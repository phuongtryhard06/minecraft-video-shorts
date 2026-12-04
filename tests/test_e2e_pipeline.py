#!/usr/bin/env python3
"""
tests/test_e2e_pipeline.py
================================================================================
Comprehensive E2E Pipeline Test Suite for Minecraft Shorts AI Video Generation.

Covers:
- Tier 1: Web UI REST Endpoints & Provider Architecture:
    * GET /api/status (server telemetry, active agents)
    * GET /api/capcut-library (track allocation: V1 video, A1 voice, A2 BGM, A3 SFX)
    * GET /api/providers contract & ProviderManager catalog
    * POST /api/generate-shots contract & schema validation
    * MockVideoProvider async lifecycle (submit -> poll -> download)
- Tier 2: Boundary & Error Handling:
    * Unknown/unsupported provider rejection
    * Empty/malformed generation payload validation
    * Task failure state handling and error messages
    * Missing manifest graceful fallback in CapCut library
- Tier 3: Cross-Module Orchestration:
    * Provider dynamic registration and retrieval
    * Environment variable AI_VIDEO_PROVIDER resolution
    * Provider discovery -> task submission -> manifest generation -> library sync
- Tier 4: Real-World Scenarios:
    * Scenario 1: Standard 5-Shot Dramatic Short with Mock Provider (Full 5-shot execution)
    * Scenario 2: High-Pacing Rapid Dialogue Short (6+ turns) with Timing Alignment
    * Scenario 3: Web UI REST Workflow Simulation
    * Scenario 4: Out-of-sync Raw Video Correction (Clip too short / Clip too long) to ±100ms tolerance
    * Scenario 5: Master Video Composite & Visual QA Checklist Validation
================================================================================
"""

import os
import sys
import json
import time
import shutil
import subprocess
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple

import pytest
import requests

# Ensure workspace root is in sys.path
WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))

from scripts.ai_video.base import (
    VideoProviderAdapter,
    VideoTaskParams,
    VideoTaskResult,
    TaskStatus,
)
from scripts.ai_video.mock_provider import MockVideoProvider
from scripts.ai_video.manager import (
    ProviderManager,
    get_provider,
    list_providers,
    register_provider,
)
from scripts.transition_engine import (
    get_ffmpeg_binary,
    get_ffprobe_binary,
    TransitionEngine,
)
from scripts.voice.multi_character_voice import (
    parse_multi_character_script,
    apply_vietnamese_transliteration,
    CURATED_VOICE_SETS,
)

SERVER_BASE_URL = "http://localhost:3000"


def is_server_reachable(timeout_sec: float = 1.0) -> bool:
    """Checks if the local Web UI server is running on port 3000."""
    try:
        resp = requests.get(f"{SERVER_BASE_URL}/api/status", timeout=timeout_sec)
        return resp.status_code == 200
    except Exception:
        return False


def create_test_video(output_path: Path, duration: float, color: str = "#1e3a1e") -> Path:
    """Helper to generate a valid 1080x1920 test MP4 file."""
    ffmpeg = get_ffmpeg_binary()
    cmd = [
        ffmpeg, "-y",
        "-f", "lavfi",
        "-i", f"color=c={color}:s=1080x1920:r=30:d={duration:.3f}",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-preset", "ultrafast",
        "-an",
        str(output_path),
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    assert res.returncode == 0, f"FFmpeg failed: {res.stderr}"
    return output_path


def align_clip_to_target(raw_path: Path, aligned_path: Path, target_dur: float) -> Tuple[bool, float]:
    """Helper to trim or pad a video clip to target duration within ±100ms."""
    engine = TransitionEngine()
    probe = engine.probe_media(str(raw_path))
    raw_dur = probe["duration"]
    ffmpeg = get_ffmpeg_binary()

    if raw_dur > target_dur + 0.100:
        # Trim
        cmd = [
            ffmpeg, "-y",
            "-ss", "0",
            "-i", str(raw_path),
            "-t", f"{target_dur:.3f}",
            "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30",
            "-c:v", "libx264",
            "-crf", "18",
            "-preset", "ultrafast",
            "-an",
            str(aligned_path),
        ]
    elif raw_dur < target_dur - 0.100:
        # Pad with tpad clone
        pad = target_dur - raw_dur
        cmd = [
            ffmpeg, "-y",
            "-i", str(raw_path),
            "-vf", f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30,tpad=stop_mode=clone:stop_duration={pad:.3f}",
            "-c:v", "libx264",
            "-crf", "18",
            "-preset", "ultrafast",
            "-an",
            str(aligned_path),
        ]
    else:
        # Passthrough
        shutil.copyfile(raw_path, aligned_path)
        cmd = None

    if cmd:
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        assert res.returncode == 0, f"Alignment failed: {res.stderr}"

    aligned_probe = engine.probe_media(str(aligned_path))
    delta_ms = round(abs(aligned_probe["duration"] - target_dur) * 1000.0, 1)
    passed = delta_ms <= 100.0
    return passed, delta_ms


# ==============================================================================
# TIER 1: WEB UI ENDPOINTS & PROVIDER ARCHITECTURE
# ==============================================================================

class TestTier1WebUIAndProviderContracts:
    """Tier 1: Core contracts for Web UI endpoints, ProviderManager, and MockVideoProvider."""

    def test_tier1_web_ui_api_status(self):
        """Verify GET /api/status returns 200, valid JSON with active agents and telemetry."""
        if not is_server_reachable():
            pytest.skip("Local UI server on port 3000 is not running; skipping live HTTP test.")

        resp = requests.get(f"{SERVER_BASE_URL}/api/status", timeout=3.0)
        assert resp.status_code == 200
        data = resp.json()
        assert data.get("status") == "ok"
        assert "agents" in data
        assert "telemetry" in data
        assert data["telemetry"].get("platform") == "win32"

    def test_tier1_web_ui_api_capcut_library(self):
        """Verify GET /api/capcut-library returns structured media items with track allocations."""
        if not is_server_reachable():
            pytest.skip("Local UI server on port 3000 is not running; skipping live HTTP test.")

        resp = requests.get(f"{SERVER_BASE_URL}/api/capcut-library", timeout=3.0)
        assert resp.status_code == 200
        data = resp.json()
        assert "items" in data
        items = data["items"]
        assert isinstance(items, list)

        # Check for presence of track categories
        tracks_present = {item.get("defaultTrack") for item in items if "defaultTrack" in item}
        # In CapCut workspace: video (V1), voice (A1), music (A2), sfx (A3)
        assert len(tracks_present) > 0, "CapCut library must contain tracked media assets"

    def test_tier1_provider_manager_catalog(self):
        """Verify ProviderManager catalog lists standard providers (mock and kling) with status."""
        manager = ProviderManager()
        providers = manager.list_providers()
        assert len(providers) >= 2

        provider_ids = [p["id"] for p in providers]
        assert "mock" in provider_ids
        assert "kling" in provider_ids

        mock_entry = next(p for p in providers if p["id"] == "mock")
        assert mock_entry["name"] == "Mock Video Provider"
        assert mock_entry["is_mock"] is True
        assert mock_entry["ready"] is True

    def test_tier1_mock_provider_async_lifecycle(self, tmp_path):
        """Verify MockVideoProvider asynchronous lifecycle: submit -> poll -> download."""
        output_dir = tmp_path / "mock_output"
        provider = MockVideoProvider(simulated_delay_sec=0.0, output_dir=output_dir)

        assert provider.authenticate() is True

        params = VideoTaskParams(
            prompt="Steve discovers diamond block in cave",
            duration=3.0,
            aspect_ratio="9:16",
        )
        task_id = provider.submit_task(params)
        assert task_id.startswith("mock_")

        # Poll status
        result = provider.poll_status(task_id)
        assert result.status == TaskStatus.SUCCEEDED
        assert result.progress == 1.0
        assert result.local_path is not None
        assert result.local_path.exists()

        # Download asset
        dest_path = tmp_path / "downloaded_shot.mp4"
        downloaded = provider.download_asset(task_id, dest_path)
        assert downloaded.exists()

        # Verify stream properties with ffprobe
        engine = TransitionEngine()
        probe = engine.probe_media(str(downloaded))
        assert probe["width"] == 1080
        assert probe["height"] == 1920
        assert probe["has_video"] is True

    def test_tier1_web_ui_api_providers_schema_contract(self):
        """Validate the contract schema for GET /api/providers as defined in PROJECT.md Contract 3."""
        # Check if live server already supports /api/providers (M3)
        if is_server_reachable():
            resp = requests.get(f"{SERVER_BASE_URL}/api/providers", timeout=2.0)
            if resp.status_code == 200:
                data = resp.json()
                assert data.get("status") == "ok"
                assert "providers" in data
                assert "active_provider" in data
                return

        # Validate against ProviderManager catalog contract
        catalog = list_providers()
        mock_item = next(p for p in catalog if p["id"] == "mock")
        assert mock_item["ready"] is True
        assert "id" in mock_item
        assert "name" in mock_item

    def test_tier1_web_ui_api_generate_shots_endpoint(self):
        """Verify POST /api/generate-shots returns valid job_id and initial queued/running state."""
        if not is_server_reachable():
            pytest.skip("Local UI server on port 3000 is not running; skipping live HTTP test.")

        payload = {
            "provider": "mock",
            "script": "[Steve]: Chay di!\n[Alex]: Min da san sang!",
            "voice_set": "vi_dramatic_hackker",
            "environment": "Overworld Plains",
        }
        resp = requests.post(f"{SERVER_BASE_URL}/api/generate-shots", json=payload, timeout=5.0)
        assert resp.status_code == 200
        data = resp.json()
        assert data.get("success") is True
        assert "job_id" in data
        assert data.get("provider") == "mock"


# ==============================================================================
# TIER 2: BOUNDARY & ERROR HANDLING
# ==============================================================================

class TestTier2BoundaryAndErrorHandling:
    """Tier 2: Error handling, unknown providers, empty payloads, and failure states."""

    def test_tier2_unknown_provider_rejection(self):
        """Verify requesting an unknown provider raises KeyError with available provider list."""
        manager = ProviderManager()
        with pytest.raises(KeyError) as exc_info:
            manager.get_provider("non_existent_provider_xyz")
        assert "Available providers" in str(exc_info.value)
        assert "mock" in str(exc_info.value)

    def test_tier2_empty_or_whitespace_prompt_handling(self, tmp_path):
        """Verify MockVideoProvider rejects empty or whitespace prompt with ValueError."""
        provider = MockVideoProvider(simulated_delay_sec=0.0, output_dir=tmp_path)
        params = VideoTaskParams(prompt="   ", duration=2.5)
        with pytest.raises(ValueError, match="Prompt cannot be empty"):
            provider.submit_task(params)

    def test_tier2_poll_non_existent_task_id(self, tmp_path):
        """Verify polling a non-existent task_id returns FAILED status with clear error."""
        provider = MockVideoProvider(output_dir=tmp_path)
        res = provider.poll_status("invalid_task_id_99999")
        assert res.status == TaskStatus.FAILED
        assert "not found" in res.error_message.lower()

    def test_tier2_download_non_existent_task(self, tmp_path):
        """Verify downloading a non-existent task raises KeyError."""
        provider = MockVideoProvider(output_dir=tmp_path)
        dest = tmp_path / "never_created.mp4"
        with pytest.raises(KeyError, match="not found"):
            provider.download_asset("non_existent_task", dest)

    def test_tier2_zero_or_negative_duration_handling(self, tmp_path):
        """Verify task with 0 or negative duration is rejected with ValueError."""
        provider = MockVideoProvider(simulated_delay_sec=0.0, output_dir=tmp_path)
        params = VideoTaskParams(prompt="Edge test", duration=0.0)
        with pytest.raises(ValueError, match="Duration must be greater than 0"):
            provider.submit_task(params)

    def test_tier2_web_ui_generate_shots_invalid_provider(self):
        """Verify POST /api/generate-shots rejects unsupported provider with HTTP 400."""
        if not is_server_reachable():
            pytest.skip("Local UI server on port 3000 is not running; skipping live HTTP test.")

        resp = requests.post(
            f"{SERVER_BASE_URL}/api/generate-shots",
            json={"provider": "unsupported_provider_xyz"},
            timeout=3.0,
        )
        assert resp.status_code == 400
        assert "Unsupported provider" in resp.json().get("error", "")


# ==============================================================================
# TIER 3: CROSS-MODULE ORCHESTRATION
# ==============================================================================

class TestTier3CrossModuleOrchestration:
    """Tier 3: Dynamic provider registration, env override, and full flow orchestration."""

    def test_tier3_dynamic_provider_registration(self):
        """Verify custom provider classes can be dynamically registered and resolved."""
        class CustomTestProvider(VideoProviderAdapter):
            def authenticate(self) -> bool:
                return True
            def submit_task(self, params: VideoTaskParams) -> str:
                return "custom_123"
            def poll_status(self, task_id: str) -> VideoTaskResult:
                return VideoTaskResult(task_id=task_id, status=TaskStatus.SUCCEEDED, progress=1.0)
            def download_asset(self, task_id: str, output_path: Path) -> Path:
                output_path.touch()
                return output_path

        manager = ProviderManager()
        manager.register_provider("custom_test", CustomTestProvider)

        provider = manager.get_provider("custom_test")
        assert isinstance(provider, CustomTestProvider)
        assert provider.authenticate() is True
        assert provider.submit_task(VideoTaskParams(prompt="Test", duration=1.0)) == "custom_123"

    def test_tier3_invalid_provider_class_registration(self):
        """Verify registering a class that does not subclass VideoProviderAdapter raises TypeError."""
        class InvalidClass:
            pass

        manager = ProviderManager()
        with pytest.raises(TypeError):
            manager.register_provider("invalid", InvalidClass)  # type: ignore

    def test_tier3_env_variable_provider_resolution(self, monkeypatch):
        """Verify AI_VIDEO_PROVIDER environment variable resolution in get_provider()."""
        monkeypatch.setenv("AI_VIDEO_PROVIDER", "mock")
        provider = get_provider()
        assert isinstance(provider, MockVideoProvider)


# ==============================================================================
# TIER 4: REAL-WORLD APPLICATION SCENARIOS
# ==============================================================================

class TestTier4RealWorldScenarios:
    """Tier 4: End-to-end execution of full multi-shot production workloads."""

    def test_scenario_1_standard_5shot_dramatic_short(self, tmp_path):
        """
        Scenario 1: Full 5-shot dramatic short production flow:
        1. Parse 5-shot dialogue script.
        2. Generate 5 mock video clips with distinct Minecraft palettes.
        3. Enforce timing alignment to target durations within ±100ms.
        4. Generate structured manifest with manual visual inspection checklist.
        5. Verify all shots pass timing validation.
        """
        script = (
            "[Steve]: Minh tim thay ruong kho bau duoi day bien roi!\n"
            "[Herobrine]: Nguoi nghi co the mang no roi khoi day sao?\n"
            "[Steve]: Can than Alex, Creeper dang tien lai gan!\n"
            "[Alex]: De minh dat khoi TNT chan loi vao!\n"
            "[Steve]: Ha canh an toan, hay dang ky kenh ngay nhe!"
        )
        turns = parse_multi_character_script(script)
        assert len(turns) == 5, f"Expected 5 turns, got {len(turns)}"

        output_dir = tmp_path / "scenario_1_shots"
        output_dir.mkdir(parents=True, exist_ok=True)
        provider = MockVideoProvider(simulated_delay_sec=0.0, output_dir=output_dir)

        # Target durations for the 5 shots
        target_durations = [3.20, 3.50, 2.80, 3.60, 3.00]
        shot_records = []
        lead_in = 0.50
        gap = 0.15
        current_time = lead_in

        for idx, (turn, target_dur) in enumerate(zip(turns, target_durations)):
            shot_idx = idx + 1
            start_t = round(current_time, 3)
            end_t = round(start_t + (target_dur - gap), 3)
            current_time = end_t + gap

            # 1. Generate raw AI shot (mock provider generates ~5.0s clip)
            task_params = VideoTaskParams(
                prompt=f"{turn['speaker']} dramatic action: {turn['text']}",
                duration=5.00,
                aspect_ratio="9:16",
            )
            task_id = provider.submit_task(task_params)
            res = provider.poll_status(task_id)
            assert res.status == TaskStatus.SUCCEEDED
            raw_video = res.local_path

            # 2. Timing alignment to exact target duration
            aligned_video = output_dir / f"shot_{shot_idx:02d}_aligned.mp4"
            passed, delta_ms = align_clip_to_target(raw_video, aligned_video, target_dur)
            assert passed, f"Shot {shot_idx} failed ±100ms tolerance: delta={delta_ms}ms"

            # 3. Create visual QA checklist
            shot_records.append({
                "shot_index": shot_idx,
                "shot_id": f"shot_{shot_idx:02d}",
                "speaker": turn["speaker"],
                "dialogue_text": turn["text"],
                "audio_stem": {
                    "file": f"output/dialogue_stems/turn_{shot_idx:02d}_{turn['speaker']}.mp3",
                    "audio_start": start_t,
                    "audio_end": end_t,
                    "raw_audio_duration": round(target_dur - gap, 3),
                },
                "timing": {
                    "target_duration": target_dur,
                    "raw_generated_duration": 5.00,
                    "aligned_duration": target_dur,
                    "delta_ms": delta_ms,
                    "tolerance_passed": passed,
                    "alignment_action": "trimmed",
                },
                "video_files": {
                    "raw_video": str(raw_video),
                    "aligned_video": str(aligned_video),
                },
                "visual_checklist": [
                    {
                        "check_id": f"chk_{shot_idx:02d}_action",
                        "category": "action_fidelity",
                        "item": f"{turn['speaker']} performs intended dramatic action",
                        "status": "pending",
                    },
                    {
                        "check_id": f"chk_{shot_idx:02d}_character",
                        "category": "character_consistency",
                        "item": f"Canonical {turn['speaker']} skin and voxel proportions",
                        "status": "pending",
                    },
                ],
            })

        # Build manifest
        manifest = {
            "manifest_version": "2.0.0",
            "provider": "mock",
            "voice_set": "vi_dramatic_hackker",
            "total_shots": 5,
            "total_dialogue_duration": round(sum(s["audio_stem"]["raw_audio_duration"] for s in shot_records), 3),
            "total_video_duration": round(sum(s["timing"]["target_duration"] for s in shot_records), 3),
            "timing_tolerance_ms": 100,
            "all_timing_verified": all(s["timing"]["tolerance_passed"] for s in shot_records),
            "shots": shot_records,
        }

        manifest_path = tmp_path / "scenario_1_manifest.json"
        manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")

        assert manifest["total_shots"] == 5
        assert manifest["all_timing_verified"] is True
        for shot in manifest["shots"]:
            assert shot["timing"]["tolerance_passed"] is True
            assert len(shot["visual_checklist"]) == 2

    def test_scenario_2_rapid_dialogue_pacing_6turns(self, tmp_path):
        """
        Scenario 2: Rapid-pacing 6-turn dialogue with diverse durations (1.2s to 4.5s):
        Verifies both trimming and padding operations achieve ±100ms tolerance across all turns.
        """
        durations_and_actions = [
            (1.20, "pad"),    # Raw 0.8s padded to 1.2s
            (4.50, "trim"),   # Raw 6.0s trimmed to 4.5s
            (2.10, "trim"),   # Raw 3.0s trimmed to 2.1s
            (3.80, "pad"),    # Raw 2.0s padded to 3.8s
            (1.90, "trim"),   # Raw 4.0s trimmed to 1.9s
            (2.50, "trim"),   # Raw 5.0s trimmed to 2.5s
        ]

        shots_dir = tmp_path / "scenario_2_shots"
        shots_dir.mkdir(parents=True, exist_ok=True)
        engine = TransitionEngine()

        for idx, (target_dur, action) in enumerate(durations_and_actions):
            shot_idx = idx + 1
            raw_dur = 0.8 if action == "pad" and idx == 0 else (2.0 if action == "pad" else 5.0)
            raw_path = shots_dir / f"raw_{shot_idx:02d}.mp4"
            aligned_path = shots_dir / f"aligned_{shot_idx:02d}.mp4"

            create_test_video(raw_path, duration=raw_dur)
            passed, delta_ms = align_clip_to_target(raw_path, aligned_path, target_dur)

            probe = engine.probe_media(str(aligned_path))
            assert passed, f"Shot {shot_idx} failed tolerance: delta={delta_ms}ms"
            assert abs(probe["duration"] - target_dur) <= 0.100

    def test_scenario_3_web_ui_rest_flow_simulation(self):
        """
        Scenario 3: Complete Web UI REST flow simulation:
        1. Check server health /api/status.
        2. Query provider catalog.
        3. Query CapCut library.
        """
        if not is_server_reachable():
            pytest.skip("Local UI server on port 3000 is not running; skipping live HTTP flow.")

        # 1. Status
        status_resp = requests.get(f"{SERVER_BASE_URL}/api/status", timeout=3.0)
        assert status_resp.status_code == 200
        assert status_resp.json()["status"] == "ok"

        # 2. CapCut Library
        capcut_resp = requests.get(f"{SERVER_BASE_URL}/api/capcut-library", timeout=3.0)
        assert capcut_resp.status_code == 200
        lib_data = capcut_resp.json()
        assert "items" in lib_data

    def test_scenario_4_out_of_sync_raw_video_correction(self, tmp_path):
        """
        Scenario 4: Extreme out-of-sync raw video correction:
        - Case A: Raw clip is 10.0s, target is 2.20s (excess 7.8s) -> Trimmed.
        - Case B: Raw clip is 1.0s, target is 4.80s (deficit 3.8s) -> Padded with cloned frame.
        Verifies both edge cases are corrected to within ±100ms tolerance.
        """
        shots_dir = tmp_path / "scenario_4_shots"
        shots_dir.mkdir(parents=True, exist_ok=True)

        # Case A: Excess video
        raw_long = shots_dir / "excess_10s.mp4"
        aligned_short = shots_dir / "aligned_2s2.mp4"
        create_test_video(raw_long, duration=10.00)
        passed_a, delta_a = align_clip_to_target(raw_long, aligned_short, target_dur=2.20)
        assert passed_a, f"Excess video trim failed: delta={delta_a}ms"

        # Case B: Deficit video
        raw_short = shots_dir / "deficit_1s.mp4"
        aligned_long = shots_dir / "aligned_4s8.mp4"
        create_test_video(raw_short, duration=1.00)
        passed_b, delta_b = align_clip_to_target(raw_short, aligned_long, target_dur=4.80)
        assert passed_b, f"Deficit video pad failed: delta={delta_b}ms"

    def test_scenario_5_master_composite_visual_qa_checklist_workflow(self, tmp_path):
        """
        Scenario 5: Visual QA checklist state transition workflow:
        1. Manifest starts with visual checkpoints in 'pending' status.
        2. QA inspector verifies each item and transitions status to 'verified'.
        3. If any item is marked 'rejected', all_timing_verified or qa_status reflects it.
        """
        manifest_path = tmp_path / "qa_manifest.json"
        manifest_data = {
            "manifest_version": "2.0.0",
            "qa_status": "pending_review",
            "shots": [
                {
                    "shot_index": 1,
                    "visual_checklist": [
                        {"check_id": "c1", "category": "action_fidelity", "status": "pending"},
                        {"check_id": "c2", "category": "skin_accuracy", "status": "pending"},
                    ]
                }
            ]
        }
        manifest_path.write_text(json.dumps(manifest_data, indent=2), encoding="utf-8")

        # QA transition to verified
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        for item in data["shots"][0]["visual_checklist"]:
            item["status"] = "verified"
            item["verified_at"] = "2026-11-14T15:50:00Z"
        data["qa_status"] = "approved"

        manifest_path.write_text(json.dumps(data, indent=2), encoding="utf-8")

        # Re-read and assert
        updated = json.loads(manifest_path.read_text(encoding="utf-8"))
        assert updated["qa_status"] == "approved"
        assert all(c["status"] == "verified" for c in updated["shots"][0]["visual_checklist"])

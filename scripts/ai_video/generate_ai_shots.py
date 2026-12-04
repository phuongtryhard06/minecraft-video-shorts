#!/usr/bin/env python3
"""
scripts/ai_video/generate_ai_shots.py
================================================================================
Batch CLI Orchestrator linking AI Video Providers, Shot Segmentation,
and Timing Alignment for Minecraft Shorts.
Generates structured shots, performs frame-accurate FFmpeg alignment,
and writes output/ai_shots_manifest.json conforming to Interface Contract 2.
================================================================================
"""

import os
import sys
import json
import time
import argparse
from pathlib import Path
from typing import Dict, Any, List, Optional, Union

from scripts.ai_video.base import VideoTaskParams, TaskStatus
from scripts.ai_video.manager import get_provider
from scripts.ai_video.shot_segmenter import ShotSegmenter
from scripts.ai_video.timing_aligner import TimingAligner

DEFAULT_CANONICAL_SCRIPT = """[Narrator]: Steve và Alex cùng nhau khám phá một hang động sâu dưới lòng đất.
[Steve]: Mình vừa tìm thấy một rương kho báu chứa đầy kim cương và Netherite!
[Alex]: Cẩn thận Steve ơi, phía sau lưng cậu có Creeper đang chuẩn bị phát nổ!
[Herobrine]: Các ngươi không thể nào trốn thoát khỏi bóng tối của ta!
[Alex]: Mau nhảy xuống hồ nước bên dưới để thoát hiểm nhanh lên!"""


def generate_ai_shots_batch(
    script_text: str,
    provider_name: str = "mock",
    voice_set_id: str = "vi_dramatic_hackker",
    output_dir: Union[str, Path] = "output/ai_shots",
    environment: str = "Overworld Plains",
    duration_limit: Optional[float] = None,
    skip_synthesis: bool = False,
    manifest_path: Optional[Union[str, Path]] = None,
) -> Dict[str, Any]:
    """
    Programmatic entry point for generating, aligning, and manifesting AI video shots.
    """
    out_dir = Path(output_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    stems_dir = out_dir / "dialogue_stems"
    stems_dir.mkdir(parents=True, exist_ok=True)

    # 1. Resolve Provider
    provider = get_provider(provider_name)
    if not provider.authenticate():
        if provider_name != "mock":
            raise RuntimeError(f"Provider '{provider_name}' failed authentication check.")
        print(f"[*] Warning: Provider {provider_name} auth check returned False, proceeding for mock.")

    # 2. Decompose Script and Build Prompts
    segmenter = ShotSegmenter(
        voice_set_id=voice_set_id,
        default_biome=environment,
        pacing_gap=0.15,
        lead_in=0.50,
    )
    shots = segmenter.segment_script(
        script_text=script_text,
        output_audio_dir=stems_dir,
        synthesize_audio=not skip_synthesis,
    )

    if not shots:
        raise ValueError("Script produced 0 dialogue turns. Please provide a valid script.")

    if duration_limit and duration_limit > 0:
        # Filter shots to fit within duration limit
        accumulated = 0.0
        filtered_shots = []
        for s in shots:
            if accumulated + s["timing"]["target_duration"] <= duration_limit:
                filtered_shots.append(s)
                accumulated += s["timing"]["target_duration"]
            elif not filtered_shots:
                filtered_shots.append(s)
                break
        shots = filtered_shots

    # 3. Instantiate Timing Aligner
    aligner = TimingAligner(tolerance_ms=100.0, target_width=1080, target_height=1920, fps=30)

    # 4. Generate and Align each Shot
    print(f"[*] Processing {len(shots)} shots using provider '{provider_name}'...")
    for s in shots:
        shot_id = s["shot_id"]
        target_dur = s["timing"]["target_duration"]
        prompt = s["visual_prompt"]["full_prompt"]
        neg_prompt = s["visual_prompt"]["negative_prompt"]

        print(f"\n[>] Generating Shot {s['shot_index']}/{len(shots)}: {shot_id}")
        print(f"    Speaker: {s['speaker']} | Target Duration: {target_dur:.2f}s")
        print(f"    Line: \"{s['dialogue_text'][:50]}...\"")

        # Submit generation task to provider
        params = VideoTaskParams(
            prompt=prompt,
            duration=target_dur,
            aspect_ratio="9:16",
            negative_prompt=neg_prompt,
        )
        task_id = provider.submit_task(params)
        print(f"    Task submitted: {task_id}, awaiting completion...")

        # Wait for provider completion
        task_result = provider.wait_for_completion(task_id, timeout_sec=120.0, poll_interval=1.0)
        if task_result.status != TaskStatus.SUCCEEDED:
            raise RuntimeError(f"Shot {shot_id} generation failed: {task_result.error_message}")

        # Download raw video
        raw_video_path = out_dir / f"raw_{shot_id}.mp4"
        provider.download_asset(task_id, raw_video_path)

        # Align video to target segment duration within ±100ms tolerance
        aligned_video_path = out_dir / f"{shot_id}.mp4"
        align_res = aligner.align(
            input_path=raw_video_path,
            output_path=aligned_video_path,
            target_duration=target_dur,
        )

        print(
            f"    Aligned: {align_res.action_taken} ({align_res.raw_duration:.2f}s -> {align_res.aligned_duration:.2f}s, "
            f"delta: {align_res.delta_ms}ms, passed: {align_res.tolerance_passed})"
        )

        # Update shot dictionary
        s["timing"]["raw_generated_duration"] = round(align_res.raw_duration, 3)
        s["timing"]["aligned_duration"] = round(align_res.aligned_duration, 3)
        s["timing"]["delta_ms"] = align_res.delta_ms
        s["timing"]["tolerance_passed"] = align_res.tolerance_passed
        s["timing"]["alignment_action"] = align_res.action_taken
        s["video_files"]["raw_video"] = str(raw_video_path.as_posix())
        s["video_files"]["aligned_video"] = str(aligned_video_path.as_posix())

    # 5. Build Unified Shot Manifest
    total_audio = round(sum(s["audio_stem"]["raw_audio_duration"] for s in shots), 2)
    total_video = round(sum(s["timing"]["aligned_duration"] for s in shots), 2)
    all_passed = all(s["timing"]["tolerance_passed"] for s in shots)
    total_checks = sum(len(s.get("visual_checklist", [])) for s in shots)

    manifest_data = {
        "manifest_version": "2.0.0",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "provider": provider_name,
        "voice_set": voice_set_id,
        "total_shots": len(shots),
        "total_dialogue_duration": total_audio,
        "total_video_duration": total_video,
        "timing_tolerance_ms": 100,
        "all_timing_verified": all_passed,
        "checklist_summary": {
            "total_checks": total_checks,
            "pending": total_checks,
            "verified": 0,
            "failed": 0,
        },
        "shots": shots,
    }

    # Write manifest file
    primary_manifest_path = Path(manifest_path) if manifest_path else (out_dir / "ai_shots_manifest.json")
    primary_manifest_path.parent.mkdir(parents=True, exist_ok=True)
    with open(primary_manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest_data, f, indent=2, ensure_ascii=False)
    print(f"\n[+] Manifest written to: {primary_manifest_path}")

    # Also keep a copy at output/ai_shots_manifest.json for Web UI integration if different
    root_manifest = Path("output/ai_shots_manifest.json")
    if primary_manifest_path.resolve() != root_manifest.resolve():
        root_manifest.parent.mkdir(parents=True, exist_ok=True)
        try:
            with open(root_manifest, "w", encoding="utf-8") as f:
                json.dump(manifest_data, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

    return manifest_data


def main():
    parser = argparse.ArgumentParser(description="Batch AI Video Shot Generation & Timing Alignment CLI")
    parser.add_argument(
        "--provider",
        type=str,
        default="mock",
        help="Video provider ID ('mock' or 'kling'). Default: 'mock'",
    )
    parser.add_argument(
        "--script-file",
        type=str,
        default=None,
        help="Path to screenplay dialogue text file. If omitted, uses default script.",
    )
    parser.add_argument(
        "--script",
        type=str,
        default=None,
        help="Inline script text to process.",
    )
    parser.add_argument(
        "--voice-set",
        type=str,
        default="vi_dramatic_hackker",
        help="Voice set ID (default: 'vi_dramatic_hackker').",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="output/ai_shots",
        help="Output directory for generated video shots and manifest (default: output/ai_shots).",
    )
    parser.add_argument(
        "--environment",
        type=str,
        default="Overworld Plains",
        help="Minecraft biome/environment setting (default: 'Overworld Plains').",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=None,
        help="Optional maximum total duration in seconds.",
    )
    parser.add_argument(
        "--skip-synthesis",
        action="store_true",
        help="Skip TTS synthesis and use existing/synthetic stems for fast testing.",
    )
    parser.add_argument(
        "--manifest-file",
        type=str,
        default=None,
        help="Explicit destination path for ai_shots_manifest.json.",
    )

    args = parser.parse_args()

    # Determine script text
    script_text = ""
    if args.script_file:
        s_path = Path(args.script_file)
        if not s_path.exists():
            print(f"[!] Error: Script file not found: {s_path}", file=sys.stderr)
            sys.exit(1)
        script_text = s_path.read_text(encoding="utf-8")
    elif args.script:
        script_text = args.script
    else:
        # Check custom_script.txt fallback
        custom_p = Path("output/custom_script.txt")
        if custom_p.exists():
            script_text = custom_p.read_text(encoding="utf-8")
        else:
            script_text = DEFAULT_CANONICAL_SCRIPT

    print("================================================================================")
    print("MINECRAFT SHORTS — SCRIPT-DRIVEN AI VIDEO SHOT GENERATION")
    print(f"Provider:    {args.provider}")
    print(f"Voice Set:   {args.voice_set}")
    print(f"Environment: {args.environment}")
    print(f"Output Dir:  {args.output_dir}")
    print("================================================================================")

    try:
        manifest = generate_ai_shots_batch(
            script_text=script_text,
            provider_name=args.provider,
            voice_set_id=args.voice_set,
            output_dir=args.output_dir,
            environment=args.environment,
            duration_limit=args.duration,
            skip_synthesis=args.skip_synthesis,
            manifest_path=args.manifest_file,
        )

        print("\n================================================================================")
        print("GENERATION SUMMARY:")
        print(f"  Total Shots:            {manifest['total_shots']}")
        print(f"  Total Dialogue Duration: {manifest['total_dialogue_duration']:.2f}s")
        print(f"  Total Video Duration:    {manifest['total_video_duration']:.2f}s")
        print(f"  All Timing Verified:    {manifest['all_timing_verified']} (±100ms tolerance)")
        print(f"  Total Visual QA Checks: {manifest['checklist_summary']['total_checks']}")
        print("================================================================================")

        if not manifest["all_timing_verified"]:
            print("[!] Warning: One or more shots exceeded the 100ms timing tolerance threshold!", file=sys.stderr)
            sys.exit(2)

        sys.exit(0)

    except Exception as e:
        print(f"[!] Error generating AI shots: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
tests/test_ai_video_provider.py
================================================================================
Comprehensive Unit & Integration Test Suite for AI Video Provider Architecture.
Verifies Base Adapter Contract, Mock Provider FFmpeg rendering & async lifecycle,
Kling AI JWT HS256 auth & API schema, and ProviderManager registry.
================================================================================
"""

import os
import time
import json
import hmac
import hashlib
import tempfile
import subprocess
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest
import requests

from scripts.ai_video.base import (
    TaskStatus,
    VideoTaskParams,
    VideoTaskResult,
    VideoProviderAdapter,
)
from scripts.ai_video.mock_provider import MockVideoProvider
from scripts.ai_video.kling_provider import (
    KlingVideoProvider,
    base64url_encode,
    base64url_decode,
)
from scripts.ai_video.manager import (
    ProviderManager,
    get_provider,
    list_providers,
    register_provider,
)
from scripts.transition_engine import get_ffprobe_binary


# ==============================================================================
# 1. Base Adapter Interface Contract Tests
# ==============================================================================

class TestBaseAdapterContract:
    """Verifies interface contracts, enums, and dataclasses."""

    def test_task_status_enum_values(self):
        assert TaskStatus.PENDING == "PENDING"
        assert TaskStatus.PROCESSING == "PROCESSING"
        assert TaskStatus.SUCCEEDED == "SUCCEEDED"
        assert TaskStatus.FAILED == "FAILED"
        assert len(TaskStatus) == 4

    def test_video_task_params_defaults(self):
        params = VideoTaskParams(prompt="Steve builds a house", duration=4.5)
        assert params.prompt == "Steve builds a house"
        assert params.duration == 4.5
        assert params.aspect_ratio == "9:16"
        assert params.negative_prompt is None
        assert params.seed is None
        assert params.reference_image_path is None
        assert isinstance(params.extra_options, dict)

    def test_video_task_result_fields(self):
        result = VideoTaskResult(
            task_id="task_123",
            status=TaskStatus.SUCCEEDED,
            progress=1.0,
            output_url="https://example.com/video.mp4",
            local_path=Path("/tmp/video.mp4"),
        )
        assert result.task_id == "task_123"
        assert result.status == TaskStatus.SUCCEEDED
        assert result.progress == 1.0
        assert result.output_url == "https://example.com/video.mp4"
        assert result.local_path == Path("/tmp/video.mp4")
        assert result.error_message is None

    def test_cannot_instantiate_abstract_base_class(self):
        with pytest.raises(TypeError):
            VideoProviderAdapter()  # type: ignore

    def test_incomplete_subclass_raises_type_error(self):
        class IncompleteProvider(VideoProviderAdapter):
            def authenticate(self) -> bool:
                return True

        with pytest.raises(TypeError):
            IncompleteProvider()  # type: ignore


# ==============================================================================
# 2. MockVideoProvider Tests (Offline, Async Simulation & FFmpeg Rendering)
# ==============================================================================

class TestMockVideoProvider:
    """Verifies MockVideoProvider async lifecycle, FFmpeg synthesis, and asset verification."""

    @pytest.fixture
    def temp_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            yield Path(tmp_dir)

    def test_mock_provider_authentication(self, temp_output_dir):
        provider = MockVideoProvider(output_dir=temp_output_dir)
        # Authentication checks FFmpeg binary locally with 0 network calls
        assert provider.authenticate() is True

    def test_mock_provider_parameter_validation(self, temp_output_dir):
        provider = MockVideoProvider(output_dir=temp_output_dir)

        with pytest.raises(ValueError, match="Prompt cannot be empty"):
            provider.submit_task(VideoTaskParams(prompt="", duration=3.0))

        with pytest.raises(ValueError, match="Duration must be greater than 0"):
            provider.submit_task(VideoTaskParams(prompt="Valid prompt", duration=0.0))

    def test_mock_provider_poll_unknown_task(self, temp_output_dir):
        provider = MockVideoProvider(output_dir=temp_output_dir)
        res = provider.poll_status("nonexistent_task_id")
        assert res.status == TaskStatus.FAILED
        assert "not found" in res.error_message.lower()

    def test_mock_provider_async_lifecycle_progression(self, temp_output_dir):
        # Configure simulated delay of 0.35s
        delay = 0.35
        provider = MockVideoProvider(simulated_delay_sec=delay, output_dir=temp_output_dir)

        params = VideoTaskParams(prompt="Steve crafting diamond sword", duration=1.0)
        task_id = provider.submit_task(params)
        assert task_id.startswith("mock_")

        # Immediate poll: task should be in progress
        initial_poll = provider.poll_status(task_id)
        assert initial_poll.status in (TaskStatus.PENDING, TaskStatus.PROCESSING)
        assert 0.0 <= initial_poll.progress < 1.0

        # Wait past simulated delay
        time.sleep(delay + 0.1)

        final_poll = provider.poll_status(task_id)
        assert final_poll.status == TaskStatus.SUCCEEDED
        assert final_poll.progress == 1.0
        assert final_poll.local_path is not None
        assert final_poll.local_path.exists()
        assert final_poll.local_path.stat().st_size > 5000

    def test_mock_provider_instant_mode(self, temp_output_dir):
        # simulated_delay_sec = 0.0 renders immediately on submission
        provider = MockVideoProvider(simulated_delay_sec=0.0, output_dir=temp_output_dir)
        params = VideoTaskParams(prompt="Creeper sneaking behind Alex", duration=1.5)

        task_id = provider.submit_task(params)
        res = provider.poll_status(task_id)

        assert res.status == TaskStatus.SUCCEEDED
        assert res.progress == 1.0
        assert res.local_path.exists()

    def test_mock_provider_ffmpeg_video_integrity_and_dimensions(self, temp_output_dir):
        """Verifies that output video is a genuine 1080x1920 vertical H.264 file with audio."""
        provider = MockVideoProvider(simulated_delay_sec=0.0, output_dir=temp_output_dir)
        target_dur = 2.0
        params = VideoTaskParams(prompt="Herobrine redstone altar", duration=target_dur)

        task_id = provider.submit_task(params)
        res = provider.poll_status(task_id)
        video_path = res.local_path

        ffprobe = get_ffprobe_binary()
        cmd = [
            ffprobe,
            "-v", "error",
            "-show_entries", "stream=width,height,codec_name,duration,codec_type",
            "-of", "json",
            str(video_path),
        ]
        probe_res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        data = json.loads(probe_res.stdout)

        video_stream = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
        audio_stream = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)

        assert video_stream is not None, "Video stream missing"
        assert video_stream["width"] == 1080, f"Expected 1080 width, got {video_stream['width']}"
        assert video_stream["height"] == 1920, f"Expected 1920 height, got {video_stream['height']}"
        assert video_stream["codec_name"] == "h264", f"Expected h264 codec, got {video_stream['codec_name']}"

        # Duration verification within 100ms tolerance
        stream_dur = float(video_stream["duration"])
        assert abs(stream_dur - target_dur) <= 0.1, f"Duration delta {abs(stream_dur - target_dur)} exceeded 100ms"

        assert audio_stream is not None, "Audio stream missing"
        assert audio_stream["codec_name"] == "aac"

    def test_mock_provider_download_asset(self, temp_output_dir):
        provider = MockVideoProvider(simulated_delay_sec=0.0, output_dir=temp_output_dir)
        params = VideoTaskParams(prompt="Steve jumping into waterfall", duration=1.0)
        task_id = provider.submit_task(params)

        target_file = temp_output_dir / "custom_destination" / "waterfall_shot.mp4"
        downloaded = provider.download_asset(task_id, target_file)

        assert downloaded.exists()
        assert downloaded == target_file.resolve()
        assert downloaded.stat().st_size > 1000

    def test_mock_provider_wait_for_completion(self, temp_output_dir):
        provider = MockVideoProvider(simulated_delay_sec=0.1, output_dir=temp_output_dir)
        params = VideoTaskParams(prompt="Zombie attacking village", duration=1.0)
        task_id = provider.submit_task(params)

        res = provider.wait_for_completion(task_id, timeout_sec=5.0, poll_interval=0.05)
        assert res.status == TaskStatus.SUCCEEDED
        assert res.progress == 1.0


# ==============================================================================
# 3. KlingVideoProvider Tests (JWT HS256 Auth & Commercial API Schema)
# ==============================================================================

class TestKlingVideoProvider:
    """Verifies Kling AI API schema, JWT signing, polling, and error handling."""

    @pytest.fixture
    def provider(self):
        return KlingVideoProvider(
            access_key="test_access_key_xyz",
            secret_key="test_secret_key_abc",
            base_url="https://api-singapore.klingai.com",
            model_name="kling-v1",
        )

    def test_authentication_without_credentials(self):
        p = KlingVideoProvider(access_key="", secret_key="")
        assert p.authenticate() is False

    def test_authentication_with_valid_credentials(self, provider):
        assert provider.authenticate() is True

    def test_jwt_hs256_structure_and_signature(self, provider):
        token = provider.generate_jwt_token()
        parts = token.split(".")
        assert len(parts) == 3, "JWT must contain header, payload, and signature separated by dots"

        header_json = base64url_decode(parts[0]).decode("utf-8")
        header = json.loads(header_json)
        assert header == {"alg": "HS256", "typ": "JWT"}

        payload_json = base64url_decode(parts[1]).decode("utf-8")
        payload = json.loads(payload_json)
        assert payload["iss"] == "test_access_key_xyz"
        assert payload["exp"] > payload["nbf"]
        assert payload["exp"] - payload["nbf"] >= 1800

        # Cryptographic verification of HMAC-SHA256 signature
        signing_input = f"{parts[0]}.{parts[1]}"
        expected_sig = hmac.new(
            b"test_secret_key_abc",
            signing_input.encode("utf-8"),
            hashlib.sha256,
        ).digest()
        actual_sig = base64url_decode(parts[2])
        assert hmac.compare_digest(expected_sig, actual_sig)

    def test_auth_headers_contain_bearer_token(self, provider):
        headers = provider.get_auth_headers()
        assert "Authorization" in headers
        assert headers["Authorization"].startswith("Bearer eyJ")
        assert headers["Content-Type"] == "application/json"

    def test_submit_task_payload_schema(self, provider):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "code": 0,
            "message": "SUCCEED",
            "data": {
                "task_id": "kling_task_98765",
                "task_status": "submitted",
            },
        }

        with patch.object(provider.session, "post", return_value=mock_response) as mock_post:
            params = VideoTaskParams(
                prompt="Minecraft Steve running from explosive Creeper",
                duration=4.8,
                aspect_ratio="9:16",
                negative_prompt="blurry, distorted",
                seed=42,
            )
            task_id = provider.submit_task(params)

            assert task_id == "kling_task_98765"
            mock_post.assert_called_once()
            call_args = mock_post.call_args
            endpoint = call_args[0][0]
            payload = call_args[1]["json"]

            assert endpoint == "https://api-singapore.klingai.com/v1/videos/text-to-video"
            assert payload["model_name"] == "kling-v1"
            assert payload["prompt"] == "Minecraft Steve running from explosive Creeper"
            assert payload["aspect_ratio"] == "9:16"
            assert payload["duration"] == "5"  # 4.8 rounded maps to Kling 5s
            assert payload["seed"] == 42
            assert payload["negative_prompt"] == "blurry, distorted"

    def test_submit_task_error_handling(self, provider):
        mock_response = MagicMock()
        mock_response.status_code = 400
        mock_response.text = '{"code": 1002, "message": "Invalid prompt content"}'
        mock_response.json.return_value = {"code": 1002, "message": "Invalid prompt content"}

        with patch.object(provider.session, "post", return_value=mock_response):
            params = VideoTaskParams(prompt="Testing error path", duration=5.0)
            with pytest.raises(RuntimeError, match="Kling task submission failed with HTTP 400"):
                provider.submit_task(params)

    def test_poll_status_transitions(self, provider):
        # 1. Submitted state
        resp_sub = MagicMock(status_code=200)
        resp_sub.json.return_value = {
            "code": 0,
            "message": "SUCCEED",
            "data": {"task_id": "tid1", "task_status": "submitted"},
        }
        with patch.object(provider.session, "get", return_value=resp_sub):
            res1 = provider.poll_status("tid1")
            assert res1.status == TaskStatus.PENDING

        # 2. Processing state
        resp_proc = MagicMock(status_code=200)
        resp_proc.json.return_value = {
            "code": 0,
            "message": "SUCCEED",
            "data": {"task_id": "tid1", "task_status": "processing"},
        }
        with patch.object(provider.session, "get", return_value=resp_proc):
            res2 = provider.poll_status("tid1")
            assert res2.status == TaskStatus.PROCESSING

        # 3. Succeed state
        resp_succ = MagicMock(status_code=200)
        resp_succ.json.return_value = {
            "code": 0,
            "message": "SUCCEED",
            "data": {
                "task_id": "tid1",
                "task_status": "succeed",
                "task_result": {
                    "videos": [{"id": "v1", "url": "https://cdn.klingai.com/v1.mp4", "duration": "5.0"}]
                },
            },
        }
        with patch.object(provider.session, "get", return_value=resp_succ):
            res3 = provider.poll_status("tid1")
            assert res3.status == TaskStatus.SUCCEEDED
            assert res3.output_url == "https://cdn.klingai.com/v1.mp4"

        # 4. Failed state
        resp_fail = MagicMock(status_code=200)
        resp_fail.json.return_value = {
            "code": 0,
            "message": "SUCCEED",
            "data": {
                "task_id": "tid1",
                "task_status": "failed",
                "task_status_msg": "Moderation flagged prompt",
            },
        }
        with patch.object(provider.session, "get", return_value=resp_fail):
            res4 = provider.poll_status("tid1")
            assert res4.status == TaskStatus.FAILED
            assert "Moderation flagged" in res4.error_message

    def test_download_and_caching(self, tempfile_path=None):
        with tempfile.TemporaryDirectory() as tmp_dir:
            cache_dir = Path(tmp_dir) / "cache"
            output_dest = Path(tmp_dir) / "output" / "final.mp4"
            provider = KlingVideoProvider(
                access_key="acc",
                secret_key="sec",
                cache_dir=cache_dir,
            )

            # Mock poll response for succeed
            poll_resp = MagicMock(status_code=200)
            poll_resp.json.return_value = {
                "code": 0,
                "data": {
                    "task_id": "cached_task_1",
                    "task_status": "succeed",
                    "task_result": {"videos": [{"url": "https://cdn.kling.com/file.mp4"}]},
                },
            }

            # Mock file stream download
            fake_video_bytes = b"FAKE_MP4_VIDEO_HEADER_CONTENT_BYTES" * 100
            dl_resp = MagicMock(status_code=200)
            dl_resp.iter_content.return_value = [fake_video_bytes]

            with patch.object(provider.session, "get", side_effect=[poll_resp, dl_resp]) as mock_get:
                downloaded = provider.download_asset("cached_task_1", output_dest)
                assert downloaded.exists()
                assert downloaded.read_bytes() == fake_video_bytes
                # Verify cached file was saved in cache directory
                assert (cache_dir / "cached_task_1.mp4").exists()

            # Second call should hit local cache without making network GET calls
            with patch.object(provider.session, "get") as mock_get_2:
                output_dest_2 = Path(tmp_dir) / "output" / "second.mp4"
                downloaded_2 = provider.download_asset("cached_task_1", output_dest_2)
                assert downloaded_2.exists()
                assert downloaded_2.read_bytes() == fake_video_bytes
                mock_get_2.assert_not_called()


# ==============================================================================
# 4. ProviderManager Tests (Dynamic Registration & Retrieval)
# ==============================================================================

class TestProviderManager:
    """Verifies ProviderManager registry, resolution, and listing."""

    def test_manager_default_registration(self):
        mgr = ProviderManager()
        providers = mgr.list_providers()
        ids = [p["id"] for p in providers]
        assert "mock" in ids
        assert "kling" in ids

    def test_get_mock_provider(self):
        mgr = ProviderManager()
        provider = mgr.get_provider("mock")
        assert isinstance(provider, MockVideoProvider)

    def test_get_kling_provider(self):
        mgr = ProviderManager()
        provider = mgr.get_provider("kling")
        assert isinstance(provider, KlingVideoProvider)

    def test_get_unknown_provider_raises_key_error(self):
        mgr = ProviderManager()
        with pytest.raises(KeyError, match="Unknown AI video provider 'unknown_backend'"):
            mgr.get_provider("unknown_backend")

    def test_environment_variable_provider_resolution(self):
        mgr = ProviderManager()
        with patch.dict(os.environ, {"AI_VIDEO_PROVIDER": "mock"}):
            p = mgr.get_provider()
            assert isinstance(p, MockVideoProvider)

    def test_custom_provider_registration(self):
        mgr = ProviderManager()

        class CustomProvider(VideoProviderAdapter):
            def authenticate(self) -> bool:
                return True
            def submit_task(self, params: VideoTaskParams) -> str:
                return "custom_1"
            def poll_status(self, task_id: str) -> VideoTaskResult:
                return VideoTaskResult(task_id=task_id, status=TaskStatus.SUCCEEDED)
            def download_asset(self, task_id: str, output_path: Path) -> Path:
                return output_path

        mgr.register_provider("custom_model", CustomProvider)
        instance = mgr.get_provider("custom_model")
        assert isinstance(instance, CustomProvider)
        assert instance.authenticate() is True

    def test_register_invalid_provider_raises_type_error(self):
        mgr = ProviderManager()
        class NotAnAdapter:
            pass
        with pytest.raises(TypeError, match="must inherit from VideoProviderAdapter"):
            mgr.register_provider("invalid", NotAnAdapter)  # type: ignore

    def test_module_level_convenience_functions(self):
        p = get_provider("mock")
        assert isinstance(p, MockVideoProvider)
        catalog = list_providers()
        assert any(item["id"] == "mock" for item in catalog)

    def test_cli_execution_mock_provider(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            out_file = Path(tmp_dir) / "cli_test_shot.mp4"
            cmd = [
                "python",
                "-m",
                "scripts.ai_video.cli",
                "--provider",
                "mock",
                "--prompt",
                "Alex finding diamonds",
                "--duration",
                "1.0",
                "--output-dir",
                tmp_dir,
                "--output-name",
                "cli_test_shot.mp4",
            ]
            res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
            assert res.returncode == 0
            assert out_file.exists()
            assert out_file.stat().st_size > 1000

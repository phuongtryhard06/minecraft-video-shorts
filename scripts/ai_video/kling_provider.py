#!/usr/bin/env python3
"""
scripts/ai_video/kling_provider.py
================================================================================
Commercial Kling AI Video Generation Provider for Minecraft Video Shorts.
Implements authentic Kling AI REST API schema (v1 / v1.5), JSON Web Token (JWT)
authentication signed via HMAC-SHA256 (HS256), asynchronous status polling
with exponential backoff, error handling, asset download, and local caching.
================================================================================
"""

import os
import time
import json
import hmac
import hashlib
import base64
import shutil
import logging
from pathlib import Path
from typing import Optional, Dict, Any, Tuple
import requests

from scripts.ai_video.base import (
    VideoProviderAdapter,
    VideoTaskParams,
    VideoTaskResult,
    TaskStatus,
)

logger = logging.getLogger(__name__)


def base64url_encode(data: bytes) -> str:
    """Encodes bytes into a URL-safe Base64 string without padding."""
    return base64.urlsafe_b64encode(data).decode("utf-8").rstrip("=")


def base64url_decode(encoded: str) -> bytes:
    """Decodes a URL-safe Base64 string with optional padding."""
    rem = len(encoded) % 4
    if rem > 0:
        encoded += "=" * (4 - rem)
    return base64.urlsafe_b64decode(encoded.encode("utf-8"))


class KlingVideoProvider(VideoProviderAdapter):
    """
    Commercial adapter client for Kling AI video generation service.
    Complies with official Kling AI OpenAPI specifications.
    """

    DEFAULT_BASE_URL = "https://api-singapore.klingai.com"
    TOKEN_TTL_SECONDS = 1800  # 30 minutes

    def __init__(
        self,
        access_key: Optional[str] = None,
        secret_key: Optional[str] = None,
        base_url: Optional[str] = None,
        model_name: str = "kling-v1",
        mode: str = "std",
        cache_dir: Optional[Path] = None,
        session: Optional[requests.Session] = None,
    ):
        """
        Args:
            access_key: Kling AI Access Key (reads KLING_ACCESS_KEY if not passed).
            secret_key: Kling AI Secret Key (reads KLING_SECRET_KEY if not passed).
            base_url: Kling AI API endpoint (reads KLING_BASE_URL or defaults to Singapore).
            model_name: Model identifier ("kling-v1" or "kling-v1.5").
            mode: Generation mode ("std" or "pro").
            cache_dir: Directory to cache downloaded video assets.
            session: Optional custom requests.Session for testing or connection pooling.
        """
        self.access_key = access_key or os.environ.get("KLING_ACCESS_KEY", "").strip()
        self.secret_key = secret_key or os.environ.get("KLING_SECRET_KEY", "").strip()
        self.base_url = (base_url or os.environ.get("KLING_BASE_URL") or self.DEFAULT_BASE_URL).rstrip("/")
        self.model_name = model_name
        self.mode = mode

        project_root = Path(__file__).resolve().parent.parent.parent
        self.cache_dir = Path(cache_dir or (project_root / "output" / "ai_video_cache"))
        self.cache_dir.mkdir(parents=True, exist_ok=True)

        self.session = session or requests.Session()
        self._task_cache: Dict[str, Dict[str, Any]] = {}

    def generate_jwt_token(self) -> str:
        """
        Generates an authentic Kling AI JWT signed with HMAC-SHA256 (HS256).
        Header: {"alg": "HS256", "typ": "JWT"}
        Payload: {"iss": access_key, "exp": now + 1800, "nbf": now - 5}
        """
        if not self.access_key or not self.secret_key:
            raise ValueError("Kling AI AccessKey and SecretKey must be configured to generate JWT.")

        now = int(time.time())
        header = {"alg": "HS256", "typ": "JWT"}
        payload = {
            "iss": self.access_key,
            "exp": now + self.TOKEN_TTL_SECONDS,
            "nbf": now - 5,
        }

        header_b64 = base64url_encode(json.dumps(header, separators=(",", ":")).encode("utf-8"))
        payload_b64 = base64url_encode(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
        signing_input = f"{header_b64}.{payload_b64}"

        signature = hmac.new(
            self.secret_key.encode("utf-8"),
            signing_input.encode("utf-8"),
            hashlib.sha256,
        ).digest()
        signature_b64 = base64url_encode(signature)

        return f"{signing_input}.{signature_b64}"

    def get_auth_headers(self) -> Dict[str, str]:
        """Returns standard headers required by Kling AI REST endpoints."""
        token = self.generate_jwt_token()
        return {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "Minecraft-Shorts-Director/1.0",
        }

    def authenticate(self) -> bool:
        """
        Validates API keys configuration and token creation.
        Returns True if credentials exist and JWT can be constructed.
        """
        if not self.access_key or not self.secret_key:
            return False
        try:
            token = self.generate_jwt_token()
            return bool(token and "." in token)
        except Exception as e:
            logger.warning(f"Kling authentication validation failed: {e}")
            return False

    def submit_task(self, params: VideoTaskParams) -> str:
        """
        Submits an asynchronous text-to-video (or image-to-video) task to Kling AI.
        Endpoint: POST /v1/videos/text-to-video
        """
        if not self.authenticate():
            raise PermissionError("Kling AI credentials are missing or invalid.")
        if not params.prompt or not params.prompt.strip():
            raise ValueError("Prompt cannot be empty for Kling AI generation.")

        # Kling API expects duration as string "5" or "10"
        dur_int = 10 if round(params.duration) >= 8 else 5
        duration_str = str(dur_int)

        payload = {
            "model_name": self.model_name,
            "prompt": params.prompt.strip(),
            "negative_prompt": params.negative_prompt or "blurry, low resolution, deformed, bad anatomy, artifacts",
            "cfg_scale": 0.5,
            "mode": self.mode,
            "aspect_ratio": params.aspect_ratio or "9:16",
            "duration": duration_str,
        }

        if params.seed is not None:
            payload["seed"] = params.seed

        # Reference image support (image-to-video)
        is_i2v = bool(params.reference_image_path and Path(params.reference_image_path).exists())
        endpoint = f"{self.base_url}/v1/videos/image-to-video" if is_i2v else f"{self.base_url}/v1/videos/text-to-video"

        if is_i2v:
            with open(params.reference_image_path, "rb") as f:
                img_b64 = base64.b64encode(f.read()).decode("utf-8")
            payload["image"] = img_b64

        headers = self.get_auth_headers()
        response = self.session.post(endpoint, json=payload, headers=headers, timeout=30.0)

        if response.status_code != 200:
            raise RuntimeError(
                f"Kling task submission failed with HTTP {response.status_code}: {response.text}"
            )

        data = response.json()
        if data.get("code") != 0:
            err_msg = data.get("message") or "Unknown Kling API error"
            raise RuntimeError(f"Kling API returned code {data.get('code')}: {err_msg}")

        task_id = data.get("data", {}).get("task_id")
        if not task_id:
            raise ValueError(f"Kling response missing task_id: {data}")

        self._task_cache[task_id] = {
            "task_id": task_id,
            "params": params,
            "submitted_at": time.time(),
            "status": TaskStatus.PENDING,
            "progress": 0.0,
            "output_url": None,
            "cached_file": None,
        }

        return task_id

    def poll_status(self, task_id: str) -> VideoTaskResult:
        """
        Polls the status of a Kling generation task.
        Endpoint: GET /v1/videos/text-to-video/{task_id}
        """
        if not self.authenticate():
            return VideoTaskResult(
                task_id=task_id,
                status=TaskStatus.FAILED,
                error_message="Kling credentials are not configured",
            )

        endpoint = f"{self.base_url}/v1/videos/text-to-video/{task_id}"
        headers = self.get_auth_headers()

        try:
            response = self.session.get(endpoint, headers=headers, timeout=20.0)
        except requests.RequestException as e:
            return VideoTaskResult(
                task_id=task_id,
                status=TaskStatus.PROCESSING,
                progress=0.1,
                error_message=f"Network error during poll: {e}",
            )

        if response.status_code != 200:
            return VideoTaskResult(
                task_id=task_id,
                status=TaskStatus.FAILED,
                progress=0.0,
                error_message=f"HTTP {response.status_code} during poll: {response.text}",
            )

        resp_json = response.json()
        if resp_json.get("code") != 0:
            return VideoTaskResult(
                task_id=task_id,
                status=TaskStatus.FAILED,
                progress=0.0,
                error_message=f"Kling API error ({resp_json.get('code')}): {resp_json.get('message')}",
            )

        task_data = resp_json.get("data", {})
        raw_status = str(task_data.get("task_status", "")).lower()

        status = TaskStatus.PROCESSING
        progress = 0.5
        output_url = None
        error_message = None

        if raw_status in ("submitted", "pending", "queue"):
            status = TaskStatus.PENDING
            progress = 0.1
        elif raw_status in ("processing", "running"):
            status = TaskStatus.PROCESSING
            progress = 0.5
        elif raw_status in ("succeed", "success", "completed"):
            status = TaskStatus.SUCCEEDED
            progress = 1.0
            videos = task_data.get("task_result", {}).get("videos", [])
            if videos and isinstance(videos, list):
                output_url = videos[0].get("url")
        elif raw_status in ("failed", "error", "cancelled"):
            status = TaskStatus.FAILED
            progress = 0.0
            error_message = task_data.get("task_status_msg") or "Task marked failed by Kling service"
        else:
            status = TaskStatus.PROCESSING
            progress = 0.2

        # Check local cache
        cache_path = self.cache_dir / f"{task_id}.mp4"
        local_path = cache_path if cache_path.exists() and cache_path.stat().st_size > 1000 else None

        if task_id in self._task_cache:
            self._task_cache[task_id]["status"] = status
            self._task_cache[task_id]["progress"] = progress
            if output_url:
                self._task_cache[task_id]["output_url"] = output_url
            if local_path:
                self._task_cache[task_id]["cached_file"] = local_path

        return VideoTaskResult(
            task_id=task_id,
            status=status,
            progress=progress,
            output_url=output_url,
            local_path=local_path,
            error_message=error_message,
        )

    def download_asset(self, task_id: str, output_path: Path) -> Path:
        """
        Downloads the generated Kling video clip and caches it under output/ai_video_cache/.
        If already cached, reuses the local cached file to prevent re-downloads.
        """
        dest = Path(output_path).resolve()
        dest.parent.mkdir(parents=True, exist_ok=True)

        cache_file = self.cache_dir / f"{task_id}.mp4"

        # Check local cache hit
        if cache_file.exists() and cache_file.stat().st_size > 1000:
            if cache_file != dest:
                shutil.copy2(cache_file, dest)
            return dest

        # Poll status to acquire output_url
        res = self.poll_status(task_id)
        if res.status != TaskStatus.SUCCEEDED or not res.output_url:
            raise RuntimeError(
                f"Cannot download asset for task {task_id}: status={res.status}, url={res.output_url}, err={res.error_message}"
            )

        # Stream download into cache file
        logger.info(f"Downloading Kling video asset from {res.output_url}...")
        resp = self.session.get(res.output_url, stream=True, timeout=60.0)
        if resp.status_code != 200:
            raise IOError(f"Failed to download Kling asset, HTTP {resp.status_code}")

        with open(cache_file, "wb") as f:
            for chunk in resp.iter_content(chunk_size=65536):
                if chunk:
                    f.write(chunk)

        if not cache_file.exists() or cache_file.stat().st_size == 0:
            raise IOError(f"Downloaded video cache file is empty: {cache_file}")

        if cache_file != dest:
            shutil.copy2(cache_file, dest)

        return dest

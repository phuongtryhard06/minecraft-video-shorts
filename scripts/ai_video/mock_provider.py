#!/usr/bin/env python3
"""
scripts/ai_video/mock_provider.py
================================================================================
Mock AI Video Generation Provider for Minecraft Video Shorts.
Simulates asynchronous provider progression (PENDING -> PROCESSING -> SUCCEEDED)
and renders genuine 1080x1920 vertical H.264 MP4 clips with audio using FFmpeg
without making any external network requests.
================================================================================
"""

import os
import time
import uuid
import shutil
import subprocess
from pathlib import Path
from typing import Optional, Dict, Any

from scripts.ai_video.base import (
    VideoProviderAdapter,
    VideoTaskParams,
    VideoTaskResult,
    TaskStatus,
)
from scripts.transition_engine import (
    get_ffmpeg_binary,
    get_ffprobe_binary,
    get_default_fontfile,
    TransitionEngine,
)


class MockVideoProvider(VideoProviderAdapter):
    """
    Offline Mock Provider simulating real AI video generation backends.
    Produces authentic, valid 1080x1920 vertical video clips for local testing
    and zero-credit-cost pipeline verification.
    """

    MINECRAFT_PALETTES = [
        {"bg": "0x1e3a1e", "name": "Creeper Forest"},
        {"bg": "0x1f2937", "name": "Deepslate Cave"},
        {"bg": "0x312e81", "name": "Nether Portal"},
        {"bg": "0x701a75", "name": "Ender Sky"},
        {"bg": "0x831843", "name": "Crimson Nether"},
        {"bg": "0x14532d", "name": "Emerald Grove"},
    ]

    def __init__(
        self,
        simulated_delay_sec: float = 1.5,
        output_dir: Optional[Path] = None,
        width: int = 1080,
        height: int = 1920,
        fps: int = 30,
    ):
        """
        Args:
            simulated_delay_sec: Simulated duration before task reaches SUCCEEDED.
                                 Set to 0.0 for immediate synchronous completion in unit tests.
            output_dir: Directory to cache generated mock video clips.
            width: Output video width (default 1080).
            height: Output video height (default 1920).
            fps: Frame rate for generated video (default 30).
        """
        self.simulated_delay_sec = max(0.0, float(simulated_delay_sec))
        self.width = width
        self.height = height
        self.fps = fps
        self.output_dir = Path(output_dir or (Path(__file__).resolve().parent.parent.parent / "output" / "mock_ai_video"))
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.ffmpeg = get_ffmpeg_binary()
        self.ffprobe = get_ffprobe_binary()
        self._transition_engine = TransitionEngine(ffmpeg_bin=self.ffmpeg, ffprobe_bin=self.ffprobe)
        self._tasks: Dict[str, Dict[str, Any]] = {}

    def authenticate(self) -> bool:
        """
        Verify local rendering tools (FFmpeg) are available.
        Does not make any network requests.
        """
        try:
            res = subprocess.run(
                [self.ffmpeg, "-version"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                check=False,
                timeout=5.0,
            )
            return res.returncode == 0
        except Exception:
            return False

    def submit_task(self, params: VideoTaskParams) -> str:
        """
        Submits a video generation task into the mock state machine.
        Returns a unique task_id.
        """
        if not params.prompt or not params.prompt.strip():
            raise ValueError("Prompt cannot be empty")
        if params.duration <= 0:
            raise ValueError(f"Duration must be greater than 0, got {params.duration}")

        task_id = f"mock_{uuid.uuid4().hex[:10]}"
        now = time.time()

        self._tasks[task_id] = {
            "task_id": task_id,
            "params": params,
            "created_at": now,
            "status": TaskStatus.PENDING,
            "progress": 0.0,
            "local_path": None,
            "error_message": None,
        }

        # If simulated delay is 0, render immediately
        if self.simulated_delay_sec == 0.0:
            self._execute_render(task_id)

        return task_id

    def poll_status(self, task_id: str) -> VideoTaskResult:
        """
        Polls the status of the simulated task.
        Transitions PENDING -> PROCESSING -> SUCCEEDED based on elapsed time.
        """
        if task_id not in self._tasks:
            return VideoTaskResult(
                task_id=task_id,
                status=TaskStatus.FAILED,
                progress=0.0,
                error_message=f"Task ID '{task_id}' not found",
            )

        task = self._tasks[task_id]

        # If already finished, return cached result
        if task["status"] in (TaskStatus.SUCCEEDED, TaskStatus.FAILED):
            return VideoTaskResult(
                task_id=task_id,
                status=task["status"],
                progress=task["progress"],
                local_path=task["local_path"],
                error_message=task["error_message"],
            )

        elapsed = time.time() - task["created_at"]

        if elapsed >= self.simulated_delay_sec:
            # Transition to SUCCEEDED and render clip
            self._execute_render(task_id)
            return VideoTaskResult(
                task_id=task_id,
                status=TaskStatus.SUCCEEDED,
                progress=1.0,
                local_path=task["local_path"],
            )
        else:
            # Ongoing progress calculation
            progress = max(0.05, min(0.95, elapsed / self.simulated_delay_sec))
            # First 25% is PENDING (queued), remaining is PROCESSING
            status = TaskStatus.PENDING if progress < 0.25 else TaskStatus.PROCESSING
            task["status"] = status
            task["progress"] = progress
            return VideoTaskResult(
                task_id=task_id,
                status=status,
                progress=progress,
            )

    def download_asset(self, task_id: str, output_path: Path) -> Path:
        """
        Copies the generated mock video to the requested output_path and verifies it.
        """
        if task_id not in self._tasks:
            raise KeyError(f"Task ID '{task_id}' not found")

        task = self._tasks[task_id]

        # If not finished yet, poll or render
        if task["status"] != TaskStatus.SUCCEEDED:
            res = self.poll_status(task_id)
            if res.status != TaskStatus.SUCCEEDED:
                # Force render if caller demands download
                self._execute_render(task_id)

        src_path = task["local_path"]
        if not src_path or not src_path.exists():
            raise FileNotFoundError(f"Generated asset for task {task_id} not found at {src_path}")

        dest = Path(output_path).resolve()
        dest.parent.mkdir(parents=True, exist_ok=True)

        if src_path != dest:
            shutil.copy2(src_path, dest)

        # Integrity check
        if not dest.exists() or dest.stat().st_size == 0:
            raise IOError(f"Asset copy failed or target is empty: {dest}")

        return dest

    def _execute_render(self, task_id: str) -> None:
        """
        Renders a genuine vertical 1080x1920 MP4 video clip via FFmpeg.
        """
        task = self._tasks[task_id]
        params: VideoTaskParams = task["params"]

        palette_idx = abs(hash(task_id)) % len(self.MINECRAFT_PALETTES)
        palette = self.MINECRAFT_PALETTES[palette_idx]

        out_file = self.output_dir / f"{task_id}.mp4"

        # Sanitize prompt for display - alphanumeric and spaces only to avoid filter parsing errors
        clean_prompt = "".join(c for c in params.prompt if c.isalnum() or c in " _-")[:45]
        label = f"MOCK AI SHOT - {clean_prompt} - {params.duration:.1f}s"
        label = label.replace(":", "-").replace("'", "")

        fontfile = get_default_fontfile()
        font_arg = f":fontfile='{fontfile}'" if fontfile else ""

        # Filtergraph: Solid background + grid + text + audio sine tone
        vf = (
            f"color=c={palette['bg']}:s={self.width}x{self.height}:r={self.fps}:d={params.duration:.3f},"
            f"drawgrid=width=108:height=192:thickness=2:color=white@0.15,"
            f"drawtext=text='{label}'{font_arg}:fontcolor=white:fontsize=48:x=(w-text_w)/2:y=(h-text_h)/2"
        )
        af = f"sine=frequency=440:duration={params.duration:.3f}"

        cmd = [
            self.ffmpeg,
            "-v", "error",
            "-y",
            "-f", "lavfi", "-i", vf,
            "-f", "lavfi", "-i", af,
            "-c:v", "libx264",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-b:a", "192k",
            "-ar", "48000",
            "-shortest",
            str(out_file),
        ]

        try:
            res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
            task["status"] = TaskStatus.SUCCEEDED
            task["progress"] = 1.0
            task["local_path"] = out_file
        except subprocess.CalledProcessError as e:
            err_msg = e.stderr.decode("utf-8", errors="ignore")
            task["status"] = TaskStatus.FAILED
            task["error_message"] = f"FFmpeg render failed: {err_msg}"
            raise RuntimeError(task["error_message"])

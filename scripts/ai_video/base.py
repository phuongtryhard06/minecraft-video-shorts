#!/usr/bin/env python3
"""
scripts/ai_video/base.py
================================================================================
Base interface and data contracts for modular AI Video Generation Providers.
Compliant with Minecraft Video Shorts 9:16 vertical standard (1080x1920).
================================================================================
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Optional, Dict, Any
import time


class TaskStatus(str, Enum):
    """Standardized asynchronous video generation task statuses."""
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"


@dataclass
class VideoTaskParams:
    """Standardized input parameters for a video generation task."""
    prompt: str
    duration: float
    aspect_ratio: str = "9:16"
    negative_prompt: Optional[str] = None
    seed: Optional[int] = None
    reference_image_path: Optional[str] = None
    extra_options: Optional[Dict[str, Any]] = field(default_factory=dict)


@dataclass
class VideoTaskResult:
    """Standardized result returned by provider status polling."""
    task_id: str
    status: TaskStatus
    progress: float = 0.0
    output_url: Optional[str] = None
    local_path: Optional[Path] = None
    error_message: Optional[str] = None


class VideoProviderAdapter(ABC):
    """
    Abstract Base Class defining the standard asynchronous lifecycle
    for all AI video generation providers (Mock, Kling, Runway, etc.).
    """

    @abstractmethod
    def authenticate(self) -> bool:
        """
        Verify API credentials, tokens, or local environment readiness.
        Returns True if authenticated and ready, False otherwise.
        """
        pass

    @abstractmethod
    def submit_task(self, params: VideoTaskParams) -> str:
        """
        Submit an asynchronous video generation task.
        Returns a unique task_id string.
        """
        pass

    @abstractmethod
    def poll_status(self, task_id: str) -> VideoTaskResult:
        """
        Poll current status and progress of a previously submitted task.
        Returns a VideoTaskResult with updated status, progress (0.0 - 1.0),
        and output asset info if completed.
        """
        pass

    @abstractmethod
    def download_asset(self, task_id: str, output_path: Path) -> Path:
        """
        Download or copy the generated video asset to a local destination file.
        Returns the resolved Path of the downloaded and verified asset.
        """
        pass

    def wait_for_completion(
        self,
        task_id: str,
        timeout_sec: float = 300.0,
        poll_interval: float = 2.0,
        backoff_factor: float = 1.2,
        max_interval: float = 15.0,
    ) -> VideoTaskResult:
        """
        Convenience blocking method that polls status with exponential backoff
        until SUCCEEDED or FAILED, or timeout is reached.
        """
        start_time = time.time()
        interval = poll_interval

        while True:
            result = self.poll_status(task_id)
            if result.status in (TaskStatus.SUCCEEDED, TaskStatus.FAILED):
                return result

            elapsed = time.time() - start_time
            if elapsed >= timeout_sec:
                return VideoTaskResult(
                    task_id=task_id,
                    status=TaskStatus.FAILED,
                    progress=result.progress,
                    error_message=f"Polling timed out after {timeout_sec:.1f}s (last status: {result.status})",
                )

            time.sleep(interval)
            interval = min(interval * backoff_factor, max_interval)

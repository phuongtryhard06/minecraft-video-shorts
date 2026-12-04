#!/usr/bin/env python3
"""
scripts/ai_video/timing_aligner.py
================================================================================
Frame-Accurate Video Timing Alignment Engine for Minecraft Shorts.
Trims or pads generated video clips to strictly match dialogue segment durations
within ±100ms tolerance via FFmpeg, probing output durations using ffprobe.
================================================================================
"""

import os
import sys
import json
import math
import shutil
import subprocess
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, Any, List, Optional, Union, Tuple

from scripts.transition_engine import (
    get_ffmpeg_binary,
    get_ffprobe_binary,
    TransitionEngine,
)


@dataclass
class AlignmentResult:
    """Detailed outcome of a video clip timing alignment operation."""
    output_path: Path
    action_taken: str  # "trimmed", "padded", or "passthrough"
    target_duration: float
    raw_duration: float
    aligned_duration: float
    delta_ms: float
    tolerance_passed: bool
    error_message: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """Convert to manifest timing dictionary conforming to PROJECT.md Contract 2."""
        return {
            "target_duration": round(self.target_duration, 3),
            "raw_generated_duration": round(self.raw_duration, 3),
            "aligned_duration": round(self.aligned_duration, 3),
            "delta_ms": round(self.delta_ms, 1),
            "tolerance_passed": self.tolerance_passed,
            "alignment_action": self.action_taken,
        }


def verify_duration_tolerance(
    actual_sec: float,
    target_sec: float,
    tolerance_ms: float = 100.0,
) -> Tuple[bool, float]:
    """
    Assert actual video duration matches target duration within ±100ms tolerance.
    Returns (tolerance_passed, delta_ms).
    """
    delta_sec = abs(actual_sec - target_sec)
    delta_ms = round(delta_sec * 1000.0, 1)
    # Add tiny epsilon to avoid floating point precision edge issues at exact boundary
    passed = delta_ms <= (tolerance_ms + 0.001)
    return passed, delta_ms


def probe_video_duration(video_path: Union[str, Path], ffprobe_bin: Optional[str] = None) -> Tuple[float, bool]:
    """
    Probe video stream duration and check if an audio stream exists.
    Returns (duration_seconds, has_audio_stream).
    """
    ffprobe = ffprobe_bin or get_ffprobe_binary()
    cmd = [
        ffprobe, "-v", "error",
        "-show_entries", "stream=codec_type:format=duration",
        "-of", "json",
        str(video_path),
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
    data = json.loads(res.stdout)
    duration = float(data.get("format", {}).get("duration", 0.0))
    streams = data.get("streams", [])
    has_audio = any(s.get("codec_type") == "audio" for s in streams)
    return duration, has_audio


def align_video_clip(
    input_path: Union[str, Path],
    output_path: Union[str, Path],
    target_duration: float,
    tolerance_ms: float = 100.0,
    target_width: int = 1080,
    target_height: int = 1920,
    fps: int = 30,
    ffmpeg_bin: Optional[str] = None,
    ffprobe_bin: Optional[str] = None,
) -> AlignmentResult:
    """
    Align a raw video clip to exact target_duration within ±100ms tolerance:
    - Trims if raw_duration > target_duration + 0.100s
    - Pads with tpad clone if raw_duration < target_duration - 0.100s
    - Conforms with passthrough if within ±0.100s boundary
    """
    inp = Path(input_path).resolve()
    out = Path(output_path).resolve()
    if not inp.exists():
        raise FileNotFoundError(f"Input video not found: {inp}")

    out.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg = ffmpeg_bin or get_ffmpeg_binary()
    ffprobe = ffprobe_bin or get_ffprobe_binary()

    # 1. Probe input duration and audio stream presence
    raw_duration, has_audio = probe_video_duration(inp, ffprobe_bin=ffprobe)

    # 2. Decide alignment action based on 100ms tolerance threshold
    threshold_sec = tolerance_ms / 1000.0  # 0.100s
    duration_diff = raw_duration - target_duration

    # Standard vertical 9:16 conforming filter chain
    vf_base = (
        f"scale={target_width}:{target_height}:force_original_aspect_ratio=increase,"
        f"crop={target_width}:{target_height},setsar=1,fps={fps}"
    )

    audio_args = ["-c:a", "aac", "-b:a", "192k"] if has_audio else ["-an"]

    if duration_diff > threshold_sec:
        # Case A: Clip is longer than target -> Frame-accurate trimming
        action = "trimmed"
        cmd = [
            ffmpeg, "-y",
            "-ss", "0",
            "-i", str(inp),
            "-t", f"{target_duration:.3f}",
            "-vf", vf_base,
            "-c:v", "libx264",
            "-crf", "18",
            "-preset", "fast",
        ] + audio_args + [str(out)]

    elif duration_diff < -threshold_sec:
        # Case B: Clip is shorter than target -> Frame-accurate padding via tpad clone
        action = "padded"
        pad_duration = target_duration - raw_duration
        vf_padded = f"{vf_base},tpad=stop_mode=clone:stop_duration={pad_duration:.3f}"
        cmd = [
            ffmpeg, "-y",
            "-i", str(inp),
            "-vf", vf_padded,
            "-c:v", "libx264",
            "-crf", "18",
            "-preset", "fast",
        ] + audio_args + [str(out)]

    else:
        # Case C: Clip is already within ±100ms tolerance -> Standard passthrough / conform
        action = "passthrough"
        cmd = [
            ffmpeg, "-y",
            "-i", str(inp),
            "-t", f"{target_duration:.3f}",
            "-vf", vf_base,
            "-c:v", "libx264",
            "-crf", "18",
            "-preset", "fast",
        ] + audio_args + [str(out)]

    # Execute FFmpeg alignment
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg alignment failed ({action}): {res.stderr}")

    # 3. Probe aligned output and verify tolerance
    aligned_duration, _ = probe_video_duration(out, ffprobe_bin=ffprobe)
    passed, delta_ms = verify_duration_tolerance(aligned_duration, target_duration, tolerance_ms=tolerance_ms)

    return AlignmentResult(
        output_path=out,
        action_taken=action,
        target_duration=target_duration,
        raw_duration=raw_duration,
        aligned_duration=aligned_duration,
        delta_ms=delta_ms,
        tolerance_passed=passed,
    )


class TimingAligner:
    """
    Object-oriented timing alignment manager supporting single-shot and batch alignment.
    """

    def __init__(
        self,
        tolerance_ms: float = 100.0,
        target_width: int = 1080,
        target_height: int = 1920,
        fps: int = 30,
        ffmpeg_bin: Optional[str] = None,
        ffprobe_bin: Optional[str] = None,
    ):
        self.tolerance_ms = tolerance_ms
        self.target_width = target_width
        self.target_height = target_height
        self.fps = fps
        self.ffmpeg_bin = ffmpeg_bin or get_ffmpeg_binary()
        self.ffprobe_bin = ffprobe_bin or get_ffprobe_binary()

    def align(
        self,
        input_path: Union[str, Path],
        output_path: Union[str, Path],
        target_duration: float,
    ) -> AlignmentResult:
        """Align a single video clip to target_duration."""
        return align_video_clip(
            input_path=input_path,
            output_path=output_path,
            target_duration=target_duration,
            tolerance_ms=self.tolerance_ms,
            target_width=self.target_width,
            target_height=self.target_height,
            fps=self.fps,
            ffmpeg_bin=self.ffmpeg_bin,
            ffprobe_bin=self.ffprobe_bin,
        )

    def batch_align(
        self,
        shot_specs: List[Dict[str, Any]],
        output_dir: Union[str, Path],
    ) -> List[AlignmentResult]:
        """
        Batch align a list of shot specs containing raw_video paths and target_durations.
        """
        results: List[AlignmentResult] = []
        out_d = Path(output_dir).resolve()
        out_d.mkdir(parents=True, exist_ok=True)

        for spec in shot_specs:
            raw_video = Path(spec["raw_video"])
            target_dur = float(spec["target_duration"])
            shot_id = spec.get("shot_id", raw_video.stem)
            out_file = out_d / f"{shot_id}_aligned.mp4"

            res = self.align(
                input_path=raw_video,
                output_path=out_file,
                target_duration=target_dur,
            )
            results.append(res)

        return results

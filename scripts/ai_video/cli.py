#!/usr/bin/env python3
"""
scripts/ai_video/cli.py
================================================================================
Command Line Interface for AI Video Generation Providers.
Enables offline mock rendering or commercial API task execution directly from CLI.
================================================================================
"""

import sys
import argparse
import json
import subprocess
from pathlib import Path

from scripts.ai_video.base import VideoTaskParams, TaskStatus
from scripts.ai_video.manager import get_provider, list_providers
from scripts.transition_engine import get_ffprobe_binary


def main():
    parser = argparse.ArgumentParser(description="Minecraft Shorts AI Video Generation CLI")
    parser.add_argument(
        "--provider",
        type=str,
        default=None,
        help="Provider ID ('mock' or 'kling'). Defaults to AI_VIDEO_PROVIDER env or 'mock'.",
    )
    parser.add_argument(
        "--prompt",
        type=str,
        required=True,
        help="Text prompt describing the visual Minecraft scene.",
    )
    parser.add_argument(
        "--duration",
        type=float,
        default=5.0,
        help="Target duration in seconds (default: 5.0).",
    )
    parser.add_argument(
        "--aspect-ratio",
        type=str,
        default="9:16",
        help="Aspect ratio (default: '9:16').",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="output/ai_shots",
        help="Output directory to save final video asset (default: output/ai_shots).",
    )
    parser.add_argument(
        "--output-name",
        type=str,
        default=None,
        help="Explicit output filename (e.g. shot_01.mp4). Defaults to auto-generated name.",
    )
    parser.add_argument(
        "--negative-prompt",
        type=str,
        default=None,
        help="Optional negative prompt.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional random seed for generation reproducibility.",
    )
    parser.add_argument(
        "--list-providers",
        action="store_true",
        help="List available video generation providers and exit.",
    )

    args = parser.parse_args()

    if args.list_providers:
        catalog = list_providers()
        print(json.dumps(catalog, indent=2))
        sys.exit(0)

    try:
        provider = get_provider(args.provider)
    except KeyError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"[*] Selected AI Video Provider: {args.provider or 'default'}")
    if not provider.authenticate():
        print(f"[!] Warning: Provider {args.provider} failed authentication check. Check credentials/environment.", file=sys.stderr)
        if args.provider != "mock":
            sys.exit(1)

    out_dir = Path(args.output_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    params = VideoTaskParams(
        prompt=args.prompt,
        duration=args.duration,
        aspect_ratio=args.aspect_ratio,
        negative_prompt=args.negative_prompt,
        seed=args.seed,
    )

    print(f"[*] Submitting task: '{params.prompt}' (Target: {params.duration:.2f}s, {params.aspect_ratio})...")
    task_id = provider.submit_task(params)
    print(f"[+] Task submitted successfully. Task ID: {task_id}")

    print("[*] Polling task status...")
    result = provider.wait_for_completion(task_id, timeout_sec=600.0, poll_interval=1.0)

    if result.status != TaskStatus.SUCCEEDED:
        print(f"[-] Generation failed with status {result.status}: {result.error_message}", file=sys.stderr)
        sys.exit(1)

    out_filename = args.output_name or f"shot_{task_id}.mp4"
    final_output_path = out_dir / out_filename

    print(f"[*] Downloading/retrieving asset to {final_output_path}...")
    saved_path = provider.download_asset(task_id, final_output_path)
    print(f"[+] Generated video ready: {saved_path} (Size: {saved_path.stat().st_size} bytes)")

    # Probe duration and format
    ffprobe = get_ffprobe_binary()
    try:
        cmd = [
            ffprobe,
            "-v", "error",
            "-show_entries", "stream=width,height,codec_name,duration,codec_type",
            "-of", "json",
            str(saved_path),
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, check=True)
        probe_data = json.loads(res.stdout)
        v_stream = next((s for s in probe_data.get("streams", []) if s.get("codec_type") == "video"), None)
        if v_stream:
            print(f"[+] Verified Stream: {v_stream.get('width')}x{v_stream.get('height')}, Codec: {v_stream.get('codec_name')}, Duration: {float(v_stream.get('duration', 0)):.3f}s")
    except Exception as e:
        print(f"[!] Probe check skipped: {e}")

    return 0


if __name__ == "__main__":
    sys.exit(main())

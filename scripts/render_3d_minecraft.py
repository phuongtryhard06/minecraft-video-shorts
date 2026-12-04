#!/usr/bin/env python3
"""
scripts/render_3d_minecraft.py
================================================================================
Standalone CLI Orchestrator for 3D Procedural Minecraft Video Generation.
Invokes Blender 5.2.3 LTS headless to generate and render 1080x1920 3D Minecraft
shot clips (Hook, Tension, Pause, Climax, CTA Outro) totaling ~45 seconds,
verifies output video integrity with FFprobe, and outputs performance metrics.

Usage:
    python scripts/render_3d_minecraft.py --dry-run
    python scripts/render_3d_minecraft.py --shots 1,2,3,4,5
    python scripts/render_3d_minecraft.py --verify-only
================================================================================
"""

import os
import sys
import time
import json
import shutil
import argparse
import subprocess
from pathlib import Path
from typing import List, Dict, Any, Optional

# Ensure WinGet paths are in PATH
WINGET_LINKS = r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Links"
if os.path.exists(WINGET_LINKS) and WINGET_LINKS not in os.environ.get("PATH", ""):
    os.environ["PATH"] = WINGET_LINKS + os.pathsep + os.environ.get("PATH", "")


def get_project_root() -> Path:
    """Finds the root directory of the stickman-video-director project."""
    env_root = os.environ.get("PROJECT_ROOT")
    if env_root and os.path.isdir(env_root):
        return Path(env_root).resolve()
    current = Path(__file__).resolve().parent
    for parent in [current, current.parent, current.parent.parent]:
        if (parent / "assets" / "minecraft").exists():
            return parent
    return Path("d:/du_an/stickman-video-director").resolve()


PROJECT_ROOT = get_project_root()
DEFAULT_OUTPUT_DIR = PROJECT_ROOT / "output" / "3d_shots"
DEFAULT_TEMP_DIR = PROJECT_ROOT / "output" / "temp_3d_frames"
BLENDER_SCRIPT = PROJECT_ROOT / "scripts" / "blender" / "build_3d_shots.py"


def find_blender_binary(custom_path: Optional[str] = None) -> str:
    """Locates Blender executable with priority given to D:\\blender.exe."""
    candidates = [
        custom_path,
        os.environ.get("BLENDER_PATH"),
        r"D:\blender.exe",
        shutil.which("blender"),
        r"C:\Program Files\Blender Foundation\Blender 5.2\blender.exe",
        r"C:\Program Files\Blender Foundation\Blender\blender.exe",
    ]
    for c in candidates:
        if c and os.path.exists(c) and os.path.isfile(c):
            return str(Path(c).resolve())
    raise FileNotFoundError(
        "Blender 5.2.3 executable not found. Checked 'D:\\blender.exe', PATH, and standard directories."
    )


def find_ffprobe_binary() -> str:
    """Locates ffprobe binary."""
    candidates = [
        shutil.which("ffprobe"),
        os.environ.get("FFPROBE_PATH"),
        r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe",
        r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffprobe.exe",
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return str(c)
    return "ffprobe"


def ensure_procedural_assets():
    """Validates required textures and generates missing procedural assets if necessary."""
    textures_dir = PROJECT_ROOT / "assets" / "minecraft" / "textures" / "blocks"
    skins_dir = PROJECT_ROOT / "assets" / "minecraft" / "skins"
    textures_dir.mkdir(parents=True, exist_ok=True)
    skins_dir.mkdir(parents=True, exist_ok=True)
    
    # Check diamond_ore.png
    diamond_path = textures_dir / "diamond_ore.png"
    if not diamond_path.exists():
        stone_path = textures_dir / "stone.png"
        if not stone_path.exists():
            stone_path = PROJECT_ROOT / "assets" / "minecraft" / "environments" / "textures" / "blocks" / "stone.png"
        if stone_path.exists():
            try:
                from PIL import Image, ImageDraw
                im = Image.open(stone_path).convert('RGBA')
                d = ImageDraw.Draw(im)
                cyan = (79, 228, 228, 255)
                dark_cyan = (21, 145, 145, 255)
                white = (255, 255, 255, 255)
                flecks = [(3, 4), (4, 4), (4, 5), (10, 3), (11, 3), (7, 8), (8, 8), (12, 10), (13, 10)]
                for x, y in flecks:
                    d.point((x, y), fill=cyan)
                d.point((3, 4), fill=white)
                d.point((10, 3), fill=white)
                d.point((4, 5), fill=dark_cyan)
                im.save(diamond_path)
            except Exception as e:
                print(f"[WARN] Could not auto-generate diamond_ore.png: {e}")

    # Check creeper.png
    creeper_path = skins_dir / "creeper.png"
    if not creeper_path.exists():
        try:
            from PIL import Image, ImageDraw
            import random
            im = Image.new('RGBA', (64, 64), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            rng = random.Random(42)
            shades = [(45, 140, 45, 255), (60, 175, 60, 255), (30, 110, 30, 255), (70, 190, 70, 255)]
            for x in range(32):
                for y in range(16):
                    d.point((x, y), fill=rng.choice(shades))
            black = (17, 17, 17, 255)
            # Eyes: 2x2 at x=9..10, 13..14 on y=10..11
            d.rectangle([9, 10, 10, 11], fill=black)
            d.rectangle([13, 10, 14, 11], fill=black)
            # Nose: x=11..12 on y=12..13 (bridge at y=10..11 remains green)
            d.rectangle([11, 12, 12, 13], fill=black)
            # Mouth: top corners at y=13, bar at y=14, inverted notch at y=15
            d.point((10, 13), fill=black)
            d.point((13, 13), fill=black)
            d.rectangle([9, 14, 14, 14], fill=black)
            d.point((10, 15), fill=black)
            d.point((13, 15), fill=black)
            for x in range(16, 40):
                for y in range(16, 32):
                    d.point((x, y), fill=rng.choice(shades))
            for x in range(0, 32):
                for y in range(32, 64):
                    d.point((x, y), fill=rng.choice(shades))
            im.save(creeper_path)
        except Exception as e:
            print(f"[WARN] Could not auto-generate creeper.png: {e}")


def probe_video(video_path: Path) -> Dict[str, Any]:
    """Runs ffprobe on an MP4 file and returns video stream properties."""
    ffprobe_bin = find_ffprobe_binary()
    cmd = [
        ffprobe_bin,
        "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate,duration,codec_name,pix_fmt",
        "-show_entries", "format=duration,size",
        "-of", "json",
        str(video_path)
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0:
        return {"error": res.stderr.strip()}
    try:
        data = json.loads(res.stdout)
        stream = data.get("streams", [{}])[0]
        fmt = data.get("format", {})
        
        # Duration fallback
        duration = float(stream.get("duration") or fmt.get("duration") or 0.0)
        return {
            "valid": True,
            "width": stream.get("width"),
            "height": stream.get("height"),
            "aspect": f"{stream.get('width')}:{stream.get('height')}",
            "codec": stream.get("codec_name"),
            "pix_fmt": stream.get("pix_fmt"),
            "fps": stream.get("r_frame_rate"),
            "duration": round(duration, 3),
            "size_bytes": int(fmt.get("size") or video_path.stat().st_size)
        }
    except Exception as e:
        return {"error": str(e)}


def run_3d_render_pipeline(
    shots: str = "all",
    dry_run: bool = False,
    fps: int = 30,
    output_dir: Optional[Path] = None,
    blender_path: Optional[str] = None,
    biome: str = "nether_portal_arena"
) -> Dict[str, Any]:
    """
    Executes headless Blender to generate and render 3D Minecraft shot clips,
    verifying all outputs and logging metrics.
    """
    start_time = time.time()
    out_dir = (output_dir or DEFAULT_OUTPUT_DIR).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    
    blender_bin = find_blender_binary(blender_path)
    print(f"================================================================================")
    print(f"🎬 3D MINECRAFT VIDEO DIRECTOR — RENDER RUNNER")
    print(f"================================================================================")
    print(f"  • Blender Executable : {blender_bin}")
    print(f"  • Blender Script     : {BLENDER_SCRIPT}")
    print(f"  • Output Directory   : {out_dir}")
    print(f"  • Target Biome       : {biome}")
    print(f"  • Target Shots       : {shots}")
    print(f"  • Frame Rate         : {fps} FPS")
    print(f"  • Dry-Run Mode       : {dry_run}")
    print(f"================================================================================")
    
    ensure_procedural_assets()
    
    # Construct Blender command line
    cmd = [
        blender_bin,
        "-b",
        "-P", str(BLENDER_SCRIPT),
        "--",
        "--shot", shots,
        "--biome", biome,
        "--output-dir", str(out_dir),
        "--fps", str(fps),
    ]
    if dry_run:
        cmd.append("--dry-run")
        
    print(f"\n[EXEC] Running Blender headless...")
    render_proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    
    # Print Blender output
    print(render_proc.stdout)
    
    if render_proc.returncode != 0:
        raise RuntimeError(f"Blender execution failed with exit code {render_proc.returncode}")
        
    elapsed = round(time.time() - start_time, 2)
    
    # Verify generated shots
    shot_manifest = {
        1: "shot1_hook.mp4",
        2: "shot2_tension.mp4",
        3: "shot3_pause.mp4",
        4: "shot4_climax.mp4",
        5: "shot5_cta.mp4"
    }
    
    if shots.lower() == "all":
        target_indices = [1, 2, 3, 4, 5]
    else:
        target_indices = [int(s.strip()) for s in shots.split(",") if s.strip().isdigit()]
        
    verified_shots = []
    total_duration = 0.0
    total_size = 0
    all_valid = True
    
    print("\n================================================================================")
    print("📊 3D SHOT CLIPS VERIFICATION REPORT")
    print("================================================================================")
    print(f"{'Shot File':<20} | {'Resolution':<10} | {'Codec':<8} | {'Duration':<8} | {'Size (KB)':<10} | {'Status'}")
    print("-" * 75)
    
    for idx in target_indices:
        fname = shot_manifest.get(idx)
        if not fname:
            continue
        clip_path = out_dir / fname
        if not clip_path.exists():
            print(f"{fname:<20} | {'MISSING':<10} | {'-':<8} | {'-':<8} | {'-':<10} | ❌ FAILED")
            all_valid = False
            continue
            
        probe = probe_video(clip_path)
        if probe.get("valid"):
            res_str = f"{probe['width']}x{probe['height']}"
            dur_str = f"{probe['duration']}s"
            size_kb = f"{probe['size_bytes'] / 1024:.1f}"
            status = "✅ PASS" if (probe['width'] == 1080 and probe['height'] == 1920) else "⚠️ RES_MISMATCH"
            print(f"{fname:<20} | {res_str:<10} | {probe['codec']:<8} | {dur_str:<8} | {size_kb:<10} | {status}")
            verified_shots.append({
                "shot_index": idx,
                "filename": fname,
                "path": str(clip_path),
                **probe
            })
            total_duration += probe['duration']
            total_size += probe['size_bytes']
        else:
            print(f"{fname:<20} | {'ERROR':<10} | {'-':<8} | {'-':<8} | {'-':<10} | ❌ {probe.get('error', 'probe failed')}")
            all_valid = False
            
    print("=" * 75)
    print(f"Total Clips   : {len(verified_shots)} / {len(target_indices)}")
    print(f"Total Duration: {total_duration:.2f} seconds")
    print(f"Total Size    : {total_size / (1024 * 1024):.2f} MB")
    print(f"Pipeline Time : {elapsed} seconds")
    print("================================================================================\n")
    
    report = {
        "success": all_valid and len(verified_shots) > 0,
        "elapsed_seconds": elapsed,
        "shots_count": len(verified_shots),
        "total_duration": total_duration,
        "total_size_bytes": total_size,
        "shots": verified_shots
    }
    
    # Save manifest report
    manifest_path = out_dir / "3d_shots_manifest.json"
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
        
    return report


def main():
    parser = argparse.ArgumentParser(description="3D Minecraft Video Director - Render Runner")
    parser.add_argument("--shots", default="all", help="Comma-separated shots to render (e.g. '1,2,3,4,5' or '1' or 'all')")
    parser.add_argument("--biome", default="nether_portal_arena", help="Biome theme: nether_portal_arena, oak_forest_treehouse")
    parser.add_argument("--dry-run", action="store_true", help="Quick test run (renders 1s per shot)")
    parser.add_argument("--fps", type=int, default=30, help="Frames per second")
    parser.add_argument("--output-dir", default=None, help="Output directory for MP4 clips")
    parser.add_argument("--blender-path", default=None, help="Path to Blender executable")
    parser.add_argument("--verify-only", action="store_true", help="Only verify existing rendered shots without re-rendering")
    parser.add_argument("--assemble", action="store_true", help="Assemble final master 3D video with transitions, voice audio, and CTA")
    parser.add_argument("--assemble-only", action="store_true", help="Assemble master video from existing rendered shots without re-rendering")
    parser.add_argument("--voice-set", default="vi_dramatic_hackker", help="Voice set for master assembly (vi_dramatic_hackker / en_charismatic_trending)")
    
    args = parser.parse_args()
    if args.output_dir:
        out_dir = Path(args.output_dir).resolve()
    else:
        if args.biome and args.biome != "nether_portal_arena":
            out_dir = (PROJECT_ROOT / "output" / f"3d_shots_{args.biome}").resolve()
        else:
            out_dir = DEFAULT_OUTPUT_DIR.resolve()
    
    if args.assemble_only:
        print(f"🎬 Assembling master video from existing 3D shots in {out_dir}...")
        from scripts.assemble_master_video import assemble_master_video
        asm_report = assemble_master_video(shots_dir=out_dir, voice_set_id=args.voice_set, fps=args.fps)
        sys.exit(0 if asm_report["success"] else 1)

    if args.verify_only:
        print(f"🔍 Verifying 3D shot clips in {out_dir}...")
        manifest = out_dir / "3d_shots_manifest.json"
        for shot_file in sorted(out_dir.glob("shot*.mp4")):
            probe = probe_video(shot_file)
            print(f"  • {shot_file.name}: {probe}")
        sys.exit(0)
        
    try:
        report = run_3d_render_pipeline(
            shots=args.shots,
            dry_run=args.dry_run,
            fps=args.fps,
            output_dir=out_dir,
            blender_path=args.blender_path,
            biome=args.biome
        )
        if not report["success"]:
            sys.exit(1)
            
        if args.assemble:
            print(f"\n🎬 Assembling final master video from rendered 3D shots...")
            from scripts.assemble_master_video import assemble_master_video
            asm_report = assemble_master_video(shots_dir=out_dir, voice_set_id=args.voice_set, fps=args.fps)
            if not asm_report["success"]:
                sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error in 3D render pipeline: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()

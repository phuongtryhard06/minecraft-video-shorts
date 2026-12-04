#!/usr/bin/env python3
"""
scripts/cta/generate_cta.py
================================================================================
Procedural End-Screen CTA Animation Component (Requirement R3).
Generates high-definition Like & Subscribe bilingual animations with 100% true
RGBA transparency (ProRes 4444 MOV and WebM VP9).

Safe Zone Adherence (YouTube Shorts 9:16 Canvas 1080x1920):
- Horizontal Safe Zone: X: 5% to 85% (54px to 918px), strictly avoiding right 15%
  Shorts native action icons (Like, Dislike, Comment, Share).
- Vertical Safe Zone: Y: 35% to 65% (672px to 1248px), strictly avoiding upper
  subtitles (pixels 384-538) and bottom Shorts UI exclusion zone (pixels 1440-1920).
================================================================================
"""

import os
import sys
import math
import shutil
import argparse
import subprocess
from pathlib import Path
from typing import Generator, Optional, Tuple, Dict, Any
from PIL import Image, ImageDraw, ImageFont

# Add project root to sys.path
WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))

# Ensure WinGet paths are in PATH
WINGET_LINKS = r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Links"
if os.path.exists(WINGET_LINKS) and WINGET_LINKS not in os.environ.get("PATH", ""):
    os.environ["PATH"] = WINGET_LINKS + os.pathsep + os.environ.get("PATH", "")


def get_ffmpeg_binary() -> str:
    """Resolve path to ffmpeg binary with multiple fallbacks."""
    candidates = [
        shutil.which("ffmpeg"),
        os.environ.get("FFMPEG_PATH"),
        r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe",
        r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe",
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    return "ffmpeg"


def get_ffprobe_binary() -> str:
    """Resolve path to ffprobe binary with multiple fallbacks."""
    candidates = [
        shutil.which("ffprobe"),
        os.environ.get("FFPROBE_PATH"),
        r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Links\ffprobe.exe",
        r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffprobe.exe",
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    return "ffprobe"


def get_font(size: int = 64) -> ImageFont.FreeTypeFont:
    """Find and return high-contrast bold font supporting Vietnamese diacritics."""
    candidates = [
        r"C:\Windows\Fonts\arialbd.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf",
        r"C:\Windows\Fonts\tahomabd.ttf",
        str(WORKSPACE_ROOT / "assets" / "fonts" / "Montserrat.ttf"),
        r"C:\Windows\Fonts\arial.ttf",
    ]
    for cand in candidates:
        if os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size)
            except Exception:
                continue
    return ImageFont.load_default()


# ==============================================================================
# 1. High-Resolution Procedural Asset Generators
# ==============================================================================

def create_hd_like_icon(size: int = 512) -> Image.Image:
    """
    Renders high-definition Like icon matching reference:
    - Sky blue fill (#5CA3F3 / RGB [92, 163, 243])
    - Crisp white outline (stroke 8px scaled)
    - Distinct vertical sleeve/cuff separated by a narrow slit
    - Upright thumb and curved fingers
    """
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    s = size / 200.0
    blue = (92, 163, 243, 255)
    white = (255, 255, 255, 255)

    # 1. Sleeve / Cuff (vertical rounded bar on the left)
    cuff_box = [int(22 * s), int(74 * s), int(54 * s), int(174 * s)]
    draw.rounded_rectangle(cuff_box, radius=int(9 * s), fill=blue, outline=white, width=int(7 * s))

    # 2. Main hand body + upright thumb + 4 folded fingers
    pts = [
        (64 * s, 84 * s),
        (96 * s, 84 * s),
        (112 * s, 28 * s),
        (136 * s, 30 * s),
        (136 * s, 64 * s),
        (174 * s, 72 * s),
        (180 * s, 96 * s),
        (172 * s, 102 * s),
        (180 * s, 118 * s),
        (172 * s, 126 * s),
        (178 * s, 142 * s),
        (168 * s, 150 * s),
        (174 * s, 164 * s),
        (154 * s, 174 * s),
        (64 * s, 174 * s),
    ]
    draw.polygon(pts, fill=blue)
    draw.line(pts + [pts[0]], fill=white, width=int(8 * s), joint="curve")

    # Inner finger separation creases
    draw.line([(136 * s, 102 * s), (170 * s, 102 * s)], fill=white, width=int(5 * s))
    draw.line([(136 * s, 126 * s), (170 * s, 126 * s)], fill=white, width=int(5 * s))
    draw.line([(136 * s, 150 * s), (166 * s, 150 * s)], fill=white, width=int(5 * s))

    return img


def create_hd_hand_cursor(size: Tuple[int, int] = (480, 660)) -> Image.Image:
    """
    Renders high-definition cartoon gloved pointing hand cursor:
    - Pure white cartoon glove (#FFFFFF) pointing straight UP
    - High-visibility neon cyan/teal contour (#2CE6D0 / RGB [44, 230, 208])
    - Outer dark separator contour (#0B1317 / RGB [11, 19, 23])
    - Wrist cuff crease curves and knuckle accents
    """
    w, h = size
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    sx = w / 200.0
    sy = h / 280.0

    cyan = (44, 230, 208, 255)
    white = (255, 255, 255, 255)
    dark = (11, 19, 23, 255)

    # Hand contour points: pointing index straight UP
    pts = [
        (86 * sx, 260 * sy),
        (50 * sx, 236 * sy),
        (32 * sx, 200 * sy),
        (24 * sx, 160 * sy),
        (32 * sx, 128 * sy),
        (48 * sx, 104 * sy),
        (80 * sx, 96 * sy),
        (80 * sx, 30 * sy),
        (94 * sx, 16 * sy),
        (112 * sx, 16 * sy),
        (124 * sx, 30 * sy),
        (126 * sx, 104 * sy),
        (144 * sx, 92 * sy),
        (176 * sx, 110 * sy),
        (188 * sx, 128 * sy),
        (180 * sx, 150 * sy),
        (144 * sx, 176 * sy),
        (128 * sx, 220 * sy),
        (120 * sx, 260 * sy),
    ]

    # Layer 1: Outer dark stroke
    draw.polygon(pts, fill=dark)
    draw.line(pts + [pts[0]], fill=dark, width=int(14 * sx), joint="curve")

    # Layer 2: Neon cyan contour
    draw.polygon(pts, fill=cyan)
    draw.line(pts + [pts[0]], fill=cyan, width=int(9 * sx), joint="curve")

    # Layer 3: Inner white glove body
    draw.polygon(pts, fill=white)

    # Layer 4: Crisp inner cyan stroke
    draw.line(pts + [pts[0]], fill=cyan, width=int(6 * sx), joint="curve")

    # Layer 5: Glove crease curves & details
    draw.arc([68 * sx, 240 * sy, 138 * sx, 266 * sy], start=180, end=360, fill=cyan, width=int(4 * sx))
    draw.line([(58 * sx, 134 * sy), (82 * sx, 148 * sy)], fill=cyan, width=int(4 * sx))
    draw.line([(50 * sx, 174 * sy), (78 * sx, 184 * sy)], fill=cyan, width=int(4 * sx))

    return img


def create_hd_pill_button(text: str, lang: str = "vi", size: Tuple[int, int] = (640, 160)) -> Image.Image:
    """
    Renders stadium pill button:
    - Pure white capsule (#FFFFFF, radius = height / 2)
    - Crisp bold centered text (Vietnamese "Đăng ký" or English "Subscribe")
    - Subtle inner border for contrast
    """
    w, h = size
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    radius = h // 2

    # Stadium capsule
    draw.rounded_rectangle([4, 4, w - 5, h - 5], radius=radius, fill=(255, 255, 255, 255), outline=(225, 230, 235, 255), width=4)

    # Typography
    font_size = 76 if len(text) <= 8 else 66
    font = get_font(font_size)

    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = (w - tw) // 2
    ty = (h - th) // 2 - int(bbox[1])
    draw.text((tx, ty), text, font=font, fill=(17, 17, 17, 255))

    return img


# ==============================================================================
# 2. Motion Easing Functions
# ==============================================================================

def ease_out_back(x: float) -> float:
    """Overshoot ease-out curve for bouncy card entry."""
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * math.pow(x - 1, 3) + c1 * math.pow(x - 1, 2)


def ease_in_out(x: float) -> float:
    """Smooth S-curve easing for cursor gliding."""
    return 2 * x * x if x < 0.5 else 1 - math.pow(-2 * x + 2, 2) / 2


# ==============================================================================
# 3. Canvas Frame Renderer
# ==============================================================================

def render_cta_frame(
    t: float,
    duration: float = 3.5,
    lang: str = "vi",
    width: int = 1080,
    height: int = 1920,
    like_asset: Optional[Image.Image] = None,
    hand_asset: Optional[Image.Image] = None,
    pill_asset: Optional[Image.Image] = None,
) -> Image.Image:
    """
    Renders single RGBA frame at timestamp t with full choreography:
    - 0.0s - 0.4s: Cards pop-in with overshoot
    - 0.3s - 0.8s: Hand cursors glide in from bottom
    - 1.0s - 1.35s: Tactile click moment (hand presses up, button scales/pulses)
    - 1.35s - End: Organic idle breathing / floating loop
    """
    frame = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(frame)

    # Load master assets if not supplied
    if like_asset is None:
        like_asset = create_hd_like_icon(512)
    if hand_asset is None:
        hand_asset = create_hd_hand_cursor((480, 660))
    if pill_asset is None:
        text = "Đăng ký" if lang.lower() == "vi" else "Subscribe"
        pill_asset = create_hd_pill_button(text, lang=lang)

    # Animation timing keypoints
    t_enter = 0.4
    t_click = 1.05
    t_click_dur = 0.30

    # Layout coordinates (Centered in middle-third safe zone: Y in [672, 1248])
    # Left Card Center: (215, 885), Width: 270, Height: 380 (X: 80 to 350)
    # Right Card Center: (640, 885), Width: 490, Height: 380 (X: 395 to 885)
    # Both strictly inside Safe Zones X: [54, 918] and Y: [672, 1248] across all frames
    lc_cx, lc_cy = 215, 885
    rc_cx, rc_cy = 640, 885

    card_alpha = min(1.0, max(0.0, t / 0.25))
    card_scale = ease_out_back(min(1.0, t / t_enter)) if t < t_enter else 1.0

    # 1. Render Left Backdrop Card (Black card)
    lc_w = int(270 * card_scale)
    lc_h = int(380 * card_scale)
    lc_x1 = lc_cx - lc_w // 2
    lc_y1 = lc_cy - lc_h // 2
    card_color = (0, 0, 0, int(235 * card_alpha))

    if lc_w > 10 and lc_h > 10:
        draw.rounded_rectangle([lc_x1, lc_y1, lc_x1 + lc_w, lc_y1 + lc_h], radius=22, fill=card_color)

    # 2. Render Right Backdrop Card (Black card)
    rc_w = int(490 * card_scale)
    rc_h = int(380 * card_scale)
    rc_x1 = rc_cx - rc_w // 2
    rc_y1 = rc_cy - rc_h // 2

    if rc_w > 10 and rc_h > 10:
        draw.rounded_rectangle([rc_x1, rc_y1, rc_x1 + rc_w, rc_y1 + rc_h], radius=22, fill=card_color)

    if t < 0.12:
        return frame

    # 3. Like Button & Click Reaction
    like_scale = 1.0
    if t >= t_click and t < t_click + t_click_dur:
        ct = (t - t_click) / t_click_dur
        like_scale = 1.0 + 0.22 * math.sin(ct * math.pi)

    lw = int(160 * like_scale)
    lh = int(160 * like_scale)
    if lw > 0 and lh > 0:
        like_scaled = like_asset.resize((lw, lh), Image.Resampling.LANCZOS)
        lx = lc_cx - lw // 2
        ly = lc_cy - 100 - lh // 2
        frame.alpha_composite(like_scaled, (lx, ly))

    # 4. Subscribe Pill Button & Click Reaction
    sub_scale = 1.0
    if t >= t_click and t < t_click + t_click_dur:
        ct = (t - t_click) / t_click_dur
        sub_scale = 1.0 - 0.08 * math.sin(ct * math.pi)

    pw = int(440 * sub_scale)
    ph = int(110 * sub_scale)
    if pw > 0 and ph > 0:
        pill_scaled = pill_asset.resize((pw, ph), Image.Resampling.LANCZOS)
        px = rc_cx - pw // 2
        py = rc_cy - 95 - ph // 2
        frame.alpha_composite(pill_scaled, (px, py))

    # 5. Hand Cursors (Glide-in, Click, and Idle Float)
    glide_p = min(1.0, max(0.0, (t - 0.3) / 0.5))
    glide_y = int((1.0 - ease_in_out(glide_p)) * 140)

    click_y = 0
    hand_scale = 1.0
    if t >= t_click and t < t_click + t_click_dur:
        ct = (t - t_click) / t_click_dur
        click_y = -int(26 * math.sin(ct * math.pi))
        hand_scale = 1.0 - 0.10 * math.sin(ct * math.pi)
    elif t >= t_click + t_click_dur:
        idle_t = t - (t_click + t_click_dur)
        click_y = int(math.sin(idle_t * 3.5) * 6)

    hw = int(140 * hand_scale)
    hh = int(195 * hand_scale)
    if hw > 0 and hh > 0 and glide_p > 0.05:
        hand_scaled = hand_asset.resize((hw, hh), Image.Resampling.LANCZOS)

        # Left hand pointing up at like icon
        hx_l = lc_cx - hw // 2 + 8
        hy_l = lc_cy + 75 - hh // 2 + glide_y + click_y
        frame.alpha_composite(hand_scaled, (hx_l, hy_l))

        # Right hand pointing up at pill button text
        hx_r = rc_cx - hw // 2 + 35
        hy_r = rc_cy + 80 - hh // 2 + glide_y + click_y
        frame.alpha_composite(hand_scaled, (hx_r, hy_r))

    return frame


def generate_cta_frames(
    duration: float = 3.5,
    fps: int = 60,
    lang: str = "vi",
    width: int = 1080,
    height: int = 1920,
) -> Generator[Image.Image, None, None]:
    """
    Yields RGBA PIL.Image frames across the animation timeline.
    """
    total_frames = max(1, int(duration * fps))
    like_asset = create_hd_like_icon(512)
    hand_asset = create_hd_hand_cursor((480, 660))
    text = "Đăng ký" if lang.lower() == "vi" else "Subscribe"
    pill_asset = create_hd_pill_button(text, lang=lang)

    for i in range(total_frames):
        t = i / fps
        yield render_cta_frame(
            t=t,
            duration=duration,
            lang=lang,
            width=width,
            height=height,
            like_asset=like_asset,
            hand_asset=hand_asset,
            pill_asset=pill_asset,
        )


# ==============================================================================
# 4. Transparent Video Exporter
# ==============================================================================

def export_cta_video(
    output_path: str,
    duration: float = 3.5,
    fps: int = 60,
    lang: str = "vi",
    codec: str = "prores",
    width: int = 1080,
    height: int = 1920,
) -> str:
    """
    Encodes CTA animation to transparent video via FFmpeg pipe:
    - ProRes 4444 (.mov) with pixel format yuva444p10le
    - WebM VP9 (.webm) with pixel format yuva420p
    """
    out_file = Path(output_path).resolve()
    out_file.parent.mkdir(parents=True, exist_ok=True)
    ffmpeg_bin = get_ffmpeg_binary()

    # Determine encoder and pixel format
    is_webm = out_file.suffix.lower() == ".webm" or codec.lower() in ("webm", "vp9")
    if is_webm:
        enc_args = [
            "-c:v", "libvpx-vp9",
            "-pix_fmt", "yuva420p",
            "-metadata:s:v:0", "alpha_mode=1",
            "-b:v", "4M",
            "-auto-alt-ref", "0",
        ]
    else:
        # Default: ProRes 4444 MOV
        enc_args = [
            "-c:v", "prores_ks",
            "-profile:v", "4444",
            "-pix_fmt", "yuva444p10le",
        ]

    cmd = [
        ffmpeg_bin,
        "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-s", f"{width}x{height}",
        "-pix_fmt", "rgba",
        "-r", str(fps),
        "-i", "-",
        *enc_args,
        str(out_file),
    ]

    proc = subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    total_frames = max(1, int(duration * fps))
    like_asset = create_hd_like_icon(512)
    hand_asset = create_hd_hand_cursor((480, 660))
    text = "Đăng ký" if lang.lower() == "vi" else "Subscribe"
    pill_asset = create_hd_pill_button(text, lang=lang)

    for i in range(total_frames):
        t = i / fps
        frame = render_cta_frame(
            t=t,
            duration=duration,
            lang=lang,
            width=width,
            height=height,
            like_asset=like_asset,
            hand_asset=hand_asset,
            pill_asset=pill_asset,
        )
        proc.stdin.write(frame.tobytes())

    stdout, stderr = proc.communicate()
    if proc.returncode != 0:
        err_msg = stderr.decode("utf-8", errors="ignore")
        raise RuntimeError(f"FFmpeg encoding failed with exit code {proc.returncode}:\n{err_msg[-600:]}")

    return str(out_file)


# ==============================================================================
# 5. CLI Interface
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(description="End-Screen CTA Animation Component Generator")
    parser.add_argument("--lang", choices=["vi", "en"], default="vi", help="Button language (vi=Đăng ký, en=Subscribe)")
    parser.add_argument("--format", choices=["mov", "webm", "png"], default="mov", help="Output format (mov=ProRes 4444, webm=VP9, png=static preview)")
    parser.add_argument("--output", type=str, default=None, help="Output destination path")
    parser.add_argument("--duration", type=float, default=3.5, help="Animation duration in seconds (default 3.5)")
    parser.add_argument("--fps", type=int, default=60, help="Frames per second (default 60)")
    parser.add_argument("--preview", action="store_true", help="Export static preview frame instead of video")

    args = parser.parse_args()

    # CLI parameter validation
    if args.fps <= 0:
        parser.error("--fps must be a positive integer >= 1")
    if args.duration <= 0:
        parser.error("--duration must be positive")

    # Default output path
    if args.output is None:
        if args.preview or args.format == "png":
            args.output = f"assets/cta/preview_cta_{args.lang}.png"
        else:
            args.output = f"assets/cta/cta_overlay_{args.lang}.{args.format}"

    if args.preview or args.format == "png":
        print(f"[*] Rendering static preview frame ({args.lang.upper()}) at t=1.15s...")
        frame = render_cta_frame(t=1.15, duration=args.duration, lang=args.lang)
        out_p = Path(args.output).resolve()
        out_p.parent.mkdir(parents=True, exist_ok=True)
        frame.save(str(out_p))
        print(f"[+] Static preview saved: {out_p}")
    else:
        print(f"[*] Exporting transparent CTA animation ({args.lang.upper()}, {args.format.upper()}, {args.duration}s @ {args.fps}fps)...")
        out_path = export_cta_video(
            output_path=args.output,
            duration=args.duration,
            fps=args.fps,
            lang=args.lang,
            codec=args.format,
        )
        file_size = os.path.getsize(out_path)
        print(f"[+] Successfully exported: {out_path} ({file_size / (1024*1024):.2f} MB)")


if __name__ == "__main__":
    main()

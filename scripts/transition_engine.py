#!/usr/bin/env python3
"""
scripts/transition_engine.py
================================================================================
YouTube Shorts 9:16 Transition & Compositing Engine for Minecraft Video Director.
Standard: 1080x1920 Vertical, 30/60 FPS, EBU R128 (-14 LUFS), Upper-Third Subtitles.

Supported Transitions:
- 'cut': Clean hard cut
- 'fade': Crossfade / dissolve (0.3s - 0.5s)
- 'wipeleft': Whip pan left transition with directional motion
- 'wiperight': Whip pan right transition with directional motion
- 'zoomin': Crash zoom punch transition
- 'glitch': Digital glitch / chromatic aberration block transition (pixelize)

Audio Crossfading & Mastering:
- Audio crossfade matching transition duration (acrossfade / afade)
- EBU R128 loudness normalization (loudnorm=I=-14:TP=-1.5:LRA=7)
- Automatic BGM sidechain ducking (-20 dB during speech)

Subtitle System:
- Upper-third safe zone enforcement (y = 18%–30%)
- Kinetic word-by-word pop-in scale-bounce animation
- Bold contrast stroke (10px black stroke, Lilita One / Montserrat Black font)
================================================================================
"""

import os
import sys
import json
import shutil
import subprocess
import argparse
from pathlib import Path
from dataclasses import dataclass, field
from typing import List, Optional, Tuple, Dict, Any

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


def get_default_fontfile() -> str:
    """Find a readable TTF font file for FFmpeg drawtext."""
    workspace_root = Path(__file__).resolve().parent.parent
    candidates = [
        workspace_root / "assets" / "fonts" / "LilitaOne-Regular.ttf",
        workspace_root / "skills" / "directing-minecraft-videos" / "assets" / "fonts" / "LilitaOne-Regular.ttf",
        Path(r"C:\Windows\Fonts\arial.ttf"),
    ]
    for c in candidates:
        if c.exists():
            return str(c.resolve()).replace("\\", "/").replace(":", r"\:")
    return ""


def get_fonts_dir() -> str:
    """Find local fonts directory for libass / FFmpeg."""
    workspace_root = Path(__file__).resolve().parent.parent
    candidates = [
        workspace_root / "assets" / "fonts",
        workspace_root / "skills" / "directing-minecraft-videos" / "assets" / "fonts",
    ]
    for c in candidates:
        if c.exists():
            return str(c.resolve()).replace("\\", "/").replace(":", r"\:")
    return ""


@dataclass
class ClipSpec:
    """Specification for a single video clip in the transition sequence."""
    path: str
    duration: Optional[float] = None
    transition_in: str = "cut"            # cut, fade, wipeleft, wiperight, zoomin, glitch
    transition_duration: float = 0.4      # Duration of overlap transition in seconds
    audio_path: Optional[str] = None      # Optional override audio stream
    has_audio: bool = True                # Flag indicating if input video contains an audio stream

    def __post_init__(self):
        valid_transitions = {"cut", "fade", "wipeleft", "wiperight", "zoomin", "glitch", "none"}
        t = self.transition_in.lower()
        if t not in valid_transitions:
            raise ValueError(f"Unsupported transition '{self.transition_in}'. Must be one of {valid_transitions}")
        self.transition_in = t
        if self.transition_duration < 0.05:
            self.transition_duration = 0.05


@dataclass
class SubtitleWord:
    """Individual word timing for kinetic subtitle rendering."""
    word: str
    start: float
    end: float
    highlight_color: str = "&H0000FFFF"  # Yellow highlight for active word in ASS format
    base_color: str = "&H00FFFFFF"       # Crisp white base color


@dataclass
class KineticSubtitleCue:
    """A subtitle phrase containing one or more words."""
    words: List[SubtitleWord]
    start: float
    end: float

    @property
    def start_time(self) -> float:
        return self.start

    @property
    def end_time(self) -> float:
        return self.end


class KineticSubtitleGenerator:
    """
    Generates ASS (Advanced SubStation Alpha) subtitles strictly positioned
    in the upper-third safe zone (y = 18%–30%) with word-by-word pop-in
    scale-bounce animation and bold contrast stroke.
    """

    DEFAULT_FONT = "Lilita One"
    FALLBACK_FONTS = ["Montserrat Black", "Montserrat", "Impact", "Arial Black"]

    @classmethod
    def generate_ass(
        cls,
        cues: List[KineticSubtitleCue],
        output_path: str,
        font_name: str = "Lilita One",
        font_size: int = 76,
        primary_color: str = "&H00FFFFFF",
        outline_color: str = "&H00000000",
        outline_width: int = 10,
        safe_zone_y: int = 420,  # ~21.8% of 1920 (Upper third: 18%-30% = 345px to 576px)
    ) -> str:
        """
        Creates an ASS subtitle script file with word-by-word scale bounce.
        safe_zone_y is the baseline Y coordinate for 1080x1920 vertical canvas.
        """
        out_path = Path(output_path).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)

        ass_lines = [
            "[Script Info]",
            "Title: Minecraft YouTube Shorts Kinetic Subtitles",
            "ScriptType: v4.00+",
            "WrapStyle: 0",
            "ScaledBorderAndShadow: yes",
            "YCbCr Matrix: TV.709",
            "PlayResX: 1080",
            "PlayResY: 1920",
            "",
            "[V4+ Styles]",
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
            # Alignment 8 = Top Center. MarginV: 384 (20% from top of screen)
            f"Style: KineticDefault,{font_name},{font_size},{primary_color},&H000000FF,{outline_color},&H80000000,-1,0,0,0,100,100,2,0,1,{outline_width},3,8,40,40,{safe_zone_y},1",
            "",
            "[Events]",
            "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
        ]

        def to_ass_time(seconds: float) -> str:
            h = int(seconds // 3600)
            m = int((seconds % 3600) // 60)
            s = seconds % 60
            return f"{h}:{m:02d}:{s:05.2f}"

        for cue in cues:
            phrase_start = cue.start
            phrase_end = cue.end
            phrase_start_str = to_ass_time(phrase_start)
            phrase_end_str = to_ass_time(phrase_end)

            # Generate individual word display lines or animated phrase
            # For each word in cue, highlight active word with scale bounce
            for idx, active_word in enumerate(cue.words):
                w_start = active_word.start
                w_end = active_word.end
                w_start_str = to_ass_time(w_start)
                w_end_str = to_ass_time(w_end)

                # Assemble phrase line where active_word has scale-bounce & highlight
                word_tokens = []
                for j, w in enumerate(cue.words):
                    if j == idx:
                        # Pop-in scale bounce: 100% -> 125% over 70ms, 125% -> 100% over 70ms
                        bounce = r"{\t(0,70,\fscx125\fscy125)\t(70,140,\fscx100\fscy100)"
                        highlight = rf"\c{active_word.highlight_color}" + r"}"
                        word_tokens.append(f"{bounce}{highlight}{w.word.upper()}" + r"{\r}")
                    else:
                        word_tokens.append(w.word.upper())

                dialogue_text = rf"{{\pos(540,{safe_zone_y})}}" + " ".join(word_tokens)
                ass_lines.append(
                    f"Dialogue: 0,{w_start_str},{w_end_str},KineticDefault,,0,0,0,,{dialogue_text}"
                )

        content = "\n".join(ass_lines) + "\n"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(content)
        return str(out_path)

    @classmethod
    def from_text_and_duration(
        cls, text: str, total_duration: float, start_offset: float = 0.0
    ) -> List[KineticSubtitleCue]:
        """
        Creates evenly spaced kinetic cues from a plain text sentence for testing or
        when word-level timestamps are synthesized.
        """
        words = text.strip().split()
        if not words:
            return []

        # Group words into chunks of 3-5 words (Shorts style)
        chunk_size = 4
        chunks = [words[i:i + chunk_size] for i in range(0, len(words), chunk_size)]
        total_words = len(words)
        word_duration = total_duration / max(total_words, 1)

        cues = []
        current_time = start_offset

        for chunk in chunks:
            chunk_start = current_time
            cue_words = []
            for w in chunk:
                w_end = current_time + word_duration
                cue_words.append(SubtitleWord(word=w, start=current_time, end=w_end))
                current_time = w_end
            chunk_end = current_time
            cues.append(KineticSubtitleCue(words=cue_words, start=chunk_start, end=chunk_end))

        return cues


class TransitionEngine:
    """
    Core Transition & Compositing Engine.
    Executes FFmpeg xfade filter complex and audio crossfading.
    Standardizes output to 1080x1920 (9:16 vertical) at 30/60 fps.
    """

    def __init__(self, ffmpeg_bin: Optional[str] = None, ffprobe_bin: Optional[str] = None):
        self.ffmpeg = ffmpeg_bin or get_ffmpeg_binary()
        self.ffprobe = ffprobe_bin or get_ffprobe_binary()

    def probe_media(self, path: str) -> Dict[str, Any]:
        """Inspect video file duration, dimensions, framerate, and audio streams."""
        cmd = [
            self.ffprobe,
            "-v", "error",
            "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate,channels",
            "-of", "json",
            str(path)
        ]
        res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
        data = json.loads(res.stdout)

        duration = float(data.get("format", {}).get("duration", 0.0))
        has_video = False
        has_audio = False
        width, height = 1080, 1920
        fps = 60.0

        for stream in data.get("streams", []):
            if stream.get("codec_type") == "video":
                has_video = True
                width = int(stream.get("width", 1080))
                height = int(stream.get("height", 1920))
                r_fps = stream.get("r_frame_rate", "60/1")
                if "/" in r_fps:
                    num, den = map(float, r_fps.split("/"))
                    fps = num / den if den != 0 else 60.0
                else:
                    fps = float(r_fps)
            elif stream.get("codec_type") == "audio":
                has_audio = True

        return {
            "duration": duration,
            "has_video": has_video,
            "has_audio": has_audio,
            "width": width,
            "height": height,
            "fps": fps,
        }

    def generate_test_clip(
        self,
        output_path: str,
        duration: float = 3.0,
        color: str = "blue",
        label: str = "SHOT 1",
        width: int = 1080,
        height: int = 1920,
        fps: int = 60,
    ) -> str:
        """
        Generates a synthetic 9:16 vertical test video clip with audio tone.
        Ideal for automated testing and transition verification.
        """
        out = Path(output_path).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)

        fontfile = get_default_fontfile()
        font_arg = f":fontfile='{fontfile}'" if fontfile else ""
        # Video filter: solid color background with big centered text and grid
        vf = (
            f"color=c={color}:s={width}x{height}:r={fps}:d={duration},"
            f"drawgrid=width=108:height=192:thickness=2:color=white@0.2,"
            f"drawtext=text='{label}'{font_arg}:fontcolor=white:fontsize=80:x=(w-text_w)/2:y=(h-text_h)/2"
        )
        # Audio: synthesized sine wave tone
        af = f"sine=frequency=440:duration={duration}"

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
            str(out)
        ]
        subprocess.run(cmd, check=True)
        return str(out)

    def build_filter_complex(
        self,
        clips: List[ClipSpec],
        width: int = 1080,
        height: int = 1920,
        fps: int = 60,
    ) -> Tuple[str, str, str, float]:
        """
        Constructs the FFmpeg -filter_complex string for N input clips.
        Calculates exact timestamp offsets and links video xfade + audio acrossfade.

        Returns: (filter_complex_str, final_v_label, final_a_label, total_duration)
        """
        if not clips:
            raise ValueError("Clip list cannot be empty.")

        n = len(clips)
        filter_steps = []

        # 1. Standardize all video inputs to 1080x1920 60fps vertical & audio to 48000Hz stereo
        for i, clip in enumerate(clips):
            # Video prep: scale to fill 9:16, crop excess, force SAR 1:1, set FPS, set PTS start 0
            v_prep = (
                f"[{i}:v]scale={width}:{height}:force_original_aspect_ratio=increase,"
                f"crop={width}:{height},setsar=1,fps={fps},settb=AVTB,setpts=PTS-STARTPTS[v{i}]"
            )
            # Audio prep: check if clip has audio or generate silence
            has_audio = getattr(clip, "has_audio", True)
            if has_audio:
                a_prep = f"[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,asetpts=PTS-STARTPTS[a{i}]"
            else:
                dur = clip.duration or 5.0
                a_prep = f"anullsrc=r=48000:cl=stereo,atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[a{i}]"
            filter_steps.append(v_prep)
            filter_steps.append(a_prep)

        if n == 1:
            return (";\n".join(filter_steps), "v0", "a0", clips[0].duration or 0.0)

        # 2. Iteratively chain transitions between consecutive clips
        # Track accumulated timeline duration
        accum_dur = clips[0].duration or 0.0
        curr_v = "v0"
        curr_a = "a0"

        for i in range(1, n):
            next_clip = clips[i]
            next_dur = next_clip.duration or 0.0
            t_type = next_clip.transition_in
            t_dur = next_clip.transition_duration

            # Clamp transition duration to not exceed half of either clip's duration
            max_t_dur = min(accum_dur, next_dur) * 0.45
            if t_dur > max_t_dur:
                t_dur = max(0.05, max_t_dur)

            out_v = f"v_xfade_{i}"
            out_a = f"a_xfade_{i}"

            if t_type == "cut" or t_dur <= 0.05:
                # Clean hard cut: concat filter on current accumulated and next stream
                v_step = f"[{curr_v}][v{i}]concat=n=2:v=1:a=0[{out_v}]"
                a_step = f"[{curr_a}][a{i}]concat=n=2:v=0:a=1[{out_a}]"
                accum_dur += next_dur
            else:
                # Overlap transition: offset is accumulated duration minus transition duration
                offset = max(0.0, accum_dur - t_dur)

                # Map transition name to FFmpeg xfade transition
                xfade_trans = "fade"
                if t_type == "fade":
                    xfade_trans = "fade"
                elif t_type == "wipeleft":
                    xfade_trans = "wipeleft"
                elif t_type == "wiperight":
                    xfade_trans = "wiperight"
                elif t_type == "zoomin":
                    xfade_trans = "zoomin"
                elif t_type == "glitch":
                    # Digital glitch uses pixelize blocks for authentic digital video glitch
                    xfade_trans = "pixelize"

                v_step = (
                    f"[{curr_v}][v{i}]xfade=transition={xfade_trans}:"
                    f"duration={t_dur:.3f}:offset={offset:.3f}[{out_v}]"
                )
                a_step = (
                    f"[{curr_a}][a{i}]acrossfade=d={t_dur:.3f}:c1=tri:c2=tri[{out_a}]"
                )
                accum_dur = offset + next_dur

            filter_steps.append(v_step)
            filter_steps.append(a_step)
            curr_v = out_v
            curr_a = out_a

        filter_complex_str = ";\n".join(filter_steps)
        return filter_complex_str, curr_v, curr_a, accum_dur

    def composite_cta_overlay(
        self,
        base_video_path: str,
        cta_overlay_path: str,
        output_path: str,
        start_time: Optional[float] = None,
    ) -> str:
        """
        Composites transparent CTA overlay onto base video at designated timestamp.
        If start_time is None, auto-calculates to end at the end of the base video.
        """
        out = Path(output_path).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)

        base_probe = self.probe_media(base_video_path)
        cta_probe = self.probe_media(cta_overlay_path)

        base_dur = base_probe["duration"]
        cta_dur = cta_probe["duration"] if cta_probe["duration"] > 0 else 3.5

        if start_time is None:
            start_time = max(0.0, base_dur - cta_dur)

        filter_complex = f"[0:v][1:v]overlay=0:0:enable='gte(t,{start_time:.3f})'[v_out]"

        cta_input_args = []
        if str(cta_overlay_path).lower().endswith(".webm"):
            cta_input_args.extend(["-c:v", "libvpx-vp9"])
        cta_input_args.extend(["-i", str(Path(cta_overlay_path).resolve())])

        cmd = [
            self.ffmpeg,
            "-v", "warning",
            "-y",
            "-i", str(Path(base_video_path).resolve()),
            *cta_input_args,
            "-filter_complex", filter_complex,
            "-map", "[v_out]",
        ]

        if base_probe.get("has_audio"):
            cmd.extend(["-map", "0:a?", "-c:a", "copy"])

        cmd.extend([
            "-c:v", "libx264",
            "-preset", "veryfast",
            "-crf", "18",
            "-pix_fmt", "yuv420p",
            "-t", f"{base_dur:.3f}",
            str(out),
        ])

        subprocess.run(cmd, check=True)
        return str(out)

    def render_sequence(
        self,
        clips: List[ClipSpec],
        output_path: str,
        subtitle_ass: Optional[str] = None,
        bgm_path: Optional[str] = None,
        bgm_volume: float = 0.25,
        ducking_ratio: float = 10.0,
        normalize_lufs: float = -14.0,
        width: int = 1080,
        height: int = 1920,
        fps: int = 60,
        cta_overlay_path: Optional[str] = None,
        cta_lang: Optional[str] = None,
        crf: int = 18,
        video_bitrate: Optional[str] = None,
    ) -> str:
        """
        Renders complete multi-shot sequence with transitions, kinetic subtitles,
        background music ducking, and EBU R128 loudness mastering.
        """
        out = Path(output_path).resolve()
        out.parent.mkdir(parents=True, exist_ok=True)

        # 1. Probe missing clip durations and audio presence
        for c in clips:
            if c.duration is None or c.duration <= 0 or not hasattr(c, "has_audio"):
                probe = self.probe_media(c.path)
                if c.duration is None or c.duration <= 0:
                    c.duration = probe["duration"]
                c.has_audio = probe.get("has_audio", True)

        # 2. Build base transition filtergraph
        fc_str, v_out, a_out, total_dur = self.build_filter_complex(
            clips, width=width, height=height, fps=fps
        )

        input_args = []
        for c in clips:
            input_args.extend(["-i", str(Path(c.path).resolve())])

        next_input_idx = len(clips)
        extra_filters = [fc_str]

        # 3. Add Subtitles (Burn-in via libass)
        final_v = v_out
        if subtitle_ass and os.path.exists(subtitle_ass):
            sub_ass_path = str(Path(subtitle_ass).resolve()).replace("\\", "/")
            # Escape colon for ffmpeg filter syntax
            sub_ass_escaped = sub_ass_path.replace(":", r"\:")
            fonts_dir = get_fonts_dir()
            fonts_dir_arg = f":fontsdir='{fonts_dir}'" if fonts_dir else ""
            sub_v = "v_sub"
            extra_filters.append(f"[{final_v}]ass='{sub_ass_escaped}'{fonts_dir_arg}[{sub_v}]")
            final_v = sub_v

        # 4. Add End-Screen CTA Overlay
        if cta_lang and not cta_overlay_path:
            workspace_root = Path(__file__).resolve().parent.parent
            cand_paths = [
                workspace_root / "assets" / "cta" / f"cta_overlay_{cta_lang}.mov",
                workspace_root / "assets" / "cta" / f"cta_overlay_{cta_lang}.webm",
            ]
            for cp in cand_paths:
                if cp.exists():
                    cta_overlay_path = str(cp)
                    break

        if cta_overlay_path and os.path.exists(cta_overlay_path):
            if str(cta_overlay_path).lower().endswith(".webm"):
                input_args.extend(["-c:v", "libvpx-vp9"])
            input_args.extend(["-i", str(Path(cta_overlay_path).resolve())])
            cta_idx = next_input_idx
            next_input_idx += 1
            cta_probe = self.probe_media(cta_overlay_path)
            cta_dur = cta_probe["duration"] if cta_probe["duration"] > 0 else 3.5
            cta_start_time = max(0.0, total_dur - cta_dur)
            cta_v = "v_cta"
            extra_filters.append(
                f"[{final_v}][{cta_idx}:v]overlay=0:0:enable='gte(t,{cta_start_time:.3f})'[{cta_v}]"
            )
            final_v = cta_v

        # 4. Audio Mixing & Mastering (BGM Ducking + EBU R128 loudnorm)
        final_a = a_out
        if bgm_path and os.path.exists(bgm_path):
            input_args.extend(["-stream_loop", "-1", "-i", str(Path(bgm_path).resolve())])
            bgm_idx = next_input_idx
            next_input_idx += 1

            # BGM prep: resample, set volume, trim to total duration
            bgm_prep = (
                f"[{bgm_idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
                f"volume={bgm_volume},atrim=0:{total_dur:.3f},asetpts=PTS-STARTPTS[bgm_raw]"
            )
            # Automatic ducking (-20 dB) via sidechaincompress
            ducking = (
                f"[bgm_raw][{a_out}]sidechaincompress=threshold=0.03:"
                f"ratio={ducking_ratio}:attack=20:release=250[bgm_ducked]"
            )
            # Mix speech and ducked BGM
            mixing = f"[{a_out}][bgm_ducked]amix=inputs=2:duration=first:normalize=0[a_mixed]"
            extra_filters.extend([bgm_prep, ducking, mixing])
            final_a = "a_mixed"

        # 5. Master loudness to EBU R128 (-14 LUFS, TP <= -1.5 dBFS, LRA 7)
        mastered_a = "a_mastered"
        loudnorm_step = (
            f"[{final_a}]loudnorm=I={normalize_lufs}:TP=-1.5:LRA=7[{mastered_a}]"
        )
        extra_filters.append(loudnorm_step)
        final_a = mastered_a

        full_filtergraph = ";\n".join(extra_filters)

        video_encoding_args = ["-c:v", "libx264", "-preset", "veryfast"]
        if video_bitrate:
            video_encoding_args.extend(["-b:v", video_bitrate, "-minrate", video_bitrate, "-maxrate", "16M", "-bufsize", "16M"])
        else:
            video_encoding_args.extend(["-crf", str(crf)])

        cmd = [
            self.ffmpeg,
            "-v", "warning",
            "-y",
            *input_args,
            "-filter_complex", full_filtergraph,
            "-map", f"[{final_v}]",
            "-map", f"[{final_a}]",
            *video_encoding_args,
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-b:a", "192k",
            "-ar", "48000",
            "-t", f"{total_dur:.3f}",
            str(out)
        ]

        subprocess.run(cmd, check=True)
        return str(out)


def composite_cta_overlay(
    base_video_path: str,
    cta_overlay_path: str,
    output_path: str,
    start_time: Optional[float] = None,
    ffmpeg_binary: Optional[str] = None,
    ffprobe_binary: Optional[str] = None,
) -> str:
    """
    Top-level helper to composite transparent CTA overlay onto a base video.
    If start_time is None, auto-calculates start_time to end with the base video.
    """
    engine = TransitionEngine(ffmpeg_bin=ffmpeg_binary, ffprobe_bin=ffprobe_binary)
    return engine.composite_cta_overlay(
        base_video_path=base_video_path,
        cta_overlay_path=cta_overlay_path,
        output_path=output_path,
        start_time=start_time,
    )


def main():
    """CLI interface for testing and rendering transitions."""
    parser = argparse.ArgumentParser(description="Minecraft YouTube Shorts Transition & Compositing Engine")
    subparsers = parser.add_subparsers(dest="command")

    # Command: test
    p_test = subparsers.add_parser("test", help="Generate synthetic test videos and render all transitions")
    p_test.add_argument("--transitions", default="cut,fade,wipeleft,wiperight,zoomin,glitch", help="Comma-separated transitions")
    p_test.add_argument("--output", default="output/transition_test.mp4", help="Output MP4 path")
    p_test.add_argument("--fps", type=int, default=60, help="Framerate (30 or 60)")
    p_test.add_argument("--cta-overlay", choices=["vi", "en", "none"], default="none", help="End-screen CTA overlay language")

    # Command: subtitles
    p_sub = subparsers.add_parser("subtitles", help="Generate kinetic ASS subtitles with upper-third safe zone")
    p_sub.add_argument("--text", required=True, help="Voiceover text phrase")
    p_sub.add_argument("--duration", type=float, default=5.0, help="Duration of subtitle phrase")
    p_sub.add_argument("--output", default="output/subtitles.ass", help="Output .ass file path")

    # Command: overlay-cta
    p_cta = subparsers.add_parser("overlay-cta", help="Composite transparent CTA overlay onto base video")
    p_cta.add_argument("--base", required=True, help="Base video MP4 path")
    p_cta.add_argument("--cta", required=True, help="CTA overlay MOV/WebM path or language code ('vi'/'en')")
    p_cta.add_argument("--output", required=True, help="Output MP4 path")
    p_cta.add_argument("--start-time", type=float, default=None, help="Start time in seconds (optional, default auto-aligned to end)")

    args = parser.parse_args()
    engine = TransitionEngine()

    if args.command == "test":
        transitions = [t.strip() for t in args.transitions.split(",")]
        temp_dir = Path("output/temp_clips")
        temp_dir.mkdir(parents=True, exist_ok=True)

        colors = ["blue", "darkgreen", "crimson", "purple", "darkorange", "teal", "indigo"]
        clips = []

        print(f"[*] Generating {len(transitions) + 1} synthetic test clips (1080x1920 @ {args.fps}fps)...")
        for i in range(len(transitions) + 1):
            clip_path = temp_dir / f"test_clip_{i}.mp4"
            color = colors[i % len(colors)]
            t_type = "cut" if i == 0 else transitions[i - 1]
            label = f"SHOT {i+1} [{t_type.upper()}]"
            engine.generate_test_clip(
                str(clip_path),
                duration=2.5,
                color=color,
                label=label,
                width=1080,
                height=1920,
                fps=args.fps,
            )
            clips.append(ClipSpec(
                path=str(clip_path),
                duration=2.5,
                transition_in=t_type,
                transition_duration=0.4
            ))

        # Generate sample kinetic subtitles
        sub_ass = str(temp_dir / "sample_kinetic.ass")
        cues = KineticSubtitleGenerator.from_text_and_duration(
            "STEVE DISCOVERS AN EXPLOSIVE CREEPER IN MINECRAFT", total_duration=len(clips) * 2.2
        )
        KineticSubtitleGenerator.generate_ass(cues, sub_ass)

        cta_lang_arg = args.cta_overlay if args.cta_overlay in ("vi", "en") else None
        print(f"[*] Rendering sequence through transition engine with transitions: {transitions} (CTA: {cta_lang_arg})...")
        out_file = engine.render_sequence(
            clips=clips,
            output_path=args.output,
            subtitle_ass=sub_ass,
            normalize_lufs=-14.0,
            width=1080,
            height=1920,
            fps=args.fps,
            cta_lang=cta_lang_arg,
        )
        print(f"[+] Successfully rendered YouTube Shorts verified transition test video: {out_file}")

    elif args.command == "subtitles":
        cues = KineticSubtitleGenerator.from_text_and_duration(args.text, args.duration)
        out_ass = KineticSubtitleGenerator.generate_ass(cues, args.output)
        print(f"[+] Kinetic subtitles generated at: {out_ass}")

    elif args.command == "overlay-cta":
        cta_target = args.cta
        if cta_target in ("vi", "en"):
            workspace_root = Path(__file__).resolve().parent.parent
            cand_paths = [
                workspace_root / "assets" / "cta" / f"cta_overlay_{cta_target}.mov",
                workspace_root / "assets" / "cta" / f"cta_overlay_{cta_target}.webm",
            ]
            cta_target = None
            for cp in cand_paths:
                if cp.exists():
                    cta_target = str(cp)
                    break
            if not cta_target:
                raise FileNotFoundError(f"Could not find pre-rendered CTA overlay for locale '{args.cta}'")

        print(f"[*] Compositing CTA overlay ({cta_target}) onto base video ({args.base})...")
        out_file = engine.composite_cta_overlay(
            base_video_path=args.base,
            cta_overlay_path=cta_target,
            output_path=args.output,
            start_time=args.start_time,
        )
        print(f"[+] Successfully composited CTA overlay: {out_file}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

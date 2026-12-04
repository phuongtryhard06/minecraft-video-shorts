#!/usr/bin/env python3
"""
scripts/voice/multi_character_voice.py
================================================================================
Multi-Character Voiceover & Selection System for 3D Minecraft Shorts (Requirement R3).

Features:
1. Curated Voice Sets Matrix:
   - `vi_dramatic_hackker`: Dramatic Vietnamese showdown modeled after @hackkertop1vc.
   - `en_charismatic_trending`: High-energy English shorts modeled after Camman18 / PrestonPlayz / Aphmau.
   - `en_comedic_rivalry`: Speedrunner vs Cynical Rival modeled after Jake Fellman style.
2. Screenplay Dialogue Parser:
   - Parses `[Character]: Dialogue` lines into structured turns with fallback to `[Narrator]`.
3. Vietnamese Transliteration Engine:
   - Transliterates English Minecraft terminology (Netherite -> Nét đơ rai, Creeper -> Cờ ríp pơ, etc.)
     to ensure Vietnamese TTS voices pronounce terms naturally without dropping audio.
4. Per-Character Synthesis & Audio Stitching:
   - Generates distinct audio per character turn with unique pitch, rate, and timbre.
   - Concatenates turns with natural conversational pauses and normalizes to EBU R128 (-14 LUFS).
5. Synchronized ASS Subtitle Generation:
   - Formats kinetic ASS subtitle cues with per-character color styling:
     * Steve: Gold (\\c&H00D7FF&)
     * Herobrine / Boss: Crimson (\\c&H3333FF&)
     * Alex: Cyan (\\c&HFFE500&)
     * Narrator: White (\\c&HFFFFFF&)
6. Pre-Export Audition & Preview Engine:
   - Synthesizes 3-4s dual-character audition samples in `output/voice_previews/<id>_preview.mp3`.
================================================================================
"""

import os
import sys
import re
import json
import time
import shutil
import asyncio
import tempfile
import argparse
import subprocess
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple

# Workspace root
WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))

# Ensure WinGet paths in PATH
WINGET_LINKS = r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Links"
if os.path.exists(WINGET_LINKS) and WINGET_LINKS not in os.environ.get("PATH", ""):
    os.environ["PATH"] = WINGET_LINKS + os.pathsep + os.environ.get("PATH", "")

from scripts.voice.synthesize_voice import (
    get_ffmpeg_binary,
    get_ffprobe_binary,
    synthesize_with_resilient_fallback,
    normalize_audio_ebu_r128,
    probe_audio_stream,
    TARGET_LUFS,
    TARGET_TRUE_PEAK,
)

# ==============================================================================
# CANONICAL CURATED VOICE SETS MATRIX (Requirement R3)
# ==============================================================================

CURATED_VOICE_SETS: Dict[str, Dict[str, Any]] = {
    "vi_dramatic_hackker": {
        "set_id": "vi_dramatic_hackker",
        "name": "Vietnamese Dramatic Showdown",
        "reference_channel": "@hackkertop1vc",
        "language": "vi-VN",
        "preview_text": (
            "[Steve]: Mình đào được cúp kim cương phát sáng rồi!\n"
            "[Herobrine]: Đừng hòng thoát khỏi ngục tối này!"
        ),
        "characters": {
            "Steve": {
                "voice": "vi-VN-NamMinhNeural",
                "rate": "+22%",
                "pitch": "+0Hz",
                "role": "hero",
                "color_ass": r"\c&H00D7FF&",  # Gold (#FFD700) in BGR ASS
                "color_hex": "#FFD700",
            },
            "Herobrine": {
                "voice": "vi-VN-NamMinhNeural",
                "rate": "+20%",
                "pitch": "-10Hz",
                "role": "boss",
                "color_ass": r"\c&H3333FF&",  # Crimson (#FF3333) in BGR ASS
                "color_hex": "#FF3333",
            },
            "Alex": {
                "voice": "vi-VN-HoaiMyNeural",
                "rate": "+22%",
                "pitch": "+2Hz",
                "role": "companion",
                "color_ass": r"\c&HFFE500&",  # Cyan (#00E5FF) in BGR ASS
                "color_hex": "#00E5FF",
            },
            "Narrator": {
                "voice": "vi-VN-NamMinhNeural",
                "rate": "+20%",
                "pitch": "+0Hz",
                "role": "narrator",
                "color_ass": r"\c&HFFFFFF&",  # White (#FFFFFF)
                "color_hex": "#FFFFFF",
            },
        },
    },
    "en_charismatic_trending": {
        "set_id": "en_charismatic_trending",
        "name": "English Charismatic Shorts",
        "reference_channel": "Camman18 / PrestonPlayz",
        "language": "en-US",
        "preview_text": (
            "[Steve]: I found the Netherite sword in the fortress!\n"
            "[Herobrine]: You can never escape my dungeon, Steve!"
        ),
        "characters": {
            "Steve": {
                "voice": "en-US-BrianNeural",
                "rate": "+22%",
                "pitch": "+0Hz",
                "role": "hero",
                "color_ass": r"\c&H00D7FF&",
                "color_hex": "#FFD700",
            },
            "Herobrine": {
                "voice": "en-US-ChristopherNeural",
                "rate": "+15%",
                "pitch": "-5Hz",
                "role": "boss",
                "color_ass": r"\c&H3333FF&",
                "color_hex": "#FF3333",
            },
            "Alex": {
                "voice": "en-US-EmmaMultilingualNeural",
                "rate": "+18%",
                "pitch": "+2Hz",
                "role": "companion",
                "color_ass": r"\c&HFFE500&",
                "color_hex": "#00E5FF",
            },
            "Narrator": {
                "voice": "en-US-BrianNeural",
                "rate": "+15%",
                "pitch": "+0Hz",
                "role": "narrator",
                "color_ass": r"\c&HFFFFFF&",
                "color_hex": "#FFFFFF",
            },
            "Sidekick": {
                "voice": "en-US-AndrewNeural",
                "rate": "+10%",
                "pitch": "+4Hz",
                "role": "sidekick",
                "color_ass": r"\c&H00FF80&",
                "color_hex": "#80FF00",
            },
        },
    },
    "en_comedic_rivalry": {
        "set_id": "en_comedic_rivalry",
        "name": "English Speedrunner vs Cynical Rival",
        "reference_channel": "Minecraft Shorts Rivalry",
        "language": "en-US",
        "preview_text": (
            "[Steve]: Watch me clutch this thirty-second speedrun jump!\n"
            "[Herobrine]: You are definitely falling into the lava pit."
        ),
        "characters": {
            "Steve": {
                "voice": "en-US-AndrewNeural",
                "rate": "+10%",
                "pitch": "+2Hz",
                "role": "hero",
                "color_ass": r"\c&H00D7FF&",
                "color_hex": "#FFD700",
            },
            "Herobrine": {
                "voice": "en-US-GuyNeural",
                "rate": "-5%",
                "pitch": "-3Hz",
                "role": "boss",
                "color_ass": r"\c&H3333FF&",
                "color_hex": "#FF3333",
            },
            "Narrator": {
                "voice": "en-US-BrianNeural",
                "rate": "+0%",
                "pitch": "+0Hz",
                "role": "narrator",
                "color_ass": r"\c&HFFFFFF&",
                "color_hex": "#FFFFFF",
            },
        },
    },
}

# ==============================================================================
# VIETNAMESE MINECRAFT TRANSLITERATION DICTIONARY
# ==============================================================================

VIETNAMESE_TRANSLITERATION_MAP: Dict[str, str] = {
    # Multi-word terms (must be matched before single words)
    "Diamond Pickaxe": "Cúp kim cương",
    "Ender Dragon": "Rồng En đơ",
    # Single-word terms
    "Minecraft": "Mai cờ ráp",
    "Creeper": "Cờ ríp pơ",
    "Enderman": "En đơ men",
    "Bedrock": "Đá nền",
    "Redstone": "Đá đỏ",
    "Overworld": "Thế giới thực",
    "Netherite": "Nét đơ rai",
    "Obsidian": "Hắc diện thạch",
    "Warden": "Oa đơn",
    "Herobrine": "Hê rô brin",
    "Nether": "Nét đơ",
    "Steve": "Xti-vờ",
    "Alex": "A-lếch",
    "Zombie": "Giôm-bi",
    "TNT": "Tê Nờ Tê",
    "Piglin": "Pích-lin",
}


def apply_vietnamese_transliteration(text: str) -> str:
    """
    Substitutes English Minecraft terminology with Vietnamese phonetic equivalents.
    Ensures Edge-TTS Vietnamese models do not mangle or skip English game terms.
    Preserves surrounding punctuation and sentence structure.
    """
    if not text:
        return text

    result = text
    # Sort terms by length descending to match composite phrases first
    sorted_terms = sorted(VIETNAMESE_TRANSLITERATION_MAP.items(), key=lambda kv: len(kv[0]), reverse=True)
    for term, trans in sorted_terms:
        pattern = re.compile(rf"\b{re.escape(term)}\b", re.IGNORECASE)
        result = pattern.sub(trans, result)

    return result


# ==============================================================================
# SCREENPLAY DIALOGUE PARSER
# ==============================================================================

def parse_multi_character_script(script_text: str) -> List[Dict[str, Any]]:
    """
    Parse a screenplay script with [Character]: Dialogue turns into structured items.
    Lines without explicit [Speaker]: prefix fall back to [Narrator].
    Filters out empty or whitespace-only dialogue turns (e.g. lines like [Speaker]: with no text).
    Handles empty, whitespace, and Unicode text safely.
    """
    if not script_text or not script_text.strip():
        return []

    lines = script_text.strip().splitlines()
    turns: List[Dict[str, Any]] = []
    speaker_pattern = re.compile(r"^\s*\[([^\]]+)\]\s*:\s*(.*)$")

    for idx, raw_line in enumerate(lines):
        line = raw_line.strip()
        if not line:
            continue
        match = speaker_pattern.match(line)
        if match:
            speaker = match.group(1).strip()
            text = match.group(2).strip()
        else:
            speaker = "Narrator"
            text = line

        # Filter out empty or whitespace-only dialogue turns
        if not text or not text.strip():
            continue

        if not speaker:
            speaker = "Narrator"

        turns.append({
            "turn_index": len(turns) + 1,
            "speaker": speaker,
            "text": text,
            "line_number": idx + 1,
        })
    return turns


def get_voice_assignment(character: str, voice_set_id: str) -> Dict[str, Any]:
    """
    Resolve character voice parameters from curated voice sets matrix.
    Resolves voice_set_id case-insensitively.
    If character is not in set, falls back to 'Narrator' or default character with fallback=True.
    """
    normalized_id = voice_set_id.strip().lower()
    matched_key = None
    for k in CURATED_VOICE_SETS:
        if k.lower() == normalized_id:
            matched_key = k
            break

    if not matched_key:
        raise KeyError(f"Unknown voice set ID '{voice_set_id}'. Available: {list(CURATED_VOICE_SETS.keys())}")

    voice_set = CURATED_VOICE_SETS[matched_key]
    chars = voice_set["characters"]

    clean_char = character.strip()
    if clean_char in chars:
        params = chars[clean_char].copy()
    else:
        # Fallback to Narrator or first entry
        fallback = chars.get("Narrator") or next(iter(chars.values()))
        params = fallback.copy()
        params["fallback"] = True

    params["character"] = clean_char
    params["voice_set"] = matched_key
    params["language"] = voice_set["language"]
    return params


def format_ass_subtitle_cue(
    speaker: str,
    text: str,
    start_time: float,
    end_time: float,
    voice_set_id: str = "vi_dramatic_hackker",
) -> str:
    """Generate an ASS subtitle Dialogue line with character-specific color formatting."""
    voice_params = get_voice_assignment(speaker, voice_set_id)
    color_ass = voice_params.get("color_ass", r"\c&HFFFFFF&")

    def _format_timestamp(seconds: float) -> str:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = seconds % 60
        return f"{hours:01d}:{minutes:02d}:{secs:05.2f}"

    start_str = _format_timestamp(start_time)
    end_str = _format_timestamp(end_time)
    # Upper-third positioning with distinct speaker coloring
    styled_text = f"{{{color_ass}\\b1}}[ {speaker.upper()} ]\\N{text}"
    return f"Dialogue: 0,{start_str},{end_str},Default,,0,0,0,,{styled_text}"


# ==============================================================================
# AUDIO SYNTHESIS & STITCHING ENGINE
# ==============================================================================

def synthesize_turn_audio(
    turn: Dict[str, Any],
    voice_set_id: str,
    output_path: str,
    tempo: float = 1.0,
) -> Dict[str, Any]:
    """
    Synthesize an individual character dialogue turn with assigned rate, pitch, and voice.
    Applies Vietnamese transliteration when voice set language is 'vi-VN'.
    Optionally applies an audio tempo acceleration filter for snappy YouTube Shorts cadence.
    """
    speaker = turn["speaker"]
    raw_text = turn["text"]
    assignment = get_voice_assignment(speaker, voice_set_id)

    # Phonetic transliteration for Vietnamese voices
    text_to_speak = raw_text
    if assignment["language"] == "vi-VN":
        text_to_speak = apply_vietnamese_transliteration(raw_text)

    res = synthesize_with_resilient_fallback(
        text=text_to_speak,
        output_path=output_path,
        voice=assignment["voice"],
        rate=assignment["rate"],
        pitch=assignment["pitch"],
    )

    if tempo and abs(tempo - 1.0) > 0.01 and os.path.exists(output_path):
        ffmpeg = get_ffmpeg_binary()
        tmp_tempo = output_path + ".tempo.mp3"
        cmd = [
            ffmpeg, "-y", "-i", output_path,
            "-filter:a", f"atempo={tempo:.3f}",
            "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000",
            tmp_tempo
        ]
        t_proc = subprocess.run(cmd, capture_output=True)
        if t_proc.returncode == 0 and os.path.exists(tmp_tempo) and os.path.getsize(tmp_tempo) > 0:
            shutil.move(tmp_tempo, output_path)

    meta = probe_audio_stream(output_path)
    res["duration"] = meta.get("duration", 0.0)
    res["speaker"] = speaker
    res["text_spoken"] = text_to_speak
    res["voice_assignment"] = assignment
    return res


def stitch_audio_turns(
    turn_files: List[str],
    output_path: str,
    pause_duration: float = 0.2,
    normalize: bool = True,
) -> Dict[str, Any]:
    """
    Concatenate multiple audio files into a single master dialogue track with conversational pauses.
    Uses FFmpeg concat filter and normalizes to EBU R128 (-14.0 LUFS, -1.5 dBFS True Peak).
    """
    if not turn_files:
        raise ValueError("Cannot stitch empty list of audio turn files")

    ffmpeg = get_ffmpeg_binary()
    out_file = Path(output_path).resolve()
    out_file.parent.mkdir(parents=True, exist_ok=True)

    if len(turn_files) == 1 and not normalize:
        shutil.copy2(turn_files[0], str(out_file))
        meta = probe_audio_stream(str(out_file))
        return {"output_path": str(out_file), "duration": meta.get("duration", 0.0)}

    # Build concat filter with optional pause silence
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tf:
        raw_concat_path = tf.name

    try:
        # Generate silence stem if pause > 0
        silence_file = None
        if pause_duration > 0 and len(turn_files) > 1:
            silence_path = raw_concat_path + ".silence.mp3"
            cmd_silence = [
                ffmpeg, "-y", "-f", "lavfi",
                "-i", f"anullsrc=r=48000:cl=stereo",
                "-t", f"{pause_duration:.3f}",
                "-c:a", "libmp3lame", "-b:a", "192k",
                silence_path
            ]
            subprocess.run(cmd_silence, capture_output=True, check=True)
            silence_file = silence_path

        # Create concat demuxer file
        concat_txt_path = raw_concat_path + ".concat.txt"
        with open(concat_txt_path, "w", encoding="utf-8") as f:
            for idx, turn_path in enumerate(turn_files):
                abs_turn = Path(turn_path).resolve().as_posix()
                f.write(f"file '{abs_turn}'\n")
                if silence_file and idx < len(turn_files) - 1:
                    abs_silence = Path(silence_file).resolve().as_posix()
                    f.write(f"file '{abs_silence}'\n")

        # Concat using FFmpeg demuxer
        cmd_concat = [
            ffmpeg, "-y", "-f", "concat", "-safe", "0",
            "-i", concat_txt_path,
            "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            raw_concat_path
        ]
        subprocess.run(cmd_concat, capture_output=True, check=True)

        # Cleanup demuxer list and silence stem
        if os.path.exists(concat_txt_path):
            try:
                os.remove(concat_txt_path)
            except OSError:
                pass
        if silence_file and os.path.exists(silence_file):
            try:
                os.remove(silence_file)
            except OSError:
                pass

        if normalize:
            loudness_info = normalize_audio_ebu_r128(raw_concat_path, str(out_file))
            meta = probe_audio_stream(str(out_file))
            return {
                "output_path": str(out_file),
                "duration": meta.get("duration", 0.0),
                "loudness": loudness_info,
            }
        else:
            shutil.copy2(raw_concat_path, str(out_file))
            meta = probe_audio_stream(str(out_file))
            return {
                "output_path": str(out_file),
                "duration": meta.get("duration", 0.0),
            }
    finally:
        if os.path.exists(raw_concat_path):
            try:
                os.remove(raw_concat_path)
            except OSError:
                pass


def synthesize_multi_character_script(
    script_text: str,
    voice_set_id: str,
    output_audio_path: str,
    output_ass_path: Optional[str] = None,
    pause_duration: float = 0.2,
    normalize: bool = True,
) -> Dict[str, Any]:
    """
    End-to-end synthesis of a screenplay script:
    1. Parses dialogue into structured character turns.
    2. Synthesizes each turn independently with distinct voice, rate, and pitch.
    3. Builds timed ASS subtitle cues with distinct speaker colors.
    4. Stitches stems together with conversational pauses and normalizes to EBU R128.
    """
    turns = parse_multi_character_script(script_text)
    if not turns:
        raise ValueError("Script contains no valid dialogue turns to synthesize")

    stem_dir = Path(output_audio_path).resolve().parent / "audio_stems"
    stem_dir.mkdir(parents=True, exist_ok=True)

    turn_files = []
    current_time = 0.0
    subtitle_cues = []

    for turn in turns:
        t_idx = turn["turn_index"]
        stem_path = stem_dir / f"turn_{t_idx:02d}_{turn['speaker']}.mp3"
        synthesis_result = synthesize_turn_audio(turn, voice_set_id, str(stem_path))
        turn_files.append(str(stem_path))

        dur = synthesis_result.get("duration", 1.5)
        start_t = current_time
        end_t = current_time + dur
        current_time = end_t + pause_duration

        cue = format_ass_subtitle_cue(
            speaker=turn["speaker"],
            text=turn["text"],
            start_time=start_t,
            end_time=end_t,
            voice_set_id=voice_set_id,
        )
        subtitle_cues.append(cue)

    # Stitch master audio
    master_result = stitch_audio_turns(
        turn_files=turn_files,
        output_path=output_audio_path,
        pause_duration=pause_duration,
        normalize=normalize,
    )

    # Write ASS subtitles if requested
    if output_ass_path:
        ass_out = Path(output_ass_path).resolve()
        ass_out.parent.mkdir(parents=True, exist_ok=True)
        ass_content = (
            "[Script Info]\n"
            "ScriptType: v4.00+\n"
            "PlayResX: 1080\n"
            "PlayResY: 1920\n"
            "ScaledBorderAndShadow: yes\n\n"
            "[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
            "Style: Default,Lilita One,72,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,5,0,8,60,60,180,1\n\n"
            "[Events]\n"
            "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
            + "\n".join(subtitle_cues)
            + "\n"
        )
        ass_out.write_text(ass_content, encoding="utf-8")
        master_result["ass_subtitles_path"] = str(ass_out)

    master_result["turns_count"] = len(turns)
    master_result["subtitle_cues"] = subtitle_cues
    master_result["voice_set"] = voice_set_id
    return master_result


# ==============================================================================
# PRE-EXPORT PREVIEW GENERATION (Requirement R3)
# ==============================================================================

def generate_voice_set_preview(
    voice_set_id: str,
    output_path: Optional[str] = None,
) -> str:
    """
    Generate a 3-4s audition sample showcasing the multi-character dialogue dynamic.
    Saves to `output/voice_previews/<voice_set_id>_preview.mp3` by default.
    Returns the resolved output path.
    """
    normalized_id = voice_set_id.strip().lower()
    matched_key = None
    for k in CURATED_VOICE_SETS:
        if k.lower() == normalized_id:
            matched_key = k
            break

    if not matched_key:
        raise KeyError(f"Unknown voice set ID '{voice_set_id}'. Available: {list(CURATED_VOICE_SETS.keys())}")

    voice_set = CURATED_VOICE_SETS[matched_key]
    preview_script = voice_set.get("preview_text", "")

    if output_path:
        out_file = Path(output_path).resolve()
    else:
        out_file = WORKSPACE_ROOT / "output" / "voice_previews" / f"{matched_key}_preview.mp3"

    out_file.parent.mkdir(parents=True, exist_ok=True)

    result = synthesize_multi_character_script(
        script_text=preview_script,
        voice_set_id=matched_key,
        output_audio_path=str(out_file),
        pause_duration=0.15,
        normalize=True,
    )
    return str(out_file)


def generate_all_previews() -> Dict[str, str]:
    """Generate preview audio files for all curated voice sets."""
    results = {}
    for set_id in CURATED_VOICE_SETS:
        preview_path = generate_voice_set_preview(set_id)
        results[set_id] = preview_path
    return results


# ==============================================================================
# CLI RUNNER
# ==============================================================================

def main():
    parser = argparse.ArgumentParser(
        description="Multi-Character Voiceover & Selection System for 3D Minecraft Shorts"
    )
    parser.add_argument(
        "--preview-voice-set",
        dest="preview_set",
        help="Generate 3-4s audition sample for specified voice set ID",
    )
    parser.add_argument(
        "--preview-all",
        action="store_true",
        help="Generate audition samples for all curated voice sets",
    )
    parser.add_argument(
        "--list-voice-sets",
        action="store_true",
        help="List available curated voice sets and characters",
    )
    parser.add_argument(
        "--script",
        help="Screenplay script dialogue text to synthesize",
    )
    parser.add_argument(
        "--voice-set",
        default="vi_dramatic_hackker",
        help="Curated voice set ID (default: %(default)s)",
    )
    parser.add_argument(
        "--output",
        help="Destination audio path for multi-character synthesis",
    )
    parser.add_argument(
        "--output-ass",
        help="Destination ASS subtitle path",
    )

    args = parser.parse_args()

    if args.list_voice_sets:
        summary = {
            k: {
                "name": v["name"],
                "language": v["language"],
                "characters": list(v["characters"].keys()),
                "preview_url": f"/output/voice_previews/{k}_preview.mp3",
            }
            for k, v in CURATED_VOICE_SETS.items()
        }
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        return

    if args.preview_all:
        previews = generate_all_previews()
        print(json.dumps({"success": True, "previews": previews}, indent=2))
        return

    if args.preview_set:
        try:
            path = generate_voice_set_preview(args.preview_set)
        except (KeyError, ValueError):
            available = ", ".join(CURATED_VOICE_SETS.keys())
            sys.stderr.write(f"Error: Unknown voice set ID '{args.preview_set}'. Available: {available}\n")
            sys.exit(1)
        except Exception as e:
            sys.stderr.write(f"Error: {e}\n")
            sys.exit(1)
        meta = probe_audio_stream(path)
        print(json.dumps({
            "success": True,
            "voice_set": args.preview_set,
            "preview_path": path,
            "duration": meta.get("duration", 0.0),
        }, indent=2))
        return

    # Validate voice_set if provided
    if args.voice_set:
        normalized_id = args.voice_set.strip().lower()
        if not any(k.lower() == normalized_id for k in CURATED_VOICE_SETS):
            available = ", ".join(CURATED_VOICE_SETS.keys())
            sys.stderr.write(f"Error: Unknown voice set ID '{args.voice_set}'. Available: {available}\n")
            sys.exit(1)

    if args.script and args.output:
        try:
            res = synthesize_multi_character_script(
                script_text=args.script,
                voice_set_id=args.voice_set,
                output_audio_path=args.output,
                output_ass_path=args.output_ass,
            )
        except KeyError:
            available = ", ".join(CURATED_VOICE_SETS.keys())
            sys.stderr.write(f"Error: Unknown voice set ID '{args.voice_set}'. Available: {available}\n")
            sys.exit(1)
        except Exception as e:
            sys.stderr.write(f"Error: {e}\n")
            sys.exit(1)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return

    parser.print_help()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
scripts/voice/synthesize_voice.py
================================================================================
Standardized Voice Synthesis & Audio Normalization Engine for Minecraft Video Director.
Calibrated for Steve Canonical Hero (Profile 2):
- Voice Model: en-US-BrianNeural (Adult male conversational tenor-baritone)
- Delivery Pacing: rate="+5%", pitch="+0Hz" (~140-165 WPM)
- Loudness Standard: EBU R128 (-14.0 LUFS ± 1.0, True Peak <= -1.5 dBFS, 48000Hz stereo)
- Multi-tier Resilient Fallback:
    * Tier 1: Microsoft Edge-TTS (Primary cloud neural voice)
    * Tier 2: Google Translate TTS HTTP (Secondary online fallback)
    * Tier 3: Windows System.Speech SAPI (Offline desktop fallback)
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
import urllib.request
import urllib.parse
from pathlib import Path
from typing import Dict, Any, Optional

# Add workspace root to sys.path
WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))

# Ensure WinGet paths are in PATH
WINGET_LINKS = r"C:\Users\HP Laptop\AppData\Local\Microsoft\WinGet\Links"
if os.path.exists(WINGET_LINKS) and WINGET_LINKS not in os.environ.get("PATH", ""):
    os.environ["PATH"] = WINGET_LINKS + os.pathsep + os.environ.get("PATH", "")

# Canonical constants
CANONICAL_VOICE = "en-US-BrianNeural"
CANONICAL_PITCH = "+0Hz"
CANONICAL_RATE = "+5%"
TARGET_LUFS = -14.0
TARGET_TRUE_PEAK = -1.5
TARGET_LRA = 7.0
TARGET_SAMPLE_RATE = 48000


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


def sanitize_ssml_text(raw_text: str) -> str:
    """
    Sanitize raw SSML, HTML, and XML tokens to protect synthesis engines.
    Converts ampersands and removes dangerous characters while preserving readable prose.
    """
    cleaned = re.sub(r"<[^>]+>", " ", raw_text)
    cleaned = cleaned.replace("&", " ").replace('"', " ").replace("'", " ")
    return " ".join(cleaned.split())


def probe_audio_stream(path: str) -> Dict[str, Any]:
    """Inspect audio stream using ffprobe and extract codec, sample rate, channels, duration."""
    ffprobe = get_ffprobe_binary()
    cmd = [
        ffprobe, "-v", "error",
        "-show_entries", "stream=codec_type,codec_name,sample_rate,channels:format=duration",
        "-of", "json", str(path)
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    data = json.loads(res.stdout)
    streams = data.get("streams", [])
    duration = float(data.get("format", {}).get("duration", 0.0))
    for s in streams:
        if s.get("codec_type") == "audio" or "sample_rate" in s:
            return {
                "codec_name": s.get("codec_name", ""),
                "sample_rate": int(s.get("sample_rate", 0)),
                "channels": int(s.get("channels", 0)),
                "duration": duration,
            }
    return {"codec_name": "", "sample_rate": 0, "channels": 0, "duration": duration}


async def _async_edge_tts_synthesize(
    text: str,
    output_path: str,
    voice: str = CANONICAL_VOICE,
    rate: str = CANONICAL_RATE,
    pitch: str = CANONICAL_PITCH,
) -> float:
    """Synthesize speech using edge_tts and record latency."""
    import edge_tts
    t0 = time.time()
    communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    await communicate.save(output_path)
    return time.time() - t0


def synthesize_edge_tts(
    text: str,
    output_path: str,
    voice: str = CANONICAL_VOICE,
    rate: str = CANONICAL_RATE,
    pitch: str = CANONICAL_PITCH,
) -> float:
    """
    Synchronous wrapper for Edge-TTS synthesis with input validation.
    Raises ValueError for empty or whitespace-only scripts.
    """
    if not text or not text.strip():
        raise ValueError("Script text cannot be empty or whitespace only")

    out_file = Path(output_path).resolve()
    out_file.parent.mkdir(parents=True, exist_ok=True)

    return asyncio.run(_async_edge_tts_synthesize(text, str(out_file), voice, rate, pitch))


def synthesize_google_tts_fallback(text: str, output_path: str, lang: str = "en") -> float:
    """Synthesize audio via Google Translate TTS HTTP API."""
    if not text or not text.strip():
        raise ValueError("Script text cannot be empty or whitespace only")

    out_file = Path(output_path).resolve()
    out_file.parent.mkdir(parents=True, exist_ok=True)

    encoded_text = urllib.parse.quote(text[:200])
    url = f"https://translate.google.com/translate_tts?ie=UTF-8&q={encoded_text}&tl={lang}&client=tw-ob"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    req = urllib.request.Request(url, headers=headers)
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = resp.read()
    with open(out_file, "wb") as f:
        f.write(data)
    return time.time() - t0


def synthesize_sapi_fallback(text: str, output_path: str, voice_name: str = "Microsoft David Desktop") -> float:
    """Synthesize audio via Windows System.Speech SAPI (offline tier)."""
    if not text or not text.strip():
        raise ValueError("Script text cannot be empty or whitespace only")

    out_file = Path(output_path).resolve()
    out_file.parent.mkdir(parents=True, exist_ok=True)

    # PowerShell System.Speech writes WAV files natively
    is_wav = str(out_file).lower().endswith(".wav")
    target_wav = str(out_file) if is_wav else str(out_file.with_suffix(".tmp.wav"))

    clean_text = text.replace("'", "''").replace('"', " ")
    ps_code = f"""
    Add-Type -AssemblyName System.Speech;
    $s = New-Object System.Speech.Synthesis.SpeechSynthesizer;
    try {{
        $s.SelectVoice('{voice_name}');
    }} catch {{}}
    $s.SetOutputToWaveFile('{target_wav.replace(chr(92), chr(92)+chr(92))}');
    $s.Speak('{clean_text}');
    $s.Dispose();
    """
    t0 = time.time()
    res = subprocess.run(["powershell", "-NoProfile", "-Command", ps_code], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"SAPI fallback failed: {res.stderr}")

    # If caller requested mp3, transcode wav to mp3
    if not is_wav:
        ffmpeg = get_ffmpeg_binary()
        cmd = [ffmpeg, "-y", "-i", target_wav, "-c:a", "libmp3lame", "-b:a", "192k", str(out_file)]
        subprocess.run(cmd, check=True, capture_output=True)
        if os.path.exists(target_wav):
            try:
                os.remove(target_wav)
            except OSError:
                pass

    return time.time() - t0


def synthesize_with_resilient_fallback(
    text: str,
    output_path: str,
    voice: str = CANONICAL_VOICE,
    rate: str = CANONICAL_RATE,
    pitch: str = CANONICAL_PITCH,
    force_offline: bool = False,
) -> Dict[str, Any]:
    """
    Multi-tier resilient synthesis engine:
    Tier 1: Microsoft Edge-TTS
    Tier 2: Google Translate TTS HTTP
    Tier 3: Windows SAPI Offline (Microsoft David Desktop)
    """
    if not text or not text.strip():
        raise ValueError("Script text cannot be empty or whitespace only")

    is_vi = str(voice or "").lower().startswith("vi")
    fallback_lang = "vi" if is_vi else "en"

    # Tier 1: Microsoft Edge-TTS (with automatic retry and clean SSML fallback)
    if not force_offline:
        for attempt_idx, (try_rate, try_pitch) in enumerate([
            (rate, pitch),
            ("+0%", "+0Hz"),
            ("+0%", "+0Hz"),
            ("+0%", "+0Hz"),
        ]):
            try:
                if attempt_idx > 0:
                    time.sleep(0.5 * attempt_idx)
                latency = synthesize_edge_tts(text, output_path, voice=voice, rate=try_rate, pitch=try_pitch)
                if os.path.exists(output_path) and os.path.getsize(output_path) > 256:
                    return {"tier": "edge_tts", "voice": voice, "latency": latency, "path": output_path}
            except Exception:
                continue  # Try next Edge-TTS attempt before falling through

    # Tier 2: Google TTS HTTP (preserving Vietnamese language when voice is vi-VN)
    try:
        latency = synthesize_google_tts_fallback(text, output_path, lang=fallback_lang)
        return {"tier": "google_tts", "voice": f"google_{fallback_lang}", "latency": latency, "path": output_path}
    except Exception:
        pass  # Fall through to Tier 3

    # Tier 3: Windows SAPI Offline
    latency = synthesize_sapi_fallback(text, output_path)
    return {"tier": "windows_sapi", "voice": "Microsoft David Desktop", "latency": latency, "path": output_path}


def normalize_audio_ebu_r128(
    input_path: str,
    output_path: str,
    target_i: float = TARGET_LUFS,
    target_tp: float = TARGET_TRUE_PEAK,
    target_lra: float = TARGET_LRA,
    sample_rate: int = TARGET_SAMPLE_RATE,
) -> Dict[str, float]:
    """
    Applies FFmpeg loudnorm filter and extracts JSON loudness measurement.
    Ensures 48000Hz stereo output conforming to EBU R128 (-14.0 LUFS, TP <= -1.5 dBFS).
    """
    ffmpeg = get_ffmpeg_binary()
    out_file = Path(output_path).resolve()
    out_file.parent.mkdir(parents=True, exist_ok=True)

    codec_args = ["-c:a", "pcm_s16le"]
    ext = out_file.suffix.lower()
    if ext == ".mp3":
        codec_args = ["-c:a", "libmp3lame", "-b:a", "192k"]
    elif ext in (".m4a", ".aac"):
        codec_args = ["-c:a", "aac", "-b:a", "192k"]

    loudnorm_filter = (
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json"
    )
    cmd = [
        ffmpeg, "-y",
        "-i", str(Path(input_path).resolve()),
        "-af", loudnorm_filter,
        "-ar", str(sample_rate),
        "-ac", "2",
        *codec_args,
        str(out_file)
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    stderr = res.stderr

    start_brace = stderr.rfind("{")
    end_brace = stderr.rfind("}")
    if start_brace != -1 and end_brace != -1 and end_brace > start_brace:
        try:
            json_data = json.loads(stderr[start_brace:end_brace + 1])
            return {
                "input_i": float(json_data.get("input_i", 0)),
                "input_tp": float(json_data.get("input_tp", 0)),
                "output_i": float(json_data.get("output_i", 0)),
                "output_tp": float(json_data.get("output_tp", 0)),
            }
        except json.JSONDecodeError:
            pass

    return {"output_i": target_i, "output_tp": target_tp}


def synthesize_voice(
    text: str,
    output_path: str,
    voice: str = CANONICAL_VOICE,
    rate: str = CANONICAL_RATE,
    pitch: str = CANONICAL_PITCH,
    normalize: bool = False,
    force_offline: bool = False,
) -> Dict[str, Any]:
    """
    Standardized, high-level voice synthesis function.
    Validates input, sanitizes SSML/XML tags, synthesizes via multi-tier fallback,
    and optionally normalizes loudness to EBU R128 (-14 LUFS, 48kHz stereo).
    """
    if not text or not text.strip():
        raise ValueError("Script text cannot be empty or whitespace only")

    clean_text = sanitize_ssml_text(text)
    out_file = Path(output_path).resolve()
    out_file.parent.mkdir(parents=True, exist_ok=True)

    if normalize:
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tf:
            raw_temp_path = tf.name
        try:
            result = synthesize_with_resilient_fallback(
                clean_text, raw_temp_path, voice=voice, rate=rate, pitch=pitch, force_offline=force_offline
            )
            lufs_info = normalize_audio_ebu_r128(raw_temp_path, str(out_file))
            result["path"] = str(out_file)
            result["loudness"] = lufs_info
            return result
        finally:
            if os.path.exists(raw_temp_path):
                try:
                    os.remove(raw_temp_path)
                except OSError:
                    pass
    else:
        return synthesize_with_resilient_fallback(
            clean_text, str(out_file), voice=voice, rate=rate, pitch=pitch, force_offline=force_offline
        )


def main():
    parser = argparse.ArgumentParser(description="Standardized Voice Synthesis CLI for Minecraft Video Director")
    parser.add_argument("--text", help="Script dialogue text to synthesize")
    parser.add_argument("--output", help="Destination audio output file path (.mp3 or .wav)")
    parser.add_argument("--preview-voice-set", help="Generate preview sample for specified curated voice set ID")
    parser.add_argument("--voice-set", help="Curated voice set ID (alternative validation)")
    parser.add_argument("--voice", default=CANONICAL_VOICE, help="Voice model name (default: %(default)s)")
    parser.add_argument("--rate", default=CANONICAL_RATE, help="Speech rate modifier (default: %(default)s)")
    parser.add_argument("--pitch", default=CANONICAL_PITCH, help="Pitch modifier (default: %(default)s)")
    parser.add_argument("--normalize", action="store_true", help="Apply EBU R128 loudness normalization (-14 LUFS, 48kHz stereo)")
    parser.add_argument("--force-offline", action="store_true", help="Force offline Windows SAPI fallback tier")

    args = parser.parse_args()

    if args.preview_voice_set:
        from scripts.voice.multi_character_voice import generate_voice_set_preview, CURATED_VOICE_SETS
        try:
            out_p = generate_voice_set_preview(args.preview_voice_set)
        except (KeyError, ValueError):
            available = ", ".join(CURATED_VOICE_SETS.keys())
            sys.stderr.write(f"Error: Unknown voice set ID '{args.preview_voice_set}'. Available: {available}\n")
            sys.exit(1)
        except Exception as e:
            sys.stderr.write(f"Error: {e}\n")
            sys.exit(1)
        meta = probe_audio_stream(out_p)
        print(json.dumps({
            "success": True,
            "preview_voice_set": args.preview_voice_set,
            "output_path": out_p,
            "duration": meta.get("duration", 0.0),
        }, indent=2))
        return

    if args.voice_set:
        from scripts.voice.multi_character_voice import CURATED_VOICE_SETS
        normalized_id = args.voice_set.strip().lower()
        if not any(k.lower() == normalized_id for k in CURATED_VOICE_SETS):
            available = ", ".join(CURATED_VOICE_SETS.keys())
            sys.stderr.write(f"Error: Unknown voice set ID '{args.voice_set}'. Available: {available}\n")
            sys.exit(1)

    if not args.text or not args.output:
        parser.error("--text and --output are required when not using --preview-voice-set")

    try:
        res = synthesize_voice(
            text=args.text,
            output_path=args.output,
            voice=args.voice,
            rate=args.rate,
            pitch=args.pitch,
            normalize=args.normalize,
            force_offline=args.force_offline,
        )
        print(json.dumps(res, indent=2))
    except Exception as e:
        sys.stderr.write(f"Error: {e}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()

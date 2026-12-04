"""
scripts/voice package.
Provides standardized speech synthesis (Edge-TTS, Google TTS, Windows SAPI)
and EBU R128 loudness normalization for Minecraft Stickman Video Director.
"""

from .synthesize_voice import (
    synthesize_voice,
    synthesize_edge_tts,
    synthesize_google_tts_fallback,
    synthesize_sapi_fallback,
    synthesize_with_resilient_fallback,
    normalize_audio_ebu_r128,
    sanitize_ssml_text,
    probe_audio_stream,
    CANONICAL_VOICE,
    CANONICAL_RATE,
    CANONICAL_PITCH,
    TARGET_LUFS,
    TARGET_TRUE_PEAK,
)

__all__ = [
    "synthesize_voice",
    "synthesize_edge_tts",
    "synthesize_google_tts_fallback",
    "synthesize_sapi_fallback",
    "synthesize_with_resilient_fallback",
    "normalize_audio_ebu_r128",
    "sanitize_ssml_text",
    "probe_audio_stream",
    "CANONICAL_VOICE",
    "CANONICAL_RATE",
    "CANONICAL_PITCH",
    "TARGET_LUFS",
    "TARGET_TRUE_PEAK",
]

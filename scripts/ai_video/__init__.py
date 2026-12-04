"""
scripts/ai_video/__init__.py
================================================================================
Modular AI Video Generation System for Minecraft Shorts.
Provides unified provider abstraction, mock generation, and commercial clients.
================================================================================
"""

from scripts.ai_video.base import (
    TaskStatus,
    VideoTaskParams,
    VideoTaskResult,
    VideoProviderAdapter,
)
from scripts.ai_video.mock_provider import MockVideoProvider
from scripts.ai_video.kling_provider import KlingVideoProvider
from scripts.ai_video.manager import (
    ProviderManager,
    default_manager,
    get_provider,
    list_providers,
    register_provider,
)
from scripts.ai_video.shot_segmenter import (
    ShotSegmenter,
    parse_dialogue_script,
    apply_vietnamese_transliteration,
    generate_5tier_visual_prompt,
    generate_visual_checklist,
    UNIVERSAL_NEGATIVE_CONSTRAINTS,
    UNIVERSAL_AUDIO_MANDATE,
)
from scripts.ai_video.timing_aligner import (
    TimingAligner,
    AlignmentResult,
    align_video_clip,
    verify_duration_tolerance,
)
from scripts.ai_video.generate_ai_shots import generate_ai_shots_batch

__all__ = [
    "TaskStatus",
    "VideoTaskParams",
    "VideoTaskResult",
    "VideoProviderAdapter",
    "MockVideoProvider",
    "KlingVideoProvider",
    "ProviderManager",
    "default_manager",
    "get_provider",
    "list_providers",
    "register_provider",
    "ShotSegmenter",
    "parse_dialogue_script",
    "apply_vietnamese_transliteration",
    "generate_5tier_visual_prompt",
    "generate_visual_checklist",
    "UNIVERSAL_NEGATIVE_CONSTRAINTS",
    "UNIVERSAL_AUDIO_MANDATE",
    "TimingAligner",
    "AlignmentResult",
    "align_video_clip",
    "verify_duration_tolerance",
    "generate_ai_shots_batch",
]

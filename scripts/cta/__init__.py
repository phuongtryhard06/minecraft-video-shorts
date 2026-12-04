"""
scripts/cta
End-Screen CTA Animation Component for Minecraft Video Director.
Provides procedural generator for Like & Subscribe animations with full alpha transparency.
"""

from .generate_cta import (
    create_hd_like_icon,
    create_hd_hand_cursor,
    create_hd_pill_button,
    render_cta_frame,
    generate_cta_frames,
    export_cta_video,
)

__all__ = [
    "create_hd_like_icon",
    "create_hd_hand_cursor",
    "create_hd_pill_button",
    "render_cta_frame",
    "generate_cta_frames",
    "export_cta_video",
]

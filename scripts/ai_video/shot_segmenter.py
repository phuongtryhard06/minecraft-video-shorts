#!/usr/bin/env python3
"""
scripts/ai_video/shot_segmenter.py
================================================================================
Screenplay Decomposition & 5-Tier Visual Prompt Generation for Minecraft Shorts.
Decomposes dialogue scripts into structured turns, synthesizes/probes audio stems,
computes sequential non-overlapping timing boundaries, and generates 5-Tier
Minecraft visual prompts with manual QA checklists.
================================================================================
"""

import os
import re
import sys
import json
import math
import shutil
import subprocess
from dataclasses import dataclass, field, asdict
from pathlib import Path
from typing import Dict, Any, List, Optional, Union, Tuple

from scripts.transition_engine import get_ffmpeg_binary, get_ffprobe_binary
from scripts.voice.synthesize_voice import probe_audio_stream
from scripts.voice.multi_character_voice import (
    parse_multi_character_script as canonical_parse_script,
    apply_vietnamese_transliteration as canonical_apply_transliteration,
    VIETNAMESE_TRANSLITERATION_MAP,
    CURATED_VOICE_SETS,
    get_voice_assignment,
    synthesize_turn_audio,
)

# Canonical re-exports for test suite and external imports
parse_dialogue_script = canonical_parse_script
apply_vietnamese_transliteration = canonical_apply_transliteration

# Standardized Negative Constraints Barrier
UNIVERSAL_NEGATIVE_CONSTRAINTS = (
    "Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, "
    "no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, "
    "no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, "
    "no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, "
    "no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, "
    "no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, "
    "no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, "
    "no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, "
    "no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, "
    "no RGB notation, no extra limbs, no detached floating limbs."
)

UNIVERSAL_AUDIO_MANDATE = "Audio voiceover only, strictly no speech bubbles, no dialogue boxes, no floating text."


# ==============================================================================
# 5-TIER PROMPT ARCHITECTURE GENERATOR
# ==============================================================================

def generate_5tier_visual_prompt(
    speaker: str,
    dialogue: str,
    biome: str = "Overworld Plains",
    shot_index: int = 1,
    total_shots: int = 5,
    target_duration: float = 3.5,
) -> Dict[str, str]:
    """
    Generate a deterministic, artifact-free 5-Tier visual prompt for Minecraft Shorts.
    Complies with skills/directing-minecraft-videos/references/prompt-templates.md
    and omni-flash-prompt-contract.md.
    """
    biome_clean = biome.strip() if biome else "Overworld Plains"
    speaker_clean = speaker.strip() if speaker else "Steve"
    dialogue_clean = dialogue.strip() if dialogue else ""

    # Tier 1: [ENVIRONMENT & BIOME]
    biome_lower = biome_clean.lower()
    if "nether" in biome_lower:
        tier1 = (
            f"{biome_clean} on a strict 1-meter voxel grid. Nether brick ramparts, dark basalt support columns, "
            "and flowing incandescent orange lava cataracts illuminating the crimson fog with radiant fiery bloom and ash motes."
        )
    elif "end" in biome_lower:
        tier1 = (
            f"{biome_clean} dimension on a 1-meter voxel grid. Pale yellow end stone islands surrounded by void, "
            "towering purple purpur block towers with end stone brick accents and glowing magenta end rods under an obsidian skybox."
        )
    elif "deep dark" in biome_lower or "cave" in biome_lower:
        tier1 = (
            f"{biome_clean} subterranean cavern on a 1-meter voxel grid. Deepslate block columns overgrown with "
            "glowing cyan sculk veins, shrieker blocks, and eerie volumetric atmospheric fog with floating teal bioluminescent motes."
        )
    elif "desert" in biome_lower:
        tier1 = (
            f"{biome_clean} pyramid plaza on a strict 1-meter voxel grid. Chiseled sandstone glyph blocks, terracotta accents, "
            "and golden sand dunes under blazing midday sunlight casting sharp angular shadows."
        )
    else:
        tier1 = (
            f"{biome_clean} clearing on a strict 1-meter voxel grid. Rustic survival base with oak wood planks, "
            "stripped oak log corner pillars, and mossy cobblestone foundation. Lush green grass blocks with 16x16 "
            "nearest-neighbor pixel noise textures, red poppies, and yellow dandelions under warm golden hour sunlight with volumetric god rays."
        )

    # Tier 2: [CHARACTER RIG & VISUAL ANCHOR]
    speaker_lower = speaker_clean.lower()
    if "alex" in speaker_lower:
        tier2 = (
            "Canonical 3D Minecraft Alex (8x8x8 head, 8x12x3 slim torso, 3x12x4 limbs) with layered ginger orange hair bangs "
            "extruded 0.8 voxels, vivid emerald-green pixel eyes, wearing a lime-green tunic, brown trousers, and dark charcoal boots. "
            "Holding an enchanted bow with drawn arrow or diamond sword in ready combat posture."
        )
    elif "herobrine" in speaker_lower:
        tier2 = (
            "Canonical 3D Minecraft Steve frame (8x8x8 head, 8x12x4 torso, 4x12x4 limbs) with terrifying pure emissive white glowing "
            "pupils without irises, short-sleeved cyan tunic, dark indigo trousers, surrounded by an ominous dark shadow aura and crackling redstone energy sparks."
        )
    elif "creeper" in speaker_lower:
        tier2 = (
            "Canonical 3D Minecraft Creeper mob with mottled lime-green pixel camouflage texture, sunken hollow black facial features, "
            "four stubby corner feet undergoing rhythmic pneumatic breathing compression, primed for sudden explosive expansion."
        )
    elif "jj" in speaker_lower or "maizen" in speaker_lower:
        tier2 = (
            "Stylized 3D Minecraft JJ character model with smooth dual-quaternion bendable elbow and knee joints, cozy long-sleeve knit sweater "
            "with horizontal teal and magenta stripes, dark indigo trousers, volumetric 3D extruded hair bangs (0.8 voxels), and expressive rectangular 3D eyebrows."
        )
    elif "narrator" in speaker_lower:
        tier2 = (
            "Canonical 3D Minecraft Steve (8x8x8 head, 8x12x4 torso, 4x12x4 limbs) in cyan tunic and Alex in lime-green tunic, "
            "standing side-by-side as visual anchors, surveying the voxel terrain with held diamond pickaxes and compass."
        )
    else:
        # Default Steve
        tier2 = (
            "Canonical 3D Minecraft Steve (8x8x8 head, 8x12x4 torso, 4x12x4 limbs) wearing a short-sleeved cyan cotton tunic, "
            "dark blue denim trousers, and charcoal block work shoes. Rigid vanilla box joint pivots with extruded 0.5 voxel hair layer. "
            "In his right hand, Steve firmly grips a glowing cyan diamond pickaxe or sword."
        )

    # Check dialogue text for referenced entities (Creeper, Diamond, Netherite, etc.)
    text_lower = dialogue_clean.lower()
    if "creeper" in text_lower and "creeper" not in speaker_lower:
        tier2 += " Lurking 3 meters behind in the background is a mottled lime-green Creeper mob with sunken black eyes."
    if "netherite" in text_lower:
        tier2 += " A polished dark metallic Netherite ingots block glints on the surface nearby."
    if "kim cương" in text_lower or "diamond" in text_lower:
        tier2 += " A faceted cyan diamond gem sparkles prominently in the foreground."

    # Tier 3: [CAMERA CHOREOGRAPHY] (5 Mandatory Cinematic Shots cycling by shot_index)
    shot_cycle = ((shot_index - 1) % 5) + 1
    if shot_cycle == 1:
        tier3 = (
            "Over-The-Shoulder (OTS) Standoff. 35mm lens, camera elevated at eye level plus 0.5 meters, "
            "looking down at a 22-degree downward tilt past the character's right shoulder toward the focal point. "
            "Slow, steady continuous dolly push forward heightening spatial confrontation within 9:16 vertical safe margins."
        )
    elif shot_cycle == 2:
        tier3 = (
            "The Dramatic Low-Angle Dutch Hero Shot. 24mm wide-angle lens, camera positioned at hip height (y ≈ 0.8m), "
            "tilted up 30 degrees with an 8-degree Dutch roll along the dynamic diagonal axis. "
            "Slow upward crane creep emphasizing dominance and tension in vertical composition."
        )
    elif shot_cycle == 3:
        tier3 = (
            "Expressive Comedy Medium / Close-up Reaction Shot. 50mm portrait lens with shallow cinematic depth of field "
            "softly blurring the background voxel structures. Camera stationed at eye level, framing character upper torso "
            "and expressive facial plane visemes."
        )
    elif shot_cycle == 4:
        tier3 = (
            "The Rapid Punch-In Impact Zoom. 35mm lens with dynamic forward snap zoom tracking sudden kinetic action, "
            "dramatic low-angle framing capturing high-velocity character movement and particle bursts."
        )
    else:
        tier3 = (
            "Isometric Tactical Bird's-Eye / Center Outro Hero Shot. 35mm lens, elevated wide perspective looking down at a "
            "45-degree angle, slowly tracking backwards to reveal the panoramic 1-meter voxel horizon and survival sanctuary."
        )

    # Tier 4: [ACTION BLOCKING] (Partitioned micro-beats tailored to target_duration)
    t1 = round(max(0.5, target_duration * 0.3), 1)
    t2 = round(max(t1 + 0.5, target_duration * 0.7), 1)
    t3 = round(target_duration, 1)

    if "creeper" in text_lower or "chạy" in text_lower or "run" in text_lower or "cẩn thận" in text_lower:
        tier4 = (
            f"[0–{t1}s] {speaker_clean} turns abruptly with wide rectangular shock viseme, spotting the impending danger. "
            f"[{t1}–{t2}s] Character lunges forward in high-cadence evasion, sprinting across the voxel floor blocks. "
            f"[{t2}–{t3}s] Sudden halt in dramatic defensive posture, braced for explosion or impact."
        )
    elif "tìm thấy" in text_lower or "found" in text_lower or "kho báu" in text_lower or "chest" in text_lower:
        tier4 = (
            f"[0–{t1}s] {speaker_clean} kneels toward the newly discovered chest, hands raised in triumph. "
            f"[{t1}–{t2}s] Lifts a sparkling rare treasure block aloft into the warm volumetric sunlight. "
            f"[{t2}–{t3}s] Turns toward camera with confident tactical smile, holding the treasure high."
        )
    elif "biến mất" in text_lower or "đột nhiên" in text_lower or "sao" in text_lower:
        tier4 = (
            f"[0–{t1}s] {speaker_clean} inspects the empty block coordinates in confusion, tilting rectangular eyebrows. "
            f"[{t1}–{t2}s] Rapidly glances left and right across the room, detecting suspicious footprints. "
            f"[{t2}–{t3}s] Clenches fists and faces forward in heightened suspicion."
        )
    else:
        tier4 = (
            f"[0–{t1}s] {speaker_clean} establishes solid stance on the voxel grid, holding tool firmly in hand. "
            f"[{t1}–{t2}s] Steps forward with decisive arm gesture and articulates dialogue delivery. "
            f"[{t2}–{t3}s] Holds assertive hero posture as dramatic lighting highlights the silhouette."
        )

    # Tier 5: [RENDER & LIGHTING]
    tier5 = (
        "3D Minecraft animation, Blender Cycles ray-traced voxel aesthetic. High-key natural golden-hour sunlight "
        "casting crisp, square contact shadow discs beneath feet. Ray-traced ambient occlusion in block crevices. "
        "Crisp 16x16 nearest-neighbor pixel noise textures with zero polygon mesh smoothing. "
        "Natural descriptive color terms only: vivid cyan, deep denim indigo, earthy moss green, charcoal black, warm honey gold. "
        "Strictly zero hexadecimal or RGB codes."
    )

    # Assemble cohesive Full Prompt
    full_prompt = (
        f"[STYLE]: Style M1 Classic Voxel Adventure (3D Minecraft Animation)\n"
        f"[OUTPUT SPECIFICATION]: Duration: {target_duration:.2f}s | Aspect Ratio: 9:16 | FPS: 30 | Resolution: 1080x1920\n\n"
        f"[ENVIRONMENT & BIOME]: {tier1}\n\n"
        f"[CHARACTER RIG & VISUAL ANCHOR]: {tier2}\n\n"
        f"[CAMERA CHOREOGRAPHY]: {tier3}\n\n"
        f"[ACTION BLOCKING]:\n{tier4}\n\n"
        f"[RENDER & LIGHTING]: {tier5}\n\n"
        f"{UNIVERSAL_AUDIO_MANDATE}\n"
        f'Voiceover Line: "{dialogue_clean}"\n\n'
        f"[NEGATIVE CONSTRAINTS]: {UNIVERSAL_NEGATIVE_CONSTRAINTS}"
    )

    return {
        "tier1_environment": tier1,
        "tier2_character_rig": tier2,
        "tier3_camera_choreography": tier3,
        "tier4_action_blocking": tier4,
        "tier5_render_lighting": tier5,
        "audio_mandate": UNIVERSAL_AUDIO_MANDATE,
        "negative_prompt": UNIVERSAL_NEGATIVE_CONSTRAINTS,
        "full_prompt": full_prompt,
    }


def generate_visual_checklist(
    shot_index: int,
    speaker: str,
    dialogue: str,
    target_duration: float,
    biome: str = "Overworld Plains",
) -> List[Dict[str, Any]]:
    """
    Generate manual visual QA checklist items per shot to inspect visual action
    and scene context against script dialogue.
    """
    spk = speaker if speaker else "Steve"
    dlg_snip = dialogue[:60] + "..." if len(dialogue) > 60 else dialogue

    checks = [
        {
            "check_id": f"chk_{shot_index:02d}_01_character",
            "category": "character_prop",
            "item": f"Speaker {spk} has canonical Minecraft rig and holds appropriate item/tool",
            "script_reference": dlg_snip,
            "status": "pending",
            "reviewer_notes": "",
        },
        {
            "check_id": f"chk_{shot_index:02d}_02_action",
            "category": "action_fidelity",
            "item": f"Character action directly reflects dialogue emotion and movement: '{dlg_snip}'",
            "script_reference": dlg_snip,
            "status": "pending",
            "reviewer_notes": "",
        },
        {
            "check_id": f"chk_{shot_index:02d}_03_composition",
            "category": "composition",
            "item": "1080x1920 vertical 9:16 safe margin respected; no critical action cut off by UI",
            "script_reference": "N/A",
            "status": "pending",
            "reviewer_notes": "",
        },
        {
            "check_id": f"chk_{shot_index:02d}_04_continuity",
            "category": "continuity",
            "item": f"Voxel environment matches {biome} palette and maintains spatial continuity",
            "script_reference": "N/A",
            "status": "pending",
            "reviewer_notes": "",
        },
    ]
    return checks


# ==============================================================================
# AUDIO SYNTHESIS & TIMING DATA STRUCTURES
# ==============================================================================

def create_synthetic_audio_stem(
    output_path: Path,
    duration: float,
    sample_rate: int = 48000,
    frequency: int = 440,
) -> Path:
    """Fallback generator creating a genuine PCM audio stem when TTS is offline."""
    ffmpeg = get_ffmpeg_binary()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        ffmpeg, "-y",
        "-f", "lavfi",
        "-i", f"sine=frequency={frequency}:sample_rate={sample_rate}:duration={duration:.3f}",
        "-c:a", "libmp3lame" if str(output_path).endswith(".mp3") else "pcm_s16le",
        "-ar", str(sample_rate),
        str(output_path),
    ]
    subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
    return output_path


class ShotSegmenter:
    """
    Decomposes screenplay text into structured dialogue turns, synthesizes/probes audio stems,
    calculates sequential non-overlapping shot timing boundaries, and builds 5-tier visual prompts.
    """

    def __init__(
        self,
        voice_set_id: str = "vi_dramatic_hackker",
        default_biome: str = "Overworld Plains",
        pacing_gap: float = 0.15,
        lead_in: float = 0.50,
    ):
        self.voice_set_id = voice_set_id
        self.default_biome = default_biome
        self.pacing_gap = max(0.0, float(pacing_gap))
        self.lead_in = max(0.0, float(lead_in))

    def segment_script(
        self,
        script_text: str,
        output_audio_dir: Optional[Union[str, Path]] = None,
        synthesize_audio: bool = True,
    ) -> List[Dict[str, Any]]:
        """
        Decomposes script_text into structured shot segments conforming to Interface Contract 2.
        Calculates sequential timestamps with 0ms overlap.
        """
        turns = parse_dialogue_script(script_text)
        if not turns:
            return []

        out_audio_dir = Path(output_audio_dir or "output/dialogue_stems").resolve()
        out_audio_dir.mkdir(parents=True, exist_ok=True)

        shots: List[Dict[str, Any]] = []
        current_time = self.lead_in
        total_turns = len(turns)

        for idx, turn in enumerate(turns):
            shot_idx = idx + 1
            speaker = turn["speaker"]
            dialogue_text = turn["text"]
            safe_speaker = re.sub(r"[^\w\-]", "_", speaker)
            shot_id = f"shot_{shot_idx:02d}_{safe_speaker.lower()}"
            stem_filename = f"turn_{shot_idx:02d}_{safe_speaker}.mp3"
            stem_path = out_audio_dir / stem_filename

            # 1. Synthesize audio stem or probe existing / fallback
            raw_audio_dur = 0.0
            if synthesize_audio:
                try:
                    synth_meta = synthesize_turn_audio(
                        turn=turn,
                        voice_set_id=self.voice_set_id,
                        output_path=str(stem_path),
                    )
                    raw_audio_dur = synth_meta.get("duration", 0.0)
                except Exception:
                    # Resilient fallback: estimate duration from word count and create clean synthetic stem
                    word_count = max(1, len(dialogue_text.split()))
                    fallback_dur = max(1.5, round(word_count * 0.35, 2))
                    create_synthetic_audio_stem(stem_path, duration=fallback_dur)
                    probe = probe_audio_stream(str(stem_path))
                    raw_audio_dur = probe.get("duration", fallback_dur)
            else:
                if stem_path.exists():
                    probe = probe_audio_stream(str(stem_path))
                    raw_audio_dur = probe.get("duration", 0.0)
                if raw_audio_dur <= 0.0:
                    word_count = max(1, len(dialogue_text.split()))
                    raw_audio_dur = max(1.5, round(word_count * 0.35, 2))
                    create_synthetic_audio_stem(stem_path, duration=raw_audio_dur)

            # Ensure minimum sensible audio duration
            if raw_audio_dur <= 0.1:
                raw_audio_dur = 1.5
                create_synthetic_audio_stem(stem_path, duration=raw_audio_dur)

            # 2. Timing calculation: strictly sequential, 0ms overlap
            audio_start = round(current_time, 3)
            audio_end = round(audio_start + raw_audio_dur, 3)
            target_duration = round(raw_audio_dur + self.pacing_gap, 3)
            current_time = round(audio_end + self.pacing_gap, 3)

            # 3. 5-Tier visual prompt generation
            visual_prompt = generate_5tier_visual_prompt(
                speaker=speaker,
                dialogue=dialogue_text,
                biome=self.default_biome,
                shot_index=shot_idx,
                total_shots=total_turns,
                target_duration=target_duration,
            )

            # 4. Manual QA checklist items
            checklist = generate_visual_checklist(
                shot_index=shot_idx,
                speaker=speaker,
                dialogue=dialogue_text,
                target_duration=target_duration,
                biome=self.default_biome,
            )

            shot_data = {
                "shot_index": shot_idx,
                "shot_id": shot_id,
                "speaker": speaker,
                "dialogue_text": dialogue_text,
                "audio_stem": {
                    "file": str(stem_path.as_posix()),
                    "audio_start": audio_start,
                    "audio_end": audio_end,
                    "raw_audio_duration": round(raw_audio_dur, 3),
                    "pacing_gap_after": self.pacing_gap,
                },
                "timing": {
                    "target_duration": target_duration,
                    "raw_generated_duration": 0.0,
                    "aligned_duration": 0.0,
                    "delta_ms": 0.0,
                    "tolerance_passed": False,
                    "alignment_action": "pending",
                },
                "video_files": {
                    "raw_video": "",
                    "aligned_video": "",
                    "resolution": "1080x1920",
                    "fps": 30,
                },
                "visual_prompt": visual_prompt,
                "visual_checklist": checklist,
            }
            shots.append(shot_data)

        return shots

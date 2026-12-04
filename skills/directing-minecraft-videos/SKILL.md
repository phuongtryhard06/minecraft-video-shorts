---
name: directing-minecraft-videos
description: "Turn topics, narrative premises, articles or scripts into production-ready 3D Minecraft video storyboards and standalone generation prompts. Routes across Style M1 (Classic Voxel Adventure), Style M2 (Expressive Character Comedy), and Style M3 (Cyberpunk Action Parable) using the 5-Stage High-Completion Heartbeat Engine, kinetic typography, and dual aspect ratios (9:16 vertical and 16:9 widescreen). Also guides prompt assembly for Gemini Omni Flash and production verification."
---

# Directing 3D Minecraft Videos

## Executive Director & Routing Architecture

Direct topics, stories, gameplay parables, or scripts into structured 3D Minecraft video storyboards and standalone prompts for video generation models (Gemini Omni Flash, Sora, Veo). Directing operates through a two-phase contract: **Phase A (Director's Storyboard Proposal)** followed by explicit user approval, then **Phase B (Standalone 5-Tier Production Prompts)**.

Before planning, determine the target visual style and route to the corresponding domain specification:
- **Style M1 · Classic Voxel Adventure (经典方块冒险)**: Pure Minecraft canon (Steve, Alex, Creepers, Villagers, Overworld Plains, rustic oak/cobblestone hut, high-key daylight). Read `references/style-catalog.md#style-m1` and `references/prehistoric-dark-comedy.md` (mob encounter and comedy pacing).
- **Style M2 · Expressive Character Comedy (表情动画喜剧 - Maizen / JJ / Aphmau)**: High-retention domestic and character comedy. Features smooth bendable limbs, 3D extruded hair geometry, articulated eyebrows & 3D mouth phonemes, domestic interiors, companion pets (tuxedo cat), and upper-third kinetic pop subtitles. Read `references/style-catalog.md#style-m2` and `references/cozy-storytelling.md`.
- **Style M3 · Cyberpunk Action Parable (赛博动作传奇 - Batworld / BatPunkGirl)**: Sci-fi and action parables with custom anime-cyberpunk skins (split-dye pastel hair, tied plaid waist-wrap), glowing emissive cyan irises & energy rifles, urban brick alleyways, and dramatic low-angle Dutch tilts. Read `references/style-catalog.md#style-m3` and `references/historical-cartoon.md`.

All styles require:
- `references/omni-flash-prompt-contract.md` (5-tier generation contract & negative constraints)
- `references/storyboard-template.md` (shot-by-shot structure & kinetic subtitle specs)
- `references/voice-continuity.md` (audio-only voice profiles and BGM continuity)
- `references/thumbnail-publishing-kit.md` (cover thumbnails & publishing metadata)
- `references/mode-execution-boundaries.md` (operational guardrails)

## Setup Gate

Require these four parameters before generating Phase A:
1. **Source Material / Premise**: Topic, story outline, script, or narrative conflict.
2. **Aspect Ratio**:
   - `9:16` (Vertical Mobile: YouTube Shorts, TikTok, Instagram Reels) — Default for short-form.
   - `16:9` (Horizontal Widescreen: Cinematic YouTube, Landscape).
3. **Target Duration**: In multiples of 10 seconds (e.g. `30s` / 3 clips, `60s` / 6 clips, `90s` / 9 clips; default: `30s` for fast-paced shorts, `60s` for story parables). Non-multiples of 10 are automatically quantized to the nearest 10-second increment.
4. **Visual Style**: Explicit selection of `Style M1`, `Style M2`, or `Style M3`.

If aspect ratio or visual style is missing, ask for all missing items in one concise message and stop. If duration is omitted, default to 30s (3 clips) for Style M1/M2 comedy and 60s (6 clips) for Style M3 action. Never select aspect ratio or style silently.

## The 5-Stage High-Completion Heartbeat Engine

Structure every script and multi-shot storyboard through the 5-stage high-completion narrative architecture. Directorial pacing operates on two strictly distinct temporal layers:
- **Macro Narrative Arc (The 5-Stage Heartbeat Engine)**: Spans the **entire duration of the multi-clip video** (e.g., mapped across 3 clips for a 30s video, or 6 clips for a 60s video).
- **Micro-Beat Partitioning (`[0–3s]`, `[3–7s]`, `[7–10s]`)**: Internal chronological rhythm executed **within each individual 10-second standalone generation prompt** (Tier 4 `[ACTION BLOCKING]`).

### Macro Narrative Stages (Story-Wide Progression):
1. **Stage 1: Golden Hook (Macro Opening / Clip 1 Hook)**:
   - Immediate *in media res* crisis, auditory trigger, or visual paradox within the initial seconds of the video.
   - Style M1: Creeper hiss `ssssss...`, arrow striking wooden door, TNT ignition click.
   - Style M2: Cat swatting at food plate, accidental cake drop, comic gasp.
   - Style M3: Visor alert, energy rifle charging hum, sudden rooftop ambush.
   - Never open with slow expository introductions, logo cards, or generic greetings.
2. **Stage 2: Disrupting Assumptions (Setup Subversion)**:
   - The protagonist executes standard gameplay logic or a conventional survival response, which backfires unexpectedly.
   - Example: MLG water bucket accidentally places lava; escape dirt tower collapses; pet cat reveals hidden motives.
3. **Stage 3: Escalating Chaos / Conflict (Mid-Video Tension Escalation)**:
   - Compounding disaster: mob reinforcements arrive, redstone traps misfire, physical chase intensifies with high-cadence motion beats.
4. **Stage 4: Ultimate Truth / Slapstick Climax (Peak Conflict / Climax Payoff)**:
   - The cognitive payoff, catastrophic comic detonation, or high-octane tactical resolution where the conflict reaches peak intensity.
5. **Stage 5: Elevation & Interactive Discussion (Resolution & Debate Outro / Final Clip)**:
   - A memorable narrative takeaway coupled with an irresistible debate question directly prompting viewer comments.
   - Example: *"Would you have survived that MLG clutch? Drop your best trick below!"*

### Narrative Stage Mapping across Video Duration:
- **30-Second Shorts (3 Clips of 10s each)**:
  - **Clip 1 (0–10s)**: Stage 1 (Golden Hook) & Stage 2 (Disrupting Assumptions).
  - **Clip 2 (10–20s)**: Stage 3 (Escalating Chaos / Conflict).
  - **Clip 3 (20–30s)**: Stage 4 (Slapstick Climax) & Stage 5 (Elevation & Discussion).
- **60-Second Story Parables (6 Clips of 10s each)**:
  - **Clip 1 (0–10s)**: Stage 1 (Golden Hook).
  - **Clip 2 (10–20s)**: Stage 2 (Disrupting Assumptions).
  - **Clips 3–4 (20–40s)**: Stage 3 (Escalating Chaos & Deepening Conflict).
  - **Clip 5 (40–50s)**: Stage 4 (Ultimate Truth / Tactical Climax).
  - **Clip 6 (50–60s)**: Stage 5 (Elevation & Interactive Discussion).

## Dual Aspect Ratio Pacing Rules

- **Vertical 9:16 (Shorts / Reels)**:
  - Visual cut or camera refocus every **1.5 to 2.5 seconds**.
  - Internal 10s micro-beat partitioning: `[0–3s]` Hook/Setup, `[3–7s]` Motion Escalation, `[7–10s]` Climax/Transition.
  - Safe-Zone Discipline: Keep essential character faces clear of top 15% and bottom 20%.
  - Kinetic Subtitles: Placed in the upper-third (`y = 18%–30%`), directly above character heads, with bold display font (`Lilita One` / `Montserrat Black`), white fill, 8–12px black stroke, and scale-bounce pop animation.
- **Widescreen 16:9 (Landscape)**:
  - Cinematic pacing: Visual beats develop over **3.0 to 5.0 seconds**.
  - Rule of Thirds horizontal staging, wide panoramic environment reveals, lateral camera tracking, and lower-third cinematic captions (`y = 80%–88%`).

## Workflow Contract

1. **Phase A (Director's Storyboard Proposal)**:
   - Assemble header: Title, Aspect Ratio, Duration, Style Key, Character Roster, Voice Profile Lock, BGM/Audio Track.
   - Generate Shot-by-Shot Table: Shot ID, Timestamps, Narrative Stage, Voxel Staging & Blocks, Character Blocking & Timed Beats, Camera Motion & Lens, English Voiceover (~20–25 words per 10s clip), Kinetic Subtitle Timing & Styling, SFX & BGM.
   - Define Shot-to-Shot Continuity Bridges (Spatial Anchor, Motion Vector, Audio Vector).
   - **STOP AND WAIT FOR USER APPROVAL**: Explicit approval of Phase A is mandatory before generating Phase B.
2. **Phase B (Standalone 5-Tier Production Prompts)**:
   - Upon explicit Phase A approval, produce N standalone prompts conforming strictly to the 5-Tier Prompt Architecture:
     1. `[ENVIRONMENT & BIOME]`: Specific voxel block types, biome setting, interior furnishings, weather, and time of day.
     2. `[CHARACTER RIG & VISUAL ANCHOR]`: Exact skin DNA, 3D extruded geometry layers (0.5–1.0 voxels), joint articulation model (rigid hinge vs smooth bendable), and emissive channels.
     3. `[CAMERA CHOREOGRAPHY]`: Explicitly select and specify one of the **5 Mandatory Camera Shots**:
        - **Dutch Hero (The Dramatic Dutch Hero Shot)**: Low-angle dynamic diagonal tilt (15°–25° Dutch angle) with a 24mm wide-angle lens, looking upward from ground level to accentuate scale, heroic dominance, or high-stakes arrival.
        - **OTS Standoff (The Over-The-Shoulder Standoff)**: Asymmetrical over-the-shoulder framing with a 35mm standard lens, placing protagonist in foreground edge contrasting against mob or rival in background to create spatial depth and confrontation tension.
        - **Expressive Comedy Medium (Expressive Medium)**: Eye-level medium framing (two-shot or single) with a 50mm portrait lens and shallow depth of field, focusing directly on expressive facial acting, 3D articulated eyebrows, and mouth visemes.
        - **Rapid Punch-In (The Rapid Punch-In Impact Zoom)**: High-cadence instant zoom snap (4-frame focal snap from medium to 85mm/105mm extreme close-up or digital crash zoom) punctuating sudden comedic failure, panic, or shock reveals.
        - **Isometric Tactical (The Isometric Tactical Bird's-Eye)**: Elevated 45° bird's-eye perspective with an 85mm orthographic/telephoto compression lens, capturing spatial layout, mob pathfinding, redstone contraptions, or team tactical positioning.
     4. `[ACTION BLOCKING]`: Chronological action beats partitioned into `[0–3s]`, `[3–7s]`, and `[7–10s]` detailing character locomotion, physical gags, and mob reactions.
     5. `[RENDER & LIGHTING]`: Ray-traced ambient occlusion, key/rim/fill lighting setup, volumetric atmospheric light rays, and render engine style (Blender Cycles / UE5 voxel look).
   - Enforce Audio Integration: Include explicit line specification `Audio voiceover only, strictly no speech bubbles, no dialogue boxes` quoting spoken dialogue and delivery tone.
   - Enforce Anti-Artifact Negative Constraints: Append standardized `[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.`

## Character Rigging & Voxel Consistency Rules

- **Voxel Grid Discipline**: All architecture and environments must adhere to the 1-meter voxel grid. Textures must exhibit crisp nearest-neighbor pixel fidelity (16×16 or 32×32 per block meter).
- **Style M1 (Rigid Block Joints)**: Standard Minecraft cubic proportions (Head 8×8×8, Torso 8×12×4, Limbs 4×12×4). Rigid shoulder/hip pivots preserving retro vanilla charm.
- **Style M2 & M3 (Smooth Deformable Rig)**: Natural subdivision bending at elbows and knees without mesh tearing. Independent 2-point torso rotation (chest yaw/pitch independent of hips).
- **Extruded 3D Mesh Layers**: Hair bangs, hoodie rims, jacket collars, and waist accessories must be modeled as 3D geometry raised 0.5–1.0 voxels above the base mesh.
- **Facial Rigging**: Articulated rectangular eyebrows capable of 3-axis rotation, large expressive eyes (squint, blink, pupil tracking), and recessed 3D mouth cavity supporting visemes (`REST`, `AA`, `EE`, `OO`, `MM`, `CRINGE`).
- **Emissive Channels (Style M3)**: Explicit self-illumination on irises, weapon energy power cells, and neon conduit lines.

## Audio & Captioning Continuity

- **Spoken Dialogue**: Treat voiceover as audio-only (`Audio voiceover only, strictly no speech bubbles, no dialogue boxes`). Quote exact dialogue (~20–25 words per 10s clip).
- **Voice Profile Lock**: Apply `references/voice-continuity.md` to lock age, accent, timbre, register, pace, and studio microphone treatment across all clips.
- **Kinetic Subtitle Spec**: Subtitles are not baked into AI video frames; they are defined in Phase A as post-production overlays (Lilita One / Montserrat Black, pure white fill with 8–12px solid black outline, active word pop-in scale bounce).
- **Minecraft Sound FX**: Synchronize native Minecraft sound effects (creeper fuse hiss, cat purr/chirp, piston thud, block break, explosion).

## Revision Rules

Recompose rather than rename:
- Changing aspect ratio, duration, or style requires a fresh storyboard and explicit re-approval.
- Global changes invalidate prior Phase A approval.

# Handoff Report: 3D Minecraft Video Director Core Skill Architecture & Metadata Conversion

**Agent**: `explorer_m1_1`  
**State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m1_1`  
**Date**: 2026-11-11T14:38:00Z  
**Target Scope**: Comprehensive architectural investigation and conversion blueprint for:
1. `skills/directing-stickman-videos/SKILL.md` (Executive Director Router, 5-Stage Heartbeat Engine, Dual Aspect Ratio Pacing)
2. `skills/directing-stickman-videos/agents/openai.yaml` (Interface Metadata & Assistant Prompts)
3. `skills/directing-stickman-videos/package.json` (Runtime Metadata & Identity)
4. Comprehensive eradication catalog of legacy stickman terminology.

---

## 1. Observation

### 1.1 Direct Observation of `skills/directing-stickman-videos/SKILL.md`
Inspection of `skills/directing-stickman-videos/SKILL.md` (114 lines) reveals complete entrenchment in 2D monochrome stick figure animation:

- **Frontmatter & Identity (Lines 1–4)**:
  ```yaml
  ---
  name: directing-stickman-videos
  description: "Turn topics, requirements, articles or scripts into stickman videos. Director mode creates approved storyboards and standalone video prompts; Autopilot mode produces narrated, captioned illustration-and-micro-animation videos through configured generation tools and a local renderer. Also guide installation handoff, first use and setup of this specific Skill."
  ---
  ```
- **Title (Line 6)**:
  `# Directing Stickman Videos`
- **Legacy Mode Bifurcation & Style Aliasing (Lines 10–26)**:
  - References legacy sub-modes: `A1` (Style 1 light/dark), `A2` (Style 2/2A/2B), `A3–A5` (Styles 3–5), `A6` (Amber Noir).
  - Mode B (Autopilot): `B1 Minimal Line Art`, `B2 Colorful Hand-Drawn`, `B3 Retro TV`, `B4 Survival Thriller` (horror stickman with Brian voice), `B5 Character Explainer` (CrazyMei vector character).
- **Setup Gate Style Taxonomy (Lines 46–54)**:
  - `Style 1 (Classic Minimalist)`: light (white canvas, black figure) or dark (black canvas, white figure).
  - `Style 2 (Modern Beanie Zeke)`:
    - `Style 2A (Modern Studio Tech)`: pure white high-key studio, subtle light-gray perspective grid, floating cyan/blue glass UI.
    - `Style 2B (Cinematic Story)`: full-color narrative environments, cinematic lighting & depth.
  - `Style 3 (Prehistoric Hand-Drawn / Dark Comedy)`: expressive white filled heads, black stick limbs, animal-hide costumes, earthy prehistoric settings.
  - `Style 4 (Cozy Storytelling / 治愈故事风)`: expressive minimalist white-filled characters with dark stick limbs in full-color 2D cartoon environments.
  - `Style 5 (Historical Cartoon / 历史卡通风)`: white heads with connected short white necks, expressive faces, black stick limbs, compact fingerless palms, cel-shaded historical settings.
- **Specific Stickman Character DNA Rules (Lines 86–94)**:
  - Line 86: `"Keep two arms and two legs, one current pose per limb... head remains hollow. Keep rich actions and effects separate from character design."`
  - Line 87: `"For light theme, enforce a flat, digitally pure-white canvas with no textures, gradients, or 3D depth."`
  - Lines 88–91: `"For Style 2 (Modern Beanie Zeke), enforce character consistency: Clip 1: A minimalist 2D animated stick figure wearing a bright red beanie (smooth knit, no pom-pom) and a yellow t-shirt, with simple black stick limbs and shorts... No detailed eyes, pupils, or photorealistic features (avoids bug-eye deformation)."`
  - Line 93: `"preserving the 2D animated stick-figure character design."`

### 1.2 Direct Observation of `skills/directing-stickman-videos/agents/openai.yaml`
```yaml
interface:
  display_name: "Stickman Video Director"
  short_description: "Direct stickman clips or auto-produce narrated videos"
  default_prompt: "Use $directing-stickman-videos to help me get started with clear outputs, tool preparation, workflow and examples for the relevant mode; reuse my requirements and explain any missing items and concrete next steps."
```
- Line 2: `display_name` is `"Stickman Video Director"`.
- Line 3: `short_description` explicitly mentions `"stickman clips"`.
- Line 4: `default_prompt` invokes `$directing-stickman-videos`.

### 1.3 Direct Observation of `skills/directing-stickman-videos/package.json`
```json
{
  "name": "directing-stickman-videos-runtime",
  "version": "1.0.0",
  "private": true,
  "type": "module",
  "description": "Local Autopilot runtime inside the existing directing-stickman-videos Skill",
  "engines": {"node": ">=20"},
  "dependencies": {"@napi-rs/canvas": "0.1.100", "sharp": "0.35.5"},
  "scripts": {"test": "node --test tests/*.test.mjs", "doctor": "node scripts/autopilot.mjs doctor"}
}
```
- Line 2: `"name": "directing-stickman-videos-runtime"`.
- Line 6: `"description": "Local Autopilot runtime inside the existing directing-stickman-videos Skill"`.

### 1.4 Direct Observation of Authoritative Milestone Scope (`PROJECT.md` & `sub_orch_m1/SCOPE.md`)
- `PROJECT.md` defines the architectural core:
  - Skill entrypoint: `skills/directing-stickman-videos/SKILL.md` acts as executive director and conversational router for 3D Minecraft videos.
  - Three distinct production styles:
    - **Style M1**: Classic Voxel Adventure (Steve, Creeper, Plains/Village, wooden/cobblestone hut, high-key daylight).
    - **Style M2**: Expressive Character Comedy (Maizen / JJ bendable rigs, cat mob, cozy interior, kinetic pop subtitles).
    - **Style M3**: Cyberpunk Action Parable (BatPunkGirl, split pastel hair, custom 3D energy rifle, red brick alley, low-angle hero Dutch shot).
- `sub_orch_m1/SCOPE.md` lines 20–22:
  - `SKILL.md`: Rewrite executive director router for 3D Minecraft Video Director. Route requests across Style M1, Style M2, and Style M3. Define 5-Stage Heartbeat Engine and 9:16 vs 16:9 pacing rules.
  - `openai.yaml` & `package.json`: Update name, display name, and description from stickman to 3D Minecraft Video Director.

---

## 2. Logic Chain

The observed facts lead directly to the following structural and content decisions:

```
[Observation: SKILL.md routes across legacy 2D stickman styles (A1–A6, B1–B5)]
       │
       ▼
[Inference 1: The entire router must be redirected to the 3 Minecraft production styles: M1, M2, and M3]
       │
       ▼
[Design Step 1: Replace Setup Gate with M1 (Classic Voxel), M2 (Expressive Comedy), M3 (Cyberpunk Action)]
```

```
[Observation: Reference shorts (haYCZGLx140, QBhz0PQg6Fo, P5qXlUZThAw) rely on intense viral retention pacing]
       │
       ▼
[Inference 2: 9:16 vertical video requires distinct micro-beat timing and safe-zones compared to 16:9 cinematic]
       │
       ▼
[Design Step 2: Formalize 5-Stage Heartbeat Engine with 9:16 vertical (1.5–2.5s cuts, upper-third kinetic captions) 
               vs 16:9 widescreen (3.0–5.0s cuts, lower-third cinematic captions)]
```

```
[Observation: openai.yaml and package.json explicitly contain "Stickman Video Director" and "directing-stickman-videos"]
       │
       ▼
[Inference 3: Downstream verification tests will fail zero-stickman checks if metadata retains legacy tokens]
       │
       ▼
[Design Step 3: Upgrade openai.yaml and package.json to "3D Minecraft Video Director" / "directing-minecraft-videos-runtime"]
```

```
[Observation: SKILL.md lines 47–94 contain dense stickman anatomical rules: hollow head, black stick limbs, Beanie Zeke]
       │
       ▼
[Inference 4: These must be replaced with voxel anatomy, extruded 3D layers, bendable vs rigid joints, and emissive channels]
       │
       ▼
[Design Step 4: Codify voxel character consistency rules in SKILL.md referencing style-catalog.md]
```

---

## 3. Caveats

1. **Physical Folder Path vs Skill Name**:
   - `PROJECT.md` line 64 and `sub_orch_m1/SCOPE.md` retain the filesystem folder path `skills/directing-stickman-videos/`.
   - In YAML frontmatter, `name: directing-minecraft-videos` eliminates stickman tokens. For environments where the skill name must strictly mirror the parent directory name, an alias or fallback identifier `$directing-stickman-videos` can be noted, but the primary name should be `directing-minecraft-videos`.
2. **Autopilot Script Ecosystem (Node.js runtime)**:
   - While Milestone M1 focuses on the Director Mode prompt and storyboard generation pipeline, `package.json` manages the runtime environment. Changing `"name": "directing-minecraft-videos-runtime"` in `package.json` is safe and non-breaking for existing Node tests.
3. **Reference File Alignment**:
   - Legacy files in `references/` (e.g. `prehistoric-dark-comedy.md`, `cozy-storytelling.md`, `historical-cartoon.md`) are mapped to the 3 Minecraft formats (M1 Mob Encounter, M2 3D Character Comedy, M3 Cyberpunk Action Parable) as planned in `PROJECT.md`.

---

## 4. Conclusion & Actionable Conversion Blueprint

Below are the exact, ready-to-implement replacements and specifications for `SKILL.md`, `agents/openai.yaml`, `package.json`, and the legacy term elimination catalog.

### 4.1 Executive Router Architecture for `SKILL.md`

#### Proposed Full Replacement for `skills/directing-stickman-videos/SKILL.md`:

```markdown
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

Structure every script and storyboard through the 5-stage high-completion narrative flow:
1. **Stage 1: Golden Hook (`0–3s`)**:
   - Immediate in media res crisis, auditory alert, or visual paradox.
   - Style M1: Creeper hiss `ssssss...`, arrow striking door, TNT click.
   - Style M2: Cat swatting at food plate, accidental cake drop, comic gasp.
   - Style M3: Visor alert, energy rifle charging hum, sudden ambush.
   - Never open with slow introductions or generic greetings.
2. **Stage 2: Disrupting Assumptions (`3–7s`)**:
   - The protagonist executes standard gameplay logic or a conventional response, which backfires unexpectedly.
   - Example: MLG water bucket places lava; dirt tower collapses; pet cat turns out to be a master thief.
3. **Stage 3: Escalating Chaos / Conflict (`7–10s`)**:
   - Compounding disaster: Mob reinforcements arrive, physical chase intensifies, high-cadence motion beats.
4. **Stage 4: Ultimate Truth / Slapstick Climax**:
   - The cognitive payoff, comedic explosion, or high-octane tactical resolution.
5. **Stage 5: Elevation & Interactive Discussion**:
   - A memorable narrative takeaway coupled with an irresistible debate question directly prompting viewer comments.
   - Example: *"Would you have survived that MLG clutch? Drop your best trick below!"*

## Dual Aspect Ratio Pacing Rules

- **Vertical 9:16 (Shorts / Reels)**:
  - Visual cut or camera refocus every **1.5 to 2.5 seconds**.
  - Internal 10s micro-beat partitioning: `[0–3s]` Hook/Setup, `[3–7s]` Motion Escalation, `[7–10s]` Climax/Transition.
  - Safe-Zone Discipline: Keep essential character faces clear of top 15% and bottom 20%.
  - Kinetic Subtitles: Placed in the upper-third (`y = 18%–30%`), directly above character heads, with bold font (`Lilita One` / `Montserrat Black`), white fill, 8–12px black stroke, and scale-bounce pop animation.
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
     1. `[ENVIRONMENT & BIOME]`
     2. `[CHARACTER RIG & VISUAL ANCHOR]`
     3. `[CAMERA CHOREOGRAPHY]`
     4. `[ACTION BLOCKING]` (`[0–3s]`, `[3–7s]`, `[7–10s]`)
     5. `[RENDER & LIGHTING]`
   - Enforce Anti-Artifact Negative Constraints: Strictly forbid raw hex/RGB color notation, 2D stick figures, smooth non-voxel humanoid meshes, and baked-in text/subtitles.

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
- **Kinetic Subtitle Spec**: Subtitles are not baked into AI video frames; they are defined in Phase A as post-production overlays (Lilita One / Montserrat Black, pure white `#FFFFFF` fill with 8–12px solid black outline `#000000`, active word pop-in scale bounce).
- **Minecraft Sound FX**: Synchronize native Minecraft sound effects (creeper fuse hiss, cat purr/chirp, piston thud, block break, explosion).

## Revision Rules

Recompose rather than rename:
- Changing aspect ratio, duration, or style requires a fresh storyboard and explicit re-approval.
- Global changes invalidate prior Phase A approval.
```

---

### 4.2 Metadata Updates for `openai.yaml`

#### Target File: `skills/directing-stickman-videos/agents/openai.yaml`
```yaml
interface:
  display_name: "3D Minecraft Video Director"
  short_description: "Direct 3D Minecraft animated clips, storyboards, and production prompts across Classic Voxel, Expressive Comedy, and Cyberpunk Action styles"
  default_prompt: "Use $directing-minecraft-videos to help me get started with clear outputs, style selection (Style M1 Classic Voxel, Style M2 Expressive Comedy, Style M3 Cyberpunk Action), workflow and prompt generation; reuse my requirements and explain any missing items and concrete next steps."
```

---

### 4.3 Metadata Updates for `package.json`

#### Target File: `skills/directing-stickman-videos/package.json`
```json
{
  "name": "directing-minecraft-videos-runtime",
  "version": "2.0.0",
  "private": true,
  "type": "module",
  "description": "3D Minecraft Video Director runtime, validation suite, and prompt generation engine",
  "engines": {"node": ">=20"},
  "dependencies": {"@napi-rs/canvas": "0.1.100", "sharp": "0.35.5"},
  "scripts": {"test": "node --test tests/*.test.mjs", "doctor": "node scripts/autopilot.mjs doctor"}
}
```

---

### 4.4 Catalog of Legacy Stickman Terminology to Eliminate

| # | Banned Term / Pattern | Current Location in `SKILL.md` / Metadata | Why It Must Be Removed | Replacement Minecraft Concept |
|---|----------------------|-------------------------------------------|-------------------------|-------------------------------|
| 1 | `directing-stickman-videos` | `SKILL.md`: line 2<br>`package.json`: lines 2, 6<br>`openai.yaml`: line 4 | Legacy repository name; triggers banned keyword regex | `directing-minecraft-videos` / `directing-minecraft-videos-runtime` |
| 2 | `stickman` / `stickman videos` / `stickman clips` | `SKILL.md`: line 3<br>`openai.yaml`: lines 2, 3 | Fundamental theme violation | `3D Minecraft Video Director` / `3D Minecraft animated videos` |
| 3 | `Directing Stickman Videos` | `SKILL.md`: line 6 | Legacy title | `Directing 3D Minecraft Videos` |
| 4 | `Style 1 (Classic Minimalist)` | `SKILL.md`: line 47 | 2D monochrome line-art preset | `Style M1 (Classic Voxel Adventure)` |
| 5 | `Style 2 (Modern Beanie Zeke)` / `Zeke` | `SKILL.md`: lines 48, 88, 89, 90 | Legacy stickman character | `Style M2 (Expressive Character Comedy)` (JJ / Maizen / Leo) |
| 6 | `Style 2A (Modern Studio Tech)` / `Style 2B (Cinematic Story)` | `SKILL.md`: lines 49, 50, 92, 93 | 2D stickman studio / cinematic variants | Subsumed into Style M2 domestic interiors or Style M3 urban environments |
| 7 | `Style 3 (Prehistoric Hand-Drawn / Dark Comedy)` | `SKILL.md`: line 51 | Hand-drawn caveman stick figures | High-energy comedic mob encounters (Creeper / Steve slapstick) |
| 8 | `Style 4 (Cozy Storytelling / 治愈故事风)` | `SKILL.md`: line 52 | 2D cartoon stick figures | 3D narrative shorts with companion pets (Cat / Maizen domestic comedy) |
| 9 | `Style 5 (Historical Cartoon / 历史卡通风)` | `SKILL.md`: line 53 | Cel-shaded historical stickmen | Style M3 Cyberpunk Action Parables (BatPunkGirl / Batworld) |
| 10 | `Amber Noir` / `A6` | `SKILL.md`: line 13 | Noir stickman with orange hoodie | Replaced by Style M3 Cyberpunk Action Parable |
| 11 | `hollow circular head` / `hollow head` | `SKILL.md`: line 86 | Stick figure anatomical rule | 3D cubic voxel head (8×8×8 canonical scale, extruded hair geometry) |
| 12 | `single-line body` / `black stick limbs` / `dark stick limbs` / `thin black exposed limbs` | `SKILL.md`: lines 51, 52, 53, 86, 89 | 2D wireframe limbs | Voxel cubic limbs (4×12×4 pixels), bendable subdivision joints (M2/M3) or rigid pivots (M1) |
| 13 | `mitten-shaped palms` / `integrated thumb lobe` | `SKILL.md`: line 53 | Style 5 stickman hands | Minecraft fingerless block mittens with 2-handed IK weapon mounts |
| 14 | `flat, digitally pure-white canvas` / `pitch-black flat canvas` | `SKILL.md`: lines 47, 87 | 2D minimalist background | Minecraft 3D voxel biomes: Overworld Plains, cozy interior, urban brick alley |
| 15 | `three saturated accent colors` | `SKILL.md`: line 87 | Stick figure graphic limitation | Rich natural voxel palette (grass block `#5B8731`, oak logs `#A07844`, cobblestone `#6B6B6B`, red brick, quartz) |

---

## 5. Verification Method

To independently verify the recommendations in this handoff report:

1. **Verify Current File Contents**:
   - Run: `Get-Content skills\directing-stickman-videos\SKILL.md -Head 20` to confirm current legacy lines.
   - Run: `Get-Content skills\directing-stickman-videos\agents\openai.yaml` to confirm current legacy display name.
   - Run: `Get-Content skills\directing-stickman-videos\package.json` to confirm legacy package name.
2. **Execute Legacy Regex Scan**:
   - Run:
     ```powershell
     Select-String -Path "skills\directing-stickman-videos\SKILL.md", "skills\directing-stickman-videos\agents\openai.yaml", "skills\directing-stickman-videos\package.json" -Pattern "stickman|stick figure|hollow|Zeke|Beanie"
     ```
   - Confirm that the matches correspond exactly to the table in Section 4.4.
3. **Validate Proposed Replacements Against Requirements**:
   - Ensure `SKILL.md` implements the Executive Router routing across `Style M1`, `Style M2`, and `Style M3`.
   - Ensure the 5-Stage Heartbeat Engine (0–3s, 3–7s, 7–10s, Climax, Elevation) is codified.
   - Ensure Dual Aspect Ratio Pacing (9:16 vertical vs 16:9 widescreen) includes cut frequency and safe-zone rules.
   - Ensure `openai.yaml` and `package.json` are upgraded without breaking runtime compatibility.
   - Confirm zero occurrences of stickman terms in the proposed replacements.

# Getting Started with 3D Minecraft Video Director

Welcome to **3D Minecraft Video Director**. This director skill transforms topics, storytelling outlines, articles, or gameplay premises into production-ready 3D Minecraft cinematic storyboards and standalone generation prompts. It is designed specifically for creating high-retention YouTube Shorts, TikToks, and cinematic widescreen videos powered by modern AI video diffusion engines (Gemini Omni Flash, Sora, Runway Gen-3, Kling, and Hailuo).

---

## 1. Visual Style Selection Matrix

The director operates across three core production visual styles. Before starting a project, select the style that best fits your narrative genre:

| Style Code & Name | Aesthetic DNA & Rigging | Best For | Camera Choreography Focus |
|---|---|---|---|
| **Style M1 · Classic Voxel Adventure**<br>(经典方块冒险) | Canonical Minecraft aesthetics. Strict 1-meter voxel grid, authentic 16×16 nearest-neighbor pixel noise textures, rigid hinge limb rotation at shoulders and hips. Steve, Alex, Creeper, Villagers, Taiga/Plains biomes, high-key midday sun, warm torchlight. | Survival lore, base defense, mob confrontations, classic gameplay slapstick, vanilla traps. | **Over-The-Shoulder (OTS) Standoff**: Elevated eye+0.5m behind character triad, looking down 20°–25° toward rival mob. |
| **Style M2 · Expressive Character Comedy**<br>(表情动画喜剧 — Maizen / Aphmau) | High-retention character comedy. Advanced deforming rigs with smooth bendable elbow and knee joints (dual-quaternion skinning, no block tearing). 3D extruded hair geometry (0.5–1.0 voxels), articulated 3D eyebrows, recessed 3D mouth cavity supporting phonemes (`AA`, `EE`, `OO`, `CRINGE`). Domestic interiors, companion tuxedo cat, warm ray-traced lighting. | Viral shorts, domestic comedy, pet mischief, cake/food heists, companion banter, relatable gaming dilemmas. | **Expressive Comedy Medium**: 50mm portrait lens, waist-to-head framing, shallow DoF.<br>**Rapid Punch-In**: 4-frame instant crash zoom to 85mm extreme close-up on shock reaction. |
| **Style M3 · Cyberpunk Action Parable**<br>(赛博动作传奇 — Batworld / BatPunkGirl) | High-octane sci-fi action and superhero parables. Custom anime-cyberpunk 3D skins (BatPunkGirl: split blonde/magenta hair, star clip, glowing cyan emissive eyes, black biker blazer over flannel waist-wrap). Custom 3D voxel energy sniper rifle, urban red brick alleyways, neon redstone conduits, dark volumetric rain. | Action parables, tactical base infiltration, sci-fi redstone heists, vigilante showdowns, futuristic lore. | **Dramatic Dutch Hero Shot**: 24mm wide angle, hip height, 25°–35° upward tilt, 5°–10° Dutch roll creating dynamic diagonal axis. |

---

## 2. Character Casting & DNA Rigging Workflow

Maintaining character consistency across multi-shot AI video generation requires precise character casting in Phase A and frozen prompt anchors in Phase B:

### Canonical Minecraft Characters & Mobs
- **Steve**: Vanilla 4-pixel arm box rig (8×8×8 head, 8×12×4 torso, 4×12×4 limbs). Vibrant cyan short-sleeve tunic, dark indigo denim jeans, charcoal boots. Articulation uses classic rigid hinge pivots.
- **Alex**: Slim 3-pixel arm box rig. Green tunic, brown trousers, orange hair.
- **Creeper**: Mottled lime-green camouflage voxel skin, four stubby feet, recessed black facial cavity, pneumatic expansion deformation before detonation.
- **Domestic Tuxedo Cat**: Sleek black coat with white muzzle, bib, and paws. Vivid emerald pixel eyes, pink nose block. Dynamic articulated limbs capable of pouncing, crouching, and paw-swatting.

### Custom 3D Extruded Characters (e.g. BatPunkGirl, JJ)
1. **Base Cubic Proportions**: Define standard voxel dimensions (Head: 8×8×8, Torso: 8×12×4, Limbs: 4×12×4).
2. **3D Extruded Secondary Geometry**: Explicitly specify layers that extend **0.5 to 1.0 voxels** beyond the base skin mesh:
   - *Hair*: Volumetric 3D bangs, side-swept locks, dual ponytails, hair clips (yellow 3D star clip).
   - *Clothing Details*: Hoodie hems, jacket collars, blazer lapels, cuff bands, tied-flannel waist wraps.
3. **Joint Articulation Model**:
   - Declare whether joints are *Rigid Classic Hinge* (Style M1) or *Smooth Bendable Dual-Quaternion* (Styles M2 & M3).
4. **Emissive Illumination Channels**:
   - For sci-fi or mystical elements, specify emissive glow (e.g. glowing cyan irises, glowing plasma rifle core, pulsing sculk veins).

### Using Character Reference Images
When using Image-to-Video diffusion workflows (e.g. Runway Gen-3 Image-to-Video, Kling Image-to-Video):
- Generate or attach a 3-view character turnaround (front, 45° three-quarter, back profile) rendered on a neutral gray background.
- Keep the character's clothing silhouette, hair extrusions, and color scheme locked across all reference keyframes.

---

## 3. End-to-End Directing Workflow (Phase A to Phase B)

Directing 3D Minecraft videos follows a structured, two-phase production protocol:

```
[User Input Premise] ──► [Step 1: Setup Gate] ──► [Step 2: Phase A Storyboard Proposal]
                                                                │
                                                                ▼
                                                 [Step 3: User Confirmation Gate]
                                                                │
                                                         (User Approves)
                                                                ▼
[Step 5: Post-Production & Video Assembly] ◄── [Step 4: Phase B 5-Tier Standalone Prompts]
```

### Step 1: Setup Gate
The user provides or confirms four essential parameters:
1. **Source Material / Premise**: Topic, story outline, or conflict idea.
2. **Aspect Ratio**: `9:16` (Vertical Mobile Shorts/TikTok) or `16:9` (Cinematic Widescreen).
3. **Target Duration**: In multiples of 10 seconds (`30s` / 3 clips, `60s` / 6 clips).
4. **Visual Style**: `Style M1`, `Style M2`, or `Style M3`.

### Step 2: Phase A Storyboard Proposal
The Director generates a comprehensive pre-production package:
- Production Header (Title, Premise, Aspect Ratio, Duration, Style, Frozen Voice Profile from `references/voice-continuity.md`, Biome/Palette, BGM Arc).
- 5-Stage Heartbeat Narrative Outline (Golden Hook → Disrupting Assumptions → Escalating Chaos → Slapstick Climax → Elevation & Debate Outro).
- 9-Column Production Storyboard Table detailing shot IDs, environment, character blocking, camera choreography, timed action beats (`[0–3s]`, `[3–7s]`, `[7–10s]`), spoken dialogue (18–25 words per clip), kinetic subtitle specs, and native SFX.
- Continuity bridges (Spatial Anchor, Motion Vector, Audio Vector).

### Step 3: Explicit User Confirmation Gate
The Director halts execution with an explicit pause. The user reviews the storyboard, timing, dialogue, and camera angles. No video prompts are written until the user replies with approval.

### Step 4: Phase B 5-Tier Production Prompts
Upon user approval, the Director delivers N standalone, production-ready prompts (where N = duration / 10). Each prompt strictly contains:
- `[ENVIRONMENT & BIOME]`
- `[CHARACTER RIG & VISUAL ANCHOR]`
- `[CAMERA CHOREOGRAPHY]` (Dutch Hero, OTS Standoff, Expressive Medium, Rapid Punch-In, Isometric Tactical)
- `[ACTION BLOCKING]` partitioned into `[0–3s]`, `[3–7s]`, and `[7–10s]`
- `[RENDER & LIGHTING]` (Blender Cycles / Complementary Shaders aesthetic, natural color words only, zero hex codes)
- `Audio voiceover only, strictly no speech bubbles, no dialogue boxes` declaration with exact spoken line and frozen voice profile.
- Standardized Anti-Artifact Negative Constraints block.

### Step 5: Post-Production & Video Assembly
The user generates the video clips using their preferred video diffusion platform, then completes final assembly:
- Edit cut pacing: Fast visual cuts every **1.5 to 3.0 seconds** for 9:16 vertical shorts.
- Apply kinetic word-pop subtitles in CapCut, Premiere, or After Effects using `Lilita One` or `Montserrat Black` in the upper-third safe-zone (`y = 18%–30%`).
- Mix native Minecraft SFX (Creeper hiss, cat chirp, door creak) and continuous BGM score per the audio continuity guide.

---

## 4. Copyable Creative Request Templates

Use these copyable templates to launch a 3D Minecraft video directing session:

### English Project Initiation Template
```text
I want to direct a 3D Minecraft video. Here are my project parameters:
- Premise: Steve builds a secret underground diamond vault, but a Creeper sneaks inside right as he activates the redstone iron door.
- Visual Style: Style M1 (Classic Voxel Adventure)
- Aspect Ratio: 9:16 (YouTube Shorts / TikTok)
- Duration: 30 seconds (3 clips)

Please provide the Phase A Storyboard Proposal following the 5-Stage Heartbeat Engine. Stop for my confirmation before writing Phase B model prompts.
```

### Chinese Project Initiation Template (中文启动模版)
```text
我想制作一条 3D 我的世界动画短片，以下是我的项目参数：
- 故事设定：JJ 在温馨的方块木屋里刚烤好一个巧克力蛋糕，准备庆祝，结果家里的黑白西装猫趁他不注意把蛋糕踢飞，引发厨房大灾难。
- 视觉风格：Style M2 · 表情动画喜剧 (Maizen / Aphmau 风格)
- 画幅比例：9:16 竖屏 (YouTube Shorts / 抖音短视频)
- 视频时长：30 秒 (3 个 10 秒片段)

请按照 5 段心跳叙事引擎为我输出 Phase A 分镜剧本提案与动感字幕规划，并在我确认前暂停，不要直接生成 Phase B 提示词。
```

### Sci-Fi Action Parable Template (Style M3)
```text
I want to direct a 3D Minecraft sci-fi action parable:
- Premise: BatPunkGirl infiltrates a corporate cyber-voxel metropolis to recover a stolen nether-star core, engaging hostile redstone sentry droids on neon-lit fire escapes.
- Visual Style: Style M3 (Cyberpunk Action Parable)
- Aspect Ratio: 9:16 (Shorts)
- Duration: 60 seconds (6 clips)

Please build the Phase A Director's Storyboard Proposal with Dutch Hero camera choreography, weapon specs, and kinetic subtitle timing.
```

---

## 5. Stage Progress Reporting & Publishing Handoff

To maintain transparent production momentum across iterations, use the standardized 3-line status format:

```text
- 已完成 (Completed): Phase A Storyboard Proposal for 30s Style M1 video assembled with 5-stage heartbeat and 9-column table.
- 还缺什么 (Pending): User review and explicit approval of Phase A storyboard.
- 下一步 (Next Step): Generate 3 standalone 5-Tier Phase B production prompts upon user approval.
```

Following Phase B prompt delivery, consult `references/thumbnail-publishing-kit.md` to produce high-CTR thumbnail composition prompts, mobile safe-zone checks, Lilita One typographic overlays, and 5 SEO title variants.

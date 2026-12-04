<div align="center">

[**🇺🇸 EN**](README.en.md) · [🇨🇳 简中](README.zh-CN.md) · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · [🇮🇩 ID](README.id.md)

# 🎬 3D Minecraft Video Director

**Turn any story, article, or gameplay premise into viral 3D Minecraft animated shorts and cinematic videos.**

[![GitHub Stars](https://img.shields.io/github/stars/kaomei/minecraft-video-director?style=flat-square)](https://github.com/kaomei/minecraft-video-director/stargazers)
![MIT License](https://img.shields.io/badge/License-MIT-16a34a?style=flat-square)

Start with a topic, an article, or a script. Automatically orchestrate 3D voxel worlds, character rigs, camera choreography, spoken dialogue, native sound effects, and kinetic subtitles into production-ready prompts.

**⚡ 100% Free & Open-Source. No expensive 3D animation suites, no manual keyframing, and ready in minutes.**

Optimized for **YouTube Shorts (9:16 vertical)**, **TikTok**, **Instagram Reels**, and **Cinematic Widescreen (16:9)** across modern AI video diffusion models (Gemini Omni Flash, Sora, Runway Gen-3, Kling, Hailuo, and Veo).

</div>

---

<table width="100%">
<tr>
<td width="33%" align="center">
<strong>Style M1 · Classic Voxel Adventure</strong><br>
<em>Canonical Steve & Creeper / Rustic Overworld Cabin / OTS Standoff / High-Key Sun</em>
</td>
<td width="33%" align="center">
<strong>Style M2 · Expressive Character Comedy</strong><br>
<em>JJ & Tuxedo Cat / Bendable Limbs / 3D Extruded Hair / Rapid Punch-In / Kinetic Pop Captions</em>
</td>
<td width="33%" align="center">
<strong>Style M3 · Cyberpunk Action Parable</strong><br>
<em>BatPunkGirl / Glowing Cyan Irises / Energy Sniper Rifle / Dutch Hero Shot / Neon Rain</em>
</td>
</tr>
</table>

<div align="center">

[Quickstart](#quickstart--installation) · [3D Visual Style Matrix](#3d-visual-style-matrix) · [Directorial Architecture](#directorial-architecture--core-capabilities) · [Two-Phase Workflow Contract](#two-phase-directing-workflow-contract) · [Thumbnail & Publishing Kit](#high-ctr-3d-minecraft-thumbnail--publishing-kit) · [FAQ](#frequently-asked-questions-faq)

</div>

---

## 🌟 Overview: What is 3D Minecraft Video Director?

The **3D Minecraft Video Director** is an autonomous AI directing skill designed for content creators, animators, and faceless YouTube channels. Instead of struggling with manual 3D keyframing in Blender, rigging geometry, or writing vague AI video prompts that warp and mutate, this director acts as your virtual film crew.

It takes any source concept—whether an intense Minecraft survival dilemma, a comedic pet heist, or a high-stakes sci-fi redstone thriller—and transforms it through a rigorous **Two-Phase Directing Workflow Contract**:
1. **Phase A (Director's Storyboard Proposal)**: Formulates the narrative arc using the 5-Stage High-Completion Heartbeat Engine, locks character DNA, establishes voiceover continuity, and choreographs camera angles in a 9-column shot table.
2. **Explicit User Approval Gate**: Execution strictly pauses until you review and confirm the proposal.
3. **Phase B (Standalone 5-Tier Production Prompts)**: Assembles standalone, generation-ready prompts formatted for top-tier video diffusion models (Gemini Omni Flash, Runway Gen-3, Sora, Kling, Hailuo), complete with micro-beat action timings (`[0–3s]`, `[3–7s]`, `[7–10s]`), spoken dialogue audio locks, and anti-artifact negative constraints.

---

<a id="3d-visual-style-matrix"></a>
## 🎨 3D Visual Style Matrix

The director routes all video generation across three distinct, production-validated 3D Minecraft visual styles:

| Dimension | Style M1 · Classic Voxel Adventure | Style M2 · Expressive Character Comedy | Style M3 · Cyberpunk Action Parable |
|---|---|---|---|
| **Narrative Tone** | Nostalgic survival parables, mob standoffs, resource clutches, base defense. | Slapstick humor, relatable gamer dilemmas, pet mischief, cake heists (Maizen / Aphmau aesthetic). | High-octane sci-fi, vigilante showdowns, tactical infiltration, redstone conspiracies. |
| **Hero Characters** | Canonical Steve (cyan tunic, denim jeans) & Creeper mob (lime-green mottled pixel skin). | JJ / stylized boy (teal/magenta striped sweater) & domestic tuxedo cat companion. | BatPunkGirl (split-dye blonde/magenta hair, black blazer, red flannel waist-wrap). |
| **Character Rigging** | Rigid 90° box-hinge pivots at shoulders/hips. Authentic cubic 8×8×8 voxel geometry. | Smooth bendable deforming joints (dual-quaternion skinning, no block tearing). 3D extruded hair (0.5–1.0 voxels). | Articulated tactical rig, 3D star clip, glowing cyan emissive irises, 3D energy sniper rifle. |
| **Voxel World** | Strict 1-meter integer grid, stripped oak logs, mossy cobblestone, Plains/Taiga biome. | Cozy domestic interior, pastel wallpapers, polished oak flooring, toy props, cake blocks. | Cyberpunk city alley, weathered red brick, quartz pavers, iron ladders, volumetric rain mist. |
| **Lighting & Shaders** | Complementary Shaders aesthetic, high-key midday sun or warm torchlight with ray-traced shadows. | Soft studio ambient occlusion, warm directional key light, gentle rim light, subtle depth of field. | High-contrast neon noir, cyan & lime-green emissive blooms, dramatic rim lighting, wet reflective street voxels. |
| **Primary Camera** | Over-The-Shoulder (OTS) Standoff (35mm lens, 20°–25° downward tilt). | Expressive Comedy Medium (50mm lens) + Rapid Punch-In Impact Zoom (4-frame snap zoom to 85mm). | Dramatic Low-Angle Dutch Hero Shot (24mm wide angle, 25°–35° upward tilt, 5°–10° Dutch roll). |

---

<a id="directorial-architecture--core-capabilities"></a>
## 📐 Directorial Architecture & Core Capabilities

### 1. The 5-Stage High-Completion Heartbeat Engine
Short-form platforms demand immediate engagement and rising stakes. The director enforces a 5-stage psychological progression designed to maintain viewer retention above 60%:

```
[Stage 1: Golden Hook (0–3s)] ──► [Stage 2: Disrupting Assumptions (3–10s)] ──► [Stage 3: Escalating Chaos (10–20s)]
                                                                                               │
[Stage 5: Elevation & Debate Outro (25–30s)] ◄── [Stage 4: Slapstick / Tactical Climax (20–25s)] ◄┘
```

- **Stage 1 · Golden Hook (0–3s)**: Immediate *in media res* crisis or auditory trigger (e.g. Creeper fuse hiss `ssssss...`, cat batting a potion off a shelf, charging plasma rifle hum). Zero static intros.
- **Stage 2 · Disrupting Assumptions**: Standard Minecraft survival logic fails unexpectedly (e.g. MLG water bucket dispenses lava, escape tower collides with ceiling).
- **Stage 3 · Escalating Chaos / Conflict**: External pressures multiply; mob reinforcements arrive or redstone chain reactions collapse terrain.
- **Stage 4 · Ultimate Truth / Slapstick Climax**: Peak narrative explosion or tactical triumph delivering maximum sensory release.
- **Stage 5 · Elevation & Interactive Discussion Outro**: Philosophical takeaway or humorous paradox paired with an irresistible viewer question to drive comment section debates.

### 2. The 5 Mandatory Cinematic Camera Choreographies
1. **Dramatic Dutch Hero Shot**: 24mm wide angle, camera placed at knee/hip height, tilting upward 25°–35° with an 5°–10° Dutch roll. Accentuates heroic defiance and tactical superiority.
2. **Over-The-Shoulder (OTS) Standoff**: 35mm lens placed 0.5m behind character triad, looking past shoulder at an approaching antagonist (Creeper, rival player).
3. **Expressive Comedy Medium**: 50mm portrait lens, waist-up framing, centered character with shallow depth of field, capturing exaggerated facial visemes.
4. **Rapid Punch-In Impact Zoom**: Instant 4-frame crash zoom from medium shot into an 85mm extreme close-up, punctuated by audio impact for comedic failure or shock.
5. **Isometric Tactical Bird's-Eye**: 45° elevated wide angle with telephoto compression, revealing environmental geometry, mob pathfinding, or redstone traps.

### 3. Voxel Geometry & Character Rigging Rules
- **Integer Voxel Alignment**: All structures conform to the 1-meter cubic block grid. No smooth organic curves, spherical terrain, or non-voxel assets.
- **Nearest-Neighbor Texture Fidelity**: Textures maintain crisp 16×16 or 32×32 pixel art fidelity; zero blurry bilinear filtering or photorealistic skin scans.
- **3D Extruded Layers**: Secondary character geometry (hair bangs, hoodie hems, jacket lapels, backpacks) extruded 0.5 to 1.0 voxels above the base skin mesh.
- **Facial Rigging & Visemes**: 3D rectangular eyebrows articulate shock, anger, or confusion. Recessed 3D mouth cavity articulates distinct phonemes (`REST`, `AA`, `EE`, `OO`, `MM`, `CRINGE`).
- **Emissive Lighting**: Character irises, energy weapons, and redstone dust emit true bloom light into surrounding voxels.

### 4. Dual Aspect Ratio Pacing & Kinetic Subtitles
- **Vertical 9:16 (YouTube Shorts / TikTok / Reels)**:
  - Visual cut cadence: 1.5 to 2.5 seconds per camera angle adjustment.
  - Micro-beat partitioning within prompts: `[0–3s]`, `[3–7s]`, `[7–10s]`.
  - Subtitle Safe Zone: Placed in the upper-third (`y = 18%–30%`) to avoid bottom UI elements (channel name, sound marquee, caption container).
  - Typography: **Lilita One** or **Montserrat Black** ultra-bold, bright white or lemon yellow with 8–12px solid black outline and scale-bounce pop animation.
- **Widescreen 16:9 (Cinematic YouTube / Landscape)**:
  - Pacing: 3.0 to 5.0 seconds per shot, allowing panoramic voxel vistas to breathe.
  - Subtitle Safe Zone: Standard lower-third (`y = 80%–88%`).

### 5. Audio Continuity & Native Minecraft Sound Effects
- Spoken voiceover is budgeted strictly to **18–25 words per 10-second clip** with 0.4s front and rear buffer padding.
- Explicit voice actor profiles (timbre, age, accent, cadence) frozen across the entire video.
- All visual prompts declare: `Audio voiceover only, strictly no speech bubbles, no dialogue boxes`.
- Native Minecraft SFX integrated at specific frame timestamps (Creeper fuse hiss, cat chirp/purr, wooden door creak, piston thud, TNT blast).

---

<a id="two-phase-directing-workflow-contract"></a>
## 🎬 Two-Phase Directing Workflow Contract

```
[User Input Premise] ──► [Setup Gate] ──► [Phase A: Storyboard Proposal]
                                                     │
                                                     ▼
                                      [Explicit User Approval Gate]
                                                     │ (Confirmed)
                                                     ▼
                                  [Phase B: Standalone 5-Tier Prompts] ──► [Publishing Kit]
```

### Setup Gate
Confirms 4 essential project parameters before directing begins:
1. **Source Premise**: The topic, gaming parable, or narrative conflict.
2. **Aspect Ratio**: `9:16` (Vertical Shorts) or `16:9` (Cinematic Widescreen).
3. **Target Duration**: Multiples of 10 seconds (`30s` = 3 clips, `60s` = 6 clips).
4. **Visual Style**: `Style M1`, `Style M2`, or `Style M3`.

### Phase A: Director's Storyboard Proposal
Delivers a comprehensive proposal containing:
- **Production Header**: Working title, premise, aspect ratio, duration, visual style, character roster, frozen voice profile, lighting & BGM arc.
- **5-Stage Heartbeat Narrative Outline**: The macro narrative progression.
- **9-Column Shot-by-Shot Table**: Shot ID, Timestamp, Stage, Voxel Staging, Character Blocking, Camera Choreography, Spoken Voiceover (18–25w), Kinetic Subtitles, SFX/BGM.
- **Continuity Bridges**: Spatial anchor, motion vector, and audio vector between clips.

### Explicit User Approval Gate
**Execution strictly halts.** The director will never generate production prompts until the user explicitly confirms the proposal.

### Phase B: Standalone 5-Tier Production Prompts
Outputs N standalone, self-contained prompts matching the 5-Tier Schema:
- `[ENVIRONMENT & BIOME]`: Voxel blocks, lighting, atmosphere.
- `[CHARACTER RIG & VISUAL ANCHOR]`: 3D voxel anatomy, clothing, accessories, facial visemes.
- `[CAMERA CHOREOGRAPHY]`: Lens focal length, camera position, tilt/pan/dolly motion.
- `[ACTION BLOCKING]`: Divided into `[0–3s]`, `[3–7s]`, and `[7–10s]` micro-beats.
- `[RENDER & LIGHTING]`: Shaders, bounce lighting, natural language colors (zero hex codes).
- `[AUDIO & VOICEOVER]`: Exact spoken dialogue with audio declaration.
- `[NEGATIVE CONSTRAINTS]`: Standardized anti-artifact negative prompt block.

---

<a id="quickstart--installation"></a>
## 🚀 Quickstart & Installation

### Step 1: Install the Skill
Provide this instruction to your AI coding assistant (Codex, Claude Code, Cursor, Antigravity):

```text
Install this Skill for me:
https://github.com/kaomei/minecraft-video-director

Once installed, read the installed SKILL.md right away.
Explain the 3D Minecraft visual styles (M1, M2, M3), the two-phase directing workflow,
and the 5-Stage Heartbeat Engine in plain language with examples I can copy.
Ask me for my topic, aspect ratio, duration, and target visual style to begin.
```

### Step 2: Launch a Production Brief

#### For Classic Survival Adventures (Style M1):
```text
Direct a 3D Minecraft short using Style M1 · Classic Voxel Adventure.
- Topic: A veteran player tries to build a dirt hut before nightfall, but an unexpected Creeper standoff turns into a high-stakes survival puzzle.
- Aspect Ratio: 9:16 (YouTube Shorts)
- Duration: 30 seconds (3 clips)
Please provide the Phase A Director's Storyboard Proposal first and wait for my approval.
```

#### For Expressive Comedic Shorts (Style M2):
```text
Direct a 3D Minecraft comedic short using Style M2 · Expressive Character Comedy.
- Topic: JJ bakes a flawless birthday cake, but his mischievous tuxedo cat discovers redstone pressure plates.
- Aspect Ratio: 9:16 (YouTube Shorts / TikTok)
- Duration: 30 seconds (3 clips)
Include upper-third kinetic pop subtitles and rapid punch-in camera zooms.
Please output Phase A and wait for my approval.
```

#### For Cyberpunk Action Parables (Style M3):
```text
Direct a 3D Minecraft cinematic short using Style M3 · Cyberpunk Action Parable.
- Topic: BatPunkGirl infiltrates a rogue redstone syndicate's brick alley fortress to retrieve a glowing energy cell.
- Aspect Ratio: 16:9 (Cinematic Widescreen)
- Duration: 30 seconds (3 clips)
Feature the Dramatic Dutch Hero shot, glowing cyan emissive irises, and neon rain reflections.
Provide Phase A first.
```

---

<a id="high-ctr-3d-minecraft-thumbnail--publishing-kit"></a>
## 🖼️ High-CTR 3D Minecraft Thumbnail & Publishing Kit

Following Phase B prompt delivery, the director offers a complete publishing metadata package:

1. **3D Thumbnail Generation Prompt**: A standalone prompt configured for diffusion models, featuring high-contrast tension, 3D facial visemes, volumetric rim lighting, and bold typography.
2. **5 High-CTR Title Variants**: Engineered around proven viral archetypes:
   - *The Impossible Clutch*: "I Survived 100 Creepers With ONLY a Wooden Shovel!"
   - *The Fatal Mistake*: "Rule #1 of the Nether: NEVER Look Here..."
   - *The Forbidden Craft*: "Minecraft Banned This Recipe For a Reason..."
   - *The Comedic Betrayal*: "My Cat Just Committed a High-Stakes Heist!"
   - *The High-Stakes Paradox*: "What Happens If You Trap 1,000 Creepers?"
3. **Description & SEO Tag Bank**: Video hook, timestamped chapters matching the 5 stages, 15–20 keyword tags, and platform hashtags.
4. **Pinned Comment Discussion Hook**: An irresistible debate prompt designed to trigger algorithmic engagement in the comments.
5. **Pre-Publish Quality Checklist**: Audits mobile safe zones, 100px thumbnail readability, character voxel fidelity, dialogue continuity, and copyright checks.

---

## 📚 Skill Reference Architecture Guide

All directorial logic is modularized inside the `references/` directory:

| Reference Guide | Core Purpose & Technical Scope |
|---|---|
| `SKILL.md` | Primary entry point, setup gates, two-phase contract, and heartbeat engine definitions. |
| `style-catalog.md` | Authoritative specifications for Styles M1, M2, and M3; character DNA anchors; tested prompt blueprints. |
| `getting-started.md` | Step-by-step onboarding guide, workflow examples, and copyable prompt templates. |
| `omni-flash-prompt-contract.md` | 5-tier schema rules, negative constraint blocks, and video diffusion compatibility guide. |
| `storyboard-template.md` | Shot-by-shot table layout, word count budgets, and continuity bridge specifications. |
| `voice-continuity.md` | Voice acting profiles, timbre locking, native Minecraft sound effect tables, and BGM arcs. |
| `thumbnail-publishing-kit.md` | Thumbnail composition rules, safe-zone diagrams, title formulas, and publishing metadata schemas. |
| `mode-execution-boundaries.md` | Operational boundaries, user confirmation enforcement, and anti-artifact rules. |

---

<a id="frequently-asked-questions-faq"></a>
## ❓ Frequently Asked Questions (FAQ)

### Q1: Is 3D Minecraft Video Director really 100% free and open-source?
**Yes.** The project is released under the permissive MIT License. There are no paywalls, hidden tiers, or monthly subscriptions. You only pay for your own direct API usage when rendering videos with commercial AI diffusion providers (such as Google Gemini, Runway, or OpenAI).

### Q2: How do I ensure character consistency across multiple AI video clips?
The director uses a **Character Rig DNA Lock**. Every 10-second prompt explicitly re-declares the character's exact voxel proportions (e.g. 8×8×8 head, 8×12×4 torso), clothing textures, 3D extruded geometry layers (0.5–1.0 voxels), and unique visual anchors. This prevents diffusion models from drifting or altering character appearance across consecutive shots.

### Q3: Which video diffusion models work best with these prompts?
The prompts are engineered to work natively with **Gemini Omni Flash, Sora, Runway Gen-3 Alpha, Kling, Luma Dream Machine, and Hailuo**. The 5-Tier architecture separates environment, character, camera, and action into distinct structural layers that modern text-to-video models parse with exceptional fidelity.

### Q4: Can I direct a video if I don't have a finished script?
**Absolutely.** You can provide a raw premise, an interesting Minecraft gameplay mechanic, or a simple one-sentence joke. The director's 5-Stage Heartbeat Engine will automatically expand your concept into a complete narrative arc with timed voiceover dialogue, camera choreography, and sound effects.

### Q5: How does this system guarantee high viewer retention on short-form platforms?
By eliminating slow introductions. Every script opens with the **Stage 1 Golden Hook (0–3s)**, immediately thrusting the viewer into high-stakes action or mystery. Visual cuts and camera updates occur every 1.5–2.5 seconds, while upper-third kinetic pop subtitles keep mobile viewers engaged even with sound muted.

### Q6: Can I monetize videos created with this workflow on YouTube and TikTok?
**Yes.** Videos directed with this skill feature original scripts, custom camera choreography, narrative pacing, and tailored voiceover acting. They comfortably exceed the originality requirements of the YouTube Partner Program (YPP) and TikTok Creator Rewards Program.

### Q7: Do I need Blender experience or an expensive computer?
**No.** All creative choreography is handled via structured AI prompting. You do not need 3D modeling skills, keyframing knowledge, or an expensive GPU. The prompts can be generated on any phone or laptop and rendered directly in cloud-based AI video generators.

---

## 🗺️ Roadmap & Ecosystem

- [x] **1,000 Stars**: Initial 3D Minecraft Video Director release with Styles M1, M2, and M3.
- [x] **3,000 Stars**: 5-Stage Heartbeat Engine and kinetic pop subtitle typography standard.
- [ ] **5,000 Stars**:
  - New Biome Expansion Packs: Nether Fortress, Deep Dark (Warden encounter), and End Dimension.
  - Automated one-click batch prompt generator for YouTube Shorts.
- [ ] **7,500 Stars**:
  - 1,000+ viral Minecraft narrative prompt templates repository.
  - 200+ royalty-free native Minecraft SFX and atmospheric ambient loops pack.
- [ ] **10,000 Stars**:
  - Official web-based 3D Minecraft Video Director visual interface with instant prompt previewing.

---

## 🤝 Contributing & Community

Contributions are warmly welcome! Whether you are designing new voxel biomes, tuning camera choreographies, or sharing tested prompt blueprints:
1. Fork the repository.
2. Create your feature branch (`git checkout -b feature/nether-biome-pack`).
3. Commit your changes (`git commit -m 'Add Nether Fortress cinematic style'`).
4. Push to the branch (`git push origin feature/nether-biome-pack`).
5. Open a Pull Request.

---

## 📄 License

Distributed under the **MIT License**. See `LICENSE` for more information.
Crafted with passion for 3D Minecraft creators and animators worldwide.

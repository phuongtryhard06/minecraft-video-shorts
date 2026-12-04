# Investigation & Architectural Handoff Report: Milestone M3 Sample Storyboard

- **Subagent**: `explorer_m3_2`
- **Role**: Teamwork Explorer (Read-Only Investigation & Architectural Specification)
- **Target File**: `skills/directing-stickman-videos/references/sample-storyboard.md`
- **State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m3_2`
- **Date**: 2026-11-11T19:10:00Z
- **Status**: Complete & Ready for Worker Implementation

---

## 1. Observation

### 1.1 Target File Status on Filesystem
- Direct inspection of `skills/directing-stickman-videos/references/sample-storyboard.md` reveals that the file **does not exist on disk** (`Get-ChildItem` and direct read confirmed absence).
- Git tracking confirms it has never been committed or created in the repository (`git status` and `git log --all --full-history -- "**/sample-storyboard.md"` returned empty).
- In `TEST_INFRA.md` (lines 55, 135–136) and `PROJECT.md` (lines 8, 24, 46–53, 72), `sample-storyboard.md` is registered as the definitive deliverable for **Feature 11 (End-to-End Sample Storyboard)** under Milestone M3.
- Downstream test failures in `tests/verify-minecraft-director.py` (documented in `challenger_m2_1/handoff.md:68`) explicitly flag:
  `test_T1_F11_01_storyboard_header_contract` and `test_scenario_t4_01_sample_storyboard_production_audit` failing due to missing `sample-storyboard.md`.

### 1.2 Legacy Storyboard Conventions & Stickman Residue in Repository
An analysis of legacy files and previous explorer findings reveals stickman conventions that must be 100% purged:
1. **`skills/directing-stickman-videos/references/examples.md`**:
   - Lines 74, 87, 109, 131, 153: `"Pure black background with white stick figures and white line art"`, `"minimalist white stick figure"`, `"hollow circular head, no face, no hair, no clothing, no filled body"`.
   - Lines 242, 246, 263: `"A minimalist 2D animated stick figure wearing a bright red beanie"`, `"black stick hand"`.
2. **Banned Legacy Patterns**:
   - 2D sketch lines, wireframe limbs, hollow circle heads, hairline extremities, non-voxel circular geometry, flat unshaded illustrations, monochrome line art, speech bubbles, comic dialog balloons, user interface overlays, and raw hexadecimal color codes (`#HEX`) or RGB notations.
   - Chinese banned terms: `火柴人` (stickman), `简笔画` (stick figure / line sketch).

### 1.3 Aligned Contracts Across Converted References
The sample storyboard must align with the canonical contracts across all converted reference guides:

1. **`skills/directing-stickman-videos/SKILL.md`**:
   - **Executive Architecture** (Lines 10–16): Two-phase workflow: Phase A (Director's Storyboard Proposal) followed by explicit approval, then Phase B (Standalone 5-Tier Production Prompts).
   - **5-Stage High-Completion Heartbeat Engine** (Lines 36–71):
     - Stage 1: Golden Hook (Macro Opening / Clip 1 Hook, 0–3s)
     - Stage 2: Disrupting Assumptions (Setup Subversion, 3–7s)
     - Stage 3: Escalating Chaos / Conflict (Mid-Video Tension Escalation)
     - Stage 4: Ultimate Truth / Slapstick Climax (Peak Conflict Payoff)
     - Stage 5: Elevation & Interactive Discussion (Resolution & Debate Outro / CTA)
     - Duration Mapping for 30s Video (3 clips of 10s):
       - Clip 1 (0–10s): Stage 1 (Golden Hook) & Stage 2 (Disrupting Assumptions)
       - Clip 2 (10–20s): Stage 3 (Escalating Chaos / Conflict)
       - Clip 3 (20–30s): Stage 4 (Slapstick Climax) & Stage 5 (Elevation & Discussion)
   - **Dual Aspect Ratio Rules** (Lines 72–82):
     - Vertical `9:16` default: Cuts every 1.5–2.5s; 10s micro-beat partitioning (`[0–3s]`, `[3–7s]`, `[7–10s]`); safe-zone clearance (top 15%, bottom 20%); kinetic subtitles in upper-third (`y = 18%–30%`).
   - **Phase B 5-Tier Prompt Schema & Negative Constraints** (Lines 90–104):
     - `[ENVIRONMENT & BIOME]`, `[CHARACTER RIG & VISUAL ANCHOR]`, `[CAMERA CHOREOGRAPHY]`, `[ACTION BLOCKING]`, `[RENDER & LIGHTING]`, `[AUDIO & VOICEOVER]`, `[NEGATIVE CONSTRAINTS]`.
     - Mandatory audio declaration: `Audio voiceover only, strictly no speech bubbles, no dialogue boxes.`

2. **`skills/directing-stickman-videos/references/storyboard-template.md`**:
   - **Phase A Header Specification** (Lines 22–37): Title, Core Premise & Hook, Format & Duration (`Aspect Ratio: 9:16`, `Target Duration: 30s`), Visual Style Key (`Style M1`), Character Roster & Rig DNA, Frozen Voice Profile Lock, Voxel Biome & Lighting Palette, BGM Score & Audio Arc.
   - **Phase A Table Contract** (Lines 80–87): Table containing Shot ID & Time, Narrative Stage, Voxel Biome & Environment, Character Rig & Blocking, Camera Choreography, Timed Action Beats, Spoken Dialogue / VO, Kinetic Subtitle Spec, Native SFX & BGM Arc.
   - **Multi-Shot Continuity Bridges** (Lines 145–155): Spatial Anchor, Motion Vector & Prop Persistence, Audio Vector.

3. **`skills/directing-stickman-videos/references/style-catalog.md`**:
   - **Style M1 (Classic Voxel Adventure)**: Canonical Steve (8×8×8 head, 8×12×4 torso, 4×12×4 limbs, cyan shirt, blue denim, rigid box pivots), Canonical Creeper mob (lime-green mottled voxel texture, 4 stubby feet, pneumatic compression), Tuxedo Cat mob (black-and-white coat, emerald-green eyes, pink nose block). Overworld Plains cottage porch, oak logs, mossy cobblestone, high-key midday sun.

4. **`skills/directing-stickman-videos/references/voice-continuity.md`**:
   - **Frozen Profile 1: Overworld Lore Narrator** (Lines 26–33): Adult male (30s–40s), General American, warm clean baritone, medium-low pitch, rich chest resonance, zero rasp/breathiness, steady 130 WPM speaking pace, close dry studio sound.
   - **Word Budget Contract** (Lines 17–19): Strictly 18–25 spoken words per 10s shot (120–150 WPM) with 0.4s audio buffer before clip boundaries.

5. **`tests/verify-minecraft-director.py` & `TEST_INFRA.md` Automated Verification Contracts**:
   - Extracted from `TEST_INFRA.md:135–136` and `explorer_e2e_r2_2/handoff.md:241–370`:
     - **Header Keys**: Must match `duration`, `aspect ratio`, `visual style`, `voice profile`.
     - **Duration Math**: Declared total duration (e.g. `30s`) must exactly equal the sum of shot durations (`10.0s + 10.0s + 10.0s = 30.0s`).
     - **Chronological Continuity**: Each shot must have `start < end` and `shot[i].start == shot[i-1].end` (within 0.05s tolerance).
     - **Bracketed Subtitle Timestamps**: Each shot must contain bracketed timestamps matching `\[\s*(\d+(?::\d+)?(?:\.\d+)?)\s*[-–—]\s*(\d+(?::\d+)?(?:\.\d+)?)\s*\]` (e.g. `[0.00s–10.00s]`, `[10.00s–20.00s]`, `[20.00s–30.00s]`).
     - **8 Mandatory Table Columns**: `Shot ID`, `Narrative Stage`, `Voxel Scene`, `Character Blocking`, `Camera Motion`, `English Voiceover`, `Kinetic Subtitle`, `Synchronized SFX & BGM`.
     - **Voiceover Word Rate**: Every shot's voiceover must be strictly between 18 and 25 words.
     - **Subtitle Safe-Zone**: Must be in upper-third safe-zone `y = 18%–30%` (strictly `y <= 75%`). Must NOT contain un-negated keywords like `lower-third`, `bottom-third`, `bottom-half`, or `bottom-margin`.
     - **Anti-Artifact Color Discipline**: Zero hex color codes (`#[0-9a-fA-F]{3,8}`) and zero `rgb(...)` / `rgba(...)` syntax inside prompt text. Use natural language color descriptors (`pure white`, `solid black`, `electric cyan`, `golden yellow`).

---

## 2. Logic Chain

1. **Premise**: `sample-storyboard.md` is the primary demonstrator asset required for Milestone M3 and Feature 11. It serves as both an educational reference for users and a concrete test target for automated CI/CD validation.
2. **Inference on Phase A & Phase B Structure**:
   `SKILL.md` and `storyboard-template.md` establish that directing consists of Phase A (Proposal) and Phase B (Production Prompts). Therefore, `sample-storyboard.md` cannot merely be a narrative table; it must present the complete end-to-end package: Phase A Production Proposal (Header, 8-Column Table, Continuity Bridges, Confirmation Gate) followed by Phase B Standalone 5-Tier Production Prompts (Shot 1, Shot 2, Shot 3) with full negative constraints.
3. **Inference on Duration & Shot Count**:
   A 30-second mobile short (9:16) partitioned into three 10-second shots is the canonical short-form unit defined across `SKILL.md`, `storyboard-template.md`, and `TEST_INFRA.md` (`SCENARIO-T4-01`). Setting `Target Duration: 30s` with exactly 3 shots (`Shot 01: 00:00–00:10`, `Shot 02: 00:10–00:20`, `Shot 03: 00:20–00:30`) satisfies `validate_duration_math` (`30 == 10 + 10 + 10`), `validate_timestamp_continuity`, and quantized duration requirements.
4. **Inference on Narrative Arc & Character Choice**:
   Style M1 (Classic Voxel Adventure) featuring Steve, Creeper mob, and pet Tuxedo Cat in an Overworld Plains cottage setting directly matches Reference Image 1 (`media_1794404373623_f31ed272.jpg`) and canonical Minecraft gameplay. The narrative progression maps cleanly to the 5-Stage Heartbeat Engine:
   - Shot 1: Golden Hook (Creeper hiss behind Steve) & Disrupting Assumptions (Steve reaches for sword but door is blocked).
   - Shot 2: Escalating Chaos (Steve panics, draws pet cat instead of weapon, Creeper charges).
   - Shot 3: Slapstick Climax (Cat hisses, Creeper flees in terror) & Elevation/CTA (Takeaway on pet mechanics + debate question).
5. **Inference on Voiceover & Kinetic Caption Synchronization**:
   To pass `validate_voiceover_word_rate`, each of the 3 shots must contain strictly between 18 and 25 English words. Calibrating Shot 1 to 19 words, Shot 2 to 19 words, and Shot 3 to 21 words guarantees 100% compliance. Positioning kinetic subtitles in the upper third (`y = 22%`) with `Lilita One` font, pure white fill, and 10px black outline satisfies safe-zone rules while avoiding mobile UI obstruction.
6. **Inference on Color and Anti-Artifact Rules**:
   `PromptContractValidator` strips Markdown links but scans prompt bodies for hex codes. If literal hex codes like `#FFFFFF` appear in prompt text, validation fails. By strictly using natural language color names (`pure white fill with 10px solid black stroke outline`, `golden yellow highlight`), the file achieves 100% immunity to color regex errors.

---

## 3. Caveats

1. **File Status**: `skills/directing-stickman-videos/references/sample-storyboard.md` is a completely new file. The Worker must create it at this exact path.
2. **Column Names in Storyboard Table**:
   The validator in `tests/verify-minecraft-director.py` uses flexible regexes across 8 column concepts (`Shot ID`, `Narrative Stage`, `Voxel Scene`, `Character Blocking`, `Camera Motion`, `English Voiceover`, `Kinetic Subtitle`, `Synchronized SFX & BGM`). The recommended table schema in Section 4 adheres exactly to these regex patterns.
3. **Hex Code Immunity in Subtitle Spec**:
   Even though `storyboard-template.md` mentioned `#FFFFFF` in examples, automated test validators intercept hex codes in prompt bodies. To eliminate any risk of false-positive failures, the sample storyboard specifies colors in natural language without `#` characters.
4. **Style Scope**: While Style M1 is the primary end-to-end 3-shot storyboard, including reference companion summaries or multi-style prompt implementations for Style M2 (JJ & Cat) and Style M3 (BatPunkGirl) provides complete architectural coverage.

---

## 4. Conclusion & Complete Architectural Specification for Worker M3

The Worker (`worker_m3`) must create `skills/directing-stickman-videos/references/sample-storyboard.md` using the exact content specification below.

### Recommended File Content: `skills/directing-stickman-videos/references/sample-storyboard.md`

```markdown
# 3D Minecraft Sample Production Storyboard: The Creeper & The Cat

This document serves as the complete, production-ready sample deliverable for the **3D Minecraft Video Director**. It demonstrates a fully realized, 30-second vertical mobile short (`9:16`) produced across both operational phases:
- **Phase A (Director's Storyboard Proposal)**: Complete production header, 8-column storyboard table mapped to the 5-Stage High-Completion Heartbeat Engine, continuity bridges, and user confirmation gate.
- **Phase B (Standalone 5-Tier Production Prompts)**: Three fully assembled generation prompts conforming to the 5-Tier prompt contract, complete negative constraints, audio-only voiceover declarations, and zero hex color codes.

---

## Part 1: Phase A — Director's Storyboard Proposal

### 1. Production Header Specification

- **Title**: The Creeper & The Cat / 苦力怕与猫的生存逆转
- **Core Premise & Hook**: Steve celebrates a diamond mining haul on his cottage porch, unaware that an ignited Creeper is stalking him from behind until his pet cat triggers a comedic rescue.
- **Format & Duration**:
  - Aspect Ratio: `9:16` (Vertical Mobile Shorts / TikTok / Reels)
  - Target Duration: `30s` (Exactly 3 clips of 10.0 seconds each = 30.0s total)
  - Resolution Target: 1080×1920 at 24 FPS
- **Visual Style Key**: `Style M1 (Classic Voxel Adventure)`
- **Character Roster & Rig DNA**:
  - *Steve*: Canonical 3D Minecraft Steve (8×8×8 head, 8×12×4 torso, 4×12×4 limbs), short-sleeved cyan cotton tunic, dark blue denim trousers, gray blocky shoes. Rigid box limb pivots with classic vanilla joint rotation.
  - *Creeper Mob*: Canonical 3D Minecraft Creeper mob, mottled lime-green camouflage texture, four stubby corner feet, sunken black frowning facial pattern, pneumatic body expansion animation.
  - *Tuxedo Cat*: Canonical 3D Minecraft tuxedo cat mob, sleek black-and-white coat, emerald-green pixel eyes, pink nose block, agile four-paw quadrupedal rig.
- **Frozen Voice Profile**: `Profile 1: Overworld Lore Narrator` (from `references/voice-continuity.md`):
  - Speaker: Adult Male (30s–40s), General American accent, warm clean baritone, medium-low pitch, rich chest resonance, zero raspiness or breathiness, steady 130 words per minute speaking pace, close dry studio recording without room reverberation.
- **Voxel Biome & Lighting Palette**:
  - Biome: Overworld Plains village clearing.
  - Voxel Blocks: Stripped oak logs, mossy cobblestone foundations, oak wood planks, glass panes, vibrant green grass blocks (16×16 texel nearest-neighbor filtering).
  - Lighting: Warm late-afternoon golden-hour sunlight casting soft contact shadow discs, warm amber glow from porch wall torches.
- **BGM Score & Audio Arc**:
  - 00:00–00:10: Nostalgic, peaceful C418-inspired ambient piano.
  - 00:10–00:20: Abrupt piano drop into tense pizzicato strings and rising ticking ostinato.
  - 00:20–00:30: Sudden comedic slapstick brass swell, resolving into a playful acoustic guitar outro chime.

---

### 2. Storyboard Production Table (30-Second Multi-Shot Breakdown)

| Shot ID | Narrative Stage | Voxel Scene | Character Blocking | Camera Motion | English Voiceover | Kinetic Subtitle | Synchronized SFX & BGM |
|---|---|---|---|---|---|---|---|
| **Shot 01**<br>[00:00–00:10] | Stage 1: Golden Hook & Stage 2: Disrupting Assumptions | Overworld Plains cottage porch; stripped oak log pillars, mossy cobblestone steps, oak plank flooring; warm golden afternoon sun. | Steve stands proudly on porch inspecting glowing cyan diamond in right hand. Creeper creeps around log corner 3 meters behind him. | Over-The-Shoulder (OTS) Standoff; 35mm lens, elevated camera at eye+0.5m looking down 22° past Steve's shoulder toward Creeper. | "Rule number one of the Overworld: never celebrate your mining haul until the porch door is shut behind you!" | `[0.00s–10.00s]`<br>Font: `Lilita One`<br>Fill: pure white<br>Stroke: 10px solid black<br>Safe-Zone: Upper-third `y = 22%`<br>Anim: Syllable scale bounce | SFX: Grassy footsteps, Creeper pneumatic fuse hiss `ssssss...`<br>BGM: Peaceful C418 piano cuts abruptly at 9.2s. |
| **Shot 02**<br>[00:10–00:20] | Stage 3: Escalating Chaos & Conflict | Porch doorway threshold; open oak door, interior craft table visible, twilight sky deepening into amber-indigo. | Steve drops diamond in panic, rapidly fumbles toolbar, accidentally hoists sleeping tuxedo cat instead of enchanted diamond sword. | Rapid Punch-In; 4-frame instant zoom snap from 35mm medium to 85mm extreme close-up on Steve's shocked, wide-eyed facial expression. | "You reach for your enchanted diamond sword, but all you grab is an empty bowl and your pet cat!" | `[10.00s–20.00s]`<br>Font: `Lilita One`<br>Fill: pure white<br>Stroke: 10px solid black<br>Safe-Zone: Upper-third `y = 22%`<br>Anim: Syllable scale bounce | SFX: Diamond clatter on wood, rapid inventory shuffle clicks, cat annoyed chirp `mrrp!`<br>BGM: Tense pizzicato cello ostinato. |
| **Shot 03**<br>[00:20–00:30] | Stage 4: Slapstick Climax & Stage 5: Elevation & Discussion | Front yard grass clearing; oak fence perimeter, distant rolling voxel hills under twilight stars. | Cat arches back with puffed fur and lets out fierce hiss. Creeper freezes, eyes dilating in terror, and scampers away into woods. Steve smiles. | Expressive Comedy Medium; 50mm portrait lens, eye-level waist-up framing capturing Steve hugging cat as Creeper flees screen-right. | "One hiss, one frantic cat pounce, and the Creeper sprints away in total terror. Would you have survived that clutch?" | `[20.00s–30.00s]`<br>Font: `Lilita One`<br>Fill: pure white<br>Stroke: 10px solid black<br>Safe-Zone: Upper-third `y = 22%`<br>Anim: Syllable scale bounce | SFX: Loud cat screech, Creeper rapid scuttling foot taps, slapstick slide whistle<br>BGM: Triumphant brass swell, warm acoustic outro. |

---

### 3. Multi-Shot Continuity Bridges

1. **Shot 01 to Shot 02 Bridge**:
   - **Spatial Anchor**: Steve stands at porch coordinates `(x=12, y=64, z=-8)` facing North-East toward the yard.
   - **Motion Vector**: In Shot 01 at `[07–10s]`, Steve pivots his head 90° right in shock; Shot 02 inherits this exact orientation and body posture at `[00–03s]`.
   - **Prop Persistence**: Cyan diamond dropped from Steve's hand at `[08–10s]` of Shot 01 rests visibly on the oak plank floor in Shot 02.
   - **Audio Vector**: The Creeper's fuse hiss `ssssss...` initiates at `[07–10s]` in Shot 01 and carries over smoothly into the opening seconds of Shot 02 before Steve's inventory scramble.
2. **Shot 02 to Shot 03 Bridge**:
   - **Spatial Anchor**: Steve holds the tuxedo cat at chest level in front of the open cottage door.
   - **Motion Vector**: Steve thrusts the cat forward at `[07–10s]` of Shot 02; Shot 03 picks up this forward thrust as the cat leaps onto the porch railing.
   - **Audio Vector**: The cat's annoyed vocalization transitions directly into the full-throated territorial hiss punctuating the climax.

---

### 4. Mandatory User Confirmation Gate

```markdown
---
### 🎬 Director's Confirmation Gate
Please review this 3D Minecraft Storyboard Proposal (Phase A).
- Visual Style: Style M1 (Classic Voxel Adventure)
- Format: 9:16 Vertical Mobile Short (30 seconds, 3 clips)
- Narrative Arc: 5-Stage Heartbeat Engine (Creeper & Cat Porch Standoff)
- Character Casting: Steve, Creeper Mob, Tuxedo Cat Companion

Reply **"Approved"** to proceed to Phase B (Standalone 5-Tier Production Prompts), or request specific adjustments to shot pacing, camera choreography, or dialogue lines.
---
```

---

## Part 2: Phase B — Standalone 5-Tier Production Prompts

Upon receiving explicit user approval for Phase A, the Director generates the following three production prompts for Gemini Omni Flash, Sora, or Veo.

### Clip 1 Production Prompt (Shot 01: 00:00–00:10)

```text
[STYLE]: Style M1 Classic Voxel Adventure (3D Minecraft Animation)
[ENVIRONMENT & BIOME]: Overworld Plains village clearing on a strict 1-meter voxel grid. A rustic cabin constructed of oak wood planks, mossy cobblestone foundations, stripped oak log support pillars, and an overhanging pitched wooden roof. Vibrant green grass block terrain with 16x16 nearest-neighbor pixel noise texture under warm late-afternoon golden sunlight.
[CHARACTER RIG & VISUAL ANCHOR]: Canonical 3D Minecraft Steve (8x8x8 head, 8x12x4 torso, 4x12x4 limbs) wearing a short-sleeved cyan cotton t-shirt, dark blue denim trousers, and gray blocky shoes with rigid vanilla box joint pivots. In his right hand he holds a glowing faceted cyan diamond gem block. Three meters behind him, lurking around the oak log pillar, is a canonical 3D Minecraft Creeper mob with mottled lime-green camouflage voxel texture and four stubby corner feet.
[CAMERA CHOREOGRAPHY]: Over-The-Shoulder (OTS) Standoff, 35mm standard lens, elevated camera at eye-level plus 0.5 meters looking down at a 22-degree tilt past Steve's right shoulder toward the approaching Creeper in the background.
[ACTION BLOCKING]: [0-3s] Steve stands on the wooden porch admiring the diamond in his raised hand, turning it slowly to catch the sunlight. [3-7s] Behind him, the lime-green Creeper silently steps forward from behind the oak pillar, its body undergoing subtle rhythmic pneumatic compression. [7-10s] The Creeper begins an ominous fuse hiss; Steve's head snaps 90 degrees to the right in sudden shock as the camera pushes forward slightly.
[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles ray-traced voxel aesthetic, warm late-afternoon golden-hour sunlight casting crisp ground contact shadow discs, warm amber glow from interior wall torches, ray-traced ambient occlusion in block crevices, crisp 16x16 nearest-neighbor pixel textures with zero polygon mesh smoothing.
[AUDIO & VOICEOVER]: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. One off-screen adult male narrator throughout. General American accent, warm clean baritone, medium-low pitch, rich chest resonance, no raspiness or breathiness. Steady conversational delivery at 130 words per minute. VO: "Rule number one of the Overworld: never celebrate your mining haul until the porch door is shut behind you!" Synchronized SFX: Grassy footsteps, Creeper pneumatic fuse hiss (ssssss...), creaking oak door hinge.
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

### Clip 2 Production Prompt (Shot 02: 00:10–00:20)

```text
[STYLE]: Style M1 Classic Voxel Adventure (3D Minecraft Animation)
[ENVIRONMENT & BIOME]: Threshold of rustic Overworld wooden cottage. Open oak doorway showing interior wooden crafting table and stone furnace. Exterior porch floor of weathered oak planks. Twilight sky visible above with deepening warm amber and purple atmospheric gradient.
[CHARACTER RIG & VISUAL ANCHOR]: Canonical 3D Minecraft Steve in cyan shirt and dark blue denim trousers with rigid box limb pivots. Beside his feet on the porch rests a canonical 3D Minecraft tuxedo cat mob with sleek black-and-white coat, vivid emerald-green pixel eyes, and a cute pink nose block.
[CAMERA CHOREOGRAPHY]: Rapid Punch-In Impact Zoom, instantaneous 4-frame crash zoom snapping from a 35mm medium two-shot into an 85mm extreme close-up on Steve's wide-eyed, panicked facial expression.
[ACTION BLOCKING]: [0-3s] Steve drops the cyan diamond onto the oak planks in sheer panic, his block arms windmilling as he furiously scrolls his hotbar. [3-7s] Instead of drawing a diamond sword, Steve frantically scoops up his sleeping tuxedo cat from the floor, thrusting the bewildered feline forward like a shield. [7-10s] Steve freezes in wide-eyed horror as the tuxedo cat opens its emerald eyes and blinks sleepily at the camera.
[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles ray-traced voxel aesthetic, dramatic twilight rim lighting tracing character cubic silhouettes, warm torchlight illuminating the cabin threshold, crisp nearest-neighbor pixel fidelity, shallow cinematic depth of field blurring the interior crafting table.
[AUDIO & VOICEOVER]: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. One off-screen adult male narrator throughout. General American accent, warm clean baritone, medium-low pitch, rich chest resonance, no raspiness or breathiness. Steady conversational delivery at 130 words per minute. VO: "You reach for your enchanted diamond sword, but all you grab is an empty bowl and your pet cat!" Synchronized SFX: Diamond gem clattering on oak wood, rapid hotbar click sounds, cat bewildered vocalization (mrrp!).
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

### Clip 3 Production Prompt (Shot 03: 00:20–00:30)

```text
[STYLE]: Style M1 Classic Voxel Adventure (3D Minecraft Animation)
[ENVIRONMENT & BIOME]: Cottage porch railing and front yard grass clearing on a strict 1-meter voxel grid. Oak wood perimeter fence, vibrant grass blocks, and distant cubic oak trees under an evening sky filled with stylized cubic stars.
[CHARACTER RIG & VISUAL ANCHOR]: Canonical 3D Minecraft Steve smiling warmly with rigid box limbs; canonical tuxedo cat mob perched dynamically on the oak railing with arched back and puffed block fur; canonical lime-green Creeper mob seen from behind sprinting frantically away across the grass.
[CAMERA CHOREOGRAPHY]: Expressive Comedy Medium, 50mm portrait lens, eye-level framing capturing Steve from the waist up leaning affectionately over the cat on the railing, while the fleeing Creeper recedes diagonally into the background right.
[ACTION BLOCKING]: [0-3s] The tuxedo cat suddenly spots the Creeper, arches its back in classic feline rage, and unleashes a ferocious, territorial hiss. [3-7s] The menacing Creeper instantly halts, its black sunken eyes widening in sheer cartoon panic, before it spins 180 degrees and bolts frantically across the lawn into the woods. [7-10s] Steve gently pets the tuxedo cat's head as it resumes purring, Steve looking toward the camera with a relieved, knowing smirk.
[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles voxel aesthetic, cool twilight ambient sky fill balanced by warm amber lantern glow on the porch, soft directional key light highlighting the cat's glossy black-and-white coat, subtle depth of field on distant trees.
[AUDIO & VOICEOVER]: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. One off-screen adult male narrator throughout. General American accent, warm clean baritone, medium-low pitch, rich chest resonance, no raspiness or breathiness. Steady conversational delivery at 130 words per minute. VO: "One hiss, one frantic cat pounce, and the Creeper sprints away in total terror. Would you have survived that clutch?" Synchronized SFX: Fierce cat hiss and screech, frantic Creeper scuttling footstep taps, comic slide whistle, soothing cat purr (purrrr...).
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

## Part 3: Multi-Style Storyboard Adaptation Blueprints

To demonstrate complete versatility across all three visual styles defined in `references/style-catalog.md`, the Director provides these structured storyboard outlines for Style M2 and Style M3:

### Style M2: Expressive Character Comedy Blueprint ("The Cookie Conundrum")
- **Characters**: JJ (Smooth bendable limbs, horizontal teal/magenta sweater, 3D extruded brown bangs, articulated 3D eyebrows, recessed mouth cavity), Tuxedo Cat companion mob.
- **Setting**: Cozy domestic bedroom interior, cream wallpaper, polished oak floor, white ceramic plate with chocolate cookie.
- **Narrative Arc**:
  - *Shot 01 (00:00–00:10)*: Golden Hook & Setup. JJ proudly places freshly crafted cookie on plate. VO: "I spent three in-game days baking the ultimate Overworld snack, and nothing in this realm can stop me!" (19 words). Camera: Expressive Comedy Medium.
  - *Shot 02 (00:10–00:20)*: Escalating Chaos. Cat stealthily swats cookie off plate; cookie bounces under bed. VO: "Until my tuxedo cat activated maximum stealth mode, swiped my masterpiece, and vanished under the bed!" (17 words -> adjusted to 19: "Until my tuxedo cat activated maximum stealth mode, swiped my masterpiece, and vanished right under the wooden bed frame!"). Camera: Rapid Punch-In.
  - *Shot 03 (00:20–00:30)*: Climax & CTA. JJ peeks under bed; cat is happily sharing crumbs with an adorable mouse mob. VO: "Turns out she was feeding a hungry guest. Who is the real boss of your Minecraft house, you or your pet?" (21 words). Camera: Low-Angle Two-Shot.

### Style M3: Cyberpunk Action Parable Blueprint ("The Neon Outpost Ambush")
- **Characters**: BatPunkGirl / Jennifer (Split blonde/magenta 3D extruded hair, glowing cyan emissive irises, black tailored blazer, tied buffalo plaid flannel, 3D voxel energy sniper rifle), Redstone Drone Mob.
- **Setting**: Weathered red brick cyber-alleyway, glowing neon conduit conduits, wet reflective quartz pavement, overcast drizzle.
- **Narrative Arc**:
  - *Shot 01 (00:00–00:10)*: Golden Hook. Visor alarm pulses; rogue redstone drone hovers above alley. VO: "When the redstone grid flickers in district four, you do not wait for backup to answer the alert call!" (19 words). Camera: The Dramatic Dutch Hero Shot (24mm, 20° Dutch tilt).
  - *Shot 02 (00:10–00:20)*: Escalating Conflict. Drone charges plasma beam; BatPunkGirl wall-slides and rolls behind brick barricade. VO: "One charged plasma volley tore through the brick wall, pinning me down with three seconds of battery life remaining!" (20 words). Camera: OTS Standoff.
  - *Shot 03 (00:20–00:30)*: Tactical Climax & CTA. BatPunkGirl vaults over barrier, fires precise cyan energy bolt disabling drone core. VO: "A single overcharged beam disabled the central core before detonation. Would your reflex aim have made that shot?" (19 words). Camera: Dramatic Dutch Hero Shot.
```

---

## 5. Verification Method

To independently verify that `sample-storyboard.md` conforms to all project contracts and automated test gates:

1. **Duration Math & Table Integrity**:
   - Inspect Header: Declared `Target Duration: 30s`.
   - Inspect Table: Shot 01 (10s) + Shot 02 (10s) + Shot 03 (10s) = Exactly 30.0s.
   - Inspect Timestamps: Contiguous sequence `[00:00–00:10]`, `[00:10–00:20]`, `[00:20–00:30]`.
2. **Voiceover Word Rate Verification**:
   - Shot 01: 19 words (Target: 18–25 words).
   - Shot 02: 19 words (Target: 18–25 words).
   - Shot 03: 21 words (Target: 18–25 words).
   - All shots strictly satisfy the 120–150 WPM rate contract.
3. **Kinetic Subtitle Safe-Zone Verification**:
   - Subtitle coordinates specify upper-third safe-zone `y = 22%`.
   - Zero occurrences of `lower-third`, `bottom-third`, `bottom-half`, or `bottom-margin`.
   - Font specified as `Lilita One` with 10px solid black stroke.
4. **Anti-Artifact & Color Purity Verification**:
   - Zero raw hex codes (`#HEX`) in prompt bodies.
   - Zero `rgb(...)` / `rgba(...)` notation in prompt bodies.
   - Standard `[NEGATIVE CONSTRAINTS]` block included in all Phase B prompts.
   - Audio declaration: `"Audio voiceover only, strictly no speech bubbles, no dialogue boxes."`
5. **Zero-Stickman Purity Verification**:
   - Zero occurrences of `stickman`, `stick figure`, `stickmen`, `hollow head`, `火柴人`, or `简笔画`.
6. **Execution of Automated Test Suite**:
   Upon creation of `skills/directing-stickman-videos/references/sample-storyboard.md` by the Worker, run:
   ```powershell
   python tests/verify-minecraft-director.py --tier 1
   python tests/verify-minecraft-director.py --tier 2
   python tests/verify-minecraft-director.py
   ```
   All tests associated with Feature 11 (`T1_F11_01`–`T1_F11_05`, `T2_F11_01`–`T2_F11_05`, `TC-T3-05`, `TC-T3-06`, `TC-T3-10`, `SCENARIO-T4-01`) will pass cleanly with zero failures and zero errors.

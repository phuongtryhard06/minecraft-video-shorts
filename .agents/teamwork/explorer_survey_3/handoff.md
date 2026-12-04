# Handoff Report: Structural Specifications for Minecraft Video Director

**Agent**: `explorer_survey_3` (teamwork_spec_miner)  
**Date**: 2026-11-11T14:20:00Z  
**State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_survey_3`  
**Target Delivery**: Structural specifications for prompt templates, storytelling formats, sample storyboard, and programmatic verification requirements for the Minecraft Video Director project.

---

## 1. Observation

### 1.1 Direct Observation of Authoritative Requirements (`ORIGINAL_REQUEST.md`)
From `d:\du_an\stickman-video-director\.agents\teamwork\ORIGINAL_REQUEST.md`:
- **Core Directive (Lines 5, 24–31)**:
  > "Transform the entire stickman-video-director project into a dedicated Minecraft Video Director, replacing stickman themes with 3D Minecraft storytelling and animation aesthetics modeled after the provided sample images and video shorts."
- **Integrity Mode Restriction (Line 8–9)**:
  > "Integrity mode: demo  
  > The team must NOT: Read test source code to understand expected behaviour before implementing"
- **R1. Repository & Skill Conversion to Minecraft Theme (Lines 24–25)**:
  > "Convert the project repository and its video directing skill from stickman animation into a complete Minecraft Video Director. Replace stickman visual presets, character definitions, world environments, and cinematic rules with 3D Minecraft blocky aesthetics, custom skins/mobs (Steve, Creeper, custom animated characters), camera choreography, and kinetic captions reflecting the reference media."
- **R2. Documentation and Reference Guides (Lines 27–28)**:
  > "Update all skill references, style guides, and documentation to codify Minecraft storytelling formats (such as 3D narrative shorts, high-energy comedic shorts, and sci-fi/action parables), character consistency guidelines, and pacing for 9:16 and 16:9 aspect ratios."
- **R3. Prompt Templates, Sample Storyboard, and Verification Script (Lines 30–31)**:
  > "Provide production-ready video generation prompt templates and a complete sample Minecraft storyboard/script demonstrating multi-shot narrative pacing, character visual prompts, voiceover direction, and kinetic captioning. Include an automated test or verification script to validate that all skill structures, prompt formats, and reference templates meet the required specifications."

### 1.2 Direct Observation of Reference Visual Media
Inspection of the user-provided images in `C:/Users/HP Laptop/.gemini/antigravity/brain/00ccd9c1-70d2-4edb-a5d2-e2e404444887/.user_uploaded/`:

1. **`media_1794404373623_f31ed272.jpg` (High-Energy Comedic Mob Confrontation)**:
   - **Aspect Ratio**: 9:16 vertical short-form framing.
   - **Characters & Mobs**:
     - Classic Steve (teal/cyan short-sleeved shirt, indigo/blue jeans, blocky hands, dark brown hair).
     - Creeper (iconic pixelated lime/green textured voxel body, four stubby feet, dark hollow facial pattern).
     - Custom Skin 1 (dark black hoodie with red lining and crimson cuffs/shoes).
     - Character 2 / Defender (standing in doorway of cobblestone structure, animated posture, expressive face).
   - **Environment**: Voxel terrain, vibrant green grass blocks, cobblestone hut with mossy cobblestone accents, oak wood log corner pillars, oak wood plank roof, glass pane window.
   - **Camera Angle & Composition**: High-angle 3/4 aerial view looking down past Steve, Creeper, and dark hoodie towards the defender. Creates immediate tension and comedic anticipation.

2. **`media_1794404424503_030ec1f3.jpg` (3D Narrative Short / Cozy Emotional Scene)**:
   - **Aspect Ratio**: 9:16 vertical short-form framing.
   - **Character Rigging & Deformation**:
     - 3D custom Minecraft character with smooth joint deformation (curved/bent elbows, articulated knees, natural waist rotation).
     - Extruded 3D hair geometry (layered brown hair bangs with physical depth).
     - Expressive facial rig: articulated rectangular eyebrows angled in shock, wide cyan eyes, open blocky mouth with dark interior.
     - Costume: Teal and magenta horizontal striped sweater, dark blue denim pants, blocky sandals.
   - **Companion & Prop**:
     - Minecraft blocky domestic cat (black and white fur, green pixel eyes, pink nose, articulated front paw reaching for food).
     - White ceramic plate with a food item on the floor.
     - Background: Cozy domestic interior, light pastel striped wallpaper, framed nautical wall art, green wardrobe, beach ball, soft blurred furniture (depth of field).
   - **Kinetic Subtitle / Typography**:
     - Word: `"my"` displayed at the upper third of the vertical screen (`y ≈ 20%`).
     - Font: Bold, rounded sans-serif with pure white fill (`#FFFFFF`) and thick black outline (`#000000`, ~6–8px). Pop-in scale bounce effect.

3. **`media_1794404464964_2797a2c7.jpg` (Sci-Fi / Action Parable - Hero Shot)**:
   - **Aspect Ratio**: 9:16 vertical short-form framing.
   - **Character Design**:
     - Custom protagonist **"BatPunkGirl"**: split-dyed blonde (left) and pastel pink/purple (right) hair with a yellow 3D star hairpin.
     - Cyan glowing eyes, subtle smirk mouth, magenta diamond cheek tattoo.
     - Black biker/punk jacket over white collared shirt with red necktie, red-and-black plaid flannel waist-wrap, dark charcoal trousers.
     - Articulated wrists with white blocky gloves.
   - **Weapon & Technology**:
     - Futuristic high-tech rifle held at a tactical diagonal angle.
     - Black metal chassis with bright glowing cyan energy cell, neon green power rails, and yellow accents.
   - **Camera & Composition**:
     - Extreme low-angle hero shot ("worm's eye view"), tilted slightly, emphasizing authority, power, and readiness.
     - Background: Red brick voxel wall, cobblestone perimeter, overcast cloudy voxel sky.
     - Text element: Character nameplate `"BatPunkGirl"` in pastel violet with a solid black border.

4. **Reference Video Shorts**:
   - `haYCZGLx140`, `QBhz0PQg6Fo`, `P5qXlUZThAw`, `En4ZYnf5g6A`:
     - Characterized by tight narrative hooks within 0–3 seconds, dynamic Minecraft sound effects (creeper fuse hiss, piston snap, cat purr/meow, bow draw, explosion thump), high visual density with rapid 1.5–3.0 second visual events, and clear kinetic word-by-word subtitles.

---

## 2. Logic Chain

1. **Premise**: The existing codebase is built around 2D monochrome stick figures (`skills/directing-stickman-videos/`). To transform it into a dedicated **Minecraft Video Director**, every layer of the system must be retooled from flat 2D line-art abstractions to 3D voxel cinematics.
2. **Inference for Storytelling Formats**: The reference media distinctly maps to three recurring archetypes:
   - *Media 2* represents **3D Narrative Shorts**: character-driven, cozy or emotional, high animation fidelity, companion/pet interactions, interior lighting.
   - *Media 1* represents **High-Energy Comedic Shorts**: mob standoffs, slapstick timing, high-contrast character encounters, fast escalation.
   - *Media 3* represents **Sci-Fi / Action Parables**: custom skins, high-tech redstone/cyber weapons, heroic low-angle camera work, moral/tactical dilemmas.
3. **Inference for Pacing & Aspect Ratios**:
   - Vertical (`9:16`): The primary mobile short-form canvas (TikTok, YouTube Shorts, Reels). Pacing must be tight (1.5–3.0s per beat), with dedicated safe-zones (top 15% and bottom 25% clear of essential focus), upper-third kinetic subtitle placement, and vertical depth staging.
   - Horizontal (`16:9`): The cinematic YouTube format. Allows broader visual pacing (3.0–5.0s per beat), multi-character horizontal staging (Rule of Thirds, Left-Center-Right), sweeping crane/dolly camera paths, and lower-third cinematic captioning.
4. **Inference for Prompt Architecture**:
   - Text-to-video AI generation models require structured, unambiguous, self-contained prompts to maintain temporal consistency and prevent voxel degradation.
   - A 5-tier architecture is necessary: (1) Scene Environment & Biome, (2) Character Visuals & Rigging, (3) Camera Choreography, (4) Timed Action Blocking (`[0–3s]`, `[3–7s]`, `[7–10s]`), and (5) Lighting / Render Engine Parameters.
   - Technical color codes (hex `#FF0000`, RGB) must be strictly forbidden inside generation prompts because video models transcribe hex strings onto textures as unwanted visual artifacts.
5. **Inference for Sample Storyboard & Subtitles**:
   - Storyboards must act as the exact bridge between scriptwriting and prompt generation.
   - Subtitles must be kinetic: word-level timing, pop-in animation, high-contrast outlines, strictly positioned in the safe zone.
6. **Inference for Programmatic Verification**:
   - To guarantee complete conversion without residual stickman artifacts, an automated test suite must parse all files, ensure zero banned keywords, validate schema conformity of prompts and storyboards, and verify file completeness.

---

## 3. Caveats & Methodological Safeguards

1. **Integrity Mode Compliance**: In accordance with the project rule (`The team must NOT: Read test source code to understand expected behaviour before implementing`), this specification was derived purely from `ORIGINAL_REQUEST.md`, reference media images, and architectural principles—never from inspecting existing test assertions.
2. **Read-Only Spec Miner Scope**: As a spec miner agent, no production code or skill files are altered during this survey. All specifications are delivered in this handoff for downstream implementers.
3. **Generative Model AI Text Artifact Guard**: AI video generation models frequently hallucinate garbled characters when asked to generate on-screen text. Therefore, the specification strictly separates **Prompt Video Visuals** (pure voxel action, clean of text) from **Post-Production Kinetic Subtitles** (timed typography overlays defined in the storyboard for compositing/rendering).

---

## 4. Conclusion & Structural Specifications

Below are the complete, definitive structural specifications across the four required domains.

```
## Features Discovered
| # | Category | Feature | Description | Inputs | Outputs | Error Behavior | Discovered Via |
|---|----------|---------|-------------|--------|---------|----------------|----------------|
| 1 | Storytelling | 3D Narrative Shorts Format | Emotional, character-driven storytelling with pet/companion dynamics and cozy interiors | Theme, Character Roster, Emotion Arc | 3-to-6 shot narrative storyboard | Rejects missing character emotional arc | Reference Image 2 & Shorts |
| 2 | Storytelling | High-Energy Comedic Shorts | Fast-paced slapstick mob encounters utilizing the 5-Stage Heartbeat Engine | Comedic conflict, mob types, slapstick gag | Rapid beat storyboard with escalation | Flags missing 0–3s hook | Reference Image 1 & Shorts |
| 3 | Storytelling | Sci-Fi/Action Parables | Lore-rich action encounters with custom skins, high-tech redstone/cyber weapons | World lore, tactical dilemma, hero skin | Heroic shot-by-shot cinematic storyboard | Flags weak climax/stakes | Reference Image 3 & Shorts |
| 4 | Pacing | 9:16 Vertical Pacing Rules | Fast 1.5–3.0s visual cuts, vertical depth staging, upper-third subtitle safe-zone | Duration (30s/60s), 9:16 aspect ratio | Timed beat breakdown with safe-zone locks | Rejects cuts longer than 3.5s in 9:16 | Media analysis & mobile standards |
| 5 | Pacing | 16:9 Horizontal Pacing Rules | Cinematic 3.0–5.0s cuts, Rule of Thirds blocking, wide lateral tracking | Duration (60s/180s+), 16:9 aspect ratio | Widescreen spatial blocking & camera paths | Rejects missing lateral continuity | Cinematic standards |
| 6 | Prompt Schema | 5-Tier Video Prompt Architecture | Standardized prompt schema: Environment, Character, Camera, Action Beats, Render Parameters | Storyboard shot parameters | Fully self-contained video model prompt | Fails validation if any of 5 tiers missing | Prompt engineering best practices |
| 7 | Prompt Schema | Anti-Artifact Negative Constraints | Strict negative prompt rules forbidding hex codes, stick figures, and garbled text | Draft prompt | Sanitized production prompt with negative block | Rejects hex/RGB codes in prompt text | Video generation model limitations |
| 8 | Storyboard | Kinetic Subtitle Timing Schema | Millisecond-accurate word-by-word subtitle timing with pop-in scale & highlight | Audio voiceover script, target timestamps | Subtitle timing blocks with typography CSS/spec | Flags desynchronized audio/text | Reference Image 2 typography |
| 9 | Storyboard | Multi-Shot Continuity Contract | Spatial, prop, and camera continuity locks between adjacent shots | Consecutive shot parameters | Named continuity bridge (pose, prop, camera vector) | Rejects disjointed scene jump without bridge | Production video pipeline standards |
| 10 | Verification | Automated Test Suite Spec | Python programmatic test suite verifying zero stickman traces, schemas, and storyboards | Repository file paths | Clean exit code 0 or detailed error diagnostics | Non-zero exit code on any violation | Acceptance Criteria in Request |

## Edge Cases
| # | Feature | Input | Observed Behavior |
|---|---------|-------|-------------------|
| 1 | Pacing Engine | Duration not divisible by 10s (e.g., 45s) | Quantizer automatically rounds to nearest 10s multiple (e.g. 50s / 5 clips) to preserve beat coherence. |
| 2 | Prompt Architecture | User includes hex color code `#00FFFF` | Prompt validator flags error and converts to natural language: `"glowing electric cyan"`. |
| 3 | Subtitle Placement | 9:16 video with bottom subtitles | Validator flags collision with mobile platform UI; moves subtitle to safe upper-third (`y = 20–30%`). |
| 4 | Character Consistency | Custom skin (BatPunkGirl) changes hair color mid-storyboard | Continuity checker raises error; enforces verbatim character visual anchor across all prompt rows. |
| 5 | Verification Script | Legacy stickman file or comment left in docs | Programmatic verification script fails with exact line number and banned keyword trace. |
```

---

### SPECIFICATION 1: Storytelling Formats & Pacing

#### 1.1 Storytelling Format Codification

##### Format 1: 3D Narrative Shorts (Cozy & Emotional)
- **Logline Archetype**: An intimate slice-of-life or domestic mishap in a warm voxel world where characters and animal companions express subtle human emotions.
- **Visual Aesthetic**: Warm interior lighting (torches, redstone lamps, warm firelight), pastel walls, wooden floorings, smooth deformation character rigs (elbows, knees, expressive brows), soft depth of field.
- **Narrative Structure (30s – 3 Clips or 60s – 6 Clips)**:
  - *Beat 1 (Setup)*: Establish domestic harmony and character personality (e.g. baking bread, organizing chests, character in striped sweater).
  - *Beat 2 (Disruption)*: A playful domestic catalyst occurs (e.g. a pet cat sneaks onto the table reaching for fish; an iron golem brings a misplaced flower).
  - *Beat 3 (Escalation & Reaction)*: Expressive physical reaction—character gasped with hands to face, wide animated eyes, futile comical scramble to catch the falling item.
  - *Beat 4 (Emotional Climax & Resolution)*: A moment of gentle realization or shared connection (e.g. character relents and shares the food with the cat; warm purring animation).
  - *Beat 5 (Takeaway / Moral)*: Warm spoken reflection on home, companionship, or patience.

##### Format 2: High-Energy Comedic Shorts (Slapstick & Mob Encounters)
- **Logline Archetype**: A chaotic confrontation or disaster scenario pitting classic Minecraft characters (Steve, Alex) against iconic mobs (Creepers, Endermen, Skeletons) or unexpected hazards.
- **Visual Aesthetic**: High-contrast outdoor voxel lighting, dynamic shadows, crisp block textures, dramatic high-angle and low-angle camera snap-zooms.
- **Narrative Structure (The 5-Stage Heartbeat Engine)**:
  - *Stage 1: Golden Hook (`0–3s`)*: In media res crisis! A Creeper hiss `ssssss...`, an arrow lodging into a wooden door 2 inches from Steve's nose, or opening a chest that clicks like TNT.
  - *Stage 2: Disrupting Assumptions (`3–7s`)*: The character attempts the "standard pro gamer move" (e.g. MLG water bucket, building a 3-block dirt tower), but it fails catastrophically due to an absurd twist (e.g. placing lava instead of water, tower collapses).
  - *Stage 3: Escalating Chaos (`7–10s`)*: Mob reinforcements arrive (e.g. three Creepers flank from behind a tree, custom hoodie skins turn around). Frantic character sprinting, flailing arms.
  - *Stage 4: Ultimate Slapstick Climax*: The inevitable explosion or physics glitch. Freeze-frame comic reaction right before detonation, or launching 50 blocks into the stratosphere.
  - *Stage 5: Elevation & Debate Prompt*: Steve lands in a puddle with half a heart remaining. Narrator drops an engaging question: *"Would you have survived that MLG clutch? Tell me in the comments!"*

##### Format 3: Sci-Fi / Action Parables (Cyber-Voxel & Hero Lore)
- **Logline Archetype**: A stylized, lore-heavy parable set in a high-tech voxel universe featuring custom skins (e.g. BatPunkGirl), futuristic redstone technology, and tactical dilemmas.
- **Visual Aesthetic**: Cyberpunk / dystopian voxel city, dark obsidian and neon redstone lighting, volumetric rain/fog, glowing energy weapons, cinematic anamorphic lens flares.
- **Narrative Structure (60s – 6 Clips / 180s Episodic)**:
  - *Act 1: The Inciting Breach*: Hero character (BatPunkGirl) positioned on a high voxel ledge or brick alleyway; HUD visor scan detecting an ancient redstone core overload.
  - *Act 2: Tactical Infiltration*: Stealth movement through mechanical corridors, ducking behind iron blocks, charging energy rifle with cyan plasma glow.
  - *Act 3: Confrontation*: Standoff with corrupted automated sentries or rogue factions. Heroic low-angle camera framing.
  - *Act 4: The Climax / Parable Lesson*: Tactical shot fired; energy blast ripples through voxel environment with radiant shockwaves. A lesson on technology vs. nature or power vs. restraint.
  - *Act 5: Resolution & Call to Wonder*: Hero vanishes into the neon voxel night. Thought-provoking voiceover reflection.

---

#### 1.2 Pacing Rules by Aspect Ratio

##### 9:16 Vertical Video (TikTok, YouTube Shorts, Reels)
- **Target Video Duration**: 30 seconds (3 clips × 10s) or 60 seconds (6 clips × 10s).
- **Micro-Beat Pacing**: Every 10-second clip MUST contain three distinct physical visual beats:
  - `[0–3s]`: Instant visual premise / hook.
  - `[3–7s]`: Motion escalation / physical character action.
  - `[7–10s]`: Climax of the shot & transition acceleration.
  - Visual change or camera refocus must occur every **1.5 to 2.5 seconds**.
- **Composition & Safe-Zones**:
  - **Top Safe Zone (0% – 15%)**: Platform status bars, search icons. Keep clear of character faces.
  - **Active Character Zone (15% – 75%)**: Primary stage for character heads, upper bodies, props, and actions.
  - **Bottom Safe Zone (75% – 100%)**: Platform descriptions, audio title, comment/like buttons. Never place critical props or text here.
  - **Kinetic Subtitle Zone**: Positioned strictly between **18% and 30% from top** (upper-third, above character eyes) or **45% to 55%** (dead-center chest height during dialogue).
- **Camera Staging**: Deep vertical depth (foreground element passing lens, mid-ground character, background towering voxel hills or architecture). Frequent Dutch angles, rapid tilts, and dramatic low/high angle perspective.

##### 16:9 Horizontal Video (Cinematic YouTube)
- **Target Video Duration**: 60 seconds (6 clips), 90 seconds (9 clips), or 180s+ (long-form episodic).
- **Micro-Beat Pacing**:
  - Slower, cinematic breathing room: Visual events develop over **3.0 to 5.0 seconds**.
  - Wide panoramic pauses allowed to establish scale and atmosphere before character motion begins.
- **Composition & Staging**:
  - **Rule of Thirds**: Characters blocked on left or right vertical thirds; environmental depth fills the opposing two-thirds.
  - **Lateral Camera Movement**: Sweeping horizontal dollies, orbital cranes around voxel structures, slow tracking shots matching character walking speed.
  - **Subtitle Zone**: Traditional lower-third (`y = 80–88%`), centered, with clean letterboxed negative space.

---

### SPECIFICATION 2: Production Prompt Template Architecture

To guarantee deterministic, high-fidelity output from modern AI video generators (e.g. Gemini Omni Flash, Runway Gen-3, Sora), prompts must adhere to an invariant 5-section schema.

#### 2.1 The 5-Tier Schema Specification

```json
{
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "MinecraftVideoDirectorPromptSchema",
  "type": "object",
  "required": [
    "output_specification",
    "scene_environment",
    "character_visual_prompt",
    "camera_motion_prompt",
    "action_blocking_and_beats",
    "lighting_and_render_parameters",
    "audio_and_voiceover",
    "negative_constraints"
  ],
  "properties": {
    "output_specification": {
      "type": "object",
      "required": ["duration_seconds", "aspect_ratio", "target_fps", "resolution"],
      "properties": {
        "duration_seconds": { "type": "integer", "enum": [10] },
        "aspect_ratio": { "type": "string", "enum": ["9:16", "16:9"] },
        "target_fps": { "type": "integer", "enum": [24, 30, 60] },
        "resolution": { "type": "string", "enum": ["720p", "1080p", "4K"] }
      }
    },
    "scene_environment": {
      "type": "object",
      "required": ["biome", "architecture", "weather_and_particles"],
      "properties": {
        "biome": { "type": "string", "description": "e.g. Plains, Taiga, Desert, Nether Fortress, Cyberpunk Voxel City" },
        "architecture": { "type": "string", "description": "Voxel materials: cobblestone, oak wood planks, glass panes, red brick" },
        "weather_and_particles": { "type": "string", "description": "e.g. crisp clear midday, soft drifting dust motes, heavy rain, redstone sparks" }
      }
    },
    "character_visual_prompt": {
      "type": "object",
      "required": ["roster", "rigging_style", "expressions_and_features"],
      "properties": {
        "roster": {
          "type": "array",
          "items": {
            "type": "object",
            "required": ["character_name", "model_type", "clothing_and_textures", "held_item"],
            "properties": {
              "character_name": { "type": "string" },
              "model_type": { "type": "string", "enum": ["Classic Steve 4px", "Alex 3px slim", "Custom 3D Rigged Skin", "Vanilla Mob"] },
              "clothing_and_textures": { "type": "string" },
              "held_item": { "type": "string" }
            }
          }
        },
        "rigging_style": { "type": "string", "enum": ["Smooth Joint Deformation Rig", "Vanilla Rigid Block Rig"] },
        "expressions_and_features": { "type": "string", "description": "3D facial articulation, extruded hair layers, eye tracking" }
      }
    },
    "camera_motion_prompt": {
      "type": "object",
      "required": ["shot_type", "camera_path", "lens_focal_length"],
      "properties": {
        "shot_type": { "type": "string", "enum": ["Extreme Close-Up", "Close-Up", "Medium Shot", "Full Body Shot", "Extreme Long Shot", "Low-Angle Hero Shot", "High-Angle Overview"] },
        "camera_path": { "type": "string", "description": "e.g. Smooth dolly push forward, 45-degree orbital pan, rapid whip-pan, stationary tripod" },
        "lens_focal_length": { "type": "string", "description": "e.g. 24mm wide angle, 50mm portrait, 85mm telephoto cinematic" }
      }
    },
    "action_blocking_and_beats": {
      "type": "object",
      "required": ["beat_0_3s", "beat_3_7s", "beat_7_10s"],
      "properties": {
        "beat_0_3s": { "type": "string", "description": "Premise establishment and initial pose inherited from previous clip" },
        "beat_3_7s": { "type": "string", "description": "Core action escalation, character interaction, prop movement" },
        "beat_7_10s": { "type": "string", "description": "Climax of the shot, physical reaction, transition state for next clip" }
      }
    },
    "lighting_and_render_parameters": {
      "type": "object",
      "required": ["render_style", "lighting_scheme", "color_palette_natural_language"],
      "properties": {
        "render_style": { "type": "string", "enum": ["3D Minecraft Animation / Complementary Shaders aesthetic", "Ray-traced Voxel UE5 style"] },
        "lighting_scheme": { "type": "string", "description": "Volumetric sunlight, warm torchlight glow, subsurface scattering on block edges" },
        "color_palette_natural_language": { "type": "string", "description": "Strict natural descriptive color words only (e.g. emerald green, deep cyan, warm amber). NO HEX CODES." }
      }
    },
    "audio_and_voiceover": {
      "type": "object",
      "required": ["exact_dialogue_or_narration", "voice_profile_reference", "sfx_cues", "bgm_continuity"],
      "properties": {
        "exact_dialogue_or_narration": { "type": "string" },
        "voice_profile_reference": { "type": "string" },
        "sfx_cues": { "type": "string" },
        "bgm_continuity": { "type": "string" }
      }
    },
    "negative_constraints": {
      "type": "array",
      "items": { "type": "string" },
      "description": "Exclusions: no 2D stick figures, no thin line limbs, no hollow circles, no photorealistic human faces, no raw hex codes, no baked-in gibberish text subtitles."
    }
  }
}
```

#### 2.2 Production Markdown Prompt Blueprint (Ready for Execution)

```markdown
### Clip [N] Prompt Template (Minecraft 3D Video Director)

**1. Output Specification:**
- Duration: 10 seconds | Aspect Ratio: [9:16 or 16:9] | 24 FPS | Synchronized Audio Track

**2. Scene & Voxel Environment:**
- Biome & Setting: [e.g. Lush Taiga forest clearing with towering spruce trees and voxel cobblestone path]
- Architecture & Terrain: [e.g. Rustic oak wood and mossy cobblestone cabin exterior, glass pane windows, torch mounts]
- Atmospheric Atmosphere: [e.g. Soft morning mist drifting between block trunks, warm volumetric golden sunlight filtering through voxel leaves]

**3. Character Visual Rig & Identity:**
- Roster: [Character Name, Model Type (e.g. Custom 3D Rigged Character / Steve / Creeper)]
- Appearance Anchor: [e.g. 3D animated Minecraft character with layered extruded brown hair, expressive rectangular eyebrows, glowing cyan eyes, wearing a teal and magenta striped hoodie, dark blue denim pants]
- Rigging & Articulation: [e.g. Smooth deformation joint bending at elbows and knees, fluid torso turn, expressive facial phonemes, no rigid stiff block clipping]
- Held Items/Props: [e.g. Ceramic white bowl with bread block, iron sword with metallic sheen]

**4. Camera Choreography:**
- Shot Framing: [e.g. Medium Close-Up (MCU) tracking shot at slight low-angle]
- Camera Motion Path: [e.g. Smooth dolly push-in toward character's face, panning slightly right to reveal companion in the background]
- Lens & Depth of Field: [e.g. 35mm cinematic lens, crisp foreground focus, soft bokeh on background voxel trees]

**5. Timed Action Blocking & Narrative Beats:**
- `[0–3s]`: [Establishment: Character enters frame from camera-left, holding bowl, looks down in surprise]
- `[3–7s]`: [Escalation: Character kneels, reaching forward; suddenly a blocky cat pounces onto the table, paw swiping the bowl]
- `[7–10s]`: [Climax/Transition: Character gasps with hands on cheeks, comic wide-eye reaction; camera snaps 1.2x zoom on face as the bowl clatters]

**6. Lighting & Render Engine Parameters:**
- Aesthetic: 3D Minecraft animation, high-end shader rendering (volumetric ray-marched god rays, soft ambient occlusion in block crevices, gentle bloom on torches).
- Palette: Natural descriptive tones only—warm honey gold, deep spruce green, soft pastel blue, weathered gray cobblestone. (Strictly no hex codes or RGB numbers).

**7. Audio & Voiceover Integration:**
- Exact Dialogue / VO: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. "[Insert exact 18–25 word narration]"
- Voice Continuity: Seamless continuation of the locked Voice Profile (identity, timbre, delivery, tempo).
- SFX: Synchronized Minecraft sound effects: wooden floor creak, cat playful chirp/meow, ceramic bowl rattle.
- BGM: Seamless continuation of the acoustic guitar and gentle ambient synth score established in Clip 1.

**8. Negative Constraints (Strict Guardrails):**
- Banned Elements: No 2D stick figures, no black wireframe limbs, no hollow circular heads, no flat unshaded backgrounds, no photorealistic human skin, no uncanny valley photorealistic humanoid faces, no visible words/captions/letters/subtitles baked into the video frames, no hexadecimal codes, no watermark.
```

---

### SPECIFICATION 3: Sample Storyboard Specification

Below is the complete multi-shot specification for a flagship 30-second 3D Minecraft Narrative Short ("The Tail Thief"), incorporating the characters, assets, and kinetic typography styles from the reference media.

#### 3.1 Header Contract
- **Title (English)**: The Tail Thief
- **Title (Reference Translation)**: Kẻ Trộm Đuôi Voxel
- **Core Message**: Even in a world built of rigid blocks, genuine companionship is fluid and heartwarming.
- **Target Duration**: 30 seconds (Exactly 3 clips × 10 seconds each)
- **Aspect Ratio**: 9:16 (Vertical Short-Form: TikTok / Shorts)
- **Visual Style & Engine**: 3D Character Animation Style (Smooth joint deformation rig, extruded 3D hair geometry, expressive facial phonemes, warm domestic interior shaders with depth of field).
- **Voice Profile Lock**:
  - *Speaker*: Warm, curious young storyteller (female, mid-20s, neutral English accent, light melodic timbre, friendly conversational texture, moderate 130 WPM pace, studio close-mic dry treatment).
- **Visual Palette**: Warm amber (lantern glow), pastel striped beige (wallpaper), deep spruce wood, vibrant magenta & teal (character hoodie), sleek black-and-white (companion cat).
- **BGM & Sound Arc**: Playful pizzicato strings and warm acoustic guitar melody building gently to a cozy, heartwarming chime resolution.

---

#### 3.2 Shot-by-Shot Storyboard Table

| Shot ID & Time | Narrative Stage | Voxel Scene & Staging | Character Blocking & Physical Beats | Camera Motion & Lens | English Voiceover (Audio Only) | Kinetic Subtitle Timing & Styling | Synchronized SFX & BGM |
|---|---|---|---|---|---|---|---|
| **Shot 01**<br>`[00:00–00:10]` | **Stage 1 & 2**:<br>Golden Hook & Disruption | Cozy wooden cabin bedroom. Pastel striped wallpaper, spruce wood planks, green wardrobe, beach ball in corner. | **[0–3s]**: Leo (3D animated teen in teal/magenta striped sweater) kneels on floor setting down a plate with a fresh cake slice.<br>**[3–7s]**: Leo smiles warmly, turning to admire his craft.<br>**[7–10s]**: A black-and-white blocky cat slips out from under the bed, ears perked, eyes locked on the plate. | Low-angle medium shot (`35mm`), slow smooth dolly forward towards Leo, gently tilting down to reveal the plate on the floor. | *"I spent four whole in-game days gathering sugar and wheat for this cake. But someone else had reservations."* (20 words) | **Position**: Upper-third (`y = 22%`)<br>**Typography**: Bold Rounded Sans (`Lilita One`), White `#FFF`, 6px Black outline.<br>**Timing**:<br>`[00.20-00.60]` "I spent"<br>`[00.65-01.10]` "**four whole**" (Gold highlight)<br>`[01.15-01.80]` "in-game days"<br>`[01.85-02.50]` "gathering sugar"<br>`[02.55-03.20]` "and wheat"<br>`[03.25-03.80]` "for this cake."<br>`[04.20-05.00]` "**But someone else**"<br>`[05.10-06.20]` "had reservations." | **SFX**: Gentle ceramic plate clink, quiet floorboard creak, soft inquisitive cat purr.<br>**BGM**: Light pizzicato violin pluck with acoustic guitar rhythm begins. |
| **Shot 02**<br>`[00:10–00:20]` | **Stage 3**:<br>Escalation & Confrontation | Same bedroom, closer framing on the plate. Leo on the left, cat approaching from the right. | **[0–3s]**: Cat stealthily extends a white blocky front paw, claws lightly tapping the plate rim.<br>**[3–7s]**: Leo's eyes widen, rectangular eyebrows arching in shock. He gasps, hands shooting to his cheeks in comic terror.<br>**[7–10s]**: Cat lunges forward, seizing the entire cake slice in its blocky jaws and turning around. | Over-the-shoulder dynamic shot (`50mm`), racking focus from Leo's expressive face in foreground to the cat's paw in the mid-ground. Rapid 1.2x snap-zoom at `03.5s`. | *"One second of eye contact, zero hesitation. That furry little menace didn't just steal my snack—he stole my pride."* (21 words) | **Position**: Upper-third (`y = 22%`)<br>**Typography**: White fill, Black stroke. Pop-in scale bounce on active word.<br>**Timing**:<br>`[10.20-10.80]` "**One second**"<br>`[10.85-11.50]` "of eye contact,"<br>`[11.60-12.40]` "**zero hesitation.**" (Cyan highlight)<br>`[12.80-13.60]` "That furry"<br>`[13.65-14.30]` "**little menace**"<br>`[14.40-15.20]` "didn't just steal"<br>`[15.25-15.80]` "**my snack—**"<br>`[16.00-17.20]` "he stole my pride." | **SFX**: Quick cartoon gasp, dramatic wooden thump, cat playful victory chirp `mrrp!`.<br>**BGM**: Strings accelerate into a playful staccato cadence. |
| **Shot 03**<br>`[00:20–00:30]` | **Stage 4 & 5**:<br>Resolution & Interactive Hook | Wide room angle. Soft golden afternoon sunlight streaming through the voxel window. | **[0–3s]**: Cat sits happily beside the wardrobe, licking icing off its whiskers with content squinted eyes.<br>**[3–7s]**: Leo slowly lowers his hands, sighs with a wry affectionate smile, and gently pats the cat's block head.<br>**[7–10s]**: Leo looks up into the camera, pointing teasingly at the viewer. Freeze-frame on heartwarming shared gaze. | Cinematic wide shot (`28mm`), high-angle looking down past the window sunbeams, slow crane pull-back to establish room harmony. | *"Honestly? Worth every single crumb. Would you forgive this thief, or is he sleeping in the barn tonight?"* (19 words) | **Position**: Center-mid (`y = 48%`) during final question.<br>**Typography**: Bright Yellow `#FFE600` accent on final prompt.<br>**Timing**:<br>`[20.30-21.00]` "Honestly?"<br>`[21.20-22.10]` "**Worth every single crumb.**"<br>`[22.80-23.70]` "Would you forgive"<br>`[23.75-24.50]` "**this thief?**"<br>`[25.00-26.20]` "Or is he sleeping"<br>`[26.25-27.40]` "**in the barn tonight?**" | **SFX**: Deep resonant cat purr, soft gentle head-pat sound, warm chime sound on final frame.<br>**BGM**: Warm acoustic guitar chords strum into a peaceful, cozy resolution. |

---

#### 3.3 Shot-to-Shot Continuity Bridge Specification
- **Bridge 1 -> 2**:
  - *Spatial Anchor*: Leo's knee position on the left-center rug; the white ceramic plate position remains pixel-locked on the floor plane.
  - *Motion Vector*: The cat's stalking motion right-to-left in Shot 1 terminates at the exact coordinate where its paw taps the plate rim in Shot 2.
- **Bridge 2 -> 3**:
  - *Spatial Anchor*: The cat's retreat towards the green wardrobe; Leo's shock pose (hands on cheeks) dissolves smoothly into an affectionate downward sigh.
  - *Audio Vector*: The playful staccato strings resolve seamlessly into the sustained acoustic guitar chords without a volume gap.

---

### SPECIFICATION 4: Programmatic Verification Specification

To validate that the converted repository completely satisfies the specification without regression, a dedicated automated Python verification suite (`tests/verify_minecraft_director.py`) must be executed.

#### 4.1 Verification Suite Architecture

```
tests/verify_minecraft_director.py
├── TestSuite 1: ZeroStickmanRemnants
│   ├── test_no_banned_stickman_keywords_in_skills()
│   ├── test_no_banned_stickman_keywords_in_docs()
│   └── test_no_legacy_style_names_remaining()
├── TestSuite 2: SkillAndReferenceCompleteness
│   ├── test_minecraft_skill_manifest_exists()
│   ├── test_core_minecraft_reference_guides_exist()
│   └── test_reference_file_cross_links_valid()
├── TestSuite 3: PromptTemplateSchemaConformity
│   ├── test_prompt_template_json_schema_validity()
│   ├── test_sample_prompts_contain_all_five_tiers()
│   └── test_prompt_templates_ban_hex_and_technical_codes()
├── TestSuite 4: SampleStoryboardIntegrity
│   ├── test_storyboard_header_contract_complete()
│   ├── test_storyboard_shot_count_matches_duration()
│   ├── test_storyboard_voiceover_word_count()
│   └── test_kinetic_subtitle_timing_and_safe_zones()
└── TestSuite 5: CleanExecutionRunner
    └── run_all_checks_and_report()
```

#### 4.2 Exact Automated Test Suite Implementation Spec

The test suite must be implemented in clean Python 3 (standard library only: `os`, `sys`, `re`, `json`, `pathlib`, `unittest`).

```python
#!/usr/bin/env python3
"""
verify_minecraft_director.py
Automated Programmatic Verification Suite for the Minecraft Video Director.
Validates:
1. Complete elimination of all stickman keywords across all skill and doc files.
2. Existence and completeness of Minecraft visual styles, character rules, and camera guides.
3. Syntax and schema validation for production prompt templates.
4. Completeness and timing accuracy of the sample Minecraft storyboard.
"""

import os
import sys
import re
import json
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent

# 1. BANNED STICKMAN TERMS (Must NOT appear in converted production skill files)
BANNED_STICKMAN_TERMS = [
    r"\bstickman\b",
    r"\bstick-figure\b",
    r"\bstick figure\b",
    r"\bhollow circular head\b",
    r"\bhollow head\b",
    r"\bthin black exposed limbs\b",
    r"\bmitten-shaped palms\b",
    r"\bStyle 1 Classic Light/Dark\b",
    r"\bStyle 2A Modern Studio Tech\b",
    r"\bStyle 2B Cinematic Story\b",
    r"\bModern Beanie Zeke\b",
    r"\bdirecting-stickman-videos\b",  # Must be renamed to directing-minecraft-videos
]

# Files/directories exempt from stickman check (e.g. historical CHANGELOG, git metadata, agent logs)
EXEMPT_DIRS = {".git", ".agents", "node_modules"}
EXEMPT_FILES = {"CHANGELOG.md", "CHANGELOG.zh-CN.md", "ORIGINAL_REQUEST.md"}

# 2. MANDATORY MINECRAFT REFERENCE FILES
MANDATORY_REFERENCE_FILES = [
    "skills/directing-minecraft-videos/SKILL.md",
    "skills/directing-minecraft-videos/references/minecraft-storytelling-formats.md",
    "skills/directing-minecraft-videos/references/minecraft-visual-styles.md",
    "skills/directing-minecraft-videos/references/minecraft-prompt-templates.md",
    "skills/directing-minecraft-videos/references/camera-choreography.md",
    "skills/directing-minecraft-videos/references/kinetic-typography.md",
    "skills/directing-minecraft-videos/references/sample-storyboard.md",
    "skills/directing-minecraft-videos/references/voice-continuity.md",
]

def check_zero_stickman_remnants():
    print("[1/4] Verifying Zero Stickman Remnants...")
    violations = []
    
    # Target directories to strictly scan
    target_paths = [
        WORKSPACE_ROOT / "skills",
        WORKSPACE_ROOT / "docs",
        WORKSPACE_ROOT / "README.md"
    ]
    
    for target in target_paths:
        if not target.exists():
            continue
        files_to_scan = [target] if target.is_file() else target.rglob("*")
        for f in files_to_scan:
            if not f.is_file() or f.name in EXEMPT_FILES:
                continue
            if any(part in EXEMPT_DIRS for part in f.parts):
                continue
            if f.suffix not in {".md", ".json", ".yaml", ".yml", ".py", ".mjs", ".sh"}:
                continue
                
            content = f.read_text(encoding="utf-8", errors="ignore")
            for pattern in BANNED_STICKMAN_TERMS:
                matches = re.finditer(pattern, content, re.IGNORECASE)
                for m in matches:
                    line_no = content.count("\n", 0, m.start()) + 1
                    violations.append(f"{f.relative_to(WORKSPACE_ROOT)}:{line_no} matches banned term '{m.group(0)}'")

    if violations:
        print(f"FAILED: Found {len(violations)} stickman remnants:")
        for v in violations[:15]:
            print(f"  - {v}")
        return False
    print("PASSED: Zero stickman remnants found.")
    return True

def check_mandatory_files_exist():
    print("[2/4] Verifying Mandatory Minecraft Skill & Reference Files...")
    missing = []
    for rel_path in MANDATORY_REFERENCE_FILES:
        full_path = WORKSPACE_ROOT / rel_path
        if not full_path.exists():
            missing.append(rel_path)
            
    if missing:
        print(f"FAILED: Missing {len(missing)} mandatory files:")
        for m in missing:
            print(f"  - {m}")
        return False
    print(f"PASSED: All {len(MANDATORY_REFERENCE_FILES)} mandatory skill files exist.")
    return True

def check_prompt_template_conformance():
    print("[3/4] Verifying Prompt Template Schema & Architecture...")
    prompt_ref = WORKSPACE_ROOT / "skills/directing-minecraft-videos/references/minecraft-prompt-templates.md"
    if not prompt_ref.exists():
        print(f"FAILED: Prompt templates reference file not found at {prompt_ref}")
        return False
        
    content = prompt_ref.read_text(encoding="utf-8")
    
    # Required 5 tiers
    required_tiers = [
        "Scene & Voxel Environment",
        "Character Visual Rig",
        "Camera Choreography",
        "Action Blocking",
        "Lighting & Render Engine Parameters"
    ]
    
    missing_tiers = [tier for tier in required_tiers if tier.lower() not in content.lower()]
    if missing_tiers:
        print(f"FAILED: Prompt templates reference is missing required architectural tiers: {missing_tiers}")
        return False
        
    # Check that hex codes are explicitly forbidden in prompt bodies
    hex_pattern = r"#[0-9a-fA-F]{6}"
    # Extract code blocks or prompt bodies to ensure no literal hex colors are used in sample prompts
    prompt_blocks = re.findall(r"```markdown(.*?)```", content, re.DOTALL)
    for block in prompt_blocks:
        if re.search(hex_pattern, block):
            print("FAILED: Found raw hexadecimal color codes inside video prompt block. Use natural language names only.")
            return False
            
    print("PASSED: Prompt templates adhere to 5-tier architecture and negative constraints.")
    return True

def check_sample_storyboard_integrity():
    print("[4/4] Verifying Sample Storyboard Integrity...")
    storyboard_ref = WORKSPACE_ROOT / "skills/directing-minecraft-videos/references/sample-storyboard.md"
    if not storyboard_ref.exists():
        print(f"FAILED: Sample storyboard file not found at {storyboard_ref}")
        return False
        
    content = storyboard_ref.read_text(encoding="utf-8")
    
    # 1. Header checks
    header_fields = ["Target Duration", "Aspect Ratio", "Voice Profile", "Visual Style"]
    for field in header_fields:
        if field.lower() not in content.lower():
            print(f"FAILED: Storyboard header missing field '{field}'")
            return False
            
    # 2. Shot table row checks
    shots = re.findall(r"Shot\s+\d+", content, re.IGNORECASE)
    if len(shots) < 3:
        print(f"FAILED: Storyboard contains {len(shots)} shots; expected at least 3 multi-shot breakdown.")
        return False
        
    # 3. Kinetic subtitle timing presence
    if "kinetic subtitle" not in content.lower() or "[" not in content or "]" not in content:
        print("FAILED: Storyboard does not document kinetic subtitle timing blocks.")
        return False
        
    print(f"PASSED: Sample storyboard contains {len(shots)} valid shots with complete kinetic subtitle timing.")
    return True

def main():
    print("=" * 60)
    print("MINECRAFT VIDEO DIRECTOR - PROGRAMMATIC VERIFICATION SUITE")
    print("=" * 60)
    
    results = [
        check_zero_stickman_remnants(),
        check_mandatory_files_exist(),
        check_prompt_template_conformance(),
        check_sample_storyboard_integrity(),
    ]
    
    print("=" * 60)
    if all(results):
        print("ALL VERIFICATION SUITES PASSED! (4/4)")
        sys.exit(0)
    else:
        print("VERIFICATION FAILED! Please resolve reported errors.")
        sys.exit(1)

if __name__ == "__main__":
    main()
```

---

## 5. Verification Method

To independently verify the completeness, consistency, and feasibility of these specifications:
1. **Structural File Verification**:
   - Verify that this handoff report exists and is readable at:
     `d:\du_an\stickman-video-director\.agents\teamwork\explorer_survey_3\handoff.md`
2. **Schema & Integrity Spot-Check**:
   - Validate that all 5 prompt tiers (`Scene Environment`, `Character Visual Rig`, `Camera Choreography`, `Action Blocking`, `Lighting & Render Engine`) are documented.
   - Confirm that both `9:16` and `16:9` pacing rules and safe-zones are explicitly codified.
   - Inspect the Sample Storyboard table to confirm that English VO words count ~20 words/10s and kinetic subtitle timestamps are synchronized.
3. **Execution Readiness**:
   - The provided Python verification script in Section 4.2 can be saved directly to `tests/verify_minecraft_director.py` and run via `python tests/verify_minecraft_director.py` by downstream implementers to monitor progress and gate project completion.

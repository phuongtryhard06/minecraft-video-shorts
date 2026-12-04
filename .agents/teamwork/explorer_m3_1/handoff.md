# Investigation & Architectural Handoff Report: Milestone M3 Prompt Templates

- **Agent**: `explorer_m3_1`
- **Role**: Teamwork Explorer (Read-Only Investigation & Architectural Specification)
- **Target File**: `skills/directing-stickman-videos/references/prompt-templates.md`
- **State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m3_1`
- **Date**: 2026-11-11T18:55:00Z
- **Status**: Complete & Ready for Worker Implementation

---

## 1. Observation

### 1.1 Target File Status on Filesystem
- The file `skills/directing-stickman-videos/references/prompt-templates.md` **does not currently exist** on disk.
- In git status, the file is absent; it represents a planned, required deliverable for Milestone M3 as confirmed by `SCOPE.md` and test suite reports.
- Downstream test failures in `tests/verify-minecraft-director.py` (documented in peer handoffs such as `worker_e2e_2/handoff.md:68`) explicitly flag:
  `test_T2_F10_02_missing_negative_constraints_block_in_template`: `prompt-templates.md missing negative constraints block`.

### 1.2 Legacy Prompt Terminology & Stickman Residue in Repository
An analysis of legacy prompt and reference files revealed extensive residual stickman conventions that must be strictly excluded from the new `prompt-templates.md`:
1. **`skills/directing-stickman-videos/references/examples.md`**:
   - Lines 74, 87, 109, 131, 153, 175, 197: `"Pure black background with white stick figures and white line art"`, `"minimalist white stick figure"`, `"hollow circular head, no face, no hair, no clothing, no filled body"`, `"uniform medium white line weight"`.
   - Lines 242, 246, 263, 284, 288: `"A minimalist 2D animated stick figure wearing a bright red beanie"`, `"black stick hand"`.
2. **`skills/directing-stickman-videos/references/a6-reference-prompts.md`**:
   - Lines 16–18: References to `"matte-black round head, connected short black neck, small cream-white eye marks/compact mouth, simplified black hands and limbs"`, `"Veo's motion field"`, and `"A6's independent Puck finishing"`.
3. **Banned Legacy Patterns**:
   - 2D sketch lines, wireframe limbs, hollow circle heads, hairline extremities, non-voxel circular geometry, flat unshaded illustrations, monochrome line art, speech bubbles, comic dialog balloons, user interface overlays, and raw hexadecimal color codes (`#HEX`) or RGB notations.

### 1.3 Alignment with Converted Skill References
The prompt templates must align with the established architectural contracts across already-converted files:

1. **`skills/directing-stickman-videos/SKILL.md`**:
   - **Visual Styles**: Style M1 (Classic Voxel Adventure), Style M2 (Expressive Character Comedy), Style M3 (Cyberpunk Action Parable) (Lines 12–16).
   - **Macro Narrative Arc**: 5-Stage High-Completion Heartbeat Engine (Stage 1 Golden Hook, Stage 2 Disrupting Assumptions, Stage 3 Escalating Chaos, Stage 4 Slapstick/Tactical Climax, Stage 5 Elevation & Discussion) mapped across clip durations (Lines 36–71).
   - **Phase B Prompt Contract**: Standalone prompts adhering to the 5-Tier architecture, dual aspect ratios (9:16 mobile and 16:9 widescreen), 10-second micro-beat partitioning (`[0–3s]`, `[3–7s]`, `[7–10s]`), 5 mandatory camera shots, audio-only voiceover declaration, and standardized anti-artifact negative constraints (Lines 90–104).

2. **`skills/directing-stickman-videos/references/style-catalog.md`**:
   - **Character DNA Anchors**:
     - *Steve* (Lines 26–28): Standard 4px arm box model (8×8×8 head, 8×12×4 torso, 4×12×4 limbs), cyan cotton tunic, dark blue denim trousers, gray shoes, rigid vanilla joint pivot.
     - *Creeper* (Lines 31–33): Quadrupedal vertical voxel entity, 4 stubby corner feet, mottled lime-green camouflage texture, sunken black facial markings, rhythmic pneumatic expansion.
     - *JJ / Animated Boy* (Lines 77–83): Knit sweater with teal/magenta horizontal stripes, dark indigo trousers, 3D extruded layered hair bangs (0.5–1.0 voxels), articulated 3D eyebrows, wide cyan eyes, recessed 3D mouth cavity, smooth dual-quaternion bendable elbows/knees.
     - *Tuxedo Cat Companion* (Lines 86–88): Canonical tuxedo feline, sleek black-and-white coat, emerald-green pixel eyes, pink nose block, articulated four-paw rig.
     - *BatPunkGirl (Jennifer)* (Lines 127–133): Split blonde/magenta extruded hair, 3D star hair clip, glowing cyan emissive irises, tailored black blazer, red-and-black buffalo plaid waist-tied flannel with 3D extruded knot geometry, slim dark charcoal trousers, custom 3D voxel energy sniper rifle.
   - **Voxel Environment & 1-Meter Grid Discipline** (Lines 206–231): 16×16 or 32×32 nearest-neighbor textures, strictly no polygon smoothing on blocks.
   - **5 Mandatory Camera Choreographies** (Lines 258–284):
     1. *The Dramatic Dutch Hero Shot*: 24mm wide-angle lens, hip height (y ≈ 0.8m), tilted up 25°–35°, 5°–10° Dutch roll.
     2. *The Over-The-Shoulder (OTS) Standoff*: 35mm lens, elevated eye+0.5m behind character triad, looking down 20°–25°.
     3. *The Expressive Comedy Medium (Two-Shot / Reaction)*: 50mm portrait lens, shallow depth of field, waist-up framing.
     4. *The Rapid Punch-In (Impact Zoom)*: 85mm portrait telephoto (or 4-frame instant focal snap from 50mm to 85mm ECU).
     5. *The Isometric Tactical Bird's-Eye*: 85mm orthographic/telephoto compression, elevated 45° angle overview of 10×10 block arena.

3. **`skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`**:
   - **5-Tier Generation Schema** (Lines 38–71):
     - `[ENVIRONMENT & BIOME]`
     - `[CHARACTER RIG & VISUAL ANCHOR]`
     - `[CAMERA CHOREOGRAPHY]`
     - `[ACTION BLOCKING]` (Partitioned into `[0–3s]`, `[3–7s]`, `[7–10s]`)
     - `[RENDER & LIGHTING]`
   - **Audio Integration Declaration** (Lines 72–76):
     `Audio voiceover only, strictly no speech bubbles, no dialogue boxes.`
   - **Standardized Negative Constraints Block** (Lines 122–124):
     `[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.`

4. **`skills/directing-stickman-videos/references/voice-continuity.md`**:
   - 4 frozen production voice profiles: Overworld Lore Narrator, Steve, Expressive Heroine, Comedic Mob.
   - Spoken dialogue budget: 18–25 spoken words per 10s clip with a mandatory 0.4s audio buffer before clip boundaries.
   - Phrased in rhythmic 2–4 word bursts for post-production kinetic caption scale-bounce synchronization.
   - Native Minecraft SFX catalog: Creeper fuse hiss (`ssssss...`), cat chirp (`mrrp!`), door creak, TNT sizzle, stone footstep, plasma shot.

5. **`skills/directing-stickman-videos/references/thumbnail-publishing-kit.md`**:
   - Upper-third safe-zone placement (`y = 18%–30%`), middle 60% primary action zone (`y = 15%–75%`), bottom 25% UI margin.
   - Natural language color descriptors only (zero `#HEX` or `rgb()` in visual prompt bodies).

---

## 2. Logic Chain

1. **Need for `prompt-templates.md`**:
   While `omni-flash-prompt-contract.md` establishes the technical governance and syntax contract, the director skill currently lacks a dedicated, modular **prompt template library** providing copy-pasteable, production-ready blueprints across varied Minecraft biomes, character archetypes, action tropes, and render styles. This omission is the direct cause of test suite failures for Feature 10 (`missing_negative_constraints_block_in_template`).

2. **Strict 5-Tier Architecture Enforcement**:
   Text-to-video diffusion models (such as Gemini Omni Flash, Runway Gen-3, and Sora) experience severe aesthetic drift, limb tearing, or character deformation when prompts are formatted as loose prose. The 5-Tier structure explicitly segregates static environment layout (`[ENVIRONMENT & BIOME]`), identity/rig geometry (`[CHARACTER RIG & VISUAL ANCHOR]`), camera physics (`[CAMERA CHOREOGRAPHY]`), temporal kinematics (`[ACTION BLOCKING]`), and optical rendering (`[RENDER & LIGHTING]`).

3. **Mandatory Audio and Anti-Artifact Constraints**:
   Video generation models frequently attempt to bake garbled text, speech bubbles, or comic captions directly into the video pixels when dialogue is mentioned. Explicitly declaring `Audio voiceover only, strictly no speech bubbles, no dialogue boxes` coupled with the comprehensive `[NEGATIVE CONSTRAINTS]` block prevents these visual defects and ensures that speech is treated strictly as an off-screen audio track.

4. **Natural Color Descriptors vs Hex/RGB Codes**:
   Diffusion models interpret `#HEX` strings (e.g. `#00f0ff`) or `rgb(...)` vectors either as nonsensical alphanumeric noise or as visual text to be stamped onto surfaces. Replacing hex codes with vivid natural language descriptors (e.g., *honey gold, deep denim indigo, glowing electric cyan, weathered rust red*) yields superior color saturation and passes the repository's strict anti-hex validation rules.

5. **Multi-Shot Continuity & Temporal Partitioning**:
   Short-form video retention relies on rapid visual beats every 1.5–2.5 seconds. Partitioning Tier 4 into `[0–3s]`, `[3–7s]`, and `[7–10s]` guarantees internal motion density within each 10-second clip, while documenting spatial coordinates and held props at `[7–10s]` enables seamless handoffs to subsequent clips in a multi-shot sequence.

---

## 3. Caveats

1. **File Status**: `prompt-templates.md` is a new file that must be authored by Worker M3-1 in its entirety.
2. **Scope of Legacy Files**: Legacy files such as `examples.md` and `a6-reference-prompts.md` still contain stickman terminology in the repository. Worker M3-1's ownership is strictly focused on creating `prompt-templates.md`. Replacing `examples.md` or other legacy files is outside M3-1's file scope unless explicitly directed by the orchestrator.
3. **Referenced Topic Titles**: The parent dispatch mentioned `references/character-consistency-guide.md`, `references/camera-choreography.md`, `references/genre-bible.md`, and `references/pacing-and-rhythm.md`. In this repository, those thematic domains are codified within `style-catalog.md`, `omni-flash-prompt-contract.md`, `storyboard-template.md`, `prehistoric-dark-comedy.md`, `cozy-storytelling.md`, and `historical-cartoon.md`. `prompt-templates.md` should cross-reference these active canonical files.
4. **Read-Only Explorer Boundary**: Explorer M3-1 does not write to `skills/` or modify repository assets directly. This handoff provides the comprehensive architectural blueprint for Worker M3-1.

---

## 4. Conclusion & Recommended Specifications for Worker M3-1

Worker M3-1 should create `skills/directing-stickman-videos/references/prompt-templates.md` following this authoritative 9-section outline and concrete template library:

### 4.1 Recommended File Structure Outline
```markdown
# 3D Minecraft Video Generation Prompt Templates & Production Blueprints

## 1. Architectural Overview & The 5-Tier Prompt Standard
- Purpose, model compatibility (Gemini Omni Flash, Sora, Runway Gen-3)
- Tier breakdown definition: [ENVIRONMENT & BIOME], [CHARACTER RIG & VISUAL ANCHOR], [CAMERA CHOREOGRAPHY], [ACTION BLOCKING], [RENDER & LIGHTING]
- Audio voiceover declaration and anti-artifact negative constraints rules

## 2. Global Continuity & Output Header Specification
- Duration (multiples of 10s: 30s / 60s)
- Aspect ratios (9:16 vertical Shorts default vs 16:9 cinematic widescreen)
- Resolution & frame rate (1080×1920 or 1920×1080 at 24 FPS)

## 3. Master Production Prompt Blueprints (The Core Style Triad)
- Blueprint 1: Style M1 · Classic Voxel Adventure (Survival Standoff at Cabin Porch)
- Blueprint 2: Style M2 · Expressive Character Comedy (Domestic Living Room Snack Heist)
- Blueprint 3: Style M3 · Cyberpunk Action Parable (Urban Brick Alleyway Sniper Duel)

## 4. Biome & Environment Template Library
- Overworld Plains & Rustic Oak/Cobblestone Cabin
- Nether Fortress & Basalt Lava Bridges
- The End & End City Purpur Towers
- Ancient City & Deep Dark Sculk Corridors
- Snowy Taiga Village & Ice Spikes
- Cyberpunk / Sci-Fi Voxel Alley & Neon Redstone Outpost

## 5. Character Rig & Visual Anchor Library
- Canonical Steve (Standard 4px arm box rig, cyan shirt, denim jeans)
- Primed Creeper Mob (4-legged vertical mob, mottled camo, pneumatic white flash)
- Custom Animated Protagonist "JJ" (Knit sweater, 3D extruded hair, bendable joints, facial visemes)
- Domestic Tuxedo Cat Companion (Articulated 4-paw rig, emerald eyes, pounce/swat poses)
- Custom Anime-Cyberpunk Heroine "BatPunkGirl" (Split blonde/magenta hair, star clip, black blazer, buffalo plaid waist flannel, custom 3D energy rifle)
- Iconic Vanilla Mobs: Skeleton Archer, Wandering Villager, Enderman, Warden

## 6. Camera Choreography & Staging Library (5 Core Cinematic Shots)
- Shot 1: The Dramatic Low-Angle Dutch Hero Shot (24mm, hip height, 25°–35° tilt, 5°–10° Dutch roll)
- Shot 2: The Over-The-Shoulder (OTS) Standoff (35mm, eye+0.5m, 20°–25° down-tilt)
- Shot 3: The Expressive Comedy Medium (50mm portrait lens, shallow DoF, waist-up framing)
- Shot 4: The Rapid Punch-In Impact Zoom (85mm telephoto, 4-frame snap to extreme close-up)
- Shot 5: The Isometric Tactical Bird's-Eye (85mm orthographic compression, 45° elevated overview)

## 7. Lighting & Optical Rendering Models
- Chunky Volumetric Voxel Daylight (High-key sun, crisp contact shadow discs, god rays)
- Warm Interior Torchlight & Soft Ambient Occlusion (Point light falloff, block crevice shading)
- Cyberpunk Emissive Bloom & Neon Cross-Keying (Glowing plasma cores, rain mist reflections)
- Physically Plausible Bounce Light (Cycles ray-traced GI, Complementary Shaders aesthetic)

## 8. Multi-Shot Sequential Prompt Package Example (30-Second Shorts Sequence)
- Shot 01 (00:00–00:10): Stage 1 Golden Hook & Stage 2 Disrupting Assumptions
- Shot 02 (00:10–00:20): Stage 3 Escalating Chaos & Conflict
- Shot 03 (00:20–00:30): Stage 4 Slapstick Climax & Stage 5 Elevation / Discussion Outro
- Shot-to-shot spatial anchors, held item continuity, and audio crossfades

## 9. Universal Negative Constraints & Prompt Assembly Checklist
- Verbatim anti-artifact negative block
- Expanded negative modifiers (smooth clay, plastic blocks, 2D vector, toy shading)
- Pre-flight prompt validation checklist
```

---

### 4.2 Concrete Production-Ready Template Blueprints for the Worker

#### Blueprint 1: Style M1 · Classic Voxel Adventure (Survival Standoff)
```text
[ENVIRONMENT & BIOME]
Voxel Biome: Overworld Plains at high-noon daylight on a strict 1-meter voxel grid.
Setting & Palette: A rustic cabin constructed of oak wood planks, stripped oak log support pillars, mossy cobblestone foundation, and an overhanging pitched wooden roof. Undulating 1-meter grass block terrain dotted with red poppies and yellow dandelions. In the background, volumetric god rays stream through blocky white cumulus clouds across an azure sky.

[CHARACTER RIG & VISUAL ANCHOR]
Steve: Canonical 3D Minecraft character with standard blocky proportions (8x8x8 head, 8x12x4 torso, 4x12x4 limbs) in a vibrant short-sleeved cyan tunic, dark indigo denim trousers, and charcoal block work shoes. Rigid vanilla joint articulation. In his right hand, he holds an enchanted iron pickaxe with faint purple specular gleams.
Creeper: Canonical 4-legged vertical voxel mob with mottled lime-green camouflage texture and recessed black facial markings, stalking silently 3 meters behind Steve around the cobblestone foundation.

[CAMERA CHOREOGRAPHY]
Cinematic Shot Type: The Over-The-Shoulder (OTS) Standoff.
Position & Angle: Camera positioned at eye level plus 0.5 meters, looking down at a 20-degree tilt past Steve's right shoulder toward the approaching Creeper.
Lens & Movement: 35mm standard lens, slow continuous forward dolly push (0.2 blocks per second) heightening spatial confrontation tension while keeping Steve's shoulder and the Creeper safely within the vertical 9:16 safe-zone.

[ACTION BLOCKING]
[0–3s] Steve stands on the porch admiring freshly excavated raw gold ore in his left palm, gently rotating the block to catch the noon sunlight.
[3–7s] In the background, the Creeper silently emerges around the mossy cobblestone wall, taking four mechanical stepping strides forward and halting directly behind Steve.
[7–10s] Steve suddenly senses the proximity, his head snapping 90 degrees in rigid vanilla rotation toward camera; the Creeper begins rapid white-flashing pneumatic expansion with a rising hiss as Steve's jaw drops in terror.

[RENDER & LIGHTING]
Blender Cycles ray-traced voxel aesthetic, Complementary Shaders look. High-key natural sunlight casting crisp, square contact shadow discs beneath feet. Warm amber point light spilling from the cabin doorway. Ray-traced ambient occlusion in block crevices. Crisp 16x16 nearest-neighbor pixel textures. Natural color descriptors only: vivid cyan, deep denim indigo, earthy moss green, charcoal black, warm honey gold. Strictly zero hexadecimal or RGB codes.

Audio & Voiceover Integration:
Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
Voiceover Line: "Rule number one of the Overworld: never celebrate your mining haul until the cabin door is securely locked behind you!"
Synchronized SFX: Grassy footstep crunch, rising pneumatic Creeper fuse hiss (ssssss...), sharp heartbeat thud.
Continuous BGM: Gentle C418 acoustic piano melody that abruptly cuts off at 9.5s on the hiss.

[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

#### Blueprint 2: Style M2 · Expressive Character Comedy (Snack Heist)
```text
[ENVIRONMENT & BIOME]
Voxel Biome: Cozy domestic bedroom and living interior on a strict 1-meter voxel grid.
Setting & Palette: Warm cream patterned wallpaper, polished oak wood plank flooring, a pastel green voxel wardrobe, a soft-edged green armchair, and a decorative woven floor rug. On the floor sits a round white ceramic plate holding a freshly crafted chocolate cake treat with colorful sprinkles.

[CHARACTER RIG & VISUAL ANCHOR]
JJ: Stylized 3D animated Minecraft character with custom bendable joint rig, wearing a cozy long-sleeve knit sweater with horizontal teal and magenta stripes and dark indigo denim trousers. Volumetric 3D extruded brown hair bangs (0.8 voxels above skull), dynamic expressive brown rectangular 3D eyebrows, wide cyan-blue eyes, recessed 3D mouth cavity, and smooth dual-quaternion elbow and knee bending.
Tuxedo Cat: Canonical 3D Minecraft domestic tuxedo cat companion with sleek black-and-white coat, vivid emerald-green pixel eyes, pink nose block, and articulated four-paw rig.

[CAMERA CHOREOGRAPHY]
Cinematic Shot Type: The Expressive Comedy Medium (Two-Shot / Reaction).
Position & Angle: Eye-level camera with slight low tilt, framing JJ and the cat from waist to head with the floor plate visible in the lower primary action zone.
Lens & Movement: 50mm portrait lens with soft depth of field softly blurring the background wardrobe; stationary tripod framing focused on comedic performance.

[ACTION BLOCKING]
[0–3s] JJ kneels on the woven rug with hands clamped to his cheeks, mouth dropping open in an exaggerated rectangular shock viseme (AA) upon spotting the plate.
[3–7s] The tuxedo cat stealthily creeps from under the green armchair, extends a white block paw, and quickly swats the cake treat off the plate with a deft flick.
[7–10s] JJ flails his bendable curved arms in high-cadence comedic panic as the cat scampers away with the treat clenched in its jaws; JJ lunges forward as the shot freezes.

[RENDER & LIGHTING]
3D Minecraft animation, Blender Cycles ray-traced interior render. Warm directional key light streaming from front-left, gentle rim light tracing character hair extrusions and sweater edges, soft ray-traced ambient occlusion in room corners and beneath furniture. Natural color descriptors only: pastel cream, teal, magenta, deep indigo, emerald green, warm chocolate brown. Strictly zero hexadecimal or RGB codes.

Audio & Voiceover Integration:
Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
Voiceover Line: "I turned around for two seconds! Two whole seconds, and my entire snack strategy completely collapsed!"
Synchronized SFX: Cat inquisitive chirp (mrrp!), ceramic plate rattle, rapid scuttling claw taps on oak planks.
Continuous BGM: Playful pizzicato strings and bouncy acoustic guitar at 135 BPM with comedic timing.

[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

#### Blueprint 3: Style M3 · Cyberpunk Action Parable (Urban Rooftop / Alley Sniper Standoff)
```text
[ENVIRONMENT & BIOME]
Voxel Biome: Gritty cyber-metropolis urban alleyway and tactical rooftop on a 1-meter voxel grid.
Setting & Palette: Weathered crimson red brick masonry walls, smooth light-gray quartz floor tiling, dark iron fire escape grating, and glowing neon redstone conduits running vertically up brick seams under a dark overcast skybox. Volumetric atmospheric mist and gentle rain particle motes drift across the pavement.

[CHARACTER RIG & VISUAL ANCHOR]
BatPunkGirl (Jennifer): Custom anime-cyberpunk 3D Minecraft character model. Asymmetrical hair with right side pale platinum blonde and left side vibrant pastel magenta, with 3D extruded volumetric bangs, side ponytails, and a yellow 3D star hair clip on the left temple. Glowing cyan emissive irises, tailored black blazer over a maroon collared shirt with protruding white cuffs, red-and-black buffalo plaid flannel shirt tied around waist with 3D extruded knot geometry, and slim charcoal trousers.
Weapon Prop: Custom matte-black 3D voxel energy sniper rifle with a glowing cyan plasma core and neon lime-green conduit rails held in a rigid two-handed firing stance.

[CAMERA CHOREOGRAPHY]
Cinematic Shot Type: The Dramatic Dutch Hero Shot.
Position & Angle: Positioned at hip height (y ≈ 0.8m), tilted up 30 degrees with an 8-degree Dutch roll along the dynamic diagonal axis following the rifle barrel.
Lens & Movement: 24mm wide-angle lens, slow upward crane creep emphasizing dominance and tactical tension within 9:16 vertical safe margins.

[ACTION BLOCKING]
[0–3s] BatPunkGirl aims the custom energy sniper rifle along the upward diagonal vector, locking her glowing cyan gaze on an unseen rooftop target.
[3–7s] Her eyes narrow in intense focus as the rifle's neon green power rails pulse with brilliant emissive bloom, charging the shot with a high-pitched energy whine.
[7–10s] She unleashes a blinding cyan energy bolt down the alleyway, recoil gently flexing her bendable elbows as she breaks into a confident tactical smirk.

[RENDER & LIGHTING]
3D Minecraft animation, Blender Cycles ray-traced lighting. Moody high-contrast cinematic lighting with cool cyan and warm amber cross-keying, low-angle rim light tracing hair ponytails and blazer silhouette, radiant bloom on weapon plasma core and conduit rails, puddle reflections on quartz tiles. Natural color descriptors only: weathered crimson red, light quartz gray, deep matte black, pastel platinum blonde, pastel magenta, vivid electric cyan, neon lime green. Strictly zero hexadecimal or RGB codes.

Audio & Voiceover Integration:
Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
Voiceover Line: "They thought controlling the redstone grid gave them the entire city. They completely forgot who built the circuits."
Synchronized SFX: High-frequency plasma charging whine, explosive energy discharge crack, sizzling ozone rain dissipation.
Continuous BGM: Dark driving synthwave with arpeggiated bass synthesizers and electronic hi-hats at 128 BPM.

[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

## 5. Verification Method

Once Worker M3-1 has authored `skills/directing-stickman-videos/references/prompt-templates.md`, independently verify using these concrete terminal commands:

1. **Existence and Syntax Verification**:
   ```powershell
   Test-Path "skills\directing-stickman-videos\references\prompt-templates.md"
   ```
   *Expected*: `True`.

2. **Negative Constraints Block Presence Check**:
   ```powershell
   Select-String -Path "skills\directing-stickman-videos\references\prompt-templates.md" -Pattern "\[NEGATIVE CONSTRAINTS\]:"
   ```
   *Expected*: Multiple matches confirming standardized negative block presence across templates.

3. **Audio Declaration Presence Check**:
   ```powershell
   Select-String -Path "skills\directing-stickman-videos\references\prompt-templates.md" -Pattern "Audio voiceover only, strictly no speech bubbles, no dialogue boxes"
   ```
   *Expected*: Matches across all prompt blueprints.

4. **5-Tier Architecture Tags Verification**:
   ```powershell
   $tags = @("\[ENVIRONMENT & BIOME\]", "\[CHARACTER RIG & VISUAL ANCHOR\]", "\[CAMERA CHOREOGRAPHY\]", "\[ACTION BLOCKING\]", "\[RENDER & LIGHTING\]")
   foreach ($t in $tags) {
       $m = Select-String -Path "skills\directing-stickman-videos\references\prompt-templates.md" -Pattern $t
       Write-Output "$t : $($m.Count) matches"
   }
   ```
   *Expected*: Every tier tag present and matched across multiple blueprint sections.

5. **Scan for Banned Stickman Terms**:
   ```powershell
   $banned = @("stick figure", "stickman", "stick figure", "hollow head", "wireframe limb", "2D line", "sketch line", "speech bubble", "comic balloon")
   foreach ($b in $banned) {
       $m = Select-String -Path "skills\directing-stickman-videos\references\prompt-templates.md" -Pattern "\b$b\b"
       if ($m) { Write-Error "Found banned term: $b" }
   }
   ```
   *Expected*: Clean output with zero violations outside the negative constraints blocks.

6. **Scan for Prohibited Hexadecimal / RGB Color Codes in Prompt Bodies**:
   ```powershell
   Select-String -Path "skills\directing-stickman-videos\references\prompt-templates.md" -Pattern "#[0-9a-fA-F]{3,8}|rgba?\("
   ```
   *Expected*: Zero matches in visual prompt bodies (all colors written in descriptive natural language).

7. **Project Test Suite Verification**:
   ```powershell
   python tests/verify-minecraft-director.py --tier 2
   ```
   *Expected*: `test_T2_F10_02_missing_negative_constraints_block_in_template` switches from FAIL to PASS.

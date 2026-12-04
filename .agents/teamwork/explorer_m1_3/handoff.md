# Handoff Report: 3D Minecraft Omni Flash Prompt Contract Specification

**Agent**: `explorer_m1_3`  
**Date**: 2026-11-11T14:38:00Z  
**State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m1_3`  
**Target File Under Investigation**: `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`  
**Role**: Read-only exploration and actionable specification formulation for Milestone M1 (Feature 3: 5-Tier 3D Minecraft Prompt Architecture).

---

## 1. Observation

### 1.1 Direct Observation of Existing Target File (`omni-flash-prompt-contract.md`)
Inspection of `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md` (139 lines total) reveals pervasive legacy stickman and 2D hand-drawn constraints that directly contradict the 3D Minecraft Video Director requirements:

1. **Legacy Style & Character References (Lines 3–9)**:
   - Line 3: `"Refer to references/style-catalog.md for full style specifications and prompt blueprints."`
   - Line 5: `"Style 3 (Prehistoric Hand-Drawn / Dark Comedy): read prehistoric-dark-comedy.md and apply its override rules... white filled heads, expressive cartoon faces, hair/clothing, earthy setting..."`
   - Line 7: `"Style 4 (Cozy Storytelling / 治愈故事风): read cozy-storytelling.md... full-color 2D cartoon environment... inherit Style 1's no-face/filled-body bans, or require hand-drawn/paper aesthetics."`
   - Line 9: `"Style 5 (Historical Cartoon / 历史卡通风): read historical-cartoon.md... Keep connected short white necks, expressive individual faces, solid oval eyes, thin black exposed limbs and small solid black mitten-shaped palms continuous with the wrists... no individual fingers, finger separations, white fills or gloves, with historical costume..."`
2. **Legacy Global Continuity Block & Background Specifications (Lines 22, 29–34)**:
   - Line 22: `"selected visual style (Style 1 Classic, Style 2A Studio Tech, Style 2B Cinematic Story, Style 3 Prehistoric, or Style 4 Cozy Storytelling)..."`
   - Line 30: `"- For Style 1 Light: flat, uniform, digitally pure-white canvas with no shading or 3D depth"`
   - Line 31: `"- For Style 1 Dark: flat, uniform, pitch-black canvas with pure white line art"`
   - Line 32: `"- For Style 2A (Studio Tech): modern bright white studio space with subtle light-gray perspective grid lines..."`
3. **Legacy Character Lock Definitions (Lines 35–40)**:
   - Line 36: `"For Style 1: repeat the concise frozen character anchor from style-catalog.md... Keep the circular head hollow, proportions and line weight stable, and only the current pose of each of the two arms and two legs..."`
   - Line 37–39: `"For Style 2 (Modern Beanie Zeke): First clip: 'A minimalist 2D animated stick figure wearing a bright red beanie (smooth knit, no pom-pom) and a yellow t-shirt, with simple black stick limbs and shorts. Simple black lines, vibrant colors, smooth 2D animation style.'"`
4. **Legacy Style Language & Negative Constraints (Lines 57, 101–113)**:
   - Line 57: `"...while preserving an identical stick-figure design, constant line weight, and strict temporal consistency"`
   - Line 101: `"photorealism and unwanted 3D humanoid rendering"` (Directly blocks 3D animation if applied uncontextualized)
   - Line 105: `"For Style 1: do not reject allowed occasional simple line expressions as character drift; filled heads, sudden head/body proportion changes, duplicated/retained limb poses, body silhouettes..."`
   - Lines 111–112: Style 2A and 2B legacy constraints referencing `"no circuit board textures"`, `"no spaceship corridors"`, etc.

### 1.2 Direct Observation of Reference Visual Media Assets
Inspection of the user-provided reference assets in `C:/Users/HP Laptop/.gemini/antigravity/brain/00ccd9c1-70d2-4edb-a5d2-e2e404444887/.user_uploaded/`:

1. **`media_1794404373623_f31ed272.jpg` (Style M1 - Classic Voxel Adventure)**:
   - **Aspect Ratio**: 9:16 vertical short format.
   - **Environment**: Minecraft Plains biome; authentic 1-meter voxel grid; rustic cabin built from oak wood logs, stripped oak planks, and cobblestone; flat grass block terrain (`16×16` texel pixelation).
   - **Character Staging**: High-angle Over-The-Shoulder (OTS) wide shot (~20°–25° tilt-down) behind a character triad: Steve (cyan t-shirt, blue trousers), Creeper mob (lime-green mottled cube body and 4-foot base), and a black/red hoodie custom skin, confronting a defender in a cabin doorway.
   - **Lighting & Rendering**: Clear high-key daylight diffuse ambient light, crisp 90° block contact shadows, sharp voxel edges.
2. **`media_1794404424503_030ec1f3.jpg` (Style M2 - Expressive Character Comedy / Maizen Aesthetic)**:
   - **Aspect Ratio**: 9:16 vertical short format.
   - **Character Geometry & Rigging**: 3D animated stylized Minecraft character (JJ/Leo); smooth deforming joint bends at elbows and knees (no rigid detached box clipping); extruded volumetric 3D hair bangs; expressive articulated 3D eyebrows tilted in shock; recessed 3D mouth cavity; teal and magenta striped sweater with red hood trim, dark indigo trousers.
   - **Companion & Prop**: Black-and-white tuxedo cat mob in dynamic mid-pounce towards a white ceramic floor plate holding food.
   - **Environment & Render**: Cozy domestic bedroom interior, warm wallpaper, soft ray-traced ambient occlusion, warm directional key light, gentle rim lighting, shallow depth of field.
3. **`media_1794404464964_2797a2c7.jpg` (Style M3 - Cyberpunk Action Parable / Batworld Universe)**:
   - **Aspect Ratio**: 9:16 vertical short format.
   - **Character Design**: Custom heroine "BatPunkGirl"; dual-tone split-dye hair (pastel blonde right, pastel magenta left) with 3D extruded bangs and yellow 3D star hair clip; cyan glowing irises; purple diamond cheek tattoo; black tailored blazer over collared shirt; red-and-black plaid flannel tied around waist; charcoal trousers.
   - **Weapon & Stance**: Two-handed dynamic rifle stance; custom 3D voxel sci-fi energy sniper rifle featuring matte-black chassis, glowing cyan internal plasma cell, neon-green conduits, and yellow sights.
   - **Camera Choreography**: Dramatic low-angle hero Dutch shot (tilted upward from hip at ~30°, with 5°–8° Dutch roll creating dynamic diagonal line along the rifle barrel).
   - **Lighting & Atmosphere**: Weathered red brick wall, overcast cloudy skybox, emissive weapon bloom, shallow depth of field.

### 1.3 Direct Observation of Project Directives & Contracts
From `ORIGINAL_REQUEST.md`, `PROJECT.md`, and `SCOPE.md`:
- **5-Tier Prompt Generation Contract**:
  - Tier 1: `[ENVIRONMENT & BIOME]`
  - Tier 2: `[CHARACTER RIG & VISUAL ANCHOR]`
  - Tier 3: `[CAMERA CHOREOGRAPHY]`
  - Tier 4: `[ACTION BLOCKING]` partitioned into `[0–3s]`, `[3–7s]`, and `[7–10s]`
  - Tier 5: `[RENDER & LIGHTING]`
- **Anti-Artifact Negative Constraints**:
  - Strictly bans hex/RGB color codes (e.g., `#FF0000`, `rgb(...)`) from generation prompts because diffusion models transcribe code strings literally as on-screen graffiti or texture glitches.
  - Strictly bans 2D stick figures, thin line limbs, hollow circle heads.
  - Strictly bans photorealistic human skin/faces and non-voxel organic humanoid meshes.
  - Strictly bans on-screen text, baked-in subtitles, and speech bubbles.
- **Three Supported Minecraft Styles**:
  - **Style M1**: Classic Voxel Adventure (Steve, Creeper, Plains/Cabin, high-key daylight).
  - **Style M2**: Expressive Character Comedy (JJ/Maizen bendable rigs, cat mob, cozy interior, kinetic pop subtitles).
  - **Style M3**: Cyberpunk Action Parable (BatPunkGirl, split pastel hair, custom 3D energy rifle, red brick alley, low-angle hero Dutch shot).

---

## 2. Logic Chain

1. **Observation 1.1** shows that `omni-flash-prompt-contract.md` is entirely structured around 2D stickman line art, hollow heads, and deprecated style numbers (Style 1 to Style 5). Attempting to direct a Minecraft video with this contract results in immediate prompt failure or severe model confusion.
2. **Observation 1.2** proves that the target aesthetic across all three reference pillars is unequivocally **3D voxel animation**, characterized by cubic geometry, layered mesh extrusions, bendable or rigid joints, specific cinematic camera staging (Dutch Hero, OTS Standoff, Expressive Medium), and advanced shader lighting (ambient occlusion, volumetric fog, emissive weapon blooms).
3. **Observation 1.3** establishes that AI video generators (such as Gemini Omni Flash, Runway Gen-3, Sora) require deterministic, highly compartmentalized input to maintain cross-clip temporal consistency and prevent voxel lattice breakdown.
4. **Deduction of the 5-Tier Architecture**:
   - Dividing prompts into 5 standardized tiers guarantees that every physical and visual dimension of a Minecraft scene is locked:
     - `Tier 1 [ENVIRONMENT & BIOME]`: Anchors the 1-meter voxel grid, biome palette, architectural materials, and weather.
     - `Tier 2 [CHARACTER RIG & VISUAL ANCHOR]`: Anchors character model type, 3D extruded hair/clothing layers, joint deformation mechanics, and facial planes.
     - `Tier 3 [CAMERA CHOREOGRAPHY]`: Anchors the camera lens, angle, motion vector, and safe-zone framing (critical for 9:16 mobile vs 16:9 widescreen).
     - `Tier 4 [ACTION BLOCKING]`: Enforces narrative momentum by dividing the 10-second clip into three concrete chronological beats (`[0–3s]`, `[3–7s]`, `[7–10s]`), eliminating character idling and diffusion lag.
     - `Tier 5 [RENDER & LIGHTING]`: Enforces shader style, ambient occlusion contact shadows, light sources, and descriptive natural-language color palettes.
5. **Deduction of Anti-Artifact Negative Constraints**:
   - AI diffusion models frequently hallucinate unwanted visual elements if not explicitly bounded:
     - Text/Hex notation in prompts leaks into the video frame as garbled graffiti or UI watermarks.
     - Ambiguous humanoid prompts cause models to blend photorealistic skin or curved bodies into blocky worlds, destroying the Minecraft aesthetic.
     - Negative constraints must therefore act as an impenetrable firewall, explicitly forbidding 2D stickmen, photorealistic skin, non-voxel curves, hex codes, and baked-in subtitles.
6. **Deduction of Complete Elimination**:
   - Every single reference to stickman terms, hollow heads, beanie figures, and legacy style numbers (Style 1–5) must be systematically eradicated and replaced with the M1, M2, and M3 Minecraft standards.

---

## 3. Caveats

1. **Separation of Video Prompting vs. Post-Production Typography**:
   - While the reference videos feature high-contrast kinetic subtitles (`"my"`, Lilita One font, white fill with heavy black stroke), these subtitles **must NOT** be requested inside the AI video generation prompt. Generative video diffusion models cannot reliably render crisp kinetic typography and will produce illegible glyphs. Subtitle specs belong exclusively to the Storyboard and post-production rendering layers.
2. **Audio-Only Dialogue Instruction**:
   - In-engine dialogue must be explicitly declared as `"Audio voiceover only, strictly no speech bubbles, no dialogue boxes"`. Without this restriction, models default to comic-book balloons or distorted UI panels.
3. **Rigging Mechanics Abstraction**:
   - Technical 3D software rig names (e.g. FMR 5.0, Mine-imator, Blender Rigify) are abstracted into prompt-actionable descriptors (`"smooth joint deformation at elbows and knees"`, `"recessed 3D mouth cavity"`) so that any modern generative video engine can parse and fulfill the visual intent.

---

## 4. Conclusion & Proposed Specification for `omni-flash-prompt-contract.md`

### 4.1 Structural Migration Matrix
The table below contrasts the legacy stickman structure against the required 3D Minecraft Video Director structure:

| Section in `omni-flash-prompt-contract.md` | Legacy Stickman Implementation | Proposed 3D Minecraft Director Implementation |
|---|---|---|
| **Title & Scope** | Minimalist line art, 2D stickman explainers, Styles 1–5 | Dedicated 3D Minecraft Video Director, Styles M1, M2, and M3 |
| **Production Order** | Global continuity, N prompts, Stitching guide, Audio note | Retained 4-stage delivery, upgraded for 3D voxel production |
| **Global Continuity Block** | Flat canvas, hollow head, Zeke beanie, 3 accent colors | Biome/Voxel setting, Character DNA rigs, Aspect ratio, Audio lock |
| **Standalone Prompt Order** | 12 arbitrary items with flat canvas & 2D line locks | **Invariant 5-Tier Architecture** + Header + Audio + Negative Block |
| **Tier 1: Environment & Biome** | Flat pure-white or pitch-black canvas, studio grid | 1-meter voxel grid, Minecraft biomes, architectural materials, particles |
| **Tier 2: Character Rig & Visual Anchor** | Hollow circle head, no face, thin stick limbs, Zeke beanie | Voxel anatomy, 3D extruded hair/accessories, rigid vs bendable joints |
| **Tier 3: Camera Choreography** | Basic 16:9/9:16 framing notes | 5 Mandatory Cinematic Shots (Dutch Hero, OTS, Expressive Medium, etc.) |
| **Tier 4: Action Blocking** | 3 beats focused on pen paths, hand gestures, icons | 3 timed beats (`[0–3s]`, `[3–7s]`, `[7–10s]`) of physical voxel actions |
| **Tier 5: Render & Lighting** | High-key 2D studio or flat monochrome lines | Ray-traced ambient occlusion, volumetric fog, directional key/rim lights |
| **Palette Notation** | Ban on hex codes, 3 accent colors | Strict natural language descriptive colors, zero hex/RGB strings |
| **Negative Constraints** | Bans on photorealism, filled heads, broken line weight | Bans on 2D stickmen, thin lines, hollow heads, photorealistic skin, hex codes, text |
| **Continuity & Stitching** | Action/prop match, hand-drawn cuts | 3D spatial coordinates, held item persistence, motion vector handoffs |
| **Phase B Verification** | Stickman line weight and anchor checks | 12-point Minecraft 5-tier schema and anti-artifact validation gate |

---

### 4.2 The Complete 5-Tier Prompt Generation Contract

Every single clip prompt generated for 3D Minecraft Video production MUST strictly conform to this 5-tier schema:

```markdown
### Clip [N] Prompt — [Shot Title]

**Output Specification:**
- Duration: 10 seconds | Aspect Ratio: [9:16 or 16:9] | Resolution: 720p/1080p | 24 FPS | Synchronized Audio Track

**Tier 1: [ENVIRONMENT & BIOME]**
- Voxel Biome & Setting: [Exact Minecraft biome: Overworld Plains, Taiga Forest, Desert Oasis, Nether Fortress, Cyber-Voxel Alley, Cozy Domestic Voxel Interior]
- Architecture & Block Palette: [Specific voxel materials: rustic oak wood logs, stripped oak planks, weathered cobblestone, red brick masonry, smooth quartz tiles, glass panes, glowstone, torches]
- Atmosphere & Particles: [Clear high-key daylight, drifting ambient dust motes, torch smoke embers, morning volumetric god rays, rain streaks, neon atmospheric mist]

**Tier 2: [CHARACTER RIG & VISUAL ANCHOR]**
- Visible Roster: [Exact characters present: Steve, Alex, Creeper, Cat mob, Custom Heroine BatPunkGirl, Custom Stylized Character JJ/Leo]
- Model & Mesh Geometry: [Standard 4px box limbs, 3px slim Alex limbs, or Custom 3D Rigged Skin with 0.5–1.0 voxel extruded hair bangs, layered jackets, tied waist accessories]
- Articulation & Deformation: [Rigid classic vanilla joint pivots (Style M1) OR smooth deforming joint bending at elbows and knees without block clipping (Styles M2 & M3)]
- Facial Plane Articulation: [Expressive 3D rectangular eyebrows, independent eye pupil tracking, recessed 3D open-mouth cavity for phoneme lip-sync]
- Held Items & Equipment: [Iron sword, custom 3D sci-fi energy sniper rifle with cyan plasma cell, ceramic food plate, enchanted pickaxe]

**Tier 3: [CAMERA CHOREOGRAPHY]**
- Cinematic Shot Type: [One of the 5 Mandatory Shots: Low-Angle Dutch Hero Shot, Over-The-Shoulder Standoff, Expressive Comedy Medium, Rapid Punch-In, Isometric Tactical Overview]
- Camera Path & Motion: [Smooth dolly push forward, 45-degree orbital pan, rapid 1.2x snap-zoom, low-angle tilt-up tracking, stationary tripod lock]
- Lens, Depth of Field & Safe-Zone: [24mm wide angle, 35mm dynamic, 50mm cinematic; crisp character subject with subtle background voxel bokeh; strictly obeying 9:16 upper-third safe-zones]

**Tier 4: [ACTION BLOCKING]**
- `[0–3s]` (Premise / Hook): [Establish initial spatial position inherited from previous clip; immediate visual hook or incoming threat]
- `[3–7s]` (Escalation / Core Interaction): [Dynamic character physical action: dodging, swinging tool, aiming rifle, cat pouncing, mob sneaking; active physical engagement, strictly no idle freezing]
- `[7–10s]` (Climax / Transition State): [Climax of the physical event: comedic shock gasp, explosive shockwave, weapon discharge, dramatic freeze posture preparing handoff to next shot]

**Tier 5: [RENDER & LIGHTING]**
- Render Engine Aesthetic: [3D Minecraft Animation style, Blender Cycles / Complementary Shaders aesthetic, clean voxel geometry, no polygon smoothing on terrain blocks]
- Lighting & Shading: [Volumetric directional sunlight, warm point light from torches/lanterns, ray-traced ambient occlusion in block crevices and under character feet, emissive weapon bloom]
- Color Palette (Natural Language): [Descriptive color words ONLY: warm honey gold, deep cyan, lime green, weathered rust red, obsidian black. Strictly NO hexadecimal `#` or RGB values]

**Audio & Voiceover Integration:**
- Dialogue / VO Line: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. "[Insert exact English narration line, 18–25 words]"
- Voice Profile Lock: [Speaker identity, gender, age, timbre, delivery, tempo, dry studio microphone profile]
- Synchronized SFX: [Authentic Minecraft sound effects: wooden creak, cat purr, creeper fuse hiss, piston snap, stone footstep, bow twang]
- BGM Continuity: [Seamless continuation of established musical score from Clip 1, matching tempo, instrumentation, and mood]

**Anti-Artifact Negative Constraints:**
- [Standardized Negative Block: Strictly no 2D stick figures, no thin line limbs, no hollow circle heads, no photorealistic human skin, no non-voxel humanoid meshes, no hex codes, no visible on-screen text or subtitles]
```

---

### 4.3 Anti-Artifact Negative Constraints Catalog & Validation Rules

To permanently protect against video model hallucinations, the negative prompt block must contain four explicit protection categories:

```text
[NEGATIVE CONSTRAINTS]:
1. 2D & Stickman Banned: No 2D stick figures, no thin line limbs, no hollow circular heads, no flat unshaded sketch drawings, no monochrome line art, no wireframe limbs, no doodle characters.
2. Photorealism Banned: No photorealistic human skin, no realistic human faces, no skin pores, no realistic eyes or lips, no curved organic human anatomy, no non-voxel humanoid meshes, no live-action footage.
3. Voxel Geometry Banned: No smooth round spherical blocks, no organic curved terrain, no non-grid architecture, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects.
4. Interface & Artifacts Banned: No visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no hexadecimal color codes (#XXXXXX), no RGB notation, no extra limbs, no detached floating limbs.
```

#### Programmatic Regex Enforcement Rules:
- **Hex Code Regex**: `r"#[0-9a-fA-F]{3,8}\b"` must return **0 matches** within all prompt bodies.
- **Banned Stickman Regex**: `r"\b(stickman|stick figure|hollow circular head|thin black exposed limbs|mitten-shaped palms|Zeke)\b"` must return **0 matches** across the entire skill and contract.
- **On-Screen Text Directive Regex**: Prompts must explicitly include `"Audio voiceover only, strictly no speech bubbles, no dialogue boxes"`.

---

### 4.4 Production Prompt Templates Across the 3 Minecraft Styles

#### Template 1: Style M1 (Classic Voxel Adventure)
*Reference: `media_1794404373623_f31ed272.jpg` & Video `haYCZGLx140`*

```markdown
### Clip 1 Prompt — Overworld Mob Confrontation (Style M1)

**Output Specification:**
- Duration: 10 seconds | Aspect Ratio: 9:16 | Resolution: 1080p | 24 FPS | Synchronized Audio Track

**Tier 1: [ENVIRONMENT & BIOME]**
- Voxel Biome & Setting: Minecraft Overworld Plains biome; authentic 1-meter voxel grid terrain with vibrant grass blocks.
- Architecture & Block Palette: Rustic wooden and cobblestone cabin exterior featuring stripped oak log corner pillars, oak wood plank walls, mossy cobblestone foundation, small glass pane window, and dark oak door frame. Distant blocky oak trees with pixelated foliage.
- Atmosphere & Particles: Clear bright high-key midday sunlight, soft ambient breeze, crisp voxel horizon without fog.

**Tier 2: [CHARACTER RIG & VISUAL ANCHOR]**
- Visible Roster: Steve, Canonical Creeper mob, and Custom Hoodie Companion facing a cabin defender.
- Model & Mesh Geometry: Standard Minecraft box proportions (Head 8x8x8, Torso 8x12x4, Limbs 4x12x4 pixels). Steve in iconic cyan short-sleeve shirt and dark blue denim trousers. Creeper with mottled lime-green voxel texture and four stubby square feet. Companion in black hoodie with crimson red lining and red cuffs.
- Articulation & Deformation: Classic rigid vanilla block joint articulation with rotational pivots at shoulders and hips; crisp box edges without organic mesh bending.
- Facial Plane Articulation: Canonical flat pixel eyes with micro-pupil tracking; Creeper with iconic hollow dark frowning mouth pattern.
- Held Items & Equipment: Steve holding an iron sword with metallic pixel texture.

**Tier 3: [CAMERA CHOREOGRAPHY]**
- Cinematic Shot Type: High-Angle Over-The-Shoulder (OTS) Standoff.
- Camera Path & Motion: Camera elevated at 2.5 meters behind Steve and Creeper shoulders, tilted down at 22 degrees toward the cabin doorway, performing a slow cinematic push-in.
- Lens, Depth of Field & Safe-Zone: 35mm lens, deep depth of field keeping all foreground mob shoulders and background doorway razor sharp; upper-third framing clear for kinetic captions.

**Tier 4: [ACTION BLOCKING]**
- `[0–3s]`: Steve and the Creeper stand side-by-side in front of the cobblestone hut, confronting the defender in the doorway who raises his hands in surprise.
- `[3–7s]`: The Creeper steps forward two blocks, beginning to flash with an intermittent white pulsating glow; Steve raises his iron sword to block, shifting into a combat stance.
- `[7–10s]`: The Creeper expands slightly in pre-detonation swelling; the defender ducks behind the oak door as Steve takes a sudden evasive leap backward.

**Tier 5: [RENDER & LIGHTING]**
- Render Engine Aesthetic: 3D Minecraft Animation, authentic Complementary Shaders aesthetic, crisp nearest-neighbor 16x16 pixel textures on all voxel surfaces.
- Lighting & Shading: High-key warm sunlight from upper-left, sharp 90-degree ambient occlusion contact shadows beneath character feet and under cabin eaves, white pulsating emissive light from Creeper core.
- Color Palette (Natural Language): Emerald grass green, deep sky cyan, weathered cobblestone gray, warm honey oak, bright lime green, and crimson red accents. Strictly no hex codes.

**Audio & Voiceover Integration:**
- Dialogue / VO Line: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. "When you hire a Creeper for home security, you don't negotiate overtime. You just run."
- Voice Profile Lock: Confident witty male gamer narrator (mid-20s, neutral American accent, energetic punchy delivery, dry studio treatment).
- Synchronized SFX: Heavy dirt footsteps, sword unsheath metallic scrape, iconic Creeper fuse hiss `ssssss`.
- BGM Continuity: Upbeat chiptune-orchestral hybrid score with punchy 128 BPM groove beginning on beat 1.

**Anti-Artifact Negative Constraints:**
- Strictly no 2D stick figures, no thin line limbs, no hollow circular heads, no flat unshaded sketch drawings, no photorealistic human skin, no non-voxel humanoid meshes, no smooth round spherical blocks, no hex codes, no visible on-screen text, no subtitles, no speech bubbles.
```

---

#### Template 2: Style M2 (Expressive Character Comedy)
*Reference: `media_1794404424503_030ec1f3.jpg` & Video `QBhz0PQg6Fo`*

```markdown
### Clip 1 Prompt — Domestic Cake Mishap (Style M2)

**Output Specification:**
- Duration: 10 seconds | Aspect Ratio: 9:16 | Resolution: 1080p | 24 FPS | Synchronized Audio Track

**Tier 1: [ENVIRONMENT & BIOME]**
- Voxel Biome & Setting: Domestic cozy voxel interior; stylized bedroom/living room setting.
- Architecture & Block Palette: Warm cream pastel striped wallpaper, polished dark spruce wood plank floor, sage-green wooden wardrobe in background, soft patterned carpet rug, round white ceramic plate on floor holding a voxel cake slice.
- Atmosphere & Particles: Warm indoor morning ambient illumination, subtle dust motes floating in sunbeam, soft depth-of-field blur on background furniture.

**Tier 2: [CHARACTER RIG & VISUAL ANCHOR]**
- Visible Roster: Leo (Stylized 3D Minecraft Teen) and Companion Tuxedo Cat mob.
- Model & Mesh Geometry: Custom 3D rigged Minecraft character; layered extruded brown hair bangs with volumetric depth; wearing a vibrant teal and magenta horizontal striped hoodie with red hood lining, and dark indigo denim trousers. Tuxedo Cat with black-and-white blocky coat, green pixel eyes, and pink block nose.
- Articulation & Deformation: Smooth deforming joint bending at elbows and knees (organic curvature without mesh clipping); fluid spine rotation; articulated cat paws.
- Facial Plane Articulation: Expressive 3D floating rectangular eyebrows angled sharply in shock; wide cyan animated eyes with responsive pupils; recessed 3D open-mouth cavity with dark interior.
- Held Items & Equipment: None (hands free, gesturing expressively).

**Tier 3: [CAMERA CHOREOGRAPHY]**
- Cinematic Shot Type: Expressive Comedy Medium Two-Shot with Rapid Punch-In.
- Camera Path & Motion: Medium low-angle shot framed from waist-up with floor plate visible; at second 03.5, camera executes a rapid 1.25x snap-zoom directly onto Leo's shocked facial expression.
- Lens, Depth of Field & Safe-Zone: 50mm portrait lens, sharp focus on Leo and the cat, creamy soft bokeh on background wardrobe; upper-third (`y = 20–30%`) kept clear of character eyes for kinetic text overlay.

**Tier 4: [ACTION BLOCKING]**
- `[0–3s]`: Leo sits on his knees on the rug, smiling proudly down at the cake plate, gently adjusting the plate with his hand.
- `[3–7s]`: The tuxedo cat suddenly darts out from behind the green wardrobe, extending a white paw toward the cake; Leo's eyebrows shoot upward, his jaw drops into an open `OO` shape, and both hands slap onto his cheeks in comic horror.
- `[7–10s]`: The cat lunges forward, snapping the entire cake slice into its jaws; Leo flails his arms frantically in the air with wide comic eyes as the plate spins empty on the floor.

**Tier 5: [RENDER & LIGHTING]**
- Render Engine Aesthetic: High-end 3D Minecraft character animation, Blender Cycles ray-traced shader style, soft subsurface scattering on character skin.
- Lighting & Shading: Warm directional key light from front-left, gentle golden rim lighting highlighting hair extrusions, soft ray-traced ambient occlusion under cat paws and rug edges.
- Color Palette (Natural Language): Warm cream, honey spruce brown, pastel sage green, electric magenta, vibrant teal, pure white, and velvet black. Strictly no hex codes.

**Audio & Voiceover Integration:**
- Dialogue / VO Line: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. "I spent four whole in-game days baking this cake. But someone else had reservations."
- Voice Profile Lock: Warm expressive female storyteller (mid-20s, friendly conversational tone, dynamic comedic inflection, clean studio recording).
- Synchronized SFX: Floorboard creak, gentle ceramic plate spin, sudden comedic cartoon gasp, playful cat `mrrp` chirp.
- BGM Continuity: Playful acoustic guitar with light pizzicato violin rhythm established seamlessly at 115 BPM.

**Anti-Artifact Negative Constraints:**
- Strictly no 2D stick figures, no thin line limbs, no hollow circular heads, no flat unshaded sketch drawings, no photorealistic human skin, no non-voxel humanoid meshes, no smooth round spherical blocks, no hex codes, no visible on-screen text, no subtitles, no speech bubbles.
```

---

#### Template 3: Style M3 (Cyberpunk Action Parable)
*Reference: `media_1794404464964_2797a2c7.jpg` & Video `P5qXlUZThAw`*

```markdown
### Clip 1 Prompt — Neon Alleyway Tactical Standoff (Style M3)

**Output Specification:**
- Duration: 10 seconds | Aspect Ratio: 9:16 | Resolution: 1080p | 24 FPS | Synchronized Audio Track

**Tier 1: [ENVIRONMENT & BIOME]**
- Voxel Biome & Setting: Dystopian Cyber-Voxel City alleyway; gritty urban Minecraft environment.
- Architecture & Block Palette: Weathered red brick voxel walls, polished light-gray quartz pavement, exposed iron conduit pipes, dark obsidian corner blocks, cracked cobblestone curbing.
- Atmosphere & Particles: Overcast stormy skybox with dramatic clouds, drifting volumetric atmospheric mist, glowing neon cyan reflections on wet quartz pavement, subtle heat shimmer near rifle core.

**Tier 2: [CHARACTER RIG & VISUAL ANCHOR]**
- Visible Roster: Protagonist BatPunkGirl (Jennifer).
- Model & Mesh Geometry: Custom anime-cyberpunk Minecraft skin model; dual-tone split-dyed hair (pastel blonde on right, pastel magenta on left) with 3D extruded bangs and an asymmetrical yellow 3D star hairpin; black tailored blazer over collared maroon inner shirt with red tie; red-and-black plaid flannel shirt tied around waist; charcoal slim trousers.
- Articulation & Deformation: Smooth deforming joints at elbows and knees; two-handed rifle grip with left arm forward on barrel handguard and right hand on trigger grip; dynamic wide-stance combat posture.
- Facial Plane Articulation: Stylized high-contrast eyes with glowing cyan emissive irises; sharp feline eyelashes; confident smirk; purple diamond cheek tattoo.
- Held Items & Equipment: Custom 3D voxel sci-fi energy sniper rifle; matte-black chassis, glowing cyan internal energy cell, neon lime-green power conduits, yellow optical sight.

**Tier 3: [CAMERA CHOREOGRAPHY]**
- Cinematic Shot Type: Dramatic Low-Angle Dutch Hero Shot.
- Camera Path & Motion: Camera positioned at hip level (0.8m height), tilted upward at 30 degrees, rolled with a 7-degree Dutch angle; slow dynamic tracking push forward along the rifle barrel vector.
- Lens, Depth of Field & Safe-Zone: 24mm wide cinematic lens; razor-sharp focus on BatPunkGirl and glowing energy rifle; shallow cinematic depth of field blurring the background brick alleyway; upper-third cleared for title overlay.

**Tier 4: [ACTION BLOCKING]**
- `[0–3s]`: BatPunkGirl steps onto a wet quartz block, sweeping her glowing energy rifle into the frame along the lower-left to upper-right diagonal.
- `[3–7s]`: She locks her stance, peering through the yellow holographic sight; the rifle's cyan energy core pulses intensely, radiating electric lime conduits as plasma energy builds.
- `[7–10s]`: She tightens her finger on the trigger, a brilliant cyan particle flash gathering at the barrel tip; she gives a confident smirk into the camera right before the tactical shot.

**Tier 5: [RENDER & LIGHTING]**
- Render Engine Aesthetic: High-end 3D Minecraft cinematic render, ray-traced shaders with volumetric Bloom and Unreal Engine style post-processing on voxel geometry.
- Lighting & Shading: Moody dramatic lighting; strong low-angle cyan rim light along character silhouette, deep shadows in alley recesses, self-illuminated emissive weapon glow lighting character face and hands.
- Color Palette (Natural Language): Weathered brick red, dark obsidian charcoal, electric neon cyan, pastel blonde, pastel magenta, vivid lime green, and tartan plaid crimson. Strictly no hex codes.

**Audio & Voiceover Integration:**
- Dialogue / VO Line: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. "In this city, redstone doesn't just power machines. It decides who owns the night."
- Voice Profile Lock: Gritty determined young heroine (early 20s, cool confident timbre, controlled measured pace, cinematic close-mic presence).
- Synchronized SFX: Wet boot step on stone, high-tech energy capacitor whine powering up, digital optic sight click, low sub-bass hum.
- BGM Continuity: Dark cyberpunk synthwave track with heavy pulsing bassline and atmospheric reese synth starting at 100 BPM.

**Anti-Artifact Negative Constraints:**
- Strictly no 2D stick figures, no thin line limbs, no hollow circular heads, no flat unshaded sketch drawings, no photorealistic human skin, no non-voxel humanoid meshes, no smooth round spherical blocks, no hex codes, no visible on-screen text, no subtitles, no speech bubbles.
```

---

### 4.5 Complete Proposed Content for Rewriting `omni-flash-prompt-contract.md`

Below is the exact, complete drop-in text ready for the Worker agent to implement in `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`:

```markdown
# Minecraft 3D Omni Flash Production Prompt Contract

Use this contract only after explicit user approval of Phase A. Refer to `references/style-catalog.md` for full visual style specifications and character DNA locks. Apply `references/voice-continuity.md` to every style; visual-style overrides never replace its complete video-level voice and audio profile.

This contract governs the production of high-fidelity, deterministic prompt packages for 3D Minecraft Video generation across modern text-to-video diffusion engines (such as Gemini Omni Flash, Runway Gen-3, and Sora). Every generated prompt must strictly adhere to the **5-Tier Prompt Generation Architecture** and the **Anti-Artifact Negative Constraints**.

---

## 1. Production Package Order

Deliver the production package in this exact order:

1. **Global Continuity Block**: Video-level locks (aspect ratio, duration, chosen Minecraft style, character roster, biome palette, voice profile lock, audio arc).
2. **N Standalone 5-Tier Generation Prompts**: Where N = target duration / 10 (e.g., exactly 3 clips for 30s Shorts; exactly 6 clips for 60s).
3. **Shot-to-Shot Stitching & Continuity Guide**: Spatial anchors, block coordinate continuity, motion vector handoffs, and audio crossfade cues between clips.
4. **Voice and Audio Continuity Note**: Verification of frozen voice profile, native Minecraft sound effects, and continuous background music score.

---

## 2. Global Continuity Block

State the chosen aspect ratio (`9:16` vertical mobile or `16:9` cinematic widescreen), total video duration, selected Minecraft style (**Style M1: Classic Voxel Adventure**, **Style M2: Expressive Character Comedy**, or **Style M3: Cyberpunk Action Parable**), character rig anchors, biome/interior definition, narrator identity, and audio arc.

Treat this block as a review summary; each individual clip prompt must still repeat all critical locks.

---

## 3. The 5-Tier Standalone Prompt Structure

Every standalone clip prompt must follow this standardized schema:

### Header: Output Specification
- **Duration**: Exactly 10 seconds.
- **Aspect Ratio**: Locked to `9:16` (default for mobile Shorts) or `16:9` (cinematic widescreen).
- **Target Resolution & FPS**: 720p/1080p at 24 FPS.
- **Audio Synchronization**: Synchronized audio track instruction.

### Tier 1: [ENVIRONMENT & BIOME]
- **Voxel Biome & Setting**: Name the exact Minecraft biome or interior (e.g., Plains, Taiga, Desert, Nether, Cyber-Voxel Alley, Cozy Domestic Voxel Interior).
- **Architecture & Block Palette**: Specific voxel materials aligned to the 1-meter grid (e.g., rustic oak logs, stripped spruce planks, mossy cobblestone, red brick, smooth quartz, glass panes).
- **Atmospheric Phenomena**: Lighting conditions and particle effects (e.g., clear midday sun, torch smoke embers, floating dust motes, morning god rays, rain streaks, volumetric neon mist).

### Tier 2: [CHARACTER RIG & VISUAL ANCHOR]
- **Visible Roster**: Explicit character names and model types (Steve 4px box, Alex 3px slim, Custom 3D Rigged Skin, Vanilla Mobs).
- **3D Extruded Secondary Geometry**: Explicitly describe layered hair bangs, hoodie rims, blazer lapels, and tied waist accessories extruded 0.5–1.0 voxels above the base mesh.
- **Articulation & Deformation**:
  - *Style M1*: Rigid classic vanilla joint rotation at shoulders and hips.
  - *Styles M2 & M3*: Smooth deforming joint bending at elbows and knees without block clipping or mesh tearing.
- **Facial Plane Articulation**: 3D rectangular eyebrows (tilting for shock/concern), eye pupil tracking, and recessed 3D mouth cavity for phoneme lip-sync.
- **Held Items & Props**: Iron sword, custom 3D sci-fi energy rifle, ceramic plate, etc.

### Tier 3: [CAMERA CHOREOGRAPHY]
- **Cinematic Shot Type**: Strictly select from the 5 Mandatory Cinematic Shots:
  1. *Low-Angle Dutch Hero Shot*: Hip height, tilted up 25°–35°, with 5°–8° Dutch roll along dynamic diagonal lines.
  2. *Over-The-Shoulder (OTS) Standoff*: Elevated eye+0.5m behind character triad looking down at target.
  3. *Expressive Comedy Medium*: Waist-up framing with prop floor plane visible, ready for comedic reaction.
  4. *Rapid Punch-In*: Instant 4-frame snap zoom from medium directly into character extreme close-up.
  5. *Isometric Tactical Bird's-Eye*: 45° elevated wide shot of a 10x10 block arena for base defense/traps.
- **Camera Path & Motion**: Smooth forward dolly push, lateral tracking, stationary tripod lock, or orbital crane.
- **Lens, Depth of Field & Safe-Zones**: Focal length (24mm wide, 35mm dynamic, 50mm portrait), shallow depth of field specifications, and strict compliance with 9:16 upper-third safe-zones.

### Tier 4: [ACTION BLOCKING] (Three Chronological Beats)
- `[0–3s]` (Premise / Hook): Inherit initial pose and spatial coordinates from preceding clip; establish immediate premise or conflict.
- `[3–7s]` (Escalation / Core Interaction): Active character movement, tool swinging, weapon aiming, cat pouncing, mob confrontation. Strictly no static idle standing.
- `[7–10s]` (Climax / Transition State): Dramatic physical climax, shock reaction, weapon blast, or freeze posture preparing handoff to the next shot.

### Tier 5: [RENDER & LIGHTING]
- **Render Engine Aesthetic**: 3D Minecraft animation, Blender Cycles / Complementary Shaders aesthetic, clean voxel geometry without polygon smoothing on blocks.
- **Lighting & Shading**: Directional sunlight, warm point lights from torches, ray-traced ambient occlusion in block crevices and under character feet, volumetric god rays, emissive weapon blooms.
- **Color Palette in Natural Language ONLY**: Use descriptive color words only (honey gold, deep cyan, lime green, weathered rust red). Strictly NO hexadecimal (`#FFFFFF`) or RGB notation.

### Audio & Voiceover Integration
- **Dialogue / VO Line**: Explicitly declare: `Audio voiceover only, strictly no speech bubbles, no dialogue boxes.` Insert the exact English narration (18–25 words per 10s clip).
- **Voice Profile Lock**: Verbatim repetition of the frozen English voice block from `voice-continuity.md` (identity, age, timbre, delivery, tempo, recording treatment).
- **Synchronized SFX**: Minecraft native sound effects (creeper fuse, cat purr, chest open, wooden door creak, stone footstep, bow twang, explosion).
- **BGM Continuity**: Seamless continuation of the musical score established in Clip 1.

### Anti-Artifact Negative Constraints Block
Every prompt must include the full standardized negative block below.

---

## 4. Anti-Artifact Negative Constraints

Always append this exact negative constraint block to every generation prompt:

```text
[NEGATIVE CONSTRAINTS]: Strictly no 2D stick figures, no thin line limbs, no hollow circular heads, no flat unshaded sketch drawings, no monochrome line art, no wireframe characters. Strictly no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes. Strictly no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects. Strictly no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays. Strictly no hexadecimal color codes (#XXXXXX), no RGB notation, no extra limbs, no detached floating limbs.
```

---

## 5. Style Pacing & Aspect Ratio Rules

### 9:16 Vertical Mobile Video (YouTube Shorts, TikTok, Reels)
- **Target Duration**: Exactly 30s (3 clips) or 60s (6 clips).
- **Fast Visual Pacing**: Action events must refresh every **1.5 to 2.5 seconds**.
- **Safe-Zone Locks**:
  - Keep character faces and critical actions between **15% and 75%** screen height.
  - Subtitle safe-zone: Upper-third (`y = 18–30%`). Never place critical props or text in the bottom 25% (obstructed by platform UI).

### 16:9 Horizontal Cinematic Video (Cinematic YouTube)
- **Target Duration**: 60s (6 clips), 90s (9 clips), or 180s+ episodic.
- **Cinematic Pacing**: Visual events breathe over **3.0 to 5.0 seconds**.
- **Composition**: Rule of Thirds lateral staging, sweeping horizontal dolly and crane paths.

---

## 6. Multi-Clip Continuity & Stitching Protocol

1. **Spatial Coordinates Lock**: Note the exact block coordinates and orientation of characters at `[07–10s]` of Clip N, and inherit them at `[00–03s]` of Clip N+1.
2. **Prop & Held Item Persistence**: If a character draws an iron sword or energy rifle in Clip 1, it must be held in the identical hand and orientation in Clip 2 unless a concrete stowing action was depicted.
3. **Audio Crossfades**: BGM must be continuous without volume drops at edit cuts; voiceover lines must conclude at least 0.4s before the 10.0s boundary to prevent clipping.

---

## 7. Phase B Audit & Verification Checklist

Before releasing any Phase B prompt package, verify:
- [ ] User gave explicit approval of Phase A storyboard.
- [ ] Exactly N standalone prompts are present (N = duration / 10).
- [ ] Every prompt adheres strictly to the 5-Tier architecture (`[ENVIRONMENT & BIOME]`, `[CHARACTER RIG & VISUAL ANCHOR]`, `[CAMERA CHOREOGRAPHY]`, `[ACTION BLOCKING]`, `[RENDER & LIGHTING]`).
- [ ] Action blocking is divided into `[0–3s]`, `[3–7s]`, and `[7–10s]`.
- [ ] Camera choreography specifies one of the 5 mandatory cinematic shots.
- [ ] Dialogue is audio-only (`Audio voiceover only, strictly no speech bubbles, no dialogue boxes`).
- [ ] Word count is within 18–25 words per 10s clip.
- [ ] Color palette uses natural language descriptive terms only.
- [ ] ZERO hexadecimal color codes (`#`) or RGB vectors are present in prompt bodies.
- [ ] ZERO stickman terms (`stickman`, `hollow head`, `thin black limbs`, `mitten palms`, `Zeke`) are present.
- [ ] Anti-artifact negative block is fully populated in every clip.
- [ ] Frozen voice profile block is repeated verbatim across all clips.
```

---

## 5. Verification Method

To independently verify the completeness, correctness, and adherence of this specification:

1. **Schema & 5-Tier Completeness Check**:
   - Inspect Section 4.2 and Section 4.5 above to verify that all five tiers (`[ENVIRONMENT & BIOME]`, `[CHARACTER RIG & VISUAL ANCHOR]`, `[CAMERA CHOREOGRAPHY]`, `[ACTION BLOCKING]`, `[RENDER & LIGHTING]`) are explicitly codified with sub-field requirements.
2. **Style Coverage Check**:
   - Confirm that Section 4.4 provides complete, production-ready prompt templates for all three styles:
     - Style M1 (Classic Voxel Adventure: Steve, Creeper, Cabin).
     - Style M2 (Expressive Character Comedy: JJ/Leo, Tuxedo Cat, Domestic Bedroom).
     - Style M3 (Cyberpunk Action Parable: BatPunkGirl, Custom Sci-Fi Rifle, Neon Alley).
3. **Zero Stickman Residue Check**:
   - Run a regex search across the proposed text in Section 4.5 for banned terms: `stickman`, `stick figure`, `hollow circular head`, `thin black exposed limbs`, `mitten-shaped palms`, `Style 1 Classic`, `Style 2A`, `Style 2B`, `Beanie Zeke`. Confirm **0 matches**.
4. **Zero Hex Code Check**:
   - Run regex `#[0-9a-fA-F]{3,8}` across prompt bodies in Section 4.4 to confirm that only descriptive natural-language color words are used.
5. **Downstream Worker Readiness**:
   - Downstream Worker agent for Milestone M1 can directly take Section 4.5 and overwrite `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md` with zero ambiguity.

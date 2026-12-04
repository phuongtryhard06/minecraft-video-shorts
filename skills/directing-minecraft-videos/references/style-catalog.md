# Style Catalog: 3D Minecraft Visual Styles & Directorial Specifications

This catalog defines the authoritative 3D visual styles for the Minecraft Video Director, including character DNA locks, mesh extrusion layers, deforming joint rigs, voxel environment grid rules, 5-core camera choreographies, and negative prompt constraints.

---

## 1. Style Matrix Overview

| Style Key | Style Name | Target Genre | Character Rigging & Skin Rules | Environment & Voxel Palette | Lighting & Render Atmosphere | Primary Camera Language |
|---|---|---|---|---|---|---|
| **Style M1** | **Classic Voxel Adventure (经典方块冒险)** | Survival lore, mob encounters, village parables, game mechanics lore | Canonical box limbs, 16x16 texel skins (Steve, Alex, Creepers, Villagers). Rigid hinge articulation; flat eye textures with micro-pupil tracking. | Pure voxel geometry: Oak wood, cobblestone, grass blocks, torches, iron golems, vanilla Overworld biomes. | High-key outdoor daylight, soft ground contact shadow discs, campfire/torch point light glow, clear or blocky-cloud sky. | Over-The-Shoulder (OTS) Standoff, elevated 3/4 group confrontation framing. |
| **Style M2** | **Expressive Character Comedy (表情动画喜剧 - Maizen/Aphmau)** | High-retention narrative comedy, relatable gamer dilemmas, pet antics, domestic banter | Smooth bendable limbs (curved elbows/knees), 3D extruded hair geometry, expressive 3D eyebrows, articulated mouth cavity with phoneme lip-sync. | Stylized voxel or hybrid domestic interiors (wallpaper, polished wood floors, blocky pets like cats/wolves, colorful toy props). | High-end 3D ray-traced lighting: Soft ambient occlusion, warm directional key light, gentle rim light, subtle depth of field (DoF). | Expressive Comedy Medium (Two-Shot / Reaction), Rapid Punch-In snap-zooms. |
| **Style M3** | **Cyberpunk Action Parable (赛博动作传奇 - Batworld/Sci-Fi)** | High-octane action, superhero/gang rivalries, sci-fi thrillers, tactical showdowns | Custom 3D extruded skins (split-dye hair, layered jackets, tied waist flannel), glowing emissive irises, custom 3D voxel energy weapons and tactical rifles. | Urban voxel alleyways, weathered red brick masonry, smooth quartz tiled plazas, neon accents, overcast or stormy photorealistic skybox. | Moody dramatic lighting: Low-angle rim light, glowing weapon conduits, volumetric light rays, shallow cinematic DoF. | Dramatic Low-Angle Dutch Hero Shot, dynamic corner-to-corner upward diagonals. |

---

<a id="style-m1"></a><a id="style-m1-classic-voxel-adventure"></a>
## 2. Style M1: Classic Voxel Adventure (经典方块冒险)

### 2.1 Target Genre & Narrative Scope
Survival parables, mob team-ups, base defense, wilderness exploration, and nostalgic sandbox mechanics. Preserves the authentic charm of canonical Minecraft while elevating cinematic staging and dramatic tension.

### 2.2 Character DNA Anchors

#### Canonical Steve DNA:
```text
Canonical 3D Minecraft Steve character with standard blocky proportions (8x8x8 head, 8x12x4 torso, 4x12x4 limbs). Wearing a vibrant short-sleeved cyan t-shirt, dark blue denim trousers, and gray blocky shoes. Dark brown pixelated block hair, neutral skin tone, and calm blue eyes with subtle pupil tracking. Rigid box limb articulation with classic Minecraft pivot rotation.
```

#### Canonical Creeper Mob DNA:
```text
Canonical 3D Minecraft Creeper mob with iconic pixelated lime-green mottled voxel texture, four stubby block feet at the base, and a sunken dark frowning facial pattern. Menacing stance with subtle rhythmic pneumatic body compression.
```

#### Custom Defender / Explorer DNA:
```text
3D Minecraft character in a black hoodie with crimson interior lining and red sleeve trims, dark charcoal pants, and red sneakers. Classic blocky limb proportions, expressive arched pixel eyebrows indicating alarm or resolve.
```

### 2.3 Environment & World Specification
- **Biome**: Overworld Plains / Village perimeter.
- **Voxel Architecture**: Rustic wooden and cobblestone hut constructed strictly on the 1-meter voxel grid. Corner pillars of stripped oak logs, walls of mossy cobblestone and oak wood planks, small glass-paned window with oak wood sill, overhanging pitched oak plank roof.
- **Ground Terrain**: Flat 1-meter grass block grid with native 16x16 pixel noise texture (vibrant grass green on top, earthy brown dirt on sides), gravel/dirt footpaths, distant rolling green hills with cubic oak trees.

### 2.4 Lighting & Atmospheric Shaders
- High-key midday diffuse sunlight casting crisp, soft-edged contact shadow discs beneath character feet.
- Warm amber point light glow from wall-mounted torches in block crevices.
- Rendering: Crisp nearest-neighbor voxel edges with no polygon smoothing, clear blue sky with stylized blocky white clouds.

### 2.5 Camera Staging: The OTS Standoff
- Camera positioned slightly above eye-level behind the confronting trio (Steve, Creeper, and black hoodie explorer) looking down at a 20°–25° angle toward the cabin doorway.
- Asymmetrical three-point foreground framing establishing immediate narrative tension.

### 2.6 Tested Generation Prompt Blueprint (Style M1)
```text
[STYLE]: Style M1 Classic Voxel Adventure (3D Minecraft Animation)
[ENVIRONMENT & BIOME]: Overworld Plains village clearing on a strict 1-meter voxel grid. A rustic cabin constructed of oak wood planks, mossy cobblestone foundations, stripped oak log support pillars, and an overhanging pitched wooden roof. Vibrant green grass block terrain under high-key midday sun.
[CHARACTER RIG & VISUAL ANCHOR]: Canonical 3D Minecraft Steve (8x8x8 head, 8x12x4 torso, 4x12x4 limbs) in cyan short-sleeved shirt and blue denim trousers with rigid box limb pivots; iconic pixelated lime-green Creeper mob with four stubby block feet; explorer companion in black hoodie with crimson lining. Canonical blocky proportions, rigid hinge joint articulation.
[CAMERA CHOREOGRAPHY]: Over-The-Shoulder (OTS) Standoff, 35mm standard lens, elevated camera at eye-level plus 0.5 meters looking down at a 22-degree tilt past Steve's right shoulder toward the cabin entrance.
[ACTION BLOCKING]: [0-3s] Steve, Creeper, and explorer approach the cabin entrance in a tense staggered formation, Steve raising a block hand in warning. [3-7s] The Creeper begins a rhythmic pneumatic compression hiss as the wooden cabin door slowly creaks inward. [7-10s] A shadowy silhouette steps back inside the doorway; Steve braces in a defensive stance as the camera pushes forward slightly.
[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles voxel aesthetic, high-key midday diffuse sunlight with sharp ground contact shadow discs, warm amber glow from interior wall torches, ray-traced ambient occlusion in block crevices, crisp 16x16 nearest-neighbor pixel textures.
[AUDIO & VOICEOVER]: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. VO: "Rule number one of the Overworld: when the front door is already open, you don't walk in." Synchronized SFX: Creeper pneumatic fuse hiss (ssssss...), creaking wooden door hinge, grassy dirt footsteps.
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth non-block spheres, no broken block geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

<a id="style-m2"></a><a id="style-m2-expressive-character-comedy"></a>
## 3. Style M2: Expressive Character Comedy (表情动画喜剧 - Maizen/Aphmau)

### 3.1 Target Genre & Narrative Scope
High-retention comedic shorts, domestic gamer dilemmas, pet mischief, cake/snack heists, and heartwarming slapstick. Designed specifically for vertical 9:16 mobile screens with expressive character performance.

### 3.2 Character Geometry & Advanced Deforming Rig

#### JJ / Animated Boy Character DNA:
```text
Stylized 3D animated Minecraft character with custom bendable joint rig. Wearing a cozy long-sleeve knit sweater with horizontal teal and magenta stripes, crimson hood lining, and dark indigo trousers with open-foot cuffs.
- 3D Extruded Hair: Volumetric layered brown hair geometry with distinct stepped fringe bangs framing the forehead.
- Articulated Face: Dynamic brown rectangular 3D eyebrows capable of expressive arching and tilting; large expressive cyan/blue eyes with dark pupils, white sclera, and blinking eyelids.
- Recessed Mouth Cavity: Deep 3D mouth cavity with dark interior allowing dynamic phonetic lip-sync and exaggerated comedic expressions.
- Smooth Bendable Joints: Curved organic elbow and knee bends using dual-quaternion deformation skinning, asymmetrical natural hand placement under chin, and flexible torso yaw/pitch.
```

#### Domestic Cat Companion Mob DNA:
```text
Canonical 3D Minecraft domestic tuxedo cat mob with sleek black-and-white coat, vivid green/teal pixel eyes, and a cute pink nose block. Dynamic articulated limbs capable of playful pouncing, crouching, and paw-swiping animations.
```

### 3.3 Environment & Staging Specification
- **Setting**: Cozy domestic bedroom / living room interior.
- **Furnishings**: Warm cream patterned wallpaper, polished oak wood plank flooring, pastel green wardrobe, soft-edged green armchair, decorative woven floor rug, and child toy props (wooden cash register, beach ball, framed wall art).
- **Key Props**: White ceramic food plate on the floor with a dark chocolate treat and colorful sprinkles.

### 3.4 Lighting & Render Pipeline
- High-end ray-traced 3D render engine (Blender Cycles / Unreal Engine 5 style).
- Warm directional key light streaming from front-left, gentle rim light tracing character hair extrusions, soft ambient occlusion in room corners.
- Subtle cinematic depth of field (DoF): Character and prop razor-sharp, background wall frames softly blurred.

### 3.5 Kinetic Typography Specification (Post-Production Layer)
- **Positioning**: Upper-third center (`y = 18%–25%` from top), anchored safely above character heads.
- **Font**: `Lilita One`, `Montserrat Black`, or heavy rounded display sans.
- **Color Styling**: Pure white fill with heavy 8px–10px solid black stroke outline and soft drop shadow. Accent punchlines in Golden Yellow or Electric Cyan.
- **Kinetic Motion**: 1–3 words per burst; scale-bounce pop-in on syllable activation (`scale 0.85 -> 1.15 -> 1.0` within 0.15s).

### 3.6 Tested Generation Prompt Blueprint (Style M2)
```text
[STYLE]: Style M2 Expressive Character Comedy (3D Minecraft Animation)
[ENVIRONMENT & BIOME]: Cozy domestic bedroom interior on a 1-meter voxel grid. Warm cream patterned wallpaper, polished oak wood plank flooring, a pastel green voxel wardrobe, a soft-edged green armchair, and a decorative woven floor rug. A round white ceramic plate sits on the floor holding a dark chocolate treat with colorful sprinkles.
[CHARACTER RIG & VISUAL ANCHOR]: JJ, a stylized 3D animated Minecraft character in a cozy knit long-sleeve sweater with horizontal teal and magenta stripes and dark indigo trousers. Volumetric 3D extruded brown hair bangs, dynamic expressive brown rectangular 3D eyebrows, wide cyan/blue eyes, recessed 3D mouth cavity, and smooth bendable elbow/knee joint deformation. Beside him is a canonical 3D Minecraft tuxedo cat mob with sleek black-and-white coat and vivid green pixel eyes.
[CAMERA CHOREOGRAPHY]: Expressive Comedy Medium (Two-Shot / Reaction), 50mm portrait lens with soft depth of field blurring the background wardrobe, framed at slight low-angle capturing characters from waist to head with floor props clearly visible in the lower primary action zone.
[ACTION BLOCKING]: [0-3s] JJ kneels on the woven rug with hands clamped to his cheeks, mouth dropping open in an exaggerated rectangular shock phoneme. [3-7s] The tuxedo cat stealthily extends a white blocky paw, swiping the chocolate treat off the plate with a quick flick. [7-10s] JJ flails his curved bendable arms in high-cadence comedic panic as the cat scampers away with the treat.
[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles ray-traced render, warm directional key light streaming from front-left, gentle rim light tracing character hair extrusions, soft ambient occlusion in room corners and beneath furniture, subtle cinematic depth of field.
[AUDIO & VOICEOVER]: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. VO: "I turned around for two seconds! Two whole seconds, and my entire snack strategy collapsed." Synchronized SFX: Cat inquisitive chirp (mrrp!), ceramic plate rattle, rapid scuttling paw taps on wood planks.
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth non-block spheres, no broken block geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

<a id="style-m3"></a><a id="style-m3-cyberpunk-action-parable"></a>
## 4. Style M3: Cyberpunk Action Parable (赛博动作传奇 - Batworld/Sci-Fi)

### 4.1 Target Genre & Narrative Scope
High-octane action, superhero/cyberpunk lore, tactical standoffs, futuristic redstone technology, and moral parables. Features dynamic camera angles and custom multi-layer sci-fi skins.

### 4.2 Protagonist DNA: "BatPunkGirl" (Jennifer)
```text
Custom anime-cyberpunk 3D Minecraft skin model "BatPunkGirl":
- Hair & Headwear: Split-tone hair with right side pastel blonde and left side pastel magenta/pink. 3D extruded volumetric bangs, side ponytails, and an asymmetrical yellow 3D star hair clip on the left temple.
- Face & Makeup: High-contrast stylized eyes with glowing cyan/teal emissive irises, sharp dark eyelashes, confident tactical smirk, and a purple diamond/rhombus cheek tattoo below the left eye.
- Wardrobe: Form-fitting black tailored blazer over a maroon collared inner shirt with white formal cuffs protruding past sleeves. Red-and-black buffalo plaid / tartan flannel shirt tied around the waist with 3D extruded knot geometry. Slim dark charcoal trousers.
- Articulation: Smooth elbow and knee bending with rigid two-handed weapon grip constraints.
```

### 4.3 Custom Sci-Fi Weapon & Props
```text
Custom 3D voxel energy sniper rifle held in an authentic two-handed dynamic firing stance (left hand gripping under-barrel handguard, right hand on rear trigger grip).
- Weapon Chassis: Matte-black geometric voxel frame with high-tech angles.
- Emissive Core: Glowing cyan plasma energy cell running along the receiver.
- Details: Neon lime-green power conduit rails and vivid yellow scope/stock accent blocks.
```

### 4.4 Environment & Atmospheric Worldbuilding
- **Setting**: Gritty urban voxel alleyway / tactical plaza.
- **Architecture**: Weathered red brick masonry walls, smooth light-gray quartz floor tiling, dark iron grating.
- **Skybox & Atmosphere**: Overcast, photorealistic cloudy skybox seamlessly composited with voxel horizon. Volumetric atmospheric mist and gentle rain particle motes.

### 4.5 Lighting & Visual Effects
- Dramatic high-contrast cinematic lighting with cool cyan and warm amber cross-keying.
- Low-angle rim light tracing the character's hair ponytails and blazer silhouette.
- Radiant bloom on the rifle's cyan energy core, neon green conduit rails, and glowing eye irises.

### 4.6 Camera Staging: The Dramatic Dutch Hero Shot
- Camera placed at hip height, tilted up 25°–35°, with a 5°–10° Dutch roll.
- Creates an aggressive upward diagonal line from the bottom-left toward the upper-right corner following the rifle barrel.

### 4.7 Tested Generation Prompt Blueprint (Style M3)
```text
[STYLE]: Style M3 Cyberpunk Action Parable (3D Minecraft Animation)
[ENVIRONMENT & BIOME]: Gritty urban voxel alleyway on a 1-meter grid with weathered crimson red brick masonry walls, smooth light-gray quartz floor tiles, and distant dark iron grating fire escapes under a dark overcast skybox. Soft atmospheric volumetric mist and gentle rain particle motes drifting across the ground plane.
[CHARACTER RIG & VISUAL ANCHOR]: BatPunkGirl (Jennifer), custom anime-cyberpunk 3D Minecraft character rig with split blonde and magenta extruded volumetric hair bangs, 3D yellow star hair clip, and glowing cyan emissive irises. Wardrobe features a tailored black blazer over a maroon collared inner shirt with white formal cuffs, a red-and-black plaid flannel shirt tied around the waist with 3D extruded knot geometry, and slim dark charcoal trousers. She holds a custom matte-black 3D voxel energy sniper rifle with a glowing cyan plasma core and neon lime-green power conduit rails in a rigid two-handed firing stance.
[CAMERA CHOREOGRAPHY]: The Dramatic Dutch Hero Shot, 24mm wide-angle lens, positioned at hip height (y ≈ 0.8m), tilted up 30 degrees with an 8-degree Dutch roll, creating an aggressive upward diagonal axis following the rifle barrel from lower-left to upper-right. Shallow cinematic depth of field.
[ACTION BLOCKING]: [0-3s] BatPunkGirl aims the custom energy sniper rifle along the upward diagonal vector, locking her glowing cyan gaze on an unseen rooftop target. [3-7s] Her eyes narrow in focus as the rifle's green power rails pulse with brilliant emissive bloom, charging the shot with a high-pitched energy whine. [7-10s] She unleashes a blinding cyan energy bolt down the alleyway, recoil gently flexing her bendable elbows as she breaks into a confident tactical smirk.
[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles ray-traced lighting, moody high-contrast cinematic lighting with cool cyan and warm amber cross-keying, low-angle rim light tracing hair ponytails and blazer silhouette, radiant emissive bloom on weapon core and conduit rails.
[AUDIO & VOICEOVER]: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. VO: "They thought controlling the redstone grid gave them the city. They forgot who built the circuits." Synchronized SFX: High-frequency plasma charge hum, explosive energy discharge crack, sizzling ozone rain drop dissipation.
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth non-block spheres, no broken block geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

## 5. Character Rigging & Skin Standards

### 5.1 Topology & Layering Hierarchy
1. **Base Cubic Mesh Layer**:
   - Standard Minecraft cubic dimensions: Head (8×8×8 units), Torso (8×12×4 units), Arms (4×12×4 units), Legs (4×12×4 units).
   - Serves as the primary deformation hull.
2. **Secondary 3D Extrusion Layer (Hat/Jacket/Armor Geometry)**:
   - Must exist as physical 3D geometry extruded 0.5 to 1.0 voxel units above the base mesh (not flat 2D texture paint).
   - Hair: Volumetric stepped bangs, layered sideburns, ponytails, and accessory clips (e.g. BatPunkGirl's star clip).
   - Clothing Accessories: Raised jacket collars, blazer lapels, wrist cuffs, and tied waist flannel shirts with physical thickness.
3. **Emissive Illumination Maps**:
   - Explicit self-illumination channels applied to glowing elements (cyan irises, energy weapon plasma cores, neon power rails, redstone lamps).

### 5.2 Articulation & Joint Physics
- **Rigid Hinge Articulation (Style M1)**:
   - Limbs rotate around single-axis shoulder and hip pivots. Preserves classic blocky game mechanics.
- **Deformable Smooth Articulation (Styles M2 & M3)**:
   - Elbows and knees feature dual-quaternion / smooth curve deformation, allowing organic 90°–130° flexion without polygon tearing.
   - Independent 2-point torso rotation: Chest yaw and pitch operate independently of the pelvic root for natural bending and breathing.
   - Hand blocks function as solid cubic blocks; weapon handles lock rigidly to hand palms with two-handed inverse kinematics (IK) constraints.

### 5.3 Facial Rigging Planes & Phonemes
- **Eyebrows**: Floating or surface-projected 3D pixel plates capable of 3-axis translation and rotation (alarm arch, furrowed anger, skeptical tilt).
- **Eyes**: Large expressive eyes (2×2 or 3×3 pixels) featuring independent pupil tracking, squint morph targets, and upper/lower eyelid blinks.
- **Mouth Cavity & Visemes (Style M2 & M3)**:
   - Recessed 3D mouth cavity supporting standard animation visemes:
     - `REST`: Neutral closed line.
     - `AA`: Wide open rectangular drop for shock or shouting.
     - `EE`: Stretched wide grin or smirk showing teeth block.
     - `OO`: Small circular O-shape for surprise or whistling.
     - `MM`: Tight compressed line for determination or hesitation.
     - `CRINGE`: Asymmetrical wavy contour for comedic distress.

---

## 6. Voxel Environment & Worldbuilding Rules

### 6.1 1-Meter Grid Discipline & Scale
- All environmental surfaces (walls, floors, ceilings, stairways, doorways) must strictly snap to the 1-meter voxel grid.
- Structural elements maintain exact Minecraft proportions: doorways are 1×2 blocks, windows are 1×1 or 1×2 blocks, walls are integer block thicknesses.

### 6.2 Texture Fidelity & Resolution
- Environmental blocks must exhibit authentic 16×16 or faithfully upscaled 32×32 pixel nearest-neighbor textures.
- Bilinear or trilinear filtering that causes blurry, muddy surfaces is strictly banned; block pixel art must remain razor-sharp.

### 6.3 Biome Palette Specifications
- **Overworld Plains (Style M1)**:
  - Vibrant grass block top, rich earth brown dirt side, warm oak wood planks, stripped oak log pillars, gray mossy cobblestone.
  - Atmosphere: Sunny, open, welcoming, natural.
- **Cozy Domestic Interior (Style M2)**:
  - Soft cream patterned wallpaper, warm polished oak planks, pastel green painted wood, decorative rug woven patterns.
  - Atmosphere: Warm, safe, intimate, comedic contrast.
- **Cyberpunk Urban Alley (Style M3)**:
  - Weathered crimson red brick, smooth light-gray quartz tiles, matte-black iron bars, glowing cyan/green neon conduits.
  - Atmosphere: Gritty, rainy, high-contrast, tactical.

### 6.4 Lighting & Atmospheric Shading
- **Outdoor Sun/Moon**: Directional sunlight with sharp cast shadows and subtle atmospheric scattering.
- **Indoor Point Lights**: Torches, lanterns, and redstone lamps emit warm amber falloff with soft ambient occlusion in block crevices.
- **Volumetric Atmosphere**: Subtle god rays filtering through forest leaves or alleyway mist.

---

## 7. Mandatory Camera Grammar (The 5 Core Cinematic Shots)

Vertical 9:16 video generation requires specialized focal lengths and camera vectors to maximize mobile immersion and prevent awkward edge clipping:

```text
+------------------------------------------+
|  [SAFE MARGIN: Top 15% - Captions]       |
|      Kinetic Subtitles ("LOOK!")         |
+------------------------------------------+
|                                          |
|         PRIMARY ACTION ZONE (15%-75%)    |
|    - Expressive 3D Face & Eyes           |
|    - Hand Gestures / Weapon Aim          |
|    - Dynamic Diagonal Framing            |
|                                          |
+------------------------------------------+
|  [SECONDARY ZONE: Props / Pets / Floor]  |
|    - Plate with Cake / Stalking Cat      |
+------------------------------------------+
|  [SAFE MARGIN: Bottom 25% - UI Platform] |
|      (Clear of essential focus)          |
+------------------------------------------+
```

### The 5 Mandatory Shot Types:

1. **The Dramatic Dutch Hero Shot**:
   - **Position & Angle**: Camera positioned at hip level (y ≈ 0.8m), tilted up 25°–35°, with a 5°–10° Dutch roll.
   - **Lens**: 24mm wide angle.
   - **Directorial Intent**: Establishes power, readiness, and epic scale. Emphasizes diagonal lines along weapons (e.g. BatPunkGirl's rifle) toward the top corner.

2. **The Over-The-Shoulder (OTS) Standoff**:
   - **Position & Angle**: Elevated camera (eye height + 0.5m) behind 2–3 foreground characters, looking down at a 20°–25° down-tilt.
   - **Lens**: 35mm standard lens.
   - **Directorial Intent**: Establishes group confrontations, mob ambushes, and spatial tension between characters and structures.

3. **The Expressive Comedy Medium (Two-Shot / Reaction)**:
   - **Position & Angle**: Eye-level or slight low-angle, framing characters from waist to head with ground plane visible.
   - **Lens**: 50mm portrait lens with soft depth of field.
   - **Directorial Intent**: Dialogue delivery, character shock, and domestic comedy interactions between characters and pets.

4. **The Rapid Punch-In (Impact Zoom)**:
   - **Position & Angle**: Instant 4-frame snap-zoom from medium shot into an Extreme Close-Up (ECU) on character eyes or open mouth.
   - **Lens**: 85mm portrait telephoto (or equivalent instant focal snap from 50mm medium to 85mm extreme close-up tight framing).
   - **Directorial Intent**: Accentuates comic disbelief, catastrophic failures, sudden plot twists, or explosive reveals.

5. **The Isometric Tactical Bird's-Eye**:
   - **Position & Angle**: Elevated 45° angle overview capturing a 10×10 block radius.
   - **Lens**: 85mm orthographic/telephoto compression.
   - **Directorial Intent**: Illustrates base defense layouts, redstone routing, mob trap setups, and tactical spatial navigation.

---

## 8. Universal Audio Continuity & SFX Contract

### 8.1 Voice Profile Lock
All clips within a video production must repeat one complete, approved Voice Profile from `references/voice-continuity.md`.
- Dialogue delivery must be audio-only (strictly no visual speech bubbles or text boxes).
- Character voice profiles must maintain locked age, timbre, delivery pace (approx. 130–140 WPM), and studio recording treatment across all shots.

### 8.2 Synchronized Minecraft SFX Integration
Prompts must specify authentic, synchronized native Minecraft sound effects:
- **Mob SFX**: Creeper fuse hiss (`ssssss...`), cat inquisitive chirp (`mrrp!`), deep cat purr, zombie groan, skeleton bone rattle.
- **Mechanical SFX**: Piston extension snap, chest latch click, wooden door creak, TNT ignition sizzle.
- **Action SFX**: Sword swing whoosh, arrow release twang, ceramic plate rattle, block break crunch, water splash.

### 8.3 BGM Continuity Lock
- **Clip 1**: Establishes the primary musical theme (playful acoustic guitar/pizzicato strings for Comedy, high-energy chip-hop for Adventure, or dark synthwave for Cyberpunk).
- **Clips 2–N**: Seamlessly continues the established BGM at identical tempo, key, and instrumentation without jarring audio jumps.

---

## 9. Timed Synchronized Visual Beats (10-Second Clip Standard)

Every generated prompt must partition its 10-second duration into three distinct, synchronized narrative beats:

```text
Timed Synchronized Visual Beats:
- [0–3s] (Audio VO: "..."): [Hook & Setup — Character enters or inherits momentum from previous shot; initial pose established]
- [3–7s] (Audio VO: "..."): [Escalation & Physical Action — Character interacts with environment, mobs, or props; core conflict unfolds]
- [7–10s] (Audio VO: "..."): [Climax & Transition Anchor — Character delivers comedic or heroic payoff; outgoing physical motion bridges into next shot]
```

---

## 10. Prohibited Legacy 2D Terminology & Anti-Deformation Guards

### 10.1 Prohibited Legacy Visual Concepts
The following legacy visual concepts are obsolete and must never appear in any Minecraft prompt or reference file:
- 2D sketch drawings, flat wireframes, non-voxel circular geometry
- Hairline extremities, unshaded line geometry, disconnected line contours
- Flat unshaded backgrounds, pure monochrome canvas
- Hand-drawn sketch overlays or paper textures

### 10.2 Model Deformation Negative Constraints
Every 3D Minecraft generation prompt must end with this standardized negative prompt block:

```text
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth non-block spheres, no broken block geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

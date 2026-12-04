# Format Guide: 3D Narrative & Expressive Comedy Shorts (Style M2 — Maizen / Aphmau)

This reference guide establishes the authoritative production standard for **Style M2 (Expressive Character Comedy)**. Modeled after high-retention 3D Minecraft storytelling channels (such as *Maizen*, *Aphmau*, and companion gamer adventures), Style M2 combines expressive character acting, advanced deforming rigs, cozy domestic staging, pet mischief, and synchronized upper-third kinetic captions to maximize completion rates on YouTube Shorts and TikTok.

---

## 1. Visual Identity & Genre Scope

Style M2 transforms Minecraft into a vibrant, character-driven comedic stage:

- **Core Narrative Dynamic**: Relatable player routines interrupted by chaotic Minecraft physics, domestic mischief, food heists (cake, golden apples, cookies), pet rivalries, and expressive comedic arguments.
- **Visual Aesthetic**: Rich, colorful 3D voxel environments rendered with modern ray-traced lighting (warm directional keys, gentle rim highlights, soft contact shadows).
- **Prohibited Visual Tropes**: Absolutely NO 2D minimalist line drawings, hollow circle heads, stick limbs, monochrome sketches, or photorealistic non-voxel human models. Every character and environment item adheres to the 3D voxel grid.

---

## 2. Character Geometry & Advanced Deforming Rig

Style M2 moves beyond rigid vanilla box hinges, employing an advanced stylized deformation rig for nuanced character comedy:

### Protagonist DNA (e.g. JJ / Player Hero)
- **Base Proportions**: Stylized Minecraft cubic anatomy (Head 8×8×8, Torso 8×12×4, Arms 4×12×4, Legs 4×12×4).
- **3D Extruded Secondary Geometry (0.5–1.0 Voxels)**:
  - *Hair*: Volumetric textured bangs and swept-back locks extending 0.5–1.0 voxels above the base cubic skull, catching rim highlights.
  - *Wardrobe*: Cozy layered knit sweater with horizontal teal and magenta stripes and a crimson collar trim; cuff rims extending 0.5 voxels over wrists; straight-cut dark indigo denim trousers.
- **Smooth Bendable Rig Articulation**:
  - Elbows and knees utilize smooth dual-quaternion deformation skinning, bending naturally without block separation, angular tearing, or texture stretching.
  - Independent torso pitch and yaw allow leaning over tables, crouching in fear, or ducking under flying props.
- **Expressive Facial Feature Plane**:
  - *Eyebrows*: Articulated 3D rectangular blocks capable of arched alarm, skeptical slant, or furrowed confusion.
  - *Eyes*: Large expressive cyan-blue pixel eyes with independent pupil tracking (looking down at food, snapping wide in shock) and eyelid blinking.
  - *Recessed 3D Mouth Cavity*: Features dedicated viseme shapes for dialogue and comedic reaction:
    - `REST`: Subtle pleasant neutral smile.
    - `AA`: Wide-open drop-jaw scream of panic.
    - `EE`: Stretched teeth-clenching grimace.
    - `OO`: Small rounded O-mouth of astonishment.
    - `CRINGE`: Wavy asymmetrical grimace during awkward failure.

### Companion Mob DNA (Domestic Tuxedo Cat)
- **Geometry**: Canonical Minecraft domestic feline mesh with sleek black-and-white coat, white muzzle, chest bib, and four white paws.
- **Sensory Anchors**: Vivid emerald green pixel eyes with blinking lids, small pink triangular nose block, erect triangular ears that twitch toward sound.
- **Articulation**: Four articulated paw limbs capable of stealth stalking, playful pouncing, swatting objects off ledges, and running with tail held high.

---

## 3. Voxel Environment & Domestic Staging

Setting the scene on a strict 1-meter voxel grid provides spatial coherence for slapstick choreography:

- **Domestic Interior Palette**:
  - *Flooring*: Polished oak wood planks with subtle wood grain textures.
  - *Walls*: Striped cream wallpaper blocks with spruce log framing and glass pane windows letting in morning sunlight.
  - *Furnishings*: Soft pastel green wardrobe, wooden crafting table, furnace with glowing orange embers, a plush armchair with woven crimson cushions, and a colorful woven carpet rug centered on the floor.
  - *Kitchen Counter & Props*: Smooth quartz counters with ceramic plates, milk buckets, sugar jars, and a freshly crafted 3D multi-layered chocolate cake block topped with white frosting and red cherries.
- **Lighting & Shader Parameters**:
  - Blender Cycles / Complementary Shaders aesthetic with warm directional key light spilling through windows.
  - Gentle rim lighting (soft peach or light cyan) tracing hair extrusions and sweater hems.
  - Soft ambient occlusion in block crevices and under character feet.
  - Subtle depth of field (DoF) gently blurring background furniture while keeping the character and companion sharp.

---

## 4. Narrative Pacing & The 5-Stage Heartbeat for Comedy

Style M2 structures comedic shorts through the 5-Stage High-Completion Heartbeat Engine, calibrated for fast-paced 30s or 60s formats:

1. **Stage 1: Golden Hook (Macro Opening / 0–3s)**:
   - Immediate crisis or comedic discovery. JJ proudly places a freshly baked chocolate cake on the kitchen counter, declaring it his masterpiece.
2. **Stage 2: Disrupting Assumptions (Setup Subversion / 3–7s)**:
   - The player assumes the situation is safe. JJ turns to grab a fork—only to hear an inquisitive cat chirp (`mrrp!`). The tuxedo cat sits on the counter right beside the cake.
3. **Stage 3: Escalating Chaos (Mid-Video Tension / 10–20s)**:
   - JJ lunges forward to save the cake; the cat gracefully bats at the plate. A high-cadence domestic chase erupts as the cat vaults over chairs, knocking over flower pots and flour bags.
4. **Stage 4: Slapstick Climax (Peak Conflict Payoff / 20–25s)**:
   - Cat leaps for the high wardrobe; JJ dives with arms outstretched. The cake block flips in slow motion, landing squarely onto JJ's face. The camera snaps into a Rapid Punch-In close-up of JJ's shocked, frosted mouth (`CRINGE` viseme).
5. **Stage 5: Elevation & Interactive Discussion (Debate Outro / 25–30s)**:
   - The cat calmly licks a dollop of frosting off JJ's cheek while purring. Spoken outro hooks the audience: *"Has your Minecraft pet ever betrayed you like this? Tell me your worst pet disaster below!"*

---

## 5. Camera Choreography & Kinetic Typography

### Camera Grammar
1. **The Expressive Comedy Medium (Primary Framing)**:
   - 50mm portrait lens, eye-level waist-to-head framing. Keeps character hand gestures, facial expressions, and table-top props simultaneously visible.
2. **The Rapid Punch-In Impact Zoom (Punctuation Framing)**:
   - Instant 4-frame crash zoom from medium shot into an 85mm extreme close-up on the character's dropped jaw or the cat's guilty stare. Punctuates comedic sound effects.

### Kinetic Typography (Post-Production Layer)
- **Screen Placement**: Upper-third safe zone (`y = 18%–30%`), horizontally centered above character heads to avoid blocking facial acting or mobile platform UI.
- **Font Styling**: `Lilita One` or `Montserrat Black`, heavy all-caps display sans.
- **Color & Stroke**: Pure white fill (`#FFFFFF`) with a 10px solid black outline (`#000000`) and a subtle 4px drop shadow.
- **Scale-Bounce Animation**: Active spoken words pop in with a scale bounce (`0.85 -> 1.15 -> 1.0` in 0.15s), synchronized with spoken comedic punchlines.

---

## 6. Multi-Clip Prop & Spatial Continuity Protocol

To prevent model hallucination across 10-second clips, enforce strict prop and spatial tracking:

1. **Room Layout Immutability**: The position of the kitchen counter, wardrobe, window, and rug established in Clip 1 must remain identical across all subsequent clips.
2. **Prop Ownership Tracking**:
   - Clip 1: Cake rests on the quartz counter at coordinates `(x=2, y=1, z=3)`.
   - Clip 2: Cake plate is propelled into the air by cat paw; JJ's hands are outstretched.
   - Clip 3: Cake is flattened against JJ's face; chocolate frosting textures adhere to his cheeks.
3. **Audio Continuity**: Playful acoustic guitar or pizzicato BGM runs continuously under dialogue, dipping by -18dB during voiceover lines and swelling during physical slapstick.

---

## 7. Production Prompt Template (Style M2)

Below is an authentic, production-ready standalone prompt illustrating a 10-second Style M2 scene:

```text
[ENVIRONMENT & BIOME]
Voxel Biome: Cozy domestic voxel cottage interior on a 1-meter grid.
Setting & Palette: Polished oak wood plank floor, cream striped wallpaper walls with spruce log corner posts, warm sunlight streaming through glass pane window on left. On right, a smooth white quartz kitchen counter holds an intact 3D multi-layered chocolate cake block with white frosting swirls and red cherries. A soft green armchair and woven geometric rug sit in foreground. Soft ray-traced ambient occlusion and warm morning light.

[CHARACTER RIG & VISUAL ANCHOR]
JJ: Stylized 3D Minecraft character rig with smooth bendable elbow and knee joints (no mesh tearing). Volumetric layered brown hair bangs extruded 0.8 voxels. Cozy knit sweater with horizontal teal and magenta stripes and crimson collar trim; dark indigo denim trousers. Articulated 3D rectangular eyebrows raised in proud delight; large cyan-blue eyes smiling; mouth in gentle curved REST viseme.
Tuxedo Cat: Small canonical black-and-white voxel cat with vivid green pixel eyes crouching silently at counter edge 0.5 meters from cake.

[CAMERA CHOREOGRAPHY]
Cinematic Shot Type: Expressive Comedy Medium (50mm lens).
Framing & Movement: Waist-to-head two-shot capturing JJ standing beside counter and cat crouching in background plane. Static tripod framing with gentle handheld camera breathe; upper-third vertical safe zone clear for subtitles.

[ACTION BLOCKING]
[0–3s] JJ holds his hands up admiring the finished chocolate cake, proudly bobbing his head to the cheerful music.
[3–7s] In the background, the tuxedo cat wiggles its blocky hindquarters, prepares its stance, and takes two agile creeping steps closer to the plate.
[7–10s] The cat's white paw swats forward, knocking the plate off balance; JJ's eyes pop wide, his eyebrows arch in panic, and his jaw drops into an open AA viseme as the frame freezes.

[RENDER & LIGHTING]
Blender Cycles ray-traced animation aesthetic, Complementary Shaders style. Warm directional sunlight spilling across floorboards, soft peach rim light tracing JJ's hair bangs and sweater shoulders. Clean voxel geometry without polygon smoothing on blocks. Natural color descriptors only: rich chocolate brown, creamy vanilla white, vibrant magenta, cool teal, warm golden sunlight. Strictly zero hexadecimal or RGB codes.

Audio & Voiceover Integration:
Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
Voiceover Line: "Spent three whole hours baking this legendary chocolate cake, and my cat is already plotting treason!"
Voice Profile: One high-energy young female protagonist voice. General American accent, bright clear soprano-mezzo timbre, forward facial resonance, no vocal fry. Energetic, expressive comedic delivery at 145 words per minute. Close, dry studio sound with zero room echo.
SFX: Light kitchen footsteps, inquisitive cat chirp (mrrp!), sudden plate ceramic rattle.
BGM: Playful upbeat pizzicato strings and bouncy acoustic guitar score that drops abruptly on the cat's paw swipe.

[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

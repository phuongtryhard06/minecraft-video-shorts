# 3D Minecraft Video Generation Prompt Templates & Production Blueprints

This document serves as the authoritative production template library for the **3D Minecraft Video Director**. It translates narrative concepts into fully specified, artifact-free text-to-video generation prompts optimized for modern generative video diffusion models (including Gemini Omni Flash, Sora, and Runway Gen-3).

Every template in this catalog adheres to the **5-Tier Prompt Architecture**, incorporates explicit camera lens kinematics, enforces natural language color discipline (zero hex codes), and integrates strict negative constraint barriers.

---

## 1. Architectural Overview & The 5-Tier Prompt Standard

To prevent character melting, floating limbs, blurry texture filtering, and visual drift, video prompts must be structured hierarchically into five modular tiers:

1. **`[ENVIRONMENT & BIOME]`**: Establishes 1-meter voxel grid discipline, block palette materials, environmental atmospheric conditions, and particle dynamics.
2. **`[CHARACTER RIG & VISUAL ANCHOR]`**: Defines canonical box proportions (8×8×8 head, 8×12×4 torso, 4×12×4 limbs), secondary 3D extruded layers (0.5–1.0 voxels for hair, collars, and waist wraps), joint articulation physics (rigid vanilla box pivots vs dual-quaternion bendable limbs), and held props.
3. **`[CAMERA CHOREOGRAPHY]`**: Selects one of the 5 mandatory cinematic shots, specifying lens focal length (24mm, 35mm, 50mm, 85mm), camera height, tilt/roll angles, and active motion trajectories (dolly push, lateral truck, crane lift).
4. **`[ACTION BLOCKING]`**: Partitions the 10-second temporal window into three distinct micro-beats:
   - `[0–3s]`: Spatial setup, premise hook, and inherited posture.
   - `[3–7s]`: Dynamic interaction, character locomotion, tool swing, or mob confrontation.
   - `[7–10s]`: Climax payoff, shock reaction viseme, or transition pose handoff.
5. **`[RENDER & LIGHTING]`**: Specifies ray-traced ambient occlusion, directional key light, rim highlights, volumetric god rays, and 16×16 nearest-neighbor pixel noise texture fidelity without smoothing.

### Audio & Negative Constraint Standard
Every generated prompt must append the verbatim audio voiceover mandate and standardized negative constraints:
- **Audio Voiceover Mandate**: `Audio voiceover only, strictly no speech bubbles, no dialogue boxes.`
- **Standardized Negative Constraints Block**:
  `[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.`

---

## 2. Global Continuity & Prompt Output Specification Block

All video production blueprints operate within standardized output container parameters:

```yaml
Output Specification:
  Duration: 10 seconds per clip (30s / 60s / 90s total duration sequences)
  Aspect Ratio: 9:16 vertical (Shorts / Reels / TikTok) or 16:9 widescreen
  Resolution: 1080p (1080x1920 or 1920x1080)
  FPS: 24 frames per second
  Audio Integration: Off-screen voiceover audio track with synchronized native SFX
```

---

## 3. Master Production Prompt Blueprints (The Core Style Triad)

### Blueprint 1: Style M1 · Classic Voxel Adventure (Survival Standoff)

Designed for canonical Minecraft survival, base building, mob encounters, and high-energy comedic mishaps:

```text
[STYLE]: Style M1 Classic Voxel Adventure (3D Minecraft Animation)
[OUTPUT SPECIFICATION]: Duration: 10s | Aspect Ratio: 9:16 | FPS: 24 | Resolution: 1080p

[ENVIRONMENT & BIOME]: Overworld Plains clearing on a strict 1-meter voxel grid. A rustic survival cottage built of oak wood planks, stripped oak log corner pillars, and a mossy cobblestone foundation. Lush green grass blocks with 16x16 nearest-neighbor pixel noise textures, red poppies, and yellow dandelions under warm late-afternoon golden sunlight with volumetric god rays streaming past blocky white clouds.

[CHARACTER RIG & VISUAL ANCHOR]: Canonical 3D Minecraft Steve (8x8x8 head, 8x12x4 torso, 4x12x4 limbs) wearing a short-sleeved cyan cotton tunic, dark blue denim trousers, and charcoal block work shoes. Rigid vanilla box joint pivots. In his right hand, Steve proudly hoists a glowing faceted cyan diamond gem block. Three meters behind him, lurking around the oak log pillar, is a canonical 3D Minecraft Creeper mob with mottled lime-green camouflage texture, sunken black facial features, and four stubby corner feet.

[CAMERA CHOREOGRAPHY]: Over-The-Shoulder (OTS) Standoff. 35mm lens, camera elevated at eye level plus 0.5 meters, looking down at a 22-degree downward tilt past Steve's right shoulder toward the approaching Creeper. Slow, steady continuous dolly push forward heightening spatial confrontation.

[ACTION BLOCKING]:
[0–3s] Steve stands on the wooden porch admiring the diamond in his raised hand, slowly rotating it to catch the afternoon sunlight.
[3–7s] Behind him, the lime-green Creeper silently steps forward from behind the oak log pillar, its vertical body undergoing rhythmic pneumatic compression.
[7–10s] Steve suddenly senses the proximity, snapping his head 90 degrees to the right in rigid shock as the Creeper begins rapid white-flashing pneumatic expansion with an escalating hiss.

[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles ray-traced voxel aesthetic. High-key natural golden-hour sunlight casting crisp, square contact shadow discs beneath feet. Warm amber point light spilling from the cabin doorway lantern. Ray-traced ambient occlusion in block crevices. Crisp 16x16 nearest-neighbor pixel textures with zero polygon mesh smoothing. Natural descriptive color terms only: vivid cyan, deep denim indigo, earthy moss green, charcoal black, warm honey gold. Strictly zero hexadecimal or RGB codes.

Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
Voiceover Line: "Rule number one of the Overworld: never celebrate your mining haul until the porch door is shut behind you!"
Synchronized SFX: Grassy footsteps, Creeper pneumatic fuse hiss (ssssss...), sharp heartbeat thud.
Continuous BGM: Peaceful C418 acoustic piano melody that cuts off abruptly at 9.2s on the fuse hiss.

[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

### Blueprint 2: Style M2 · Expressive Character Comedy (Snack Heist)

Designed for emotional character acting, comedic domestic mishaps, expressive facial visemes, and pet interactions:

```text
[STYLE]: Style M2 Expressive Character Comedy (3D Minecraft Animation)
[OUTPUT SPECIFICATION]: Duration: 10s | Aspect Ratio: 9:16 | FPS: 24 | Resolution: 1080p

[ENVIRONMENT & BIOME]: Cozy domestic bedroom and living interior on a strict 1-meter voxel grid. Warm cream patterned wallpaper, polished oak wood plank flooring, pastel green voxel wardrobe, soft-cushioned green armchair, and a decorative woven floor rug. On the floor sits a round white ceramic plate holding a freshly crafted chocolate cake treat with colorful sprinkles.

[CHARACTER RIG & VISUAL ANCHOR]: JJ (Animated Boy): Stylized 3D Minecraft character model featuring smooth dual-quaternion bendable elbow and knee joints. Wearing a cozy long-sleeve knit sweater with horizontal teal and magenta stripes and dark indigo trousers. Volumetric 3D extruded layered hair bangs (0.8 voxels above skull), dynamic expressive brown rectangular 3D eyebrows, wide cyan-blue eyes, and recessed 3D mouth cavity. Tuxedo Cat: Canonical 3D Minecraft domestic cat with sleek black-and-white coat, emerald-green pixel eyes, pink nose block, and articulated four-paw rig.

[CAMERA CHOREOGRAPHY]: Expressive Comedy Medium (Two-Shot / Reaction). 50mm portrait lens with shallow cinematic depth of field softly blurring the background wardrobe. Camera stationed at eye level with slight low tilt, framing JJ kneeling on the rug with the plate in the lower primary action zone.

[ACTION BLOCKING]:
[0–3s] JJ kneels on the woven rug with hands clamped to his cheeks, mouth dropping open in an exaggerated rectangular shock viseme upon spotting the treat.
[3–7s] The tuxedo cat stealthily creeps from under the green armchair, extends an agile white block paw, and quickly swats the cake treat off the plate with a deft flick.
[7–10s] JJ flails his bendable curved arms in high-cadence comedic panic as the tuxedo cat scampers away with the treat clenched in its jaws; JJ lunges forward in comic despair.

[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles ray-traced interior render. Warm directional key light streaming from front-left, gentle rim light tracing character 3D hair extrusions and sweater edges, soft ray-traced ambient occlusion in room corners and beneath furniture. Natural descriptive color terms only: pastel cream, vibrant teal, bright magenta, deep indigo, emerald green, warm chocolate brown. Strictly zero hexadecimal or RGB codes.

Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
Voiceover Line: "I turned around for two seconds! Two whole seconds, and my entire snack strategy completely collapsed!"
Synchronized SFX: Cat inquisitive chirp (mrrp!), ceramic plate rattle, rapid scuttling claw taps on oak planks.
Continuous BGM: Playful pizzicato strings and bouncy acoustic guitar at 135 BPM with comedic timing.

[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

### Blueprint 3: Style M3 · Cyberpunk Action Parable (Urban Rooftop Sniper Duel)

Designed for gritty sci-fi parables, high-stakes superhero action, redstone city heists, and tactical sniper duels:

```text
[STYLE]: Style M3 Cyberpunk Action Parable (3D Minecraft Animation)
[OUTPUT SPECIFICATION]: Duration: 10s | Aspect Ratio: 9:16 | FPS: 24 | Resolution: 1080p

[ENVIRONMENT & BIOME]: Gritty cyber-metropolis urban alleyway and tactical rooftop on a 1-meter voxel grid. Weathered crimson red brick masonry walls, smooth light-gray quartz floor tiling, dark iron fire escape grating, and glowing neon redstone conduits running vertically up brick seams under a dark overcast skybox. Volumetric atmospheric mist and gentle rain particle motes drift across the reflective pavement.

[CHARACTER RIG & VISUAL ANCHOR]: BatPunkGirl (Jennifer): Custom anime-cyberpunk 3D Minecraft character model. Asymmetrical hair with right side pale platinum blonde and left side vibrant pastel magenta, featuring 3D extruded volumetric bangs, side ponytails, and a yellow 3D star hair clip on the left temple. Glowing cyan emissive irises, tailored black blazer over a maroon collared shirt with protruding white cuffs, red-and-black buffalo plaid flannel shirt tied around waist with 3D extruded knot geometry, and slim charcoal trousers with bendable joint articulation. Weapon Prop: Custom matte-black 3D voxel energy sniper rifle with glowing cyan plasma core and neon lime-green conduit rails held in a rigid two-handed firing stance.

[CAMERA CHOREOGRAPHY]: The Dramatic Dutch Hero Shot. 24mm wide-angle lens, camera positioned at hip height (y ≈ 0.8m), tilted up 30 degrees with an 8-degree Dutch roll along the dynamic diagonal axis following the rifle barrel. Slow upward crane creep emphasizing dominance and tactical tension within vertical safe margins.

[ACTION BLOCKING]:
[0–3s] BatPunkGirl aims the custom 3D voxel energy sniper rifle along the upward diagonal vector, locking her glowing cyan gaze on an unseen rooftop drone.
[3–7s] Her eyes narrow in intense focus as the rifle's neon green power rails pulse with brilliant emissive bloom, charging the shot with a high-pitched energy whine.
[7–10s] She unleashes a blinding cyan energy bolt down the alleyway, recoil gently flexing her bendable elbows as she breaks into a confident tactical smirk.

[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles ray-traced lighting. Moody high-contrast cinematic lighting with cool cyan and warm amber cross-keying, low-angle rim light tracing hair ponytails and blazer silhouette, radiant bloom on weapon plasma core and conduit rails, puddle reflections on quartz tiles. Natural descriptive color terms only: weathered crimson red, light quartz gray, deep matte black, pastel platinum blonde, pastel magenta, vivid electric cyan, neon lime green. Strictly zero hexadecimal or RGB codes.

Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
Voiceover Line: "They thought controlling the redstone grid gave them the entire city. They completely forgot who built the circuits."
Synchronized SFX: High-frequency plasma charging whine, explosive energy discharge crack, sizzling ozone rain dissipation.
Continuous BGM: Dark driving synthwave with arpeggiated bass synthesizers and electronic hi-hats at 128 BPM.

[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

## 4. Biome & Environment Template Library

Quick-insert modular environment descriptions conforming to the 1-meter voxel grid:

1. **Overworld Plains & Rustic Cabin**:
   `Overworld Plains clearing on a strict 1-meter voxel grid. Rustic cabin with oak wood planks, stripped oak log pillars, and mossy cobblestone foundations. Lush green grass blocks, red poppies, and yellow dandelions under warm golden sunlight.`
2. **Nether Fortress & Basalt Lava Bridges**:
   `Nether Fortress interior on a 1-meter voxel grid. Nether brick ramparts, dark basalt support columns, and flowing incandescent orange lava cataracts illuminating the crimson fog with radiant fiery bloom.`
3. **The End & End City Purpur Towers**:
   `The End dimension on a 1-meter voxel grid. Pale yellow end stone islands surrounded by void, towering purple purpur block towers with end stone brick accents and glowing magenta end rods.`
4. **Ancient City & Deep Dark Sculk Corridors**:
   `Deep Dark Ancient City ruins on a 1-meter voxel grid. Deepslate brick corridors coated in pulsing teal sculk veins, sculk shrieker blocks, and glowing soul lanterns casting eerie blue ambient light.`
5. **Snowy Taiga Village & Ice Spikes**:
   `Snowy Taiga biome on a 1-meter voxel grid. Spruce wood cabins with snow layer caps, frosty packed ice pillars, and pine needle canopy blocks surrounded by falling snow particle motes.`
6. **Cyberpunk Voxel Alley & Neon Redstone Outpost**:
   `Futuristic voxel metropolis alleyway on a 1-meter voxel grid. Weathered red brick walls, smooth gray quartz pavement, glowing neon redstone conduits, dark iron fire escapes, and wet puddle reflections under dark overcast skies.`

---

## 5. Character Rig & Visual Anchor Library

Standardized character rig definitions maintaining continuous visual DNA:

1. **Steve (Canonical Overworld Adventurer)**:
   `Canonical 3D Minecraft Steve (8x8x8 head, 8x12x4 torso, 4x12x4 limbs) in short-sleeved cyan cotton tunic, dark blue denim trousers, and charcoal block work shoes. Rigid vanilla box joint pivots with classic hinge rotation.`
2. **Creeper (Canonical Mob)**:
   `Canonical 3D Minecraft Creeper mob with mottled lime-green camouflage texture, sunken black facial markings, four stubby corner feet, and rhythmic pneumatic expansion animation.`
3. **JJ / Animated Boy (Expressive Protagonist)**:
   `Stylized 3D Minecraft character with smooth dual-quaternion bendable elbow and knee joints, knit long-sleeve sweater with horizontal teal and magenta stripes, dark indigo trousers, 3D extruded volumetric brown hair bangs (0.8 voxels), dynamic rectangular 3D eyebrows, wide cyan eyes, and recessed 3D mouth cavity.`
4. **Tuxedo Cat (Companion Mob)**:
   `Canonical 3D Minecraft domestic tuxedo cat companion with sleek black-and-white coat, emerald-green pixel eyes, pink nose block, and articulated four-paw rig.`
5. **BatPunkGirl / Jennifer (Cyberpunk Heroine)**:
   `Custom anime-cyberpunk 3D Minecraft character model. Split blonde and magenta 3D extruded volumetric hair bangs and side ponytails with yellow 3D star hair clip, glowing cyan emissive irises, black tailored blazer over maroon shirt, red-and-black buffalo plaid flannel tied at waist with 3D extruded knot geometry, slim charcoal trousers, and custom 3D voxel energy sniper rifle.`

---

## 6. Camera Choreography & Staging Library (5 Core Cinematic Shots)

Every prompt must select and specify one of these five proven camera choreographies:

1. **The Dramatic Low-Angle Dutch Hero Shot**:
   `24mm wide-angle lens, camera positioned at hip height (y ≈ 0.8m), tilted up 25°–35° with an 8° Dutch roll along the dynamic upward diagonal axis. Upward crane creep emphasizing heroic scale.`
2. **The Over-The-Shoulder (OTS) Standoff**:
   `35mm lens, camera elevated at eye level plus 0.5 meters, looking down at a 20°–25° tilt past foreground protagonist's shoulder toward confronting mob in midground. Slow dolly push.`
3. **The Expressive Comedy Medium**:
   `50mm portrait lens, eye-level framing from waist to head with shallow depth of field softly blurring background blocks. Stationary framing prioritizing facial visemes and physical prop comedy.`
4. **The Rapid Punch-In Impact Zoom**:
   `85mm telephoto portrait lens, instantaneous 4-frame crash zoom snapping from medium two-shot into extreme close-up on shocked wide-eyed facial expression.`
5. **The Isometric Tactical Bird's-Eye**:
   `85mm orthographic compression, camera elevated at a 45° angle overviewing a 10x10 block arena capturing spatial positioning, traps, and mob pathfinding.`

---

## 7. Multi-Shot Sequential Prompt Package Example (30s Shorts Sequence)

Demonstrating seamless shot-to-shot handoff across a complete 3-shot sequence:

### Shot 01 (00:00–00:10): Hook & Setup
- **Visual Prompt**: Blueprint 1 (Survival Standoff). Steve on porch admiring diamond; Creeper approaches.
- **Continuity Lock**: Steve at porch coordinates `(x=12, y=64, z=-8)` facing North-East. Diamond held in right hand.
- **Audio Track**: VO line (19 words) + C418 piano + Creeper fuse hiss.

### Shot 02 (00:10–00:20): Escalating Chaos
- **Visual Prompt**: Rapid Punch-In Impact Zoom. Steve drops diamond onto floor planks, frantically scoops up sleeping tuxedo cat instead of sword.
- **Continuity Lock**: Inherits Steve's porch threshold location, dropped diamond resting on planks, cat held in arms.
- **Audio Track**: VO line (19 words) + diamond drop clatter + cat chirp + tense strings.

### Shot 03 (00:20–00:30): Climax & Resolution
- **Visual Prompt**: Expressive Comedy Medium. Cat hisses from porch railing; Creeper flees in panic into woods. Steve smiles.
- **Continuity Lock**: Steve holding railing, cat perched facing yard, Creeper retreating toward forest.
- **Audio Track**: VO line (20 words) + cat screech + Creeper scamper foot taps + comic slide whistle outro.

---

## 8. Universal Negative Constraints & Prompt Assembly Checklist

Before submitting any prompt to generation:
1. Verify all 5 Tiers (`[ENVIRONMENT & BIOME]`, `[CHARACTER RIG & VISUAL ANCHOR]`, `[CAMERA CHOREOGRAPHY]`, `[ACTION BLOCKING]`, `[RENDER & LIGHTING]`) are present.
2. Confirm Action Blocking is partitioned into `[0–3s]`, `[3–7s]`, and `[7–10s]`.
3. Verify `Audio voiceover only, strictly no speech bubbles, no dialogue boxes.` is included.
4. Verify complete standardized `[NEGATIVE CONSTRAINTS]` block is appended.
5. Check for zero hexadecimal and zero RGB color codes in prompt bodies.
6. Check for zero banned terms (zero line figures, zero sketch lines, zero non-voxel geometry).

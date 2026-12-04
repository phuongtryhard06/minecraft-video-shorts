# Format Guide: High-Energy Comedic Shorts (Style M1 — Slapstick Mob Dynamics & Survival Mishaps)

This reference guide establishes the authoritative production standard for **Style M1 (Classic Voxel Adventure)** high-energy comedic shorts. Focusing on iconic Minecraft survival slapstick, mob confrontations, redstone mishaps, and rapid visual timing, Style M1 captures the authentic retro charm of the vanilla game while delivering high completion rates on vertical short-form platforms (YouTube Shorts and TikTok).

---

## 1. Visual Identity & Slapstick Survival Scope

Style M1 celebrates canonical Minecraft gameplay and deadpan humor:

- **Core Narrative Dynamic**: The comedic friction between confident player plans and unpredictable game physics or mob AI. Iconic setups include Steve mining into hidden lava pockets, failing an MLG water clutch, building a dirt tower that gets shot down by a Skeleton sniper, or crafting peacefully while a Creeper creeps up behind.
- **Visual Aesthetic**: Pure vanilla 3D voxel geometry on a strict 1-meter grid, rendered with authentic 16×16 nearest-neighbor pixel noise textures, crisp direct sunlight, and warm torchlight point sources.
- **Prohibited Legacy Tropes**: Strictly forbid 2D hand-drawn line art, circular 2D line heads, paper textures, animal-hide caveman tropes, or photorealistic non-voxel human skin. All elements must exist as authentic Minecraft 3D cubic blocks and mobs.

---

## 2. Character Rigging & Canonical Mob Anchors

Preserving the authentic blocky silhouette is paramount in Style M1:

### Canonical Steve Rig
- **Anatomy & Dimensions**: Standard 4-pixel arm box rig (Head: 8×8×8, Torso: 8×12×4, Arms: 4×12×4, Legs: 4×12×4).
- **Wardrobe**: Classic short-sleeve vibrant cyan cotton tunic, dark indigo denim jeans, and charcoal block work shoes.
- **Joint Articulation**: Classic rigid hinge rotation at shoulders and hips. Limbs rotate along primary axes without organic mesh bending or curving, honoring the authentic vanilla animation aesthetic.
- **Facial Features**: Authentic 8×8 pixel face texture featuring dark brown block hair, indigo pixel eyes, and the classic goatee/smile block mouth.

### Canonical Creeper Rig
- **Geometry**: Quadrupedal vertical voxel entity with four stubby corner feet, a central vertical torso block, and an 8×8×8 cubic head with recessed black facial markings.
- **Texture**: Mottled lime-green, olive, and charcoal camouflage pixel grid.
- **Deformation**: Rhythmic pneumatic expansion—swelling in size and flashing bright white textures during the final 2.5 seconds before detonation.

### Canonical Mob Triad
- **Skeleton**: Bleached bone-white cubic ribs, articulated shoulder joints drawing an oak bow, rattling skull tracking target.
- **Villager**: Brown robe, folded conjoined arms, long protruding nose block, nasal grunts on reaction.
- **Zombie**: Dark green skin, outstretched rigid arms, lumbering forward strides.

---

## 3. Voxel Environment & Biome Palette

Grounding every scene in authentic Overworld biomes reinforces the Minecraft identity:

- **Overworld Plains & Rustic Cabin**:
  - Undulating terrain of lush green grass blocks, red poppies, and yellow dandelions on a 1-meter grid.
  - Rustic wood cabin constructed from stripped oak logs, cobblestone foundations, glass panes, and an oak door.
- **Deep Caverns & Mine Shafts**:
  - Rough deepslate and stone blocks with exposed raw iron and gold ore veins.
  - Wooden support trestles, iron rails, and warm flickering wall torches illuminating dark stone recesses.
- **Lighting & Shader Parameters**:
  - High-noon direct sun casting sharp, square contact shadow discs onto voxel ground blocks.
  - Warm amber point-source illumination from torches (color temperature around 2200K) spilling into cavern corners.
  - Ray-traced ambient occlusion emphasizing block seams and corners without softening cubic geometry.

---

## 4. Slapstick Staging & Comic Mechanics

Comedic timing in Style M1 is driven by sharp visual subversion and tight micro-beat pacing:

### Classic Survival Subversions
- **The Crafting Distraction**: The protagonist is laser-focused on crafting a high-tier item (diamond armor, golden apple) while an environmental hazard silently approaches in the background.
- **The Failed Clutch**: An overconfident pro-gamer maneuver (MLG water bucket, dirt tower escape, redstone TNT launcher) goes wrong due to a misplaced block or mob knockback.
- **The Rigid Snap-Turn**: The protagonist suddenly realizes danger, snapping their head 90 degrees in a rigid, instantaneous vanilla frame turn before screaming.

### Micro-Beat Pacing (10-Second Short Format)
Every 10-second prompt must be partitioned into three chronological beats:
1. `[0–3s] (Premise / Overconfidence)`: Steve inspects his mining loot or finishes a structure, smiling in satisfaction.
2. `[3–7s] (Tension & Escalation)`: A Creeper or Skeleton emerges silently in the background; the distinctive auditory cue starts (fuse hiss `ssssss...` or bowstring draw).
3. `[7–10s] (Slapstick Climax & Payoff)`: Steve snaps his head around in horror; his jaw drops; the Creeper flashes white and detonates, launching Steve and wooden blocks through the air; freeze frame.

---

## 5. Camera Grammar & Native Minecraft SFX

### Camera Choreography
1. **The Over-The-Shoulder (OTS) Standoff (Primary Framing)**:
   - 35mm lens, positioned behind Steve's right shoulder at eye level plus 0.5 meters, looking down at a 20°–25° angle past his shoulder toward the advancing Creeper. Creates depth and impending confrontation tension.
2. **The Rapid Punch-In Impact Zoom (Punchline Framing)**:
   - 4-frame instant crash zoom from OTS medium framing into an 85mm extreme close-up of Steve's pixelated face at the exact instant he realizes his doom.

### Synchronized Native Sound Design
- **Mob SFX**: The signature pneumatic Creeper fuse hiss (`ssssss...`, 2.5s duration) followed by a bass-heavy concussive blast; crisp grass footsteps; Skeleton bow twang.
- **Mechanical SFX**: Wooden door click, chest squeak, pickaxe striking stone.
- **BGM Arc**: Nostalgic, calm C418-style ambient piano that abruptly cuts to total silence at second 7.5 when the Creeper begins to expand.

---

## 6. Production Prompt Template (Style M1)

Below is an authentic, production-ready standalone prompt illustrating a 10-second Style M1 slapstick scene:

```text
[ENVIRONMENT & BIOME]
Voxel Biome: Overworld Plains at clear midday sun on a 1-meter voxel grid.
Setting & Palette: Rustic oak-log and mossy cobblestone cabin porch with grass blocks and yellow dandelions in foreground. A weathered wooden chest sits open beside the cabin doorway. In the background, volumetric sunlight streams between cubic white clouds across rolling green hills. Crisp contact shadows on block surfaces.

[CHARACTER RIG & VISUAL ANCHOR]
Steve: Canonical vanilla 4-pixel arm box rig (8x8x8 head, 8x12x4 torso, 4x12x4 limbs) wearing vibrant cyan short-sleeve shirt, dark blue denim jeans, and charcoal boots. Classic rigid hinge articulation at shoulders. Holding an enchanted diamond sword with faint purple specular glints in right hand.
Creeper: Canonical 4-legged lime-green pixelated mob lurking 2.5 meters behind Steve just outside the cabin door.

[CAMERA CHOREOGRAPHY]
Cinematic Shot Type: OTS Standoff (The Over-The-Shoulder Standoff).
Position & Lens: Elevated 35mm camera looking over Steve's right shoulder at eye-level plus 0.5 meters, tilted downward 20 degrees to frame Steve's arm in lower-left foreground and Creeper centered in midground. Continuous slow forward dolly push (0.2 meters/sec) maintaining safe-zone margins.

[ACTION BLOCKING]
[0–3s] Steve stands on the porch proudly holding his diamond sword upward, admiring the blade glint in the midday sun.
[3–7s] In the background, the Creeper quietly rounds the cobblestone wall, taking four mechanical stepping paces toward Steve's back before coming to a complete stop.
[7–10s] The Creeper begins rapid white-flashing texture expansion and swells; Steve hears the hiss, his head snapping around 90 degrees in rigid vanilla rotation as his jaw drops in shock right before detonation; freeze frame.

[RENDER & LIGHTING]
Blender Cycles ray-traced aesthetic, Complementary Shaders style. High-key natural sunlight with warm golden rim illumination tracing character edges. Deep ray-traced ambient occlusion grounding feet into voxel grass blocks. Warm torchlight spilling from cabin doorway. Natural color descriptors only: vivid cyan, deep denim indigo, earthy moss green, charcoal black, warm honey gold. Strictly zero hexadecimal or RGB codes.

Audio & Voiceover Integration:
Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
Voiceover Line: "Rule number one of the Overworld: never celebrate your mining haul until the porch door is shut behind you!"
Voice Profile: One young adult male protagonist voice (Steve). General American accent, grounded tenor-baritone, clear friendly timbre, natural conversational inflection at 140 words per minute. Punctuate dialogue with grounded practical reactions and sharp comedic timing. Dry, close-mic studio recording with zero artificial reverb.
SFX: Grass footstep crunch, low resonant Creeper hissing fuse (2.5s duration), rapid heartbeat thud.
BGM: Gentle acoustic C418 piano intro that abruptly cuts off at 9.5s on the hiss.

[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

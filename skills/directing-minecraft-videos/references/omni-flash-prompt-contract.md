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
  1. *Dutch Hero (The Low-Angle Dutch Hero Shot)*: Hip height, tilted up 25°–35°, with 5°–8° Dutch roll along dynamic diagonal lines.
  2. *OTS Standoff (The Over-The-Shoulder Standoff)*: Elevated eye+0.5m behind character triad looking down at target.
  3. *Expressive Comedy Medium (Expressive Medium)*: Waist-up framing with prop floor plane visible, ready for comedic reaction.
  4. *Rapid Punch-In (The Rapid Punch-In Impact Zoom)*: Instant 4-frame snap zoom from medium directly into character extreme close-up.
  5. *Isometric Tactical (The Isometric Tactical Bird's-Eye)*: 45° elevated wide shot of a 10x10 block arena for base defense/traps.
- **Camera Path & Motion**: Smooth forward dolly push, lateral tracking, stationary tripod lock, or orbital crane.
- **Lens, Depth of Field & Safe-Zones**: Focal length (24mm wide, 35mm dynamic, 50mm portrait), shallow depth of field specifications, and strict compliance with 9:16 upper-third safe-zones.

### Tier 4: [ACTION BLOCKING] (Three Chronological Beats)
- `[0–3s]` (Premise / Hook): Inherit initial pose and spatial coordinates from preceding clip; establish immediate premise or conflict.
- `[3–7s]` (Escalation / Core Interaction): Active character movement, tool swinging, weapon aiming, cat pouncing, mob confrontation. Strictly no static idle standing.
- `[7–10s]` (Climax / Transition State): Dramatic physical climax, shock reaction, weapon blast, or freeze posture preparing handoff to the next shot.

### Tier 5: [RENDER & LIGHTING]
- **Render Engine Aesthetic**: 3D Minecraft animation, Blender Cycles / Complementary Shaders aesthetic, clean voxel geometry without polygon smoothing on blocks.
- **Lighting & Shading**: Directional sunlight, warm point lights from torches, ray-traced ambient occlusion in block crevices and under character feet, volumetric god rays, emissive weapon blooms.
- **Color Palette in Natural Language ONLY**: Use descriptive color words only (honey gold, deep cyan, lime green, weathered rust red). Strictly NO hexadecimal or RGB notation.

### Audio & Voiceover Integration
- **Dialogue / VO Line**: Explicitly declare: `Audio voiceover only, strictly no speech bubbles, no dialogue boxes.` Insert the exact English narration (18–25 words per 10s clip).
- **Voice Profile Lock**: Verbatim repetition of the frozen English voice block from `voice-continuity.md` (identity, age, timbre, delivery, tempo, recording treatment).
- **Synchronized SFX**: Minecraft native sound effects (creeper fuse, cat purr, chest open, wooden door creak, stone footstep, bow twang, explosion).
- **BGM Continuity**: Seamless continuation of the musical score established in Clip 1.

### Anti-Artifact Negative Constraints Block
Every prompt must include the full standardized negative block below.

### 3.1 Assembled Production Prompt Example

The following block illustrates a complete, production-ready 10-second standalone prompt where all 5 tiers, audio integration, and anti-artifact negative constraints are fully populated:

```text
[ENVIRONMENT & BIOME]
Voxel Biome: Overworld Plains at high-noon daylight.
Setting & Palette: Rustic oak-log and cobblestone cottage exterior on an undulating 1-meter voxel grid of grass blocks and dandelions. A weathered wooden porch leads to a dark oak plank door. In the background, volumetric god rays stream through blocky cumulus clouds against an azure sky.

[CHARACTER RIG & VISUAL ANCHOR]
Steve (Vanilla 4-pixel arm box model, 8x8x8 head, 8x12x4 torso, 4x12x4 limbs) in a classic vibrant cyan cotton tunic with dark indigo denim trousers and charcoal work boots. Holding an enchanted iron pickaxe with subtle purple specular glints in his right hand.
Creeper (4-legged vanilla mob, green-and-black pixelated camouflage skin, recessed black facial cavity) lurking silently 3 meters behind Steve around the cobblestone corner.

[CAMERA CHOREOGRAPHY]
Cinematic Shot Type: OTS Standoff (The Over-The-Shoulder Standoff).
Position & Angle: Elevated camera positioned over Steve's right shoulder at eye level plus 0.5 meters, looking down diagonally at 15 degrees toward the creeping mob.
Lens & Movement: 35mm dynamic lens, slow continuous forward dolly push (0.3 blocks per second) emphasizing mounting spatial tension while keeping Steve's shoulder and the creeper within the vertical 9:16 safe-zone.

[ACTION BLOCKING]
[0–3s] Steve stands on the wooden porch admiring freshly mined gold ore in his left palm, gently rotating the block to catch the noon sunlight.
[3–7s] In the background, the Creeper silently emerges around the cobblestone wall, taking four mechanical stepping strides forward and halting right behind Steve.
[7–10s] Steve suddenly senses the threat, his head snapping 90 degrees in rigid vanilla rotation toward camera; the Creeper begins rapid white-flashing expansion, prompting Steve's jaw to drop in shock as the frame freezes.

[RENDER & LIGHTING]
Blender Cycles ray-traced voxel aesthetic, Complementary Shaders style. High-key natural sunlight with warm golden rim illumination outlining character edges. Deep ray-traced ambient occlusion grounding feet into voxel grass blocks. Warm torchlight spilling from cabin doorway. Natural color descriptors only: vivid cyan, deep denim indigo, earthy moss green, charcoal black, warm honey gold. Strictly zero hexadecimal or RGB codes.

Audio & Voiceover Integration:
Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
Voiceover Line: "Rule number one of the Overworld: never celebrate your mining haul until the porch door is shut behind you!"
SFX: Grass footstep crunch, low resonant Creeper hissing fuse (2.5s duration), rapid heartbeat thud.
BGM: Gentle acoustic C418 piano intro that abruptly cuts off at 9.5s on the hiss.

[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

## 4. Anti-Artifact Negative Constraints

Always append this exact negative constraint block to every generation prompt:

```text
[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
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
- [ ] ZERO hexadecimal color codes or RGB vectors are present in prompt bodies.
- [ ] ZERO legacy 2D line figure or non-voxel terms are present.
- [ ] Anti-artifact negative block is fully populated in every clip.
- [ ] Frozen voice profile block is repeated verbatim across all clips.

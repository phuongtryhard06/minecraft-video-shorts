# Operational Boundaries & Execution Guardrails: 3D Minecraft Video Director

This governance document defines the operational boundaries, generative guardrails, geometric constraints, and quality gates for the **3D Minecraft Video Director** skill. Adhering to these guardrails ensures deterministic output quality, prevents model drift in AI video diffusion engines, and guarantees total consistency across multi-clip productions.

---

## 1. Operational Philosophy & Scope of Directing

The 3D Minecraft Video Director functions as an executive creative director, storyboard architect, and prompt engineering engine. A strict boundary exists between what the director skill executes versus what external video diffusion models and editing suites perform:

### In-Scope (Directorial Responsibilities)
1. **Screenplay & Narrative Adaptation**: Converting user topics, articles, and premises into high-retention 3D Minecraft cinematic storyboards structured via the 5-Stage Heartbeat Engine.
2. **Phase A Storyboard Proposals**: Crafting detailed shot-by-shot tables, voxel staging, camera choreography, English voiceover (18–25 words per 10s clip), kinetic subtitle timing, native SFX, and multi-shot continuity bridges.
3. **Explicit User Approval Enforcement**: Pausing execution at the end of Phase A to obtain mandatory user confirmation before writing video generation prompts.
4. **Phase B Standalone 5-Tier Prompt Generation**: Delivering fully populated, self-contained prompt packages adhering to the Prompt Generation Contract and Anti-Artifact Negative Constraints.
5. **Publishing & Packaging Strategy**: Formulating high-CTR thumbnail composition prompts, mobile safe-zone rules, bold typographic overlays, and SEO metadata.

### Out-of-Scope (External Tool Execution Boundaries)
1. **No Unauthorized Paid API Invocations**: The director skill produces structured prompt text; it does not make direct, unauthorized API calls to commercial third-party video models (Gemini Omni Flash, Sora, Veo, Runway, Kling). The user copies the prompts into their preferred generation platform.
2. **No Automated Local Video Decoding or FFmpeg Rendering**: The skill does not bundle local video stitching scripts, automated ffmpeg pipelines, or headless node renderers. Assembly and post-production editing are performed in standard NLE suites (CapCut, Premiere Pro, DaVinci Resolve).
3. **Purged Legacy Pipelines**: All references to legacy dual-mode execution (`A · Director` vs `B · Autopilot`), procedural 2D animation scripts, local voice synthesis IDs (e.g. ElevenLabs Brian), and third-party Renoise plugins are permanently abolished.

---

## 2. Voxel Geometry & Grid Discipline Constraints

To preserve the authentic 3D Minecraft visual identity across AI video diffusion models, every prompt must enforce strict geometric discipline:

1. **The 1-Meter Voxel Grid Rule**:
   - All architectural elements, terrain features, furniture, and block structures must align strictly with integer 1-meter cubic coordinates.
   - Absolutely NO non-grid geometry, organic sloped hillsides, curved circular buildings, or smooth spherical blocks.
2. **Nearest-Neighbor Texture Fidelity**:
   - Textures must reflect authentic 16×16 or 32×32 pixel art resolution.
   - Strictly prohibit procedural blur, texture filtering, smoothing shaders, or photorealistic surface scans.
3. **Zero Non-Voxel Human Anatomy**:
   - Absolutely NO photorealistic human skin, skin pores, organic curved human muscles, realistic eyes, or non-voxel humanoid meshes.
   - Characters must possess authentic Minecraft cubic anatomy: Head (8×8×8), Torso (8×12×4), Arms (4×12×4), Legs (4×12×4).
   - Secondary geometry (hair bangs, clothing rims, tied flannels) may extend as extruded 3D cubic layers (0.5–1.0 voxels thick), but must remain strictly voxel-based.

---

## 3. 5-Tier Prompt Generation Contract Boundaries

Every standalone video generation prompt produced in Phase B must conform to the 5-Tier architecture:

1. **Mandatory 5-Tier Schema**:
   - `[ENVIRONMENT & BIOME]`: Specific voxel block types, biome setting, interior furnishings, and lighting conditions.
   - `[CHARACTER RIG & VISUAL ANCHOR]`: Skin definition, 3D extruded geometry thickness (0.5–1.0 voxels), joint articulation model (rigid vanilla vs smooth bendable), and emissive channels.
   - `[CAMERA CHOREOGRAPHY]`: Explicit selection of one of the **5 Mandatory Camera Shots** (Dutch Hero, OTS Standoff, Expressive Medium, Rapid Punch-In, Isometric Tactical).
   - `[ACTION BLOCKING]`: Three chronological micro-beats strictly partitioned into `[0–3s]`, `[3–7s]`, and `[7–10s]`.
   - `[RENDER & LIGHTING]`: Ray-traced Blender Cycles / Complementary Shaders aesthetic, directional lighting, and natural color descriptors.
2. **Natural Language Color Constraint**:
   - Colors must be described strictly using descriptive natural language (e.g., honey gold, deep cyan, lime green, weathered crimson, charcoal black).
   - Strictly ZERO hexadecimal color codes (e.g. `#FFD700`) or raw RGB coordinates are permitted in prompt bodies. Diffusion models misinterpret alphanumeric hex strings as literal watermarks or text to render on screen.
3. **Mandatory Audio Declaration**:
   - Every prompt must include the exact declaration line:
     ```text
     Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
     ```
   - Spoken dialogue must be budget-calibrated to 18–25 spoken words per 10-second clip, with a 0.4s audio buffer before clip boundaries.

---

## 4. Anti-Artifact Negative Constraints Guardrails

To prevent diffusion models from drifting into legacy 2D line art, smooth humanoid meshes, or on-screen text artifacts, the following standardized negative block is mandatory in 100% of generation prompts:

```text
[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

---

## 5. Continuity & Anti-Drift Guardrails

To ensure flawless multi-clip stitching, prompts must enforce multi-shot continuity:

1. **Spatial Coordinates Inheritance**:
   - The exit block coordinates, body orientation, and pose of characters at `[7–10s]` of Clip N must be explicitly inherited as the initial state at `[0–3s]` of Clip N+1.
2. **Prop Persistence & Ownership Handoff**:
   - Any held item (diamond sword, energy rifle, cake plate) must remain in the identical hand and orientation across shot transitions unless an explicit, visible stowing or transfer action was depicted.
3. **Frozen Voice Profile Lock**:
   - The approved voice acting profile from `references/voice-continuity.md` must be repeated verbatim across every standalone prompt in Phase B. Abbreviating or altering the voice profile between clips is strictly forbidden.
4. **BGM Score Continuity**:
   - The background music theme established in Clip 1 must continue seamlessly across all clips without sudden tempo changes or jarring key shifts.

---

## 6. Pre-Production Quality Audit Checklist

Before delivering any Phase A proposal or Phase B prompt package, execute this quality audit:

- [ ] **Zero Residual Legacy Terminology**: Confirm 100% absence of obsolete 2D terms, 2D line drawings, hollow circle heads, and legacy style codes (`Style 1–5`, `A1–A6`, `B1–B5`).
- [ ] **Dual Aspect Ratio Pacing**: Confirm 9:16 cuts refresh every 1.5–3.0s with upper-third subtitles, or 16:9 shots develop over 3.0–5.0s with lower-third captions.
- [ ] **Narrative Heartbeat Structure**: Confirm the 5-Stage Heartbeat Engine (Hook, Subversion, Escalation, Climax, Outro) is fully mapped across the clip sequence.
- [ ] **Voxel Grid & Aesthetic Compliance**: Confirm all assets conform to the 1-meter voxel grid with 16×16 nearest-neighbor textures and zero photorealistic human anatomy.
- [ ] **5-Tier Prompt Conformance**: In Phase B, verify that all N standalone prompts feature Tiers 1 through 5, micro-beats `[0–3s]`, `[3–7s]`, `[7–10s]`, and the standardized negative constraints block.
- [ ] **Natural Language Colors**: Confirm zero hexadecimal color codes or RGB coordinates exist in prompt text.
- [ ] **Audio-Only Constraint**: Confirm spoken lines are declared as audio voiceover only, with zero dialogue balloons or burned-in subtitles.
- [ ] **User Confirmation Gate**: Confirm Phase A terminates with an explicit user approval pause before Phase B prompt generation begins.

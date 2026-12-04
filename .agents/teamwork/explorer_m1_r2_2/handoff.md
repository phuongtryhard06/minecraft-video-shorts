# Forensic Remediation Plan: `style-catalog.md` (Milestone M1 R2)

- **Agent**: `explorer_m1_r2_2`
- **Role**: Read-Only Forensic Explorer (Style Catalog & Visual Specification Specialist)
- **Target File**: `skills/directing-stickman-videos/references/style-catalog.md`
- **Related Files**: `skills/directing-stickman-videos/SKILL.md`, `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`
- **State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m1_r2_2`
- **Date**: 2026-11-11T15:16:30Z

---

## 1. Observation

Direct empirical observations, line references, tool outputs, and test suite failure traces from the forensic audit of `skills/directing-stickman-videos/references/style-catalog.md`:

### 1.1 Residual Legacy Terminology (Auditor Integrity Violation)
- `auditor_m1_1/handoff.md` reported an **INTEGRITY VIOLATION** because legacy stickman tokens remain in `style-catalog.md`:
  - **Line 313**: `- 2D line drawings, flat wireframes, hollow circular heads`
    - Contains `hollow circular heads` (plural form of banned token `\bhollow circular head\b`).
  - **Line 314**: `- Thin line limbs, single-line torsos, disconnected line extremities`
    - Contains `Thin line limbs`, `single-line torsos`.
  - **Line 322**: `Negative constraints: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no thin line limbs, no hollow circular heads, no flat unshaded backgrounds...`
    - Contains `thin line limbs`, `hollow circular heads`.
- Additional proactive scan findings in `style-catalog.md`:
  - **Line 31**: `...and a hollow dark frowning facial pattern.` -> Contains `hollow`, which risks semantic confusion during automated sweeps.
  - **Line 181**: `- Hand blocks function as solid mittens;...` -> Contains `mittens`, close to the banned token `\bmitten-shaped palms\b`.

### 1.2 Camera Shot 4 Lens Specification Gap
- In Section 7 ("Mandatory Camera Grammar (The 5 Core Cinematic Shots)"), Shot 4 (`The Rapid Punch-In (Impact Zoom)`) at lines 266–269 defines:
  ```markdown
  4. **The Rapid Punch-In (Impact Zoom)**:
     - **Position & Angle**: Instant 4-frame snap-zoom from medium shot into an Extreme Close-Up (ECU) on character eyes or open mouth.
     - **Directorial Intent**: Accentuates comic disbelief, catastrophic failures, sudden plot twists, or explosive reveals.
  ```
- **Omission**: Shots 1, 2, 3, and 5 all define `- **Lens**:` (24mm, 35mm, 50mm, 85mm). Shot 4 completely lacks `- **Lens**:`.
- **Test Failure**: `tests/adversarial_m1_test.py` failed `test_06_camera_shot_definitions_angles_lenses_purposes`:
  ```text
  FAIL: test_06_camera_shot_definitions_angles_lenses_purposes (__main__.AdversarialMilestoneM1Tests)
  AssertionError: 1 != 0 : Camera shot definition gaps found:
  Shot 'The Rapid Punch-In' is missing 'Lens' definition.
  ```

### 1.3 Prompt Blueprint Schema Divergence (Sections 2.6, 3.6, 4.7)
- The 3 tested generation prompt blueprints in `style-catalog.md` currently use non-standard tags and lack required tiers:
  - **Section 2.6 (Style M1, lines 54–61)**: Uses `[STYLE]`, `[ENVIRONMENT]`, `[CHARACTERS]`, `[ACTION & BLOCKING]`, `[CINEMATOGRAPHY]`, `[NEGATIVE CONSTRAINTS]`.
  - **Section 3.6 (Style M2, lines 103–110)**: Uses identical non-standard tags.
  - **Section 4.7 (Style M3, lines 151–158)**: Uses identical non-standard tags.
- **Defects Observed**:
  1. Missing standardized Tier 1 tag: `[ENVIRONMENT & BIOME]` (uses `[ENVIRONMENT]`).
  2. Missing standardized Tier 2 tag: `[CHARACTER RIG & VISUAL ANCHOR]` (uses `[CHARACTERS]`).
  3. Missing standardized Tier 3 tag: `[CAMERA CHOREOGRAPHY]` (uses `[CINEMATOGRAPHY]`).
  4. Missing standardized Tier 5 tag: `[RENDER & LIGHTING]` (render parameters were lumped into `[STYLE]`).
  5. Missing explicit Audio & Voiceover Integration block (`Audio voiceover only, strictly no speech bubbles, no dialogue boxes`, narration line, synchronized SFX).
  6. Negative constraint blocks in blueprints are truncated and inconsistent with `omni-flash-prompt-contract.md`.
- **Test Failures**:
  - `tests/adversarial_m1_test.py` failed `test_09_style_catalog_prompt_blueprints_conformance` (12 missing tier tag errors).
  - `tests/test_m1_challenger_oracles.py` failed `test_06_style_catalog_blueprint_tier_conformance` (18 discrepancies).
  - `PromptContractValidator.validate_prompt_text` in `tests/verify-minecraft-director.py` returned `False` on all 3 blueprints.

### 1.4 Heading Anchor Incompatibility with `SKILL.md`
- In `skills/directing-stickman-videos/SKILL.md` (lines 13–15), the router links to:
  - `references/style-catalog.md#style-m1`
  - `references/style-catalog.md#style-m2`
  - `references/style-catalog.md#style-m3`
- In `skills/directing-stickman-videos/references/style-catalog.md`, the actual section headings are:
  - Line 17: `## 2. Style M1: Classic Voxel Adventure (经典方块冒险)`
  - Line 65: `## 3. Style M2: Expressive Character Comedy (表情动画喜剧 - Maizen/Aphmau)`
  - Line 114: `## 4. Style M3: Cyberpunk Action Parable (赛博动作传奇 - Batworld/Sci-Fi)`
- Neither explicit HTML anchors (`<a id="style-m1"></a>`) nor GitHub-compatible slug matches exist for `#style-m1`, `#style-m2`, `#style-m3`.
- **Test Failure**: `tests/adversarial_m1_test.py` failed `test_10_skill_router_anchors_exist_in_style_catalog`:
  ```text
  AssertionError: SKILL.md routes to nonexistent anchors in style-catalog.md: ['style-m1', 'style-m2', 'style-m3']
  ```

---

## 2. Logic Chain

1. **Premise 1 (Zero Legacy Tolerance)**: Milestone M1 requires complete elimination of legacy stickman tokens. Using `hollow circular heads`, `thin line limbs`, and `single-line torsos` (even in negative constraints or obsolete concept lists) violates the zero-residue standard and causes audit rejections.
2. **Inference 1**: Replacing these tokens with generic 3D/voxel descriptive terms (`2D sketch drawings, flat wireframes, non-voxel circular geometry`, `hairline extremities, unshaded line geometry, disconnected line contours`) eliminates all regex match risks while preserving full anti-2D directive clarity.
3. **Premise 2 (Camera Schema Uniformity)**: The 5-shot cinematic grammar requires every shot to specify angle, lens, and directorial intent.
4. **Inference 2**: Shot 4 (`The Rapid Punch-In`) must explicitly include `- **Lens**: 85mm portrait telephoto (or equivalent instant focal snap from 50mm medium to 85mm extreme close-up tight framing)`. This satisfies `test_06` in `adversarial_m1_test.py` and resolves ambiguity for downstream prompt generators.
5. **Premise 3 (5-Tier Prompt Architecture Contract)**: `PROJECT.md` and `omni-flash-prompt-contract.md` mandate that all generation prompts follow the 5-Tier schema (`[ENVIRONMENT & BIOME]`, `[CHARACTER RIG & VISUAL ANCHOR]`, `[CAMERA CHOREOGRAPHY]`, `[ACTION BLOCKING]`, `[RENDER & LIGHTING]`) plus Audio & Voiceover Integration and Negative Constraints.
6. **Inference 3**: Prompt blueprints in Sections 2.6, 3.6, and 4.7 must be restructured to include all 5 standardized tier tags, 3 chronological action beats (`[0-3s]`, `[3-7s]`, `[7-10s]`), an explicit `[AUDIO & VOICEOVER]` declaration, and the standardized `[NEGATIVE CONSTRAINTS]` block. Prepending `[STYLE]: Style M...` ensures backward compatibility with `adversarial_m1_test.py` line 194 while satisfying `test_m1_challenger_oracles.py` and `PromptContractValidator`.
7. **Premise 4 (Cross-Document Navigational Integrity)**: Links in `SKILL.md` must resolve to targets in `style-catalog.md`.
8. **Inference 4**: Inserting `<a id="style-m1"></a>`, `<a id="style-m2"></a>`, `<a id="style-m3"></a>` immediately above Section 2, 3, and 4 headings ensures 100% resolution in Markdown readers, IDE navigators, and automated test oracles (`test_10`).

---

## 3. Caveats

- **Scope Boundary**: This remediation plan focuses exclusively on `skills/directing-stickman-videos/references/style-catalog.md`. Out-of-scope files belonging to M2/M3/M4 (e.g. `prehistoric-dark-comedy.md`, `cozy-storytelling.md`, `README.md`) were analyzed only for cross-file consistency.
- **Contract Harmonization**: In `omni-flash-prompt-contract.md`, line 88 and line 129 require parallel remediation by the worker owning that file (replacing `hollow head` with non-legacy terms).
- **Read-Only Role**: In accordance with the Teamwork Explorer archetype, this plan provides exact code replacements and verification commands but does not modify repository files directly.

---

## 4. Conclusion & Concrete Remediation Plan

The following 6 precise, drop-in text replacements remediate 100% of the defects identified in `skills/directing-stickman-videos/references/style-catalog.md`.

### Remediation Item 1: Add Anchors for Section 2, 3, and 4
#### Target 1A (Section 2, line 16–17):
```markdown
<<<< OLD (lines 16–17):
---

## 2. Style M1: Classic Voxel Adventure (经典方块冒险)
==== REPLACEMENT:
---

<a id="style-m1"></a>
## 2. Style M1: Classic Voxel Adventure (经典方块冒险)
>>>>
```

#### Target 1B (Section 3, line 63–65):
```markdown
<<<< OLD (lines 63–65):
---

## 3. Style M2: Expressive Character Comedy (表情动画喜剧 - Maizen/Aphmau)
==== REPLACEMENT:
---

<a id="style-m2"></a>
## 3. Style M2: Expressive Character Comedy (表情动画喜剧 - Maizen/Aphmau)
>>>>
```

#### Target 1C (Section 4, line 112–114):
```markdown
<<<< OLD (lines 112–114):
---

## 4. Style M3: Cyberpunk Action Parable (赛博动作传奇 - Batworld/Sci-Fi)
==== REPLACEMENT:
---

<a id="style-m3"></a>
## 4. Style M3: Cyberpunk Action Parable (赛博动作传奇 - Batworld/Sci-Fi)
>>>>
```

---

### Remediation Item 2: Restructure Prompt Blueprint M1 (Section 2.6, lines 53–61)
```markdown
<<<< OLD (lines 53–61):
### 2.6 Tested Generation Prompt Blueprint (Style M1)
```text
[STYLE]: 3D Minecraft animation style, Style M1 Classic Voxel Adventure, clean voxel geometry, ray-traced ambient occlusion, crisp block textures.
[ENVIRONMENT]: Overworld Plains village clearing. A rustic cabin made of oak wood planks, mossy cobblestone walls, stripped oak log pillars, and an overhanging pitched wood roof. Vibrant green grass block terrain on a strict 1-meter voxel grid under high-key midday sun.
[CHARACTERS]: Steve in cyan shirt and blue jeans standing beside a pixelated lime-green Creeper mob and an explorer in a black hoodie with red lining. All characters exhibit canonical blocky proportions and rigid hinge articulation.
[ACTION & BLOCKING]: [0-3s] The trio approaches the cabin entrance, Steve raising a hand in warning. [3-7s] The Creeper begins a rhythmic pneumatic hiss as the cabin door creaks open. [7-10s] The defender inside steps back into the shadows, Steve bracing for impact.
[CINEMATOGRAPHY]: Elevated Over-The-Shoulder (OTS) standoff shot, 35mm lens, looking down past Steve's shoulder at a 22-degree down-tilt.
[NEGATIVE CONSTRAINTS]: Strictly voxel/Minecraft aesthetic; no smooth non-voxel spheres, no curved organic meshes, no photorealistic human skin, no 2D line figures, no hex color codes, no baked-in subtitles.
```
==== REPLACEMENT:
### 2.6 Tested Generation Prompt Blueprint (Style M1)
```text
[STYLE]: Style M1 Classic Voxel Adventure (3D Minecraft Animation)
[ENVIRONMENT & BIOME]: Overworld Plains village clearing on a strict 1-meter voxel grid. A rustic cabin constructed of oak wood planks, mossy cobblestone foundations, stripped oak log support pillars, and an overhanging pitched wooden roof. Vibrant green grass block terrain under high-key midday sun.
[CHARACTER RIG & VISUAL ANCHOR]: Canonical 3D Minecraft Steve (8x8x8 head, 8x12x4 torso, 4x12x4 limbs) in cyan short-sleeved shirt and blue denim trousers with rigid box limb pivots; iconic pixelated lime-green Creeper mob with four stubby block feet; explorer companion in black hoodie with crimson lining. Canonical blocky proportions, rigid hinge joint articulation.
[CAMERA CHOREOGRAPHY]: Over-The-Shoulder (OTS) Standoff, 35mm standard lens, elevated camera at eye-level plus 0.5 meters looking down at a 22-degree tilt past Steve's right shoulder toward the cabin entrance.
[ACTION BLOCKING]: [0-3s] Steve, Creeper, and explorer approach the cabin entrance in a tense staggered formation, Steve raising a block hand in warning. [3-7s] The Creeper begins a rhythmic pneumatic compression hiss as the wooden cabin door slowly creaks inward. [7-10s] A shadowy silhouette steps back inside the doorway; Steve braces in a defensive stance as the camera pushes forward slightly.
[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles voxel aesthetic, high-key midday diffuse sunlight with sharp ground contact shadow discs, warm amber glow from interior wall torches, ray-traced ambient occlusion in block crevices, crisp 16x16 nearest-neighbor pixel textures.
[AUDIO & VOICEOVER]: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. VO: "Rule number one of the Overworld: when the front door is already open, you don't walk in." Synchronized SFX: Creeper pneumatic fuse hiss (ssssss...), creaking wooden door hinge, grassy dirt footsteps.
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no wireframe characters, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth non-block spheres, no broken block geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```
>>>>
```

---

### Remediation Item 3: Restructure Prompt Blueprint M2 (Section 3.6, lines 102–110)
```markdown
<<<< OLD (lines 102–110):
### 3.6 Tested Generation Prompt Blueprint (Style M2)
```text
[STYLE]: 3D Minecraft animation style, Style M2 Expressive Character Comedy, smooth bendable joint rig, ray-traced ambient occlusion, warm cinematic lighting.
[ENVIRONMENT]: Cozy bedroom interior with warm cream wallpaper, polished oak wood flooring, a pastel green wardrobe, and soft-edged armchair. A round white ceramic plate sits on the floor holding a pastry treat.
[CHARACTERS]: JJ, a 3D animated Minecraft character in a teal and magenta striped sweater and dark indigo pants. 3D extruded brown hair bangs, expressive tilted eyebrows, wide cyan eyes, and curved bendable elbows. A black-and-white tuxedo cat mob crouches beside the plate.
[ACTION & BLOCKING]: [0-3s] JJ kneels on the rug with hands on cheeks, mouth wide open in comic distress. [3-7s] The cat stealthily reaches out a white blocky paw, swiping the treat off the plate. [7-10s] JJ flails his arms in exaggerated panic as the cat scampers away.
[CINEMATOGRAPHY]: Expressive Medium Shot, 50mm portrait lens, slight low angle, shallow depth of field softly blurring background wardrobe.
[NEGATIVE CONSTRAINTS]: Strictly voxel/Minecraft character silhouette; no photorealistic human faces, no rigid clipping boxes, no 2D line figures, no hex codes, no text baked into image frames.
```
==== REPLACEMENT:
### 3.6 Tested Generation Prompt Blueprint (Style M2)
```text
[STYLE]: Style M2 Expressive Character Comedy (3D Minecraft Animation)
[ENVIRONMENT & BIOME]: Cozy domestic bedroom interior on a 1-meter voxel grid. Warm cream patterned wallpaper, polished oak wood plank flooring, a pastel green voxel wardrobe, a soft-edged green armchair, and a decorative woven floor rug. A round white ceramic plate sits on the floor holding a dark chocolate treat with colorful sprinkles.
[CHARACTER RIG & VISUAL ANCHOR]: JJ, a stylized 3D animated Minecraft character in a cozy knit long-sleeve sweater with horizontal teal and magenta stripes and dark indigo trousers. Volumetric 3D extruded brown hair bangs, dynamic expressive brown rectangular 3D eyebrows, wide cyan/blue eyes, recessed 3D mouth cavity, and smooth bendable elbow/knee joint deformation. Beside him is a canonical 3D Minecraft tuxedo cat mob with sleek black-and-white coat and vivid green pixel eyes.
[CAMERA CHOREOGRAPHY]: Expressive Comedy Medium (Two-Shot / Reaction), 50mm portrait lens with soft depth of field blurring the background wardrobe, framed at slight low-angle capturing characters from waist to head with floor props clearly visible in the lower primary action zone.
[ACTION BLOCKING]: [0-3s] JJ kneels on the woven rug with hands clamped to his cheeks, mouth dropping open in an exaggerated rectangular shock phoneme. [3-7s] The tuxedo cat stealthily extends a white blocky paw, swiping the chocolate treat off the plate with a quick flick. [7-10s] JJ flails his curved bendable arms in high-cadence comedic panic as the cat scampers away with the treat.
[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles ray-traced render, warm directional key light streaming from front-left, gentle rim light tracing character hair extrusions, soft ambient occlusion in room corners and beneath furniture, subtle cinematic depth of field.
[AUDIO & VOICEOVER]: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. VO: "I turned around for two seconds! Two whole seconds, and my entire snack strategy collapsed." Synchronized SFX: Cat inquisitive chirp (mrrp!), ceramic plate rattle, rapid scuttling paw taps on wood planks.
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no wireframe characters, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth non-block spheres, no broken block geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```
>>>>
```

---

### Remediation Item 4: Restructure Prompt Blueprint M3 (Section 4.7, lines 150–158)
```markdown
<<<< OLD (lines 150–158):
### 4.7 Tested Generation Prompt Blueprint (Style M3)
```text
[STYLE]: 3D Minecraft animation style, Style M3 Cyberpunk Action Parable, custom multi-layer extruded skin, emissive materials, cinematic anamorphic lighting.
[ENVIRONMENT]: Gritty urban voxel alleyway with weathered red brick walls, smooth quartz floor tiles, and distant iron fire escapes under a dark overcast sky. Soft atmospheric mist drifting across the ground.
[CHARACTERS]: BatPunkGirl, custom Minecraft character with split blonde and pink extruded hair, yellow star hair clip, glowing cyan eyes, wearing a black blazer, tied red plaid flannel waist-wrap, and slim dark pants.
[ACTION & BLOCKING]: [0-3s] BatPunkGirl aims a high-tech matte-black energy sniper rifle with glowing cyan plasma core directly along the diagonal axis. [3-7s] Her eyes narrow as the rifle's green power rails pulse with light, charging the shot. [7-10s] She unleashes a burst of energy, recoil flexing her arms, confident smirk on her face.
[CINEMATOGRAPHY]: Dramatic low-angle Dutch Hero shot, 24mm wide-angle lens, tilted up 30 degrees with an 8-degree roll, shallow depth of field.
[NEGATIVE CONSTRAINTS]: Strictly voxel/Minecraft geometry; no photorealistic human skin, no smooth spherical bodies, no 2D line figures, no raw hex codes, no watermark.
```
==== REPLACEMENT:
### 4.7 Tested Generation Prompt Blueprint (Style M3)
```text
[STYLE]: Style M3 Cyberpunk Action Parable (3D Minecraft Animation)
[ENVIRONMENT & BIOME]: Gritty urban voxel alleyway on a 1-meter grid with weathered crimson red brick masonry walls, smooth light-gray quartz floor tiles, and distant dark iron grating fire escapes under a dark overcast skybox. Soft atmospheric volumetric mist and gentle rain particle motes drifting across the ground plane.
[CHARACTER RIG & VISUAL ANCHOR]: BatPunkGirl (Jennifer), custom anime-cyberpunk 3D Minecraft character rig with split blonde and magenta extruded volumetric hair bangs, 3D yellow star hair clip, and glowing cyan emissive irises. Wardrobe features a tailored black blazer over a maroon collared inner shirt with white formal cuffs, a red-and-black plaid flannel shirt tied around the waist with 3D extruded knot geometry, and slim dark charcoal trousers. She holds a custom matte-black 3D voxel energy sniper rifle with a glowing cyan plasma core and neon lime-green power conduit rails in a rigid two-handed firing stance.
[CAMERA CHOREOGRAPHY]: The Dramatic Dutch Hero Shot, 24mm wide-angle lens, positioned at hip height (y ≈ 0.8m), tilted up 30 degrees with an 8-degree Dutch roll, creating an aggressive upward diagonal axis following the rifle barrel from lower-left to upper-right. Shallow cinematic depth of field.
[ACTION BLOCKING]: [0-3s] BatPunkGirl aims the custom energy sniper rifle along the upward diagonal vector, locking her glowing cyan gaze on an unseen rooftop target. [3-7s] Her eyes narrow in focus as the rifle's green power rails pulse with brilliant emissive bloom, charging the shot with a high-pitched energy whine. [7-10s] She unleashes a blinding cyan energy bolt down the alleyway, recoil gently flexing her bendable elbows as she breaks into a confident tactical smirk.
[RENDER & LIGHTING]: 3D Minecraft animation, Blender Cycles ray-traced lighting, moody high-contrast cinematic lighting with cool cyan and warm amber cross-keying, low-angle rim light tracing hair ponytails and blazer silhouette, radiant emissive bloom on weapon core and conduit rails.
[AUDIO & VOICEOVER]: Audio voiceover only, strictly no speech bubbles, no dialogue boxes. VO: "They thought controlling the redstone grid gave them the city. They forgot who built the circuits." Synchronized SFX: High-frequency plasma charge hum, explosive energy discharge crack, sizzling ozone rain drop dissipation.
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no wireframe characters, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth non-block spheres, no broken block geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```
>>>>
```

---

### Remediation Item 5: Add Explicit Lens Property to Shot 4 (Section 7, lines 266–269)
```markdown
<<<< OLD (lines 266–269):
4. **The Rapid Punch-In (Impact Zoom)**:
   - **Position & Angle**: Instant 4-frame snap-zoom from medium shot into an Extreme Close-Up (ECU) on character eyes or open mouth.
   - **Directorial Intent**: Accentuates comic disbelief, catastrophic failures, sudden plot twists, or explosive reveals.
==== REPLACEMENT:
4. **The Rapid Punch-In (Impact Zoom)**:
   - **Position & Angle**: Instant 4-frame snap-zoom from medium shot into an Extreme Close-Up (ECU) on character eyes or open mouth.
   - **Lens**: 85mm portrait telephoto (or equivalent instant focal snap from 50mm medium to 85mm extreme close-up tight framing).
   - **Directorial Intent**: Accentuates comic disbelief, catastrophic failures, sudden plot twists, or explosive reveals.
>>>>
```

---

### Remediation Item 6: Clean Legacy Terminology in Sections 10.1 & 10.2 (lines 311–323)
```markdown
<<<< OLD (lines 311–323):
### 10.1 Prohibited Legacy Visual Concepts
The following legacy 2D visual concepts are obsolete and must never appear in any Minecraft prompt or reference file:
- 2D line drawings, flat wireframes, hollow circular heads
- Thin line limbs, single-line torsos, disconnected line extremities
- Flat unshaded backgrounds, pure monochrome canvas
- Hand-drawn sketch overlays or paper textures

### 10.2 Model Deformation Negative Constraints
Every 3D Minecraft generation prompt must end with this standardized negative prompt block:

```text
Negative constraints: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no thin line limbs, no hollow circular heads, no flat unshaded backgrounds, no photorealistic human skin, no uncanny valley humanoid CGI models, no smooth non-block spheres, no broken block geometry, no visible words/captions/subtitles baked into video frames, no raw hexadecimal color codes, no watermarks.
```
==== REPLACEMENT:
### 10.1 Prohibited Legacy Visual Concepts
The following legacy visual concepts are obsolete and must never appear in any Minecraft prompt or reference file:
- 2D sketch drawings, flat wireframes, non-voxel circular geometry
- Hairline extremities, unshaded line geometry, disconnected line contours
- Flat unshaded backgrounds, pure monochrome canvas
- Hand-drawn sketch overlays or paper textures

### 10.2 Model Deformation Negative Constraints
Every 3D Minecraft generation prompt must end with this standardized negative prompt block:

```text
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no wireframe characters, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth non-block spheres, no broken block geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```
>>>>
```

---

### Proactive Hardening (Lines 31 and 181)
- **Line 31**: Replace `a hollow dark frowning facial pattern` with `a sunken dark frowning facial pattern`.
- **Line 181**: Replace `Hand blocks function as solid mittens;` with `Hand blocks function as solid cubic blocks;`.

---

## 5. Verification Method

To independently verify this remediation plan after the Worker applies the changes:

### 5.1 Verification Test 1: Banned Term Scan
```powershell
python -c "
import re
from pathlib import Path
content = Path('skills/directing-stickman-videos/references/style-catalog.md').read_text(encoding='utf-8')
banned = [r'\bstickman\b', r'\bstick-figure\b', r'\bstick figure\b', r'\bhollow circular head\b', r'\bhollow head\b', r'\bthin black exposed limbs\b', r'\bmitten-shaped palms\b']
matches = []
for p in banned:
    m = re.findall(p, content, re.I)
    if m: matches.append((p, m))
print('Banned term violations in style-catalog.md:', matches)
assert len(matches) == 0, f'Found violations: {matches}'
print('PASS: Zero banned terms.')
"
```

### 5.2 Verification Test 2: Camera Shot 4 Definition Audit
```powershell
python -c "
import unittest, sys
sys.path.insert(0, 'tests')
from adversarial_m1_test import AdversarialMilestoneM1Tests
suite = unittest.TestSuite()
suite.addTest(AdversarialMilestoneM1Tests('test_06_camera_shot_definitions_angles_lenses_purposes'))
res = unittest.TextTestRunner().run(suite)
assert res.wasSuccessful(), 'Camera shot definitions audit failed!'
print('PASS: Camera shot definitions verified.')
"
```

### 5.3 Verification Test 3: Prompt Blueprint 5-Tier Conformance
```powershell
python -c "
import unittest, sys
sys.path.insert(0, 'tests')
from test_m1_challenger_oracles import TestM1PromptContractAndConsistency
suite = unittest.TestSuite()
suite.addTest(TestM1PromptContractAndConsistency('test_06_style_catalog_blueprint_tier_conformance'))
suite.addTest(TestM1PromptContractAndConsistency('test_10_negative_constraints_consistency'))
res = unittest.TextTestRunner().run(suite)
assert res.wasSuccessful(), 'Blueprint tier conformance failed!'
print('PASS: Blueprints conform to 5-Tier contract.')
"
```

### 5.4 Verification Test 4: Router Anchor Resolution
```powershell
python -c "
import unittest, sys
sys.path.insert(0, 'tests')
from adversarial_m1_test import AdversarialMilestoneM1Tests
suite = unittest.TestSuite()
suite.addTest(AdversarialMilestoneM1Tests('test_10_skill_router_anchors_exist_in_style_catalog'))
res = unittest.TextTestRunner().run(suite)
assert res.wasSuccessful(), 'Router anchors failed!'
print('PASS: SKILL.md router anchors resolve cleanly.')
"
```

### 5.5 Invalidation Conditions
- Any occurrence of `hollow circular head`, `hollow head`, `thin line limbs`, or `single-line torsos` remaining in `style-catalog.md`.
- Shot 4 omitting `- **Lens**:`.
- Any prompt blueprint failing `PromptContractValidator.validate_prompt_text` or missing `[AUDIO & VOICEOVER]`.
- Non-resolution of anchor links `#style-m1`, `#style-m2`, `#style-m3`.

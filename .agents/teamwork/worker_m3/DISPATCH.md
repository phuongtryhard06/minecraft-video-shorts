## 2026-11-11T19:22:49Z
You are worker_m3 (Milestone M3 Worker).
Working directory: d:\du_an\stickman-video-director
State folder: d:\du_an\stickman-video-director\.agents\teamwork\worker_m3

MANDATORY INTEGRITY WARNING:
DO NOT CHEAT. All implementations must be genuine. DO NOT hardcode test results, create dummy/facade implementations, or circumvent the intended task. A teamwork_auditor will independently verify your work. Integrity violations WILL be detected and your work WILL be rejected.

MANDATORY INPUTS:
- Read ORIGINAL_REQUEST.md: d:\du_an\stickman-video-director\.agents\teamwork\ORIGINAL_REQUEST.md
- Read SCOPE.md: d:\du_an\stickman-video-director\.agents\teamwork\orchestrator_gen3\SCOPE.md
- Read Explorer 1 report: d:\du_an\stickman-video-director\.agents\teamwork\explorer_m3_1\handoff.md
- Read Explorer 2 report: d:\du_an\stickman-video-director\.agents\teamwork\explorer_m3_2\handoff.md
- Read Explorer 3 report: d:\du_an\stickman-video-director\.agents\teamwork\explorer_m3_3\handoff.md

EXCLUSIVE FILE WRITE OWNERSHIP:
You own and must create/modify:
1. `skills/directing-stickman-videos/references/prompt-templates.md` (CREATE)
2. `skills/directing-stickman-videos/references/sample-storyboard.md` (CREATE)
3. `skills/directing-stickman-videos/references/historical-cartoon.md` (Surgical cleanup of line 13: replace `2D cel-shaded stick figures` with `2D cel-shaded line figures`)
4. `skills/directing-stickman-videos/references/prehistoric-dark-comedy.md` (Surgical cleanup of line 13: replace `circular stick figure heads` with `circular 2D line heads`)
DO NOT modify any other files.

CRITICAL IMPLEMENTATION RULES (READ CAREFULLY):
1. **THE "NEGATIVE PROHIBITION" RESIDUE TRAP**:
   The automated test suite scanner (`assertFileCleanOfStickman`) checks for the substring `stick` (e.g. `stick figure`, `stickman`, `stick figures`). It does NOT parse semantics. Writing "No stick figures" in a negative constraint WILL TRIGGER A TEST FAILURE!
   Therefore, NEVER write the word `stick` in any form in `prompt-templates.md` or `sample-storyboard.md`!
   Use the voxel-safe negative constraints block:
   `[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds, no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes, no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects, no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays, no raw hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.`

2. **AUDIO & VOICEOVER MANDATE**:
   In all video diffusion prompts, include verbatim:
   `Audio voiceover only, strictly no speech bubbles, no dialogue boxes.`

3. **NATURAL LANGUAGE COLOR DESCRIPTORS**:
   Strictly zero hexadecimal (`#HEX`) and zero `rgb(...)` color codes in prompt bodies. Use natural descriptive color terms (e.g. cyan, denim indigo, moss green, honey gold, charcoal black, pure white).

4. **PROMPT-TEMPLATES.MD REQUIREMENTS**:
   - Provide complete, production-ready 5-tier blueprints for all 3 styles: Style M1 (Classic Voxel Adventure), Style M2 (Expressive Character Comedy), Style M3 (Cyberpunk Action Parable).
   - Each prompt must contain: `[ENVIRONMENT & BIOME]`, `[CHARACTER RIG & VISUAL ANCHOR]`, `[CAMERA CHOREOGRAPHY]`, `[ACTION BLOCKING]` (with `[0–3s]`, `[3–7s]`, `[7–10s]`), `[RENDER & LIGHTING]`, audio voiceover declaration, and standardized `[NEGATIVE CONSTRAINTS]`.
   - Output specifications: Duration (10s), Aspect Ratio (9:16 / 16:9), FPS (24), Resolution (1080p).
   - Biome & Character libraries (Steve, Creeper, JJ with 3D extruded hair & bendable limbs, Tuxedo Cat, BatPunkGirl with 3D extruded hair/flannel and custom 3D energy rifle).
   - 5 core camera shots: Dutch Hero (24mm, 25°–35° tilt, 5°–10° Dutch roll), OTS Standoff (35mm), Expressive Comedy Medium (50mm), Rapid Punch-In Impact Zoom (85mm), Isometric Tactical Bird's-Eye (85mm).
   - Multi-shot sequential prompt package example (30s / 3 shots).

5. **SAMPLE-STORYBOARD.MD REQUIREMENTS**:
   - Follow the complete specification and drop-in content in `explorer_m3_2\handoff.md` Section 4.
   - Header with: Title, Duration (`30s`), Aspect Ratio (`9:16`), Visual Style (`Style M1`), Voice Profile (`Profile 1: Overworld Lore Narrator`), Core Premise & Hook, Voxel Biome & Lighting Palette, BGM Score.
   - 8-column table with exact headers:
     `| Shot ID | Narrative Stage | Voxel Scene | Character Blocking | Camera Motion | English Voiceover | Kinetic Subtitle | Synchronized SFX & BGM |`
   - Exactly 3 shots of 10s: Shot 01 `[00:00–00:10]`, Shot 02 `[00:10–00:20]`, Shot 03 `[00:20–00:30]` summing to 30.0s.
   - Voiceover word budget: strictly 18 to 25 words per shot (Shot 1: 19 words, Shot 2: 19 words, Shot 3: 21 words).
   - Kinetic subtitle specs: bracketed timestamps `[0.00s–10.00s]`, font `Lilita One`, upper-third safe-zone `y = 22%` (strictly `y <= 75%`, NO bottom placement).
   - Mandatory section: `## Continuity Bridges` detailing Spatial Anchor, Motion Vector, Audio Vector.
   - Phase B: Standalone 5-tier production prompts for all 3 shots.
   - Director Confirmation Gate.

6. **TEST EXECUTION & VERIFICATION**:
   After creating the files, run:
   `python tests/verify-minecraft-director.py`
   Verify that tests pass cleanly and document commands and output in your handoff report.

Write your handoff report in `d:\du_an\stickman-video-director\.agents\teamwork\worker_m3\handoff.md` and notify orchestrator when done.

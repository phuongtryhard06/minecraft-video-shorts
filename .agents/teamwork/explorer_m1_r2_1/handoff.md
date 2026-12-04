# Milestone M1 Forensic Remediation Plan: `SKILL.md`

- **Author**: `explorer_m1_r2_1`
- **Role**: Explorer / Forensic Investigator (Read-Only)
- **Target File**: `skills/directing-stickman-videos/SKILL.md`
- **Related Files**: `skills/directing-stickman-videos/references/style-catalog.md`, `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`
- **Date**: 2026-11-11T15:15:00Z
- **Verdict / Status**: Complete Remediation Specification Ready for Worker Implementation

---

## 1. Observation

Direct empirical observations, file line citations, verbatim test failures, and tool command execution results from the Milestone M1 codebase:

### 1.1 Direct Observation of `skills/directing-stickman-videos/SKILL.md` (103 lines)

1. **Camera Shot Enumeration Gap in Phase B**:
   - Location: `skills/directing-stickman-videos/SKILL.md:74-82`
   - Verbatim Content:
     ```markdown
     2. **Phase B (Standalone 5-Tier Production Prompts)**:
        - Upon explicit Phase A approval, produce N standalone prompts conforming strictly to the 5-Tier Prompt Architecture:
          1. `[ENVIRONMENT & BIOME]`
          2. `[CHARACTER RIG & VISUAL ANCHOR]`
          3. `[CAMERA CHOREOGRAPHY]`
          4. `[ACTION BLOCKING]` (`[0–3s]`, `[3–7s]`, `[7–10s]`)
          5. `[RENDER & LIGHTING]`
        - Enforce Anti-Artifact Negative Constraints: Strictly forbid raw hex/RGB color notation, 2D line figures, smooth non-voxel humanoid meshes, and baked-in text/subtitles.
     ```
   - **Defect**: Tier 3 `[CAMERA CHOREOGRAPHY]` does not enumerate or reference the 5 mandatory camera choreographies (`Dutch Hero`, `OTS Standoff`, `Expressive Comedy Medium` / `Expressive Medium`, `Rapid Punch-In`, `Isometric Tactical`).

2. **Test Failure Induced by Missing Camera Shots in `SKILL.md`**:
   - Script: `tests/test_m1_challenger_oracles.py`
   - Execution Output:
     ```text
     FAIL: test_07_cross_file_consistency_camera_shots (__main__.TestM1PromptContractAndConsistency)
     Verify that the 5 mandatory camera shots are explicitly listed across SKILL.md, style-catalog.md, and omni-flash-prompt-contract.md.
     ----------------------------------------------------------------------
     Traceback (most recent call last):
       File "D:\du_an\stickman-video-director\tests\test_m1_challenger_oracles.py", line 163, in test_07_cross_file_consistency_camera_shots
         self.assertIn(shot, skill_text, f"SKILL.md missing explicit reference to shot: {shot}")
     AssertionError: 'Dutch Hero' not found in SKILL.md
     ```

3. **Anchor Navigation Links in `SKILL.md` vs `style-catalog.md`**:
   - Location in `SKILL.md`: Lines 13–15
     ```markdown
     - **Style M1 · Classic Voxel Adventure (经典方块冒险)**: ... Read `references/style-catalog.md#style-m1` ...
     - **Style M2 · Expressive Character Comedy (表情动画喜剧 - Maizen / JJ / Aphmau)**: ... Read `references/style-catalog.md#style-m2` ...
     - **Style M3 · Cyberpunk Action Parable (赛博动作传奇 - Batworld / BatPunkGirl)**: ... Read `references/style-catalog.md#style-m3` ...
     ```
   - Target Headings in `references/style-catalog.md`:
     - Line 17: `## 2. Style M1: Classic Voxel Adventure (经典方块冒险)`
     - Line 65: `## 3. Style M2: Expressive Character Comedy (表情动画喜剧 - Maizen/Aphmau)`
     - Line 114: `## 4. Style M3: Cyberpunk Action Parable (赛博动作传奇 - Batworld/Sci-Fi)`
   - Target Anchors: `style-catalog.md` currently does not contain `<a id="style-m1">` or `<a id="style-m1-classic-voxel-adventure">`. While `tests/adversarial_m1_test.py:test_10` performs a permissive substring match on headings, standard Markdown renderers (GitHub, VS Code, web docs) cannot navigate to `#style-m1` without matching heading slugs (`#style-m1-classic-voxel-adventure`) or explicit HTML anchors.

4. **Conflation in the 5-Stage Heartbeat Engine (`SKILL.md:36-55`)**:
   - Verbatim Content:
     ```markdown
     ## The 5-Stage High-Completion Heartbeat Engine

     Structure every script and storyboard through the 5-stage high-completion narrative flow:
     1. **Stage 1: Golden Hook (`0–3s`)**:
        - Immediate in media res crisis, auditory alert, or visual paradox.
        ...
     2. **Stage 2: Disrupting Assumptions (`3–7s`)**:
        ...
     3. **Stage 3: Escalating Chaos / Conflict (`7–10s`)**:
        ...
     4. **Stage 4: Ultimate Truth / Slapstick Climax**:
        ...
     5. **Stage 5: Elevation & Interactive Discussion**:
        ...
     ```
   - **Defect**: Assigning `0–3s`, `3–7s`, `7–10s` to Stages 1, 2, and 3 confuses the macro multi-clip narrative arc (a 30s or 60s video) with the micro-beats inside an individual 10-second prompt clip. Stages 4 and 5 are left without duration mapping, implying all 5 stages must fit into 10 seconds.

5. **Legacy Terminology Scan on `SKILL.md`**:
   - Command: `Select-String -Path skills\directing-stickman-videos\SKILL.md -Pattern "stickman|stick figure|stick-figure|hollow head|hollow circular head|thin black limbs|thin line limbs|mitten|Zeke|Beanie|Style 1|Style 2|Style 3|Style 4|Style 5|火柴人|简笔画"`
   - Output: `0 matches`.
   - `SKILL.md` is currently 100% clean of banned stickman terminology.

6. **Cross-File Integrity Issues Affecting M1**:
   - `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md:129` contains verbatim `hollow head`:
     `- [ ] ZERO legacy 2D line figures or hollow head terms are present.`
     Fails `test_scenario_t4_05` in `tests/verify-minecraft-director.py`.
   - `skills/directing-stickman-videos/references/style-catalog.md:266-269` (Shot 4: Rapid Punch-In) omits `- **Lens**:`.
   - `skills/directing-stickman-videos/references/style-catalog.md` prompt blueprints (Sections 2.6, 3.6, 4.7) use non-standard tags (`[STYLE]`, `[CHARACTERS]`, `[CINEMATOGRAPHY]`) instead of standardized 5-tier tags.

---

## 2. Logic Chain

1. **Defect 1 (Camera Shot Enumeration)**:
   - `tests/test_m1_challenger_oracles.py` executes `test_07_cross_file_consistency_camera_shots` which checks that `"Dutch Hero"`, `"OTS Standoff"`, `"Expressive Comedy Medium"`, `"Rapid Punch-In"`, and `"Isometric Tactical"` are in `SKILL.md`.
   - In `SKILL.md`, under `Phase B (Standalone 5-Tier Production Prompts)`, item 3 (`[CAMERA CHOREOGRAPHY]`) only stated `3. [CAMERA CHOREOGRAPHY]` with no further enumeration.
   - Therefore, `test_07` asserted `AssertionError: 'Dutch Hero' not found in SKILL.md`.
   - Adding explicit definitions and descriptions of the 5 shots under Phase B Tier 3 directly resolves this failure and provides vital instructional guidance for AI directors.

2. **Defect 2 (Anchor Navigation)**:
   - `SKILL.md` references `references/style-catalog.md#style-m1`, `#style-m2`, and `#style-m3`.
   - In `style-catalog.md`, headings contain numbers and Chinese translations: `## 2. Style M1: Classic Voxel Adventure (经典方块冒险)`.
   - To ensure universal resolution across web browsers, IDE previewers, and automated anchor validators:
     - In `SKILL.md`, update references to `#style-m1-classic-voxel-adventure`, `#style-m2-expressive-character-comedy`, `#style-m3-cyberpunk-action-parable`.
     - In `style-catalog.md`, place dual HTML anchors (`<a id="style-m1"></a><a id="style-m1-classic-voxel-adventure"></a>`) immediately above each corresponding style heading.
   - This ensures both short-form `#style-m1` and slug `#style-m1-classic-voxel-adventure` resolve without dead links.

3. **Defect 3 (Macro Heartbeat vs Micro Beats Decoupling)**:
   - A video directed by this skill has a target duration of multiples of 10s (e.g. 30s = 3 clips, 60s = 6 clips).
   - The 5-Stage Heartbeat Engine (Golden Hook, Disrupting Assumptions, Escalating Chaos, Slapstick Climax, Elevation & Discussion) represents the **macro narrative flow across the entire video**.
   - Conversely, `[0–3s]`, `[3–7s]`, `[7–10s]` represents the **per-clip micro-beats inside Tier 4 `[ACTION BLOCKING]` of each 10-second prompt**.
   - Attaching `(0–3s)` to Stage 1, `(3–7s)` to Stage 2, and `(7–10s)` to Stage 3 misled downstream agents into compressing Stages 1–3 into clip 1 (10s) and leaving Stages 4–5 undefined.
   - Decoupling these concepts in `SKILL.md` with an explicit duration mapping table (30s vs 60s) clarifies the exact pacing architecture.

4. **Defect 4 (Zero Stickman Cleanliness)**:
   - `tests/verify-minecraft-director.py` and `tests/adversarial_m1_test.py` strictly enforce zero occurrences of regexes matching `\bstickman\b`, `\bstick-figure\b`, `\bstick figure\b`, `\bhollow circular head\b`, `\bhollow head\b`, `\bthin black exposed limbs\b`, etc.
   - Negative constraints must formulate bans using positive technical terms (e.g. "Strictly no 2D line figures, no non-voxel circular geometry, no wireframe limbs") and never use legacy tokens like `hollow head`.

---

## 3. Caveats

- **Scope Boundary**: As an Explorer agent, I perform read-only analysis and do not directly write changes to `skills/directing-stickman-videos/` or other production files. The Worker (`worker_m1_r2_1`) will execute the proposed edits.
- **Out-of-Scope Milestones**: Test failures in `tests/verify-minecraft-director.py` relating to Features 5–9 (`README.md`, `voice-continuity.md`, `thumbnail-publishing-kit.md`) belong to Milestone M2; Features 10–11 (`prompt-templates.md`, `sample-storyboard.md`) belong to Milestone M3; total workspace cleanup belongs to Milestone M4. Those are not regressions of M1.

---

## 4. Conclusion: Exact Remediation Specification

The Worker must execute the following exact edits to `skills/directing-stickman-videos/SKILL.md`:

### 4.1 Update Navigation Links in Section `Executive Director & Routing Architecture`

**Target File**: `skills/directing-stickman-videos/SKILL.md`  
**Target Lines**: 12–16

#### Before:
```markdown
Before planning, determine the target visual style and route to the corresponding domain specification:
- **Style M1 · Classic Voxel Adventure (经典方块冒险)**: Pure Minecraft canon (Steve, Alex, Creepers, Villagers, Overworld Plains, rustic oak/cobblestone hut, high-key daylight). Read `references/style-catalog.md#style-m1` and `references/prehistoric-dark-comedy.md` (mob encounter and comedy pacing).
- **Style M2 · Expressive Character Comedy (表情动画喜剧 - Maizen / JJ / Aphmau)**: High-retention domestic and character comedy. Features smooth bendable limbs, 3D extruded hair geometry, articulated eyebrows & 3D mouth phonemes, domestic interiors, companion pets (tuxedo cat), and upper-third kinetic pop subtitles. Read `references/style-catalog.md#style-m2` and `references/cozy-storytelling.md`.
- **Style M3 · Cyberpunk Action Parable (赛博动作传奇 - Batworld / BatPunkGirl)**: Sci-fi and action parables with custom anime-cyberpunk skins (split-dye pastel hair, tied plaid waist-wrap), glowing emissive cyan irises & energy rifles, urban brick alleyways, and dramatic low-angle Dutch tilts. Read `references/style-catalog.md#style-m3` and `references/historical-cartoon.md`.
```

#### After:
```markdown
Before planning, determine the target visual style and route to the corresponding domain specification:
- **Style M1 · Classic Voxel Adventure (经典方块冒险)**: Pure Minecraft canon (Steve, Alex, Creepers, Villagers, Overworld Plains, rustic oak/cobblestone hut, high-key daylight). Read `references/style-catalog.md#style-m1-classic-voxel-adventure` and `references/prehistoric-dark-comedy.md` (mob encounter and comedy pacing).
- **Style M2 · Expressive Character Comedy (表情动画喜剧 - Maizen / JJ / Aphmau)**: High-retention domestic and character comedy. Features smooth bendable limbs, 3D extruded hair geometry, articulated eyebrows & 3D mouth phonemes, domestic interiors, companion pets (tuxedo cat), and upper-third kinetic pop subtitles. Read `references/style-catalog.md#style-m2-expressive-character-comedy` and `references/cozy-storytelling.md`.
- **Style M3 · Cyberpunk Action Parable (赛博动作传奇 - Batworld / BatPunkGirl)**: Sci-fi and action parables with custom anime-cyberpunk skins (split-dye pastel hair, tied plaid waist-wrap), glowing emissive cyan irises & energy rifles, urban brick alleyways, and dramatic low-angle Dutch tilts. Read `references/style-catalog.md#style-m3-cyberpunk-action-parable` and `references/historical-cartoon.md`.
```

---

### 4.2 Decouple and Clarify `The 5-Stage High-Completion Heartbeat Engine` vs Micro-Beats

**Target File**: `skills/directing-stickman-videos/SKILL.md`  
**Target Lines**: 36–55

#### Before:
```markdown
## The 5-Stage High-Completion Heartbeat Engine

Structure every script and storyboard through the 5-stage high-completion narrative flow:
1. **Stage 1: Golden Hook (`0–3s`)**:
   - Immediate in media res crisis, auditory alert, or visual paradox.
   - Style M1: Creeper hiss `ssssss...`, arrow striking door, TNT click.
   - Style M2: Cat swatting at food plate, accidental cake drop, comic gasp.
   - Style M3: Visor alert, energy rifle charging hum, sudden ambush.
   - Never open with slow introductions or generic greetings.
2. **Stage 2: Disrupting Assumptions (`3–7s`)**:
   - The protagonist executes standard gameplay logic or a conventional response, which backfires unexpectedly.
   - Example: MLG water bucket places lava; dirt tower collapses; pet cat turns out to be a master thief.
3. **Stage 3: Escalating Chaos / Conflict (`7–10s`)**:
   - Compounding disaster: Mob reinforcements arrive, physical chase intensifies, high-cadence motion beats.
4. **Stage 4: Ultimate Truth / Slapstick Climax**:
   - The cognitive payoff, comedic explosion, or high-octane tactical resolution.
5. **Stage 5: Elevation & Interactive Discussion**:
   - A memorable narrative takeaway coupled with an irresistible debate question directly prompting viewer comments.
   - Example: *"Would you have survived that MLG clutch? Drop your best trick below!"*
```

#### After:
```markdown
## The 5-Stage High-Completion Heartbeat Engine

Structure every script and multi-shot storyboard through the 5-stage high-completion narrative architecture. Directorial pacing operates on two strictly distinct temporal layers:
- **Macro Narrative Arc (The 5-Stage Heartbeat Engine)**: Spans the **entire duration of the multi-clip video** (e.g., mapped across 3 clips for a 30s video, or 6 clips for a 60s video).
- **Micro-Beat Partitioning (`[0–3s]`, `[3–7s]`, `[7–10s]`)**: Internal chronological rhythm executed **within each individual 10-second standalone generation prompt** (Tier 4 `[ACTION BLOCKING]`).

### Macro Narrative Stages (Story-Wide Progression):
1. **Stage 1: Golden Hook (Macro Opening / Clip 1 Hook)**:
   - Immediate *in media res* crisis, auditory trigger, or visual paradox within the initial seconds of the video.
   - Style M1: Creeper hiss `ssssss...`, arrow striking wooden door, TNT ignition click.
   - Style M2: Cat swatting at food plate, accidental cake drop, comic gasp.
   - Style M3: Visor alert, energy rifle charging hum, sudden rooftop ambush.
   - Never open with slow expository introductions, logo cards, or generic greetings.
2. **Stage 2: Disrupting Assumptions (Setup Subversion)**:
   - The protagonist executes standard gameplay logic or a conventional survival response, which backfires unexpectedly.
   - Example: MLG water bucket accidentally places lava; escape dirt tower collapses; pet cat reveals hidden motives.
3. **Stage 3: Escalating Chaos / Conflict (Mid-Video Tension Escalation)**:
   - Compounding disaster: mob reinforcements arrive, redstone traps misfire, physical chase intensifies with high-cadence motion beats.
4. **Stage 4: Ultimate Truth / Slapstick Climax (Peak Conflict / Climax Payoff)**:
   - The cognitive payoff, catastrophic comic detonation, or high-octane tactical resolution where the conflict reaches peak intensity.
5. **Stage 5: Elevation & Interactive Discussion (Resolution & Debate Outro / Final Clip)**:
   - A memorable narrative takeaway coupled with an irresistible debate question directly prompting viewer comments.
   - Example: *"Would you have survived that MLG clutch? Drop your best trick below!"*

### Narrative Stage Mapping across Video Duration:
- **30-Second Shorts (3 Clips of 10s each)**:
  - **Clip 1 (0–10s)**: Stage 1 (Golden Hook) & Stage 2 (Disrupting Assumptions).
  - **Clip 2 (10–20s)**: Stage 3 (Escalating Chaos / Conflict).
  - **Clip 3 (20–30s)**: Stage 4 (Slapstick Climax) & Stage 5 (Elevation & Discussion).
- **60-Second Story Parables (6 Clips of 10s each)**:
  - **Clip 1 (0–10s)**: Stage 1 (Golden Hook).
  - **Clip 2 (10–20s)**: Stage 2 (Disrupting Assumptions).
  - **Clips 3–4 (20–40s)**: Stage 3 (Escalating Chaos & Deepening Conflict).
  - **Clip 5 (40–50s)**: Stage 4 (Ultimate Truth / Tactical Climax).
  - **Clip 6 (50–60s)**: Stage 5 (Elevation & Interactive Discussion).
```

---

### 4.3 Explicitly Enumerate the 5 Mandatory Camera Shots in Phase B

**Target File**: `skills/directing-stickman-videos/SKILL.md`  
**Target Lines**: 74–82

#### Before:
```markdown
2. **Phase B (Standalone 5-Tier Production Prompts)**:
   - Upon explicit Phase A approval, produce N standalone prompts conforming strictly to the 5-Tier Prompt Architecture:
     1. `[ENVIRONMENT & BIOME]`
     2. `[CHARACTER RIG & VISUAL ANCHOR]`
     3. `[CAMERA CHOREOGRAPHY]`
     4. `[ACTION BLOCKING]` (`[0–3s]`, `[3–7s]`, `[7–10s]`)
     5. `[RENDER & LIGHTING]`
   - Enforce Anti-Artifact Negative Constraints: Strictly forbid raw hex/RGB color notation, 2D line figures, smooth non-voxel humanoid meshes, and baked-in text/subtitles.
```

#### After:
```markdown
2. **Phase B (Standalone 5-Tier Production Prompts)**:
   - Upon explicit Phase A approval, produce N standalone prompts conforming strictly to the 5-Tier Prompt Architecture:
     1. `[ENVIRONMENT & BIOME]`: Specific voxel block types, biome setting, interior furnishings, weather, and time of day.
     2. `[CHARACTER RIG & VISUAL ANCHOR]`: Exact skin DNA, 3D extruded geometry layers (0.5–1.0 voxels), joint articulation model (rigid hinge vs smooth bendable), and emissive channels.
     3. `[CAMERA CHOREOGRAPHY]`: Explicitly select and specify one of the **5 Mandatory Camera Shots**:
        - **Dutch Hero (The Dramatic Dutch Hero Shot)**: Low-angle dynamic diagonal tilt (15°–25° Dutch angle) with a 24mm wide-angle lens, looking upward from ground level to accentuate scale, heroic dominance, or high-stakes arrival.
        - **OTS Standoff (The Over-The-Shoulder Standoff)**: Asymmetrical over-the-shoulder framing with a 35mm standard lens, placing protagonist in foreground edge contrasting against mob or rival in background to create spatial depth and confrontation tension.
        - **Expressive Comedy Medium (Expressive Medium)**: Eye-level medium framing (two-shot or single) with a 50mm portrait lens and shallow depth of field, focusing directly on expressive facial acting, 3D articulated eyebrows, and mouth visemes.
        - **Rapid Punch-In (The Rapid Punch-In Impact Zoom)**: High-cadence instant zoom snap (4-frame focal snap from medium to 85mm/105mm extreme close-up or digital crash zoom) punctuating sudden comedic failure, panic, or shock reveals.
        - **Isometric Tactical (The Isometric Tactical Bird's-Eye)**: Elevated 45° bird's-eye perspective with an 85mm orthographic/telephoto compression lens, capturing spatial layout, mob pathfinding, redstone contraptions, or team tactical positioning.
     4. `[ACTION BLOCKING]`: Chronological action beats partitioned into `[0–3s]`, `[3–7s]`, and `[7–10s]` detailing character locomotion, physical gags, and mob reactions.
     5. `[RENDER & LIGHTING]`: Ray-traced ambient occlusion, key/rim/fill lighting setup, volumetric atmospheric light rays, and render engine style (Blender Cycles / UE5 voxel look).
   - Enforce Audio Integration: Include explicit line specification `Audio voiceover only, strictly no speech bubbles, no dialogue boxes` quoting spoken dialogue and delivery tone.
   - Enforce Anti-Artifact Negative Constraints: Append standardized `[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no thin line limbs, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no wireframe characters. Strictly no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes. Strictly no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects. Strictly no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays. Strictly no hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.`
```

---

### 4.4 Synchronized Remediation Required in Related M1 Files

To ensure the worker achieves 100% test pass on the test suites:

1. **`skills/directing-stickman-videos/references/style-catalog.md`**:
   - Insert explicit HTML anchors above style headings:
     - Above line 17: `<a id="style-m1"></a><a id="style-m1-classic-voxel-adventure"></a>`
     - Above line 65: `<a id="style-m2"></a><a id="style-m2-expressive-character-comedy"></a>`
     - Above line 114: `<a id="style-m3"></a><a id="style-m3-cyberpunk-action-parable"></a>`
   - In Section 7, Shot 4 (`The Rapid Punch-In`, lines 266–269), add the missing lens:
     ```markdown
     - **Lens**: 50mm portrait lens executing rapid push-in to 85mm/105mm tight framing (or digital crash zoom).
     ```
   - In Sections 2.6, 3.6, and 4.7, replace prompt blueprints with standardized 5-tier tags (`[ENVIRONMENT & BIOME]`, `[CHARACTER RIG & VISUAL ANCHOR]`, `[CAMERA CHOREOGRAPHY]`, `[ACTION BLOCKING]`, `[RENDER & LIGHTING]`), add Audio specification, and include `[NEGATIVE CONSTRAINTS]:`.
   - In Section 10.2, align negative constraints header and remove `hollow circular heads` (replace with `non-voxel circular geometry`).

2. **`skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`**:
   - In line 88, replace `no hollow circular heads` with `no non-voxel circular geometry`.
   - In line 129, replace `- [ ] ZERO legacy 2D line figures or hollow head terms are present.` with:
     ```markdown
     - [ ] ZERO legacy 2D line figures, wireframe limbs, or non-voxel circular geometry terms are present.
     ```
   - In Section 3, insert Section 3.1 containing a complete, copy-pasteable assembled 5-Tier prompt example block.

---

## 5. Verification Method

To independently verify that the remediations resolve all issues:

1. **Verify Camera Shot Consistency across All Files**:
   ```powershell
   python tests/test_m1_challenger_oracles.py TestM1PromptContractAndConsistency.test_07_cross_file_consistency_camera_shots
   ```
   *Expected Result*: Returns `OK` (0 failures), confirming that `"Dutch Hero"`, `"OTS Standoff"`, `"Expressive Comedy Medium"`, `"Rapid Punch-In"`, and `"Isometric Tactical"` are detected in `SKILL.md`.

2. **Verify Anchor Resolution in `SKILL.md`**:
   ```powershell
   python tests/adversarial_m1_test.py AdversarialMilestoneM1Tests.test_10_skill_router_anchors_exist_in_style_catalog
   ```
   *Expected Result*: Returns `OK` (0 failures), confirming that all referenced anchors exist in `style-catalog.md`.

3. **Verify Zero Stickman Keywords in `SKILL.md` and All M1 Files**:
   ```powershell
   python tests/adversarial_m1_test.py AdversarialMilestoneM1Tests.test_03_scan_banned_stickman_terms_in_m1_files
   ```
   *Expected Result*: Returns `OK` (0 failures).

4. **Verify Schema Conformance in Official Project Test Harness**:
   ```powershell
   python tests/verify-minecraft-director.py Tier4RealWorldScenarios.test_scenario_t4_05_reference_guides_schema_conformance
   ```
   *Expected Result*: Returns `OK` (0 failures), confirming the elimination of `hollow head`.

5. **Full Adversarial Test Run**:
   ```powershell
   python tests/adversarial_m1_test.py
   python tests/test_m1_challenger_oracles.py
   ```
   *Expected Result*: All 10 tests in `adversarial_m1_test.py` and all 10 tests in `test_m1_challenger_oracles.py` pass cleanly with exit code 0.

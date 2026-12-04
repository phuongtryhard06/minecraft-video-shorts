# Adversarial Challenge & Empirical Verification Report: Milestone M1

- **Agent**: `challenger_m1_2`
- **Role**: Empirical Challenger (critic, specialist)
- **State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\challenger_m1_2`
- **Date**: 2026-11-11T15:01:00Z
- **Verdict**: **REQUEST_CHANGES**

---

## 1. Observation

Direct empirical observations gathered by executing automated test scripts and inspecting Milestone M1 files:

### 1.1 Automated Test Execution Results

1. **Adversarial Test Suite (`tests/adversarial_m1_test.py`) Execution**:
   - Command: `python tests/adversarial_m1_test.py`
   - Result: Exited with code 1, `FAILED (failures=3)` out of 10 tests.
   - Verbatim Output:
     ```text
     ..F..F..F.
     ======================================================================
     FAIL: test_03_scan_banned_stickman_terms_in_m1_files (__main__.AdversarialMilestoneM1Tests)
     ----------------------------------------------------------------------
     Traceback (most recent call last):
       File "D:\du_an\stickman-video-director\tests\adversarial_m1_test.py", line 76, in test_03_scan_banned_stickman_terms_in_m1_files
         self.assertEqual(
     AssertionError: 1 != 0 : Found 1 banned stickman/legacy term violations:
     omni-flash-prompt-contract.md:129 matches '\bhollow head\b': "- [ ] ZERO legacy 2D line figures or hollow head terms are present."

     ======================================================================
     FAIL: test_06_camera_shot_definitions_angles_lenses_purposes (__main__.AdversarialMilestoneM1Tests)
     ----------------------------------------------------------------------
     Traceback (most recent call last):
       File "D:\du_an\stickman-video-director\tests\adversarial_m1_test.py", line 149, in test_06_camera_shot_definitions_angles_lenses_purposes
         self.assertEqual(
     AssertionError: 1 != 0 : Camera shot definition gaps found:
     Shot 'The Rapid Punch-In' is missing 'Lens' definition.

     ======================================================================
     FAIL: test_09_style_catalog_prompt_blueprints_conformance (__main__.AdversarialMilestoneM1Tests)
     ----------------------------------------------------------------------
     Traceback (most recent call last):
       File "D:\du_an\stickman-video-director\tests\adversarial_m1_test.py", line 210, in test_09_style_catalog_prompt_blueprints_conformance
         self.assertEqual(
     AssertionError: 12 != 0 : Prompt blueprints in style-catalog.md do not conform to 5-tier tags:
     Blueprint #1 missing Tier 2 Character Rig tag
     Blueprint #1 missing Tier 3 Camera Choreography tag
     Blueprint #1 missing Tier 4 Action Blocking tag
     Blueprint #1 missing Tier 5 Render & Lighting tag
     Blueprint #2 missing Tier 2 Character Rig tag
     Blueprint #2 missing Tier 3 Camera Choreography tag
     Blueprint #2 missing Tier 4 Action Blocking tag
     Blueprint #2 missing Tier 5 Render & Lighting tag
     Blueprint #3 missing Tier 2 Character Rig tag
     Blueprint #3 missing Tier 3 Camera Choreography tag
     Blueprint #3 missing Tier 4 Action Blocking tag
     Blueprint #3 missing Tier 5 Render & Lighting tag
     ```

2. **Official Project Verification Suite (`tests/verify-minecraft-director.py`) Execution**:
   - Command: `python tests/verify-minecraft-director.py`
   - Verbatim Output (Failure #29):
     ```text
     FAIL: __main__.Tier4RealWorldScenarios.test_scenario_t4_05_reference_guides_schema_conformance
     Details: <re.Match object; span=(9747, 9758), match='hollow head'> is not None : File omni-flash-prompt-contract.md contains banned term 'hollow head'
     Location: D:\du_an\stickman-video-director\tests\verify-minecraft-director.py:293
     ```
   - Target line in `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`:
     - Line 129: `- [ ] ZERO legacy 2D line figures or hollow head terms are present.`

### 1.2 File-Specific Observations

1. **`skills/directing-stickman-videos/references/style-catalog.md` (Lines 250–274)**:
   - Shot 1 (Dramatic Dutch Hero Shot): Defines `Position & Angle`, `Lens` (24mm wide angle), and `Directorial Intent`.
   - Shot 2 (OTS Standoff): Defines `Position & Angle`, `Lens` (35mm standard lens), and `Directorial Intent`.
   - Shot 3 (Expressive Comedy Medium): Defines `Position & Angle`, `Lens` (50mm portrait lens), and `Directorial Intent`.
   - Shot 4 (Rapid Punch-In, lines 266–269):
     ```markdown
     4. **The Rapid Punch-In (Impact Zoom)**:
        - **Position & Angle**: Instant 4-frame snap-zoom from medium shot into an Extreme Close-Up (ECU) on character eyes or open mouth.
        - **Directorial Intent**: Accentuates comic disbelief, catastrophic failures, sudden plot twists, or explosive reveals.
     ```
     **Missing**: No `Lens` specification is defined for Shot 4.
   - Shot 5 (Isometric Tactical): Defines `Position & Angle`, `Lens` (85mm orthographic/telephoto compression), and `Directorial Intent`.

2. **`skills/directing-stickman-videos/references/style-catalog.md` (Prompt Blueprints at Lines 54–61, 103–110, 151–158)**:
   - Blueprint tags used:
     - `[STYLE]: ...`
     - `[ENVIRONMENT]: ...`
     - `[CHARACTERS]: ...`
     - `[ACTION & BLOCKING]: ...`
     - `[CINEMATOGRAPHY]: ...`
     - `[NEGATIVE CONSTRAINTS]: ...`
   - Contract tags specified by `omni-flash-prompt-contract.md` (lines 38–71) and `PROJECT.md` (lines 38–43):
     - Tier 1: `[ENVIRONMENT & BIOME]`
     - Tier 2: `[CHARACTER RIG & VISUAL ANCHOR]`
     - Tier 3: `[CAMERA CHOREOGRAPHY]`
     - Tier 4: `[ACTION BLOCKING]`
     - Tier 5: `[RENDER & LIGHTING]`
   - Empirical validation with `PromptContractValidator.validate_prompt_text` failed on all 3 blueprints with 4 missing tiers each.

3. **`skills/directing-stickman-videos/SKILL.md` (Lines 13–15)**:
   - Lines 13–15 route to:
     - `references/style-catalog.md#style-m1`
     - `references/style-catalog.md#style-m2`
     - `references/style-catalog.md#style-m3`
   - Inspection of `references/style-catalog.md` reveals that neither `<a id="style-m1">` anchor tags nor headings matching `#style-m1` exist. The actual markdown headings are:
     - Line 17: `## 2. Style M1: Classic Voxel Adventure (经典方块冒险)`
     - Line 65: `## 3. Style M2: Expressive Character Comedy (表情动画喜剧 - Maizen/Aphmau)`
     - Line 114: `## 4. Style M3: Cyberpunk Action Parable (赛博动作传奇 - Batworld/Sci-Fi)`
   - Result: In-browser or editor jump links to `#style-m1`, `#style-m2`, and `#style-m3` fail to resolve to the target sections.

---

## 2. Logic Chain

1. **Banned Term Invalidation Chain**:
   - The project's automated verification harness `tests/verify-minecraft-director.py` enforces `assertFileCleanOfStickman` on reference files (line 291).
   - `BANNED_STICKMAN_TERMS` in the harness explicitly includes `r"\bhollow head\b"`.
   - `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md` at line 129 literally contains `hollow head`.
   - As observed in Observation 1.1, this triggers a direct `AssertionError` in `test_scenario_t4_05_reference_guides_schema_conformance`.
   - Conclusion: The claim in `worker_m1/handoff.md` that all 5 files contain "zero matches" for banned stickman terms was evaluated only against the worker's own subset regex and is empirically false against the authoritative project test suite.

2. **Camera Shot Parameter Gap Chain**:
   - The mission instructions state: *"Test that all 5 camera shot types (Dutch Hero, OTS Standoff, Expressive Medium, Rapid Punch-In, Isometric Tactical) are clearly defined with angles, lenses, and purposes."*
   - Inspection of `references/style-catalog.md` shows Shots 1, 2, 3, and 5 clearly define `Lens: ...`.
   - Shot 4 (The Rapid Punch-In) omits the lens specification entirely.
   - Conclusion: Shot 4 fails the explicit requirement for lens definition, leading to ambiguity in downstream prompt generation.

3. **Prompt Architecture Inconsistency Chain**:
   - `omni-flash-prompt-contract.md` and `PROJECT.md` define an interface contract requiring prompts to follow the 5-Tier structure (`[ENVIRONMENT & BIOME]`, `[CHARACTER RIG & VISUAL ANCHOR]`, `[CAMERA CHOREOGRAPHY]`, `[ACTION BLOCKING]`, `[RENDER & LIGHTING]`).
   - The 3 "Tested Generation Prompt Blueprints" embedded in `style-catalog.md` (Sections 2.6, 3.6, and 4.7) use non-standard tags (`[STYLE]`, `[CHARACTERS]`, `[CINEMATOGRAPHY]`).
   - When parsed by the project's own `PromptContractValidator.validate_prompt_text`, all 3 blueprints produce 4 validation errors each.
   - Conclusion: Examples provided in `style-catalog.md` violate the prompt contract defined in `omni-flash-prompt-contract.md`.

4. **Navigational Integrity Chain**:
   - `SKILL.md` serves as the primary conversational router and directs users/agents to `references/style-catalog.md#style-m1`, `#style-m2`, `#style-m3`.
   - Without corresponding HTML anchors or exact heading slugs in `style-catalog.md`, deep links fail to resolve to the relevant section.
   - Conclusion: Anchors must be explicitly added to `style-catalog.md`.

---

## 3. Caveats

- **Scope Boundary**: Files belonging to Milestone M2 (e.g. `storyboard-template.md`, `README.md`, `prehistoric-dark-comedy.md`) and Milestone M3 (e.g. `prompt-templates.md`, `sample-storyboard.md`) were excluded from this M1 challenge as they are scheduled for subsequent milestones.
- **Node Autopilot Scripts**: `scripts/autopilot.mjs` and canvas-related unit tests in `tests/*.test.mjs` belong to the legacy stickman Autopilot engine and are slated for retirement/replacement in M4.

---

## 4. Conclusion & Explicit Verdict

**Verdict**: **REQUEST_CHANGES**

Milestone M1 cannot be approved in its current state due to 3 reproducible empirical test failures and 1 navigational defect:
1. **[HIGH] Banned Term Residue in `omni-flash-prompt-contract.md:129`**: Line 129 contains `hollow head`, failing `test_scenario_t4_05_reference_guides_schema_conformance` in `tests/verify-minecraft-director.py`.
2. **[MEDIUM] Incomplete Camera Shot Definition in `style-catalog.md:266`**: Shot 4 (Rapid Punch-In) lacks an explicit `Lens` specification.
3. **[HIGH] Prompt Blueprint Schema Mismatch in `style-catalog.md` (Sections 2.6, 3.6, 4.7)**: Blueprints fail `PromptContractValidator` because they use non-standard tags instead of the official 5-tier tags.
4. **[LOW] Broken Anchor Slugs in `SKILL.md:13-15`**: Links `#style-m1`, `#style-m2`, `#style-m3` lack corresponding anchor tags in `style-catalog.md`.

### Required Worker Actions:
1. In `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md` (line 129):
   - Replace `hollow head` with a non-matching descriptor, e.g.:
     `- [ ] ZERO legacy 2D line figures, wireframe limbs, or circular head descriptors are present.`
2. In `skills/directing-stickman-videos/references/style-catalog.md` (Section 7, Shot 4):
   - Add the missing `Lens` specification, e.g.:
     `- **Lens**: 50mm portrait lens executing rapid push-in to 85mm/105mm tight framing (or digital crash zoom).`
3. In `skills/directing-stickman-videos/references/style-catalog.md` (Sections 2.6, 3.6, 4.7):
   - Align the prompt blueprints to the strict 5-tier schema:
     `[ENVIRONMENT & BIOME]: ...`
     `[CHARACTER RIG & VISUAL ANCHOR]: ...`
     `[CAMERA CHOREOGRAPHY]: ...`
     `[ACTION BLOCKING]: [0-3s] ... [3-7s] ... [7-10s] ...`
     `[RENDER & LIGHTING]: ...`
     `[NEGATIVE CONSTRAINTS]: ...`
4. In `skills/directing-stickman-videos/references/style-catalog.md`:
   - Add explicit anchor tags `<a id="style-m1"></a>`, `<a id="style-m2"></a>`, `<a id="style-m3"></a>` above headings for Sections 2, 3, and 4.

---

## 5. Verification Method

To independently reproduce all observations and verify the required fixes:

1. **Run the Adversarial Test Suite**:
   ```powershell
   python tests/adversarial_m1_test.py
   ```
   - Current status: `FAILED (failures=3)`.
   - Invalidation condition: All 10 tests pass cleanly with exit code 0.

2. **Run Reference Guides Schema Conformance in Official Project Test**:
   ```powershell
   python -c "
   import unittest, importlib.util
   spec = importlib.util.spec_from_file_location('vmd', 'tests/verify-minecraft-director.py')
   mod = importlib.util.module_from_spec(spec)
   spec.loader.exec_module(mod)
   suite = unittest.TestSuite()
   suite.addTest(mod.Tier4RealWorldScenarios('test_scenario_t4_05_reference_guides_schema_conformance'))
   unittest.TextTestRunner().run(suite)
   "
   ```
   - Current status: `FAIL: File omni-flash-prompt-contract.md contains banned term 'hollow head'`.
   - Invalidation condition: Passes cleanly once line 129 is sanitized.

3. **Verify Blueprint Conformance via `PromptContractValidator`**:
   ```powershell
   python -c "
   import importlib.util
   spec = importlib.util.spec_from_file_location('vmd', 'tests/verify-minecraft-director.py')
   mod = importlib.util.module_from_spec(spec)
   spec.loader.exec_module(mod)
   doc = mod.MarkdownDoc(mod.Path('skills/directing-stickman-videos/references/style-catalog.md'))
   for i, b in enumerate(doc.get_code_blocks('text')):
       if '[ENVIRONMENT' in b:
           valid, errs = mod.PromptContractValidator.validate_prompt_text(b)
           print(f'Blueprint {i} valid: {valid}, errs: {errs}')
   "
   ```
   - Invalidation condition: All blueprints return `valid: True, errs: []`.

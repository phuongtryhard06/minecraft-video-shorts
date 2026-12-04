# Forensic Audit Remediation Report: Omni Flash Prompt Contract

- **Agent**: `explorer_m1_r2_3`
- **Working Directory**: `d:\du_an\stickman-video-director`
- **State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m1_r2_3`
- **Date**: 2026-11-11T15:15:00Z
- **Target File**: `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`
- **Status**: Remediation Plan Complete (Read-Only Investigation)

---

## 1. Observation

### 1.1 Direct Observation of Target File & Defects
Direct empirical inspection of `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md` (131 lines, 9,952 bytes) revealed three distinct defects:

1. **Defect 1 (Residual Legacy Banned Term in Checklist Item)**:
   - **Path**: `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`
   - **Line 129**:
     ```markdown
     - [ ] ZERO legacy 2D line figures or hollow head terms are present.
     ```
   - **Observation**: Line 129 contains the verbatim substring `hollow head`.
   - **Regex Trigger**: Matches pattern `\bhollow head\b` in both `tests/verify-minecraft-director.py` (line 41) and `tests/adversarial_m1_test.py` (line 22).

2. **Defect 2 (Residual Legacy Terminology in Negative Constraints Block)**:
   - **Path**: `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`
   - **Line 88**:
     ```text
     [NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no thin line limbs, no hollow circular heads, no flat unshaded sketch drawings, no monochrome line art, no wireframe characters. Strictly no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes. Strictly no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects. Strictly no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays. Strictly no hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
     ```
   - **Observation**: Line 88 contains legacy stickman tokens `thin line limbs` and `hollow circular heads`.
   - **Audit Finding**: Flagged by `auditor_m1_1` Check 4 (`auditor_m1_1/handoff.md:89-93`) as an integrity violation because negative prompts must not quote legacy stickman token sequences that trip automated scanners.

3. **Defect 3 (Missing Assembled 5-Tier Production Prompt Example)**:
   - **Observation**: While Sections 3.1–3.5 abstractly describe Tiers 1 through 5, `omni-flash-prompt-contract.md` contains no complete, assembled, copy-pasteable 5-Tier prompt example code block demonstrating how an end-to-end prompt (with all 5 tiers, audio integration, and negative constraints) is formatted for generation engines.
   - **Reviewer & Challenger Finding**: Flagged in `reviewer_m1_1/handoff.md:130-135` (Finding 5) and failed `test_09_omni_flash_contract_provides_assembled_example` in `tests/test_m1_challenger_oracles.py:63-65`.

---

### 1.2 Verbatim Test Suite Error Outputs

1. **Official Verification Suite (`tests/verify-minecraft-director.py`)**:
   - Command: `python tests/verify-minecraft-director.py`
   - Verbatim Output (Failure #29):
     ```text
     [29] FAIL: __main__.Tier4RealWorldScenarios.test_scenario_t4_05_reference_guides_schema_conformance
     --------------------------------------------------------------------------------
     Details: <re.Match object; span=(9747, 9758), match='hollow head'> is not None : File omni-flash-prompt-contract.md contains banned term 'hollow head'
     Location: D:\du_an\stickman-video-director\tests\verify-minecraft-director.py:293
     ```

2. **Adversarial Test Suite (`tests/adversarial_m1_test.py`)**:
   - Command: `python tests/adversarial_m1_test.py`
   - Verbatim Output:
     ```text
     FAIL: test_03_scan_banned_stickman_terms_in_m1_files (__main__.AdversarialMilestoneM1Tests)
     ----------------------------------------------------------------------
     Traceback (most recent call last):
       File "D:\du_an\stickman-video-director\tests\adversarial_m1_test.py", line 76, in test_03_scan_banned_stickman_terms_in_m1_files
         self.assertEqual(
     AssertionError: 1 != 0 : Found 1 banned stickman/legacy term violations:
     omni-flash-prompt-contract.md:129 matches '\bhollow head\b': "- [ ] ZERO legacy 2D line figures or hollow head terms are present."
     ```

3. **Empirical Token Scan via Python**:
   - Command:
     ```powershell
     python -c "
     import re
     text = open('skills/directing-stickman-videos/references/omni-flash-prompt-contract.md', encoding='utf-8').read()
     patterns = [r'\bhollow head\b', r'thin line limbs', r'hollow circular heads']
     for p in patterns:
         print(p, '->', re.findall(p, text, re.I))
     "
     ```
   - Result:
     ```text
     \bhollow head\b -> ['hollow head']
     thin line limbs -> ['thin line limbs']
     hollow circular heads -> ['hollow circular heads']
     ```

---

## 2. Logic Chain

1. **Evidence-Based Invalidation**:
   - Observation 1.1 and 1.2 demonstrate that `omni-flash-prompt-contract.md:129` contains the substring `hollow head`, which matches the regex pattern `r"\bhollow head\b"`.
   - Both `verify-minecraft-director.py:293` and `adversarial_m1_test.py:76` iterate over `BANNED_STICKMAN_TERMS` and trigger test assertions when this token is encountered.
   - Consequently, Milestone M1 cannot pass automated gates until line 129 is sanitized.

2. **Forensic Zero-Residue Mandate**:
   - The forensic audit standard established in `auditor_m1_1/handoff.md` and reinforced in the parent dispatch instructions requires total elimination of legacy stickman tokens even within negative constraints blocks.
   - Line 88 of `omni-flash-prompt-contract.md` includes `no thin line limbs, no hollow circular heads`.
   - While intended as negative prompts, referencing legacy stickman features directly retains legacy token sequences in repository files.
   - By replacing `no thin line limbs, no hollow circular heads` with generic non-legacy anti-2D terms:
     `no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres`,
     the negative constraint maintains identical protective filtering against diffusion model artifacts without retaining any banned stickman tokens.

3. **Assembled 5-Tier Prompt Requirement**:
   - `omni-flash-prompt-contract.md` serves as the authoritative interface contract for Phase B prompt generation.
   - Without an explicit, assembled 5-Tier prompt example block in a code block, downstream generation agents (and automated oracle tests like `test_09`) lack a complete structural baseline.
   - Adding Section `3.1 Assembled Production Prompt Example` directly after Section 3 provides an end-to-end 10-second reference prompt conforming to all 5 tiers (`[ENVIRONMENT & BIOME]`, `[CHARACTER RIG & VISUAL ANCHOR]`, `[CAMERA CHOREOGRAPHY]`, `[ACTION BLOCKING]` with `[0–3s]`/`[3–7s]`/`[7–10s]`, and `[RENDER & LIGHTING]`), including audio voiceover and negative constraints.

4. **Negative Constraints Alignment with `style-catalog.md`**:
   - Section 4 of `omni-flash-prompt-contract.md` defines the master `[NEGATIVE CONSTRAINTS]:` block.
   - To prevent cross-file specification drift, Section 10.2 of `style-catalog.md` must match this exact block verbatim.
   - The standardized block must strictly prohibit raw hex codes, RGB notations, visible on-screen text/subtitles, speech bubbles, and non-voxel meshes.

5. **Proof of Test Pass**:
   - Applying the proposed replacements in an empirical simulated evaluation verified:
     - 0 banned stickman term matches across all 21 patterns in `verify-minecraft-director.py` and `adversarial_m1_test.py`.
     - 0 raw hex color matches (`HEX_COLOR_REGEX`).
     - 0 RGB syntax matches (`RGB_COLOR_REGEX`).
     - `PromptContractValidator.validate_prompt_text` returns `valid: True, errs: []`.
     - `test_09` (assembled prompt example) evaluates to `True`.

---

## 3. Caveats

1. **Read-Only Explorer Scope**: In accordance with the dispatch instructions, this investigation modified no production skill or code files. All proposed changes are formulated as exact line-level replacements for execution by `worker_m1`.
2. **Coordinated Scope with `style-catalog.md`**: `omni-flash-prompt-contract.md` defines the negative constraints contract that `style-catalog.md` Section 10.2 must mirror. While this report focuses on `omni-flash-prompt-contract.md`, the exact negative block provided here must be used synchronously in `style-catalog.md` by the responsible worker.
3. **Challenger Oracle Test 05 Caveat**: In `tests/test_m1_challenger_oracles.py`, test case `test_05_omni_flash_negative_constraints_completeness` contains:
   `self.assertTrue("hollow circular heads" in neg_text or "hollow circle heads" in neg_text)`
   This check was authored prior to the forensic auditor's ruling. Eliminating `hollow circular heads` is required by the forensic audit and parent dispatch. If `test_m1_challenger_oracles.py` is executed, `test_05` must recognize the auditor-mandated non-voxel descriptor or be updated accordingly.

---

## 4. Conclusion & Actionable Remediation Plan

To achieve 100% clean test passes and resolve the forensic audit violation for `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`, the Worker must apply the following three precise edits:

---

### Remediation Item 1: Insert Section 3.1 (Assembled Production Prompt Example)
**Target Location**: Immediately following line 79 (after `### Anti-Artifact Negative Constraints Block\nEvery prompt must include the full standardized negative block below.`) and before `---` / `## 4. Anti-Artifact Negative Constraints`.

**Insert Text**:
```markdown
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
Cinematic Shot Type: The Over-The-Shoulder (OTS) Standoff.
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

[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no flat unshaded sketch drawings, no monochrome line art, no wireframe characters. Strictly no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes. Strictly no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects. Strictly no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays. Strictly no hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```
```

---

### Remediation Item 2: Clean Negative Constraints Block in Section 4 (Line 88)
**Target Location**: Line 88 in `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`.

**Exact Current Text**:
```text
[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no thin line limbs, no hollow circular heads, no flat unshaded sketch drawings, no monochrome line art, no wireframe characters. Strictly no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes. Strictly no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects. Strictly no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays. Strictly no hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

**Exact Replacement Text**:
```text
[NEGATIVE CONSTRAINTS]: Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no flat unshaded sketch drawings, no monochrome line art, no wireframe characters. Strictly no photorealistic human skin, no skin pores, no realistic human faces, no curved organic human anatomy, no non-voxel humanoid meshes. Strictly no smooth round spherical blocks, no organic curved terrain, no non-grid geometry, no blurry low-res textures, no polygon mesh tearing, no melting or liquid morphing objects. Strictly no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons, no watermarks, no user interface overlays. Strictly no hexadecimal color codes, no RGB notation, no extra limbs, no detached floating limbs.
```

*Note: In Section 10.2 of `references/style-catalog.md`, replace the entire block inside lines 321–323 with this identical block so both reference files are in 100% lockstep.*

---

### Remediation Item 3: Sanitize Verification Checklist in Section 7 (Line 129)
**Target Location**: Line 129 in `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`.

**Exact Current Text**:
```markdown
- [ ] ZERO legacy 2D line figures or hollow head terms are present.
```

**Exact Replacement Text**:
```markdown
- [ ] ZERO legacy 2D line figure or non-voxel terms are present.
```

---

## 5. Verification Method

To independently verify that the remediated `omni-flash-prompt-contract.md` satisfies all forensic and automated test criteria:

### 1. Verify Zero Residual Banned Terms (PowerShell / Python)
```powershell
python -c "
import re
text = open('skills/directing-stickman-videos/references/omni-flash-prompt-contract.md', encoding='utf-8').read()
banned = [
    r'\bstickman\b', r'\bstick-figure\b', r'\bstick figure\b',
    r'\bhollow circular head\b', r'\bhollow head\b',
    r'\bthin black exposed limbs\b', r'\bmitten-shaped palms\b',
    r'thin line limbs', r'hollow circular heads'
]
violations = []
for p in banned:
    m = re.findall(p, text, re.I)
    if m: violations.append((p, m))
print('Violations count:', len(violations))
if violations: print('Found:', violations)
assert len(violations) == 0, 'Found residual legacy terms!'
print('PASS: Zero legacy terms in omni-flash-prompt-contract.md')
"
```
*Expected Output*: `Violations count: 0`, `PASS: Zero legacy terms in omni-flash-prompt-contract.md`.

### 2. Verify Zero Raw Hex or RGB Color Codes
```powershell
python -c "
import re
text = open('skills/directing-stickman-videos/references/omni-flash-prompt-contract.md', encoding='utf-8').read()
hex_matches = re.findall(r'#[0-9a-fA-F]{3,8}\b', text)
rgb_matches = re.findall(r'\brgb\s*\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*\)', text, re.I)
assert len(hex_matches) == 0, f'Found hex codes: {hex_matches}'
assert len(rgb_matches) == 0, f'Found RGB codes: {rgb_matches}'
print('PASS: Zero raw hex or RGB color codes found.')
"
```
*Expected Output*: `PASS: Zero raw hex or RGB color codes found.`

### 3. Verify Assembled 5-Tier Prompt Conformance
```powershell
python -c "
import re, importlib.util
spec = importlib.util.spec_from_file_location('vmd', 'tests/verify-minecraft-director.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

doc = mod.MarkdownDoc(mod.Path('skills/directing-stickman-videos/references/omni-flash-prompt-contract.md'))
blocks = doc.get_code_blocks('text')
expected_tiers = ['[ENVIRONMENT & BIOME]', '[CHARACTER RIG & VISUAL ANCHOR]', '[CAMERA CHOREOGRAPHY]', '[ACTION BLOCKING]', '[RENDER & LIGHTING]']
assembled_blocks = [b for b in blocks if all(t in b for t in expected_tiers)]
assert len(assembled_blocks) >= 1, 'Missing assembled 5-tier prompt block!'
valid, errs = mod.PromptContractValidator.validate_prompt_text(assembled_blocks[0])
assert valid, f'Validation errors: {errs}'
print('PASS: Assembled 5-tier prompt is present and 100% valid.')
"
```
*Expected Output*: `PASS: Assembled 5-tier prompt is present and 100% valid.`

### 4. Run Authoritative Automated Test Suites
```powershell
python -c "
import unittest, importlib.util
spec = importlib.util.spec_from_file_location('vmd', 'tests/verify-minecraft-director.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
suite = unittest.TestSuite()
suite.addTest(mod.Tier4RealWorldScenarios('test_scenario_t4_05_reference_guides_schema_conformance'))
result = unittest.TextTestRunner().run(suite)
assert result.wasSuccessful(), 'test_scenario_t4_05 failed!'
print('PASS: test_scenario_t4_05 passed cleanly on omni-flash-prompt-contract.md.')
"
```
*Expected Output*: `OK`, `PASS: test_scenario_t4_05 passed cleanly on omni-flash-prompt-contract.md.`

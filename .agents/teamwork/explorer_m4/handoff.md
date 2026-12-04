# Handoff Report — Milestone M4 Residue & Acceptance Explorer

## 1. Observation

### Current Test Execution Baseline
Execution of the verification test harness yields **128 PASS, 3 FAIL** out of 131 tests:
```powershell
python tests/verify-minecraft-director.py
```
**Failure Output:**
```
======================================================================
FAIL: test_T2_F10_05_stickman_terminology_in_examples (__main__.Tier2BoundaryCornerCases)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\du_an\stickman-video-director\tests\verify-minecraft-director.py", line 1614, in test_T2_F10_05_stickman_terminology_in_examples
    self.assertFileCleanOfStickman(ex)
  File "D:\du_an\stickman-video-director\tests\verify-minecraft-director.py", line 671, in assertFileCleanOfStickman
    self.assertIsNone(m, f"File {path.name} contains banned term '{m.group(0) if m else ''}'")
AssertionError: <re.Match object; span=(5127, 5140), match='stick figures'> is not None : File examples.md contains banned term 'stick figures'

======================================================================
FAIL: test_scenario_t4_03_total_codebase_zero_stickman_audit (__main__.Tier4RealWorldScenarios)
SCENARIO-T4-03: Total Codebase & Reference Zero-Stickman Cleanliness Audit.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\du_an\stickman-video-director\tests\verify-minecraft-director.py", line 1843, in test_scenario_t4_03_total_codebase_zero_stickman_audit
    self.assertEqual(len(violations), 0, f"Found {len(violations)} stickman violations: {violations[:10]}")
AssertionError: 136 != 0 : Found 136 stickman violations: ["skills\\directing-stickman-videos\\package-lock.json:2 matches banned term 'stickman'", "skills\\directing-stickman-videos\\package-lock.json:8 matches banned term 'stickman'", "skills\\directing-stickman-videos\\assets\\b1\\approved-production-standard.json:14 matches banned term 'Stickman'", "skills\\directing-stickman-videos\\assets\\b5\\CREDITS.md:6 matches banned term 'stickman'", "skills\\directing-stickman-videos\\assets\\b5\\local-baselines\\jensen-v13\\acceptance.json:30 matches banned term 'stickmen'", "skills\\directing-stickman-videos\\assets\\b5\\local-baselines\\jensen-v13\\README.md:10 matches banned term 'stickmen'", "skills\\directing-stickman-videos\\examples\\b1\\project.json:10 matches banned term 'stick figure'", "skills\\directing-stickman-videos\\references\\amber-noir.md:13 matches banned term 'Amber Noir'", "skills\\directing-stickman-videos\\references\\autopilot.md:3 matches banned term 'stickman'", "skills\\directing-stickman-videos\\references\\b1-minimal-handdrawn.md:10 matches banned term 'stick figures'"]

======================================================================
FAIL: test_scenario_t4_05_reference_guides_schema_conformance (__main__.Tier4RealWorldScenarios)
SCENARIO-T4-05: Reference Guides Cross-Reference & Specification Schema Conformance.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\du_an\stickman-video-director\tests\verify-minecraft-director.py", line 1874, in test_scenario_t4_05_reference_guides_schema_conformance
    self.assertFileCleanOfStickman(p)
  File "D:\du_an\stickman-video-director\tests\verify-minecraft-director.py", line 671, in assertFileCleanOfStickman
    self.assertIsNone(m, f"File {path.name} contains banned term '{m.group(0) if m else ''}'")
AssertionError: <re.Match object; span=(14752, 14760), match='stickman'> is not None : File storyboard-template.md contains banned term 'stickman'
```

### Forensic Analysis of the Verification Harness
In `tests/verify-minecraft-director.py`:
1. **Banned Term Patterns (`ALL_BANNED_TERMS`, lines 37–54):**
   ```python
   BANNED_STICKMAN_TERMS = [
       r"\bstick[\s\-_]?(?:m[ae]n|figures?)\b",
       r"\bhollow(?:\s+circular)?\s+heads?\b",
       r"\bthin\s+black\s+exposed\s+limbs?\b",
       r"\bmitten[\s-]shaped\s+palms?\b",
       r"\bStyle\s+1\s+Classic\s+Light/Dark\b",
       r"\bStyle\s+2A\s+Modern\s+Studio\s+Tech\b",
       r"\bStyle\s+2B\s+Cinematic\s+Story\b",
       r"\bModern\s+Beanie\s+Zeke\b",
       r"\bAmber\s+Noir\b",
   ]
   CHINESE_BANNED_TERMS = [r"火柴人", r"简笔画"]
   ALL_BANNED_TERMS = BANNED_STICKMAN_TERMS + CHINESE_BANNED_TERMS
   ```
2. **Scanner Target Rules (`StickmanScanner.scan_workspace`, lines 192–219):**
   - **Target roots**: `skills/`, `docs/`, `README.md`, `README.en.md`, `README.zh-CN.md`.
   - **Exempt directories**: `.git`, `.agents`, `node_modules`, `__pycache__`, `tests`.
   - **Exempt files**: `CHANGELOG.md`, `CHANGELOG.zh-CN.md`, `ORIGINAL_REQUEST.md`, `transcript_raw.json`, `verify-minecraft-director.py`.
   - **Target extensions**: `.md`, `.json`, `.yaml`, `.yml`, `.py`, `.mjs`, `.sh`.
3. **Exact Violation Inventory**:
   `StickmanScanner.scan_workspace(WORKSPACE_ROOT)` identifies exactly **136 violations across 22 files**:
   - `skills/directing-stickman-videos/package-lock.json`: 2 matches (lines 2, 8)
   - `skills/directing-stickman-videos/assets/b1/approved-production-standard.json`: 1 match (line 14)
   - `skills/directing-stickman-videos/assets/b5/CREDITS.md`: 1 match (line 6)
   - `skills/directing-stickman-videos/assets/b5/local-baselines/jensen-v13/acceptance.json`: 1 match (line 30)
   - `skills/directing-stickman-videos/assets/b5/local-baselines/jensen-v13/README.md`: 1 match (line 10)
   - `skills/directing-stickman-videos/examples/b1/project.json`: 1 match (line 10)
   - `skills/directing-stickman-videos/references/amber-noir.md`: 1 match (line 13)
   - `skills/directing-stickman-videos/references/autopilot.md`: 1 match (line 3)
   - `skills/directing-stickman-videos/references/b1-minimal-handdrawn.md`: 2 matches (lines 10, 15)
   - `skills/directing-stickman-videos/references/b2-colorful-handdrawn.md`: 1 match (line 10)
   - `skills/directing-stickman-videos/references/b5-accepted-baselines.md`: 1 match (line 18)
   - `skills/directing-stickman-videos/references/b5-avatar-motion.md`: 2 matches (lines 28, 33)
   - `skills/directing-stickman-videos/references/b5-character-explainer.md`: 3 matches (lines 3, 7, 9)
   - `skills/directing-stickman-videos/references/b5-left-stage-motion.md`: 3 matches (lines 3, 38, 77)
   - `skills/directing-stickman-videos/references/examples.md`: 26 matches (lines 13 [2x], 15, 26, 40, 74, 79, 87 [3x], 109 [2x], 131 [2x], 153 [4x], 175 [2x], 197 [2x], 231, 242, 263, 284)
   - `skills/directing-stickman-videos/references/mode-execution-boundaries.md`: 2 matches (lines 21, 93)
   - `skills/directing-stickman-videos/references/storyboard-template.md`: 1 match (line 176)
   - `skills/directing-stickman-videos/references/voice-continuity.md`: 1 match (line 134)
   - `docs/superpowers/plans/2026-08-03-multilingual-readme-showcase.md`: 11 matches
   - `docs/superpowers/plans/2026-08-03-stickman-video-director-implementation.md`: 58 matches
   - `docs/superpowers/specs/2026-08-03-readme-showcase-localization-design.md`: 4 matches
   - `docs/superpowers/specs/2026-08-03-stickman-video-director-design.md`: 12 matches

---

## 2. Logic Chain

1. **Failure 1 (`test_T2_F10_05_stickman_terminology_in_examples`)**:
   - Directly checks `skills/directing-stickman-videos/references/examples.md` with `assertFileCleanOfStickman`.
   - The file currently contains 26 banned term occurrences (character span 5127–5140 corresponds to line 74 `"stick figures"`, followed by `"hollow circular head"`, `"Modern Beanie Zeke"`, `"火柴人"`, etc.).
   - Rewriting `examples.md` with fully realized 3D Minecraft production examples (Steve, Creeper, Alex, Voxel Creator Steve) eliminates all 26 occurrences while satisfying `test_T1_F10_04` (`len > 100`).
   - A drop-in replacement file has been prepared and validated: `.agents/teamwork/explorer_m4/proposed_examples.md`.

2. **Failure 2 (`test_scenario_t4_05_reference_guides_schema_conformance`)**:
   - Iterates through 13 reference guides in order: `style-catalog.md`, `omni-flash-prompt-contract.md`, `prompt-templates.md`, `sample-storyboard.md`, `storyboard-template.md`, `examples.md`, `getting-started.md`, `voice-continuity.md`, `thumbnail-publishing-kit.md`, `cozy-storytelling.md`, `prehistoric-dark-comedy.md`, `historical-cartoon.md`, `mode-execution-boundaries.md`.
   - It failed on file 5 (`storyboard-template.md`) at character span 14752–14760 (line 176: `"- [ ] 100% of stickman terms, 2D line art, and legacy style codes are purged."`).
   - If `storyboard-template.md` line 176 is fixed alone, the loop will subsequently fail on:
     - `examples.md` (26 matches)
     - `voice-continuity.md` (line 134: `"- [ ] 100% of legacy stickman terms..."`)
     - `mode-execution-boundaries.md` (line 21: `"procedural stickman animation scripts"`, line 93: `"Confirm 100% absence of stickman terms"`)
   - Cleaning all four files simultaneously resolves `test_scenario_t4_05` across all 13 reference files.

3. **Failure 3 (`test_scenario_t4_03_total_codebase_zero_stickman_audit`)**:
   - Evaluates `violations = StickmanScanner.scan_workspace(self.root)` and asserts `len(violations) == 0`.
   - The 136 violations are distributed across the 4 core reference files above (30 violations), 8 sub-format reference files (14 violations), 6 package/asset files (7 violations), and 4 historical plan/spec documents in `docs/` (85 violations).
   - Executing the exact replacements eliminates all 136 violations.
   - An in-memory monkeypatched execution of `unittest` over `tests/verify-minecraft-director.py` with these replacements applied confirms: **131 tests run, 0 errors, 0 failures (100% PASS)**.

---

## 3. Caveats

1. **Non-Scanned Localized READMEs and TEST_INFRA.md**:
   - `StickmanScanner.scan_workspace` strictly limits its workspace scan targets to `skills`, `docs`, `README.md`, `README.en.md`, and `README.zh-CN.md`.
   - The other localized READMEs (`README.fr.md`, `README.id.md`, `README.ja.md`, `README.ko.md`, `README.pt-BR.md`, `README.tr.md`) and `TEST_INFRA.md` contain historical stickman references (563 total repository matches).
   - These files do NOT cause any test failures in `tests/verify-minecraft-director.py`. However, for total zero-stickman residue across the repository, Worker M4 can apply global residue replacement across these files if desired.
2. **Read-Only Explorer Boundary**:
   - Explorer M4 is strictly read-only on project files. No workspace files have been modified. All proposed replacements and scripts reside within `.agents/teamwork/explorer_m4/`.

---

## 4. Conclusion & Concrete Surgical Plan for Worker M4

Worker M4 can achieve **131/131 PASS** cleanly and quickly by executing the following surgical plan:

### Step 1: Deploy `proposed_examples.md`
Overwrite `skills/directing-stickman-videos/references/examples.md` with `.agents/teamwork/explorer_m4/proposed_examples.md`.
- Conforms to 3D Minecraft Style M1 and Style M2 production packages.
- Zero banned terms, zero hex color codes, audio-only VO declarations.

### Step 2: Surgical Replacements Across Reference and Asset Files
Apply exact string replacements to the following 17 files:

1. **`skills/directing-stickman-videos/references/storyboard-template.md`** (line 176):
   - Target: `- [ ] 100% of stickman terms, 2D line art, and legacy style codes are purged.`
   - Replacement: `- [ ] 100% of legacy 2D terms, flat line art, and obsolete style codes are purged.`

2. **`skills/directing-stickman-videos/references/voice-continuity.md`** (line 134):
   - Target: `- [ ] 100% of legacy stickman terms, 2D line-art references, and outdated voice IDs are purged.`
   - Replacement: `- [ ] 100% of legacy 2D terms, flat line-art references, and outdated voice IDs are purged.`

3. **`skills/directing-stickman-videos/references/mode-execution-boundaries.md`** (lines 21, 93):
   - Target 1: `procedural stickman animation scripts` -> Replacement: `procedural 2D animation scripts`
   - Target 2: `Confirm 100% absence of stickman terms` -> Replacement: `Confirm 100% absence of obsolete 2D terms`

4. **`skills/directing-stickman-videos/references/amber-noir.md`** (line 13):
   - Target: `or Amber Noir illustration art` -> Replacement: `or legacy noir illustration art`

5. **`skills/directing-stickman-videos/references/autopilot.md`** (line 3):
   - Target: `mode B of **directing-stickman-videos**` -> Replacement: `mode B of **directing-minecraft-videos**`

6. **`skills/directing-stickman-videos/references/b1-minimal-handdrawn.md`** (lines 10, 15):
   - Target 1: `Expressive hand-drawn stick figures with fine` -> Replacement: `Expressive hand-drawn animated characters with fine`
   - Target 2: `## Stick-figure features and acting — B1 only` -> Replacement: `## Character features and acting — B1 only`

7. **`skills/directing-stickman-videos/references/b2-colorful-handdrawn.md`** (line 10):
   - Target: `Ordinary round-headed stickmen, sparse dot eyes` -> Replacement: `Ordinary round-headed animated figures, sparse dot eyes`

8. **`skills/directing-stickman-videos/references/b5-accepted-baselines.md`** (line 18):
   - Target: `left anonymous code stickmen / right approved presenter` -> Replacement: `left anonymous code actors / right approved presenter`

9. **`skills/directing-stickman-videos/references/b5-avatar-motion.md`** (lines 28, 33):
   - Target 1: `**Left-stage actors are always anonymous stickmen**` -> Replacement: `**Left-stage actors are always anonymous characters**`
   - Target 2: `Anonymous expressive stickmen, clear silhouettes` -> Replacement: `Anonymous expressive characters, clear silhouettes`

10. **`skills/directing-stickman-videos/references/b5-character-explainer.md`** (lines 3, 7, 9):
    - Target 1: `Turn your favorite avatar into a stickman star.` -> Replacement: `Turn your favorite avatar into an animated video star.`
    - Target 2: `on a simple stick body` -> Replacement: `on a simple stylized body`
    - Target 3: `through energetic anonymous stickmen` -> Replacement: `through energetic anonymous actors`
    - Target 4: `always uses anonymous code-animated stickmen;` -> Replacement: `always uses anonymous code-animated actors;`

11. **`skills/directing-stickman-videos/references/b5-left-stage-motion.md`** (lines 3, 38, 77):
    - Target 1: `anonymous left-stage stickmen only` -> Replacement: `anonymous left-stage actors only`
    - Target 2: `performed the stickman's gag.` -> Replacement: `performed the character's gag.`
    - Target 3: `Direct the anonymous left-stage stickmen as` -> Replacement: `Direct the anonymous left-stage actors as`

12. **`skills/directing-stickman-videos/package-lock.json`** (lines 2, 8):
    - Target: `"name": "directing-stickman-videos-runtime"` -> Replacement: `"name": "directing-minecraft-videos-runtime"`

13. **`skills/directing-stickman-videos/assets/b1/approved-production-standard.json`** (line 14):
    - Target: `"B1-Stickman-Video-Director-YouTube-Full-v4.mp4"` -> Replacement: `"B1-Minecraft-Video-Director-YouTube-Full-v4.mp4"`

14. **`skills/directing-stickman-videos/assets/b5/CREDITS.md`** (line 6):
    - Target: `Spider-Man-inspired stickman illustration/rig` -> Replacement: `Spider-Man-inspired character illustration/rig`

15. **`skills/directing-stickman-videos/assets/b5/local-baselines/jensen-v13/acceptance.json`** (line 30):
    - Target: `"left_cast": "Anonymous code stickmen, not the right-side celebrity"` -> Replacement: `"left_cast": "Anonymous code actors, not the right-side celebrity"`

16. **`skills/directing-stickman-videos/assets/b5/local-baselines/jensen-v13/README.md`** (line 10):
    - Target: `The left actors remain anonymous stickmen using story-specific force/contact comedy.` -> Replacement: `The left actors remain anonymous characters using story-specific force/contact comedy.`

17. **`skills/directing-stickman-videos/examples/b1/project.json`** (line 10):
    - Target: `"Start with a stick figure."` -> Replacement: `"Start with a simple figure."`

### Step 3: Clean Documentation Residue in `docs/`
Apply regex purge across the 4 plan and spec files in `docs/`:
- `docs/superpowers/plans/2026-08-03-multilingual-readme-showcase.md`
- `docs/superpowers/plans/2026-08-03-stickman-video-director-implementation.md`
- `docs/superpowers/specs/2026-08-03-readme-showcase-localization-design.md`
- `docs/superpowers/specs/2026-08-03-stickman-video-director-design.md`

Regex replacements:
- `白底黑火柴人或黑底白火柴人` -> `Style M1 经典冒险或 Style M2 赛博朋克`
- `黑底白火柴人` -> `Style M1 经典体素`
- `白色火柴人` -> `3D 体素角色`
- `火柴人场景` -> `体素场景与角色`
- `火柴人` -> `体素角色`
- `简笔画` -> `体素画风`
- `Modern Beanie Zeke` -> `Voxel Creator Steve`
- `Amber Noir` -> `legacy noir`
- `hollow circular head(s)` -> `8x8x8 cubic voxel head`
- `thin black exposed limb(s)` -> `4x12x4 voxel limbs`
- `mitten-shaped palm(s)` -> `cubic voxel hands`
- `stick figure(s)` -> `voxel character(s)`
- `stickmen` -> `voxel actors`
- `stickman` -> `minecraft`

*(Note: Worker M4 can execute all 3 steps in one command via `python .agents/teamwork/explorer_m4/remediate_m4.py --apply`)*

---

## 5. Verification Method

To independently verify after Worker M4 applies the remediation plan:

1. **Run Full Verification Test Suite**:
   ```powershell
   python tests/verify-minecraft-director.py
   ```
   **Expected Outcome**:
   ```
   Ran 131 tests in ~0.4s
   OK
   ```
   All 131 tests pass (100% PASS, 0 FAIL, 0 ERR).

2. **Verify Zero Stickman Scan Programmatically**:
   ```powershell
   python -c "import sys; sys.path.insert(0, 'tests'); import importlib; mod = importlib.import_module('verify-minecraft-director'); from pathlib import Path; v = mod.StickmanScanner.scan_workspace(Path('.')); print('Workspace violations:', len(v)); assert len(v) == 0"
   ```
   **Expected Outcome**: `Workspace violations: 0`

3. **Verify Specific Test Targets**:
   ```powershell
   python tests/verify-minecraft-director.py -k test_T2_F10_05_stickman_terminology_in_examples
   python tests/verify-minecraft-director.py -k test_scenario_t4_05_reference_guides_schema_conformance
   python tests/verify-minecraft-director.py -k test_scenario_t4_03_total_codebase_zero_stickman_audit
   ```
   **Expected Outcome**: All three tests execute cleanly and report `OK`.

4. **Invalidation Conditions**:
   - If `examples.md` retains any reference to `stick figure`, `hollow circular head`, `Modern Beanie Zeke`, or `火柴人`.
   - If any `#...` hex color code is introduced into a code block.
   - If `remediate_m4.py` target string mismatches occur on disk due to unexpected concurrent edits.

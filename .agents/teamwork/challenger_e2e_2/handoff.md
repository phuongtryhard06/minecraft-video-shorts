# Adversarial Challenge Handoff Report: E2E Parser Boundaries & Assertion Invariants

**Subagent**: `challenger_e2e_2` (Teamwork Challenger / Critic)  
**Parent Orchestrator ID**: `dc3d9633-e3ca-4900-859d-985089bb170e`  
**Verdict**: **`CHALLENGE_FAILED`** (Significant gaps, bypasses, and tautological invariants identified across all 3 embedded parsers in `tests/verify-minecraft-director.py`)

---

## 1. Observation

Direct observations and verbatim empirical evidence obtained from inspecting `tests/verify-minecraft-director.py` and executing tests:

### 1.1 Unittest Discovery & Direct Runner Execution
1. Executing `python -m unittest discover tests` output:
   ```
   Ran 10 tests in 0.088s
   FAILED (failures=5)
   ```
   Unittest discovery by default searches for `test*.py`. Because `tests/verify-minecraft-director.py` contains a hyphen and lacks the `test_` prefix, standard unparameterized `unittest discover` completely ignores `verify-minecraft-director.py`, executing only `tests/test_m1_challenger_oracles.py`.
2. Executing `python tests/verify-minecraft-director.py` output:
   ```
   TOTAL SUMMARY: 130 tests | 99 Pass | 31 Fail | 0 Err | 0 Skip | 0.89s | FAIL
   Tier 1: Feature Coverage            | 55 Total | 42 Pass | 13 Fail
   Tier 2: Boundary & Corner Cases     | 55 Total | 48 Pass |  7 Fail
   Tier 3: Cross-Feature Interactions  | 13 Total |  8 Pass |  5 Fail
   Tier 4: Real-World Scenarios        |  7 Total |  1 Pass |  6 Fail
   ```
   The 31 failures reflect expected downstream missing files (e.g. `prompt-templates.md`, `sample-storyboard.md`) and residual stickman mentions in untransformed documentation.

### 1.2 `StickmanScanner` Boundary Probes (`tests/verify-minecraft-director.py:36-58, 230-255`)
1. **Keyword Pluralization & Spacing Bypasses**:
   In `tests/verify-minecraft-director.py:36-49`:
   ```python
   BANNED_STICKMAN_TERMS = [
       r"\bstickman\b",
       r"\bstick-figure\b",
       r"\bstick figure\b",
       r"\bhollow circular head\b",
       r"\bhollow head\b",
       r"\bthin black exposed limbs\b",
       r"\bmitten-shaped palms\b",
       ...
   ]
   ```
   Empirical probe (`tests/test_challenger_e2e_parsers.py:test_plural_and_grammatical_variations_bypassed`) proved that **6 out of 6 variations bypass** the scanner:
   - `'stickmen'` (plural of stickman) -> NOT caught.
   - `'stick figures'` (plural of stick figure) -> NOT caught.
   - `'stick-figures'` (plural of stick-figure) -> NOT caught.
   - `'stick man'` (spaced variation) -> NOT caught.
   - `'stick_figure'` (underscore delimited) -> NOT caught.
   - `'stickfigure'` (compound word) -> NOT caught.
2. **Omission of Chinese Terms in `scan_workspace()`**:
   In `tests/verify-minecraft-director.py:51-54`, `CHINESE_BANNED_TERMS` (`火柴人`, `简笔画`) are defined, but in `StickmanScanner.scan_workspace()` (line 247):
   ```python
   for pat in BANNED_STICKMAN_TERMS:
       for m in re.finditer(pat, content, re.IGNORECASE):
   ```
   `scan_workspace()` never iterates over `CHINESE_BANNED_TERMS`. An empirical file containing `火柴人` or `简笔画` yielded `0` violations in `scan_workspace()`.

### 1.3 `PromptContractValidator` Boundary Probes (`tests/verify-minecraft-director.py:59-61, 152-187`)
1. **Hexadecimal & RGB Notation Gaps**:
   - `HEX_COLOR_REGEX = re.compile(r"#[0-9a-fA-F]{6}\b")`
     - 3-digit shorthand (`#FFF`, `#000`) -> Bypasses validation (`valid=True`).
     - 8-digit hex with alpha channel (`#FFFFFFFF`) -> Bypasses validation (`valid=True`).
   - `RGB_COLOR_REGEX = re.compile(r"\brgb\s*\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*\)", re.IGNORECASE)`
     - `rgba(255, 255, 255, 0.5)` -> Bypasses validation (`valid=True`).
2. **False Positive on Markdown Anchors**:
   A prompt referencing a valid Markdown anchor such as `[ref](#abcdef)` is falsely flagged as an illegal hex color code: `Found forbidden hex color codes in prompt body: ['#abcdef']`.
3. **5-Tier & Temporal Beat Invariants**:
   Empirical probe confirmed strict enforcement: omitting any of Tiers 1 through 5, or omitting any of the 3 action beats `[0-3s]`, `[3-7s]`, `[7-10s]`, properly causes validation to fail.

### 1.4 `StoryboardValidator` Boundary Probes (`tests/verify-minecraft-director.py:189-228`)
1. **Total Absence of Duration Math Validation**:
   `StoryboardValidator.validate_storyboard()` only checks `header_keys = ["duration", ...]` (line 195) and `len(shot_rows) < 3` (line 213). It never extracts individual shot durations, never sums them, and never checks that sum against the declared total duration.
   Empirical test: A storyboard declaring `Duration: 30s` with three shots of 2s each (total 6s) passes with `valid=True, errors=[]`.
2. **Safe Zone False Positive on Visual Action Text**:
   `StoryboardValidator` checks:
   ```python
   if "bottom" in row_str.lower() and "subtitle" in row_str.lower():
       errors.append(f"Shot {i} has subtitle positioned in unsafe bottom zone")
   ```
   Because `row_str` joins all table cells, if the Visual Prompt contains `"Steve drops to the bottom of the ravine"` and the Kinetic Subtitle column specifies `"Upper-third subtitle"`, the row is falsely rejected as an unsafe bottom zone.
3. **Safe Zone Bypass via Industry Phrasing**:
   If an unsafe subtitle uses `Positioned in lower-third (y=85%) safe-zone collision`, `StoryboardValidator` passes it because the substring `"bottom"` is not present.

### 1.5 Tautological Mock Tests in Tier 2 (`tests/verify-minecraft-director.py:915-936`)
Three test cases in Tier 2 do not inspect files or execute validator logic; they assert hardcoded constant math:
- `test_T2_F11_01_shot_count_mismatch_with_declared_duration`:
  ```python
  declared_duration = 30
  shot_count = 2
  calculated_duration = shot_count * 10
  self.assertNotEqual(declared_duration, calculated_duration) # Asserts 30 != 20
  ```
- `test_T2_F11_02_non_chronological_subtitle_timestamps`:
  ```python
  start_time = 14.20
  end_time = 13.80
  self.assertGreater(start_time, end_time, "Timestamp range inverted") # Asserts 14.20 > 13.80
  ```
- `test_T2_F11_04_thin_stroke_subtitle_outline_in_spec`:
  ```python
  thin_stroke = 1
  min_required_stroke = 6
  self.assertLess(thin_stroke, min_required_stroke) # Asserts 1 < 6
  ```

---

## 2. Logic Chain

1. **Premise**: Authoritative requirements (`ORIGINAL_REQUEST.md:42`, `PROJECT.md:54-61`, and `TEST_INFRA.md:29-35`) require a robust programmatic verification harness enforcing zero stickman residue, 5-tier prompt schema, and storyboard duration/safe-zone invariants.
2. **From Observation 1.2**: `StickmanScanner` relies on rigid singular regex patterns (`\bstickman\b`, `\bstick figure\b`), causing common variants (`stickmen`, `stick figures`, `stick man`) to slip through undetected. Furthermore, `scan_workspace()` leaves Chinese terms unmonitored.
3. **From Observation 1.3**: `PromptContractValidator` restricts hex validation to exact 6-digit tokens (`{6}`), allowing 3-digit shorthand (`#FFF`) and 8-digit alpha (`#FFFFFFFF`), while regex anchor collisions falsely penalize hex-like URLs (`#abcdef`).
4. **From Observation 1.4**: `StoryboardValidator` claims to validate duration and kinetic subtitle safe zones, but performs zero duration math (allowing 6s shots under a 30s header) and uses an unsegmented string search that produces both false positives (action text mentioning "bottom") and false negatives (bypassing "lower-third").
5. **From Observation 1.5**: Tier 2 tests for Feature 11 contain tautological assertions (`assertNotEqual(30, 20)`) instead of invoking `StoryboardValidator` or evaluating markdown storyboard tables.
6. **From Observation 1.1**: The test file naming (`verify-minecraft-director.py`) prevents out-of-the-box discovery by `python -m unittest discover tests`.
7. **Conclusion**: The test suite's embedded parsers and test invariants exhibit exploitable blind spots and tautologies, warranting a verdict of **`CHALLENGE_FAILED`**.

---

## 3. Caveats

1. **Downstream Track Independence**: The 31 test failures observed when running `python tests/verify-minecraft-director.py` are primarily caused by missing M2/M3 deliverables (`prompt-templates.md`, `sample-storyboard.md`) and unconverted legacy files currently assigned to other tracks. Those failures are expected work-in-progress states.
2. **Parser Intended Role**: The embedded parsers are lightweight static analyzers intended for markdown files rather than a full AST compiler. However, their vulnerabilities allow invalid outputs to pass undetected.
3. **Non-Modification Constraint**: As an adversarial reviewer (`challenger_e2e_2`), I did not modify `tests/verify-minecraft-director.py`. All evidence is captured through the external test harness `tests/test_challenger_e2e_parsers.py`.

---

## 4. Conclusion & Actionable Recommendations

### Verdict: `CHALLENGE_FAILED`

### Actionable Remediation Checklist for Sub-Orchestrator E2E / Test Suite Author:
1. **Harden `StickmanScanner`**:
   - Update `BANNED_STICKMAN_TERMS` to include plurals and variants:
     `r"\bstickm[ae]n\b"`, `r"\bstick[-\s_]?figures?\b"`, `r"\bstickfigure\b"`.
   - In `StickmanScanner.scan_workspace()`, add iteration over `CHINESE_BANNED_TERMS` alongside `BANNED_STICKMAN_TERMS`.
2. **Harden `PromptContractValidator`**:
   - Expand `HEX_COLOR_REGEX` to catch 3-digit and 8-digit hex: `r"#[0-9a-fA-F]{3,8}\b"`.
   - Prevent false positives on markdown anchor links by ensuring the hex code is not preceded by `](` or `href=`.
   - Expand `RGB_COLOR_REGEX` to catch `rgba`: `r"\brgba?\s*\([^)]+\)"`.
3. **Implement Duration Math in `StoryboardValidator`**:
   - Extract the declared duration from header metadata (e.g. `Duration: 30s`).
   - Extract shot duration cells from the markdown table, sum them, and assert that the sum equals declared duration.
4. **Refine Subtitle Safe Zone Checking**:
   - Check the `Kinetic Subtitle` column specifically (rather than `row_str`), checking for unsafe position indicators: `bottom`, `lower-third`, `y=[7-9]\d%`, or `y=100%`.
5. **Eliminate Tautological Mock Tests**:
   - Replace constant comparisons in `test_T2_F11_01`, `test_T2_F11_02`, and `test_T2_F11_04` with actual invocations of `StoryboardValidator.validate_storyboard()` against synthetic or sample markdown fixtures.
6. **Support Unittest Discovery**:
   - Either add `tests/test_verify_minecraft_director.py` (or a symlink/wrapper) that imports the suite, or add discovery instruction `python -m unittest discover tests -p "*verify*.py"` to `TEST_INFRA.md`.

---

## 5. Verification Method

To independently reproduce and verify all observations and conclusions:

1. **Execute Empirical Adversarial Harness (14/14 Probes PASS)**:
   ```bash
   python -m unittest tests/test_challenger_e2e_parsers.py
   ```
2. **Execute Full Test Suite Directly**:
   ```bash
   python tests/verify-minecraft-director.py
   ```
3. **Execute Standard Unittest Discovery (Demonstrating Discovery Gap & Oracle Failures)**:
   ```bash
   python -m unittest discover tests
   ```
4. **Inspect Source Locations**:
   - `tests/verify-minecraft-director.py:36-58` (`BANNED_STICKMAN_TERMS` & `CHINESE_BANNED_TERMS`)
   - `tests/verify-minecraft-director.py:59-61` (`HEX_COLOR_REGEX` & `RGB_COLOR_REGEX`)
   - `tests/verify-minecraft-director.py:189-228` (`StoryboardValidator`)
   - `tests/verify-minecraft-director.py:915-936` (Tautological mock tests)

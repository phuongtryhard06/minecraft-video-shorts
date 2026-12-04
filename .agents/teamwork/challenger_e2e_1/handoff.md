# Adversarial Challenge Handoff Report: E2E Verification Harness Robustness & CLI Interface

**Subagent**: `challenger_e2e_1` (Teamwork Challenger / Critic)  
**Parent Orchestrator ID**: `dc3d9633-e3ca-4900-859d-985089bb170e`  
**Target Under Test**: `tests/verify-minecraft-director.py`  
**Verdict**: **`CHALLENGE_FAILED`** (Identified unhandled crash on JSON export to non-existent directory, silent false-pass on invalid tier numbers, and standard unittest discovery bypass)

---

## 1. Observation

Direct empirical evidence obtained from executing test combinations, fuzzing CLI parameters, probing error handlers, and timing executions on Windows:

### 1.1 Mandated CLI Parameter Combinations

1. **Tier 3 Execution (`python tests/verify-minecraft-director.py --tier 3`)**:
   - Exit code: `1`
   - Output summary: `13 Total | 8 Pass | 5 Fail | 0 Err | 0 Skip | 0.03s | FAIL`
   - Diagnostic table: Rendered cleanly with Diagnostic Failure Cards identifying missing downstream M3 files (`sample-storyboard.md`, `prompt-templates.md`).
   - Execution time: `0.026s` (<2.0s bounded).

2. **Tier 4 Execution (`python tests/verify-minecraft-director.py --tier 4`)**:
   - Exit code: `1`
   - Output summary: `7 Total | 1 Pass | 6 Fail | 0 Err | 0 Skip | 0.53s | FAIL`
   - Diagnostic table: Caught 6 expected downstream failures (missing `sample-storyboard.md`, missing `prompt-templates.md`, 350 stickman residues in untransformed files, `hollow head` in contract checklist, etc.).
   - Execution time: `0.53s` (<2.0s bounded).

3. **Failfast Execution (`python tests/verify-minecraft-director.py --failfast`)**:
   - Exit code: `1`
   - Output summary: Stopped execution immediately upon the very first failing test at test #28 (`test_T1_F06_03_five_stage_heartbeat_engine`).
   - Summary table: `28 Total | 27 Pass | 1 Fail | 0 Err | 0 Skip | 0.02s | FAIL`
   - Execution time: `0.021s` (<2.0s bounded).

4. **JSON Export (`python tests/verify-minecraft-director.py --json test_out.json`)**:
   - Exit code: `1`
   - Output file: Generated valid JSON with root keys `['timestamp', 'total', 'passed', 'failed', 'errors', 'skipped', 'was_successful', 'tiers']`.
   - Content: `{"total": 130, "passed": 99, "failed": 31, "errors": 0, "was_successful": false}`.
   - Clean summary table rendered to stdout and `Results exported to test_out.json`.

---

### 1.2 Adversarial Robustness & Stress-Testing Probes

1. **CRITICAL DEFECT: Unhandled `FileNotFoundError` Crash on `--json` with Missing Directory**:
   - **Command**:
     ```powershell
     python tests/verify-minecraft-director.py --tier 3 --json tests/reports/nested/output.json
     ```
   - **Result**: Crash with unhandled Python traceback at exit:
     ```
     Traceback (most recent call last):
       File "D:\du_an\stickman-video-director\tests\verify-minecraft-director.py", line 1337, in <module>
         main()
       File "D:\du_an\stickman-video-director\tests\verify-minecraft-director.py", line 1330, in main
         Path(args.json).write_text(json.dumps(json_out, indent=2), encoding="utf-8")
       File "...\pathlib.py", line 1154, in write_text
       ...
     FileNotFoundError: [Errno 2] No such file or directory: 'tests\\reports\\nested\\output.json'
     ```
   - **Root Cause**: Line 1330 executes `Path(args.json).write_text(...)` without ensuring parent directories exist via `Path(args.json).parent.mkdir(parents=True, exist_ok=True)`.

2. **CRITICAL DEFECT: Silent False-Pass on Invalid Tier Number**:
   - **Command**:
     ```powershell
     python tests/verify-minecraft-director.py --tier 5
     ```
   - **Result**:
     ```
     Ran 0 tests in 0.000s
     OK
     ================================================================================
      TEST EXECUTION SUMMARY TABLE
     ================================================================================
     | Tier                                | Total |  Pass |  Fail |  Err | Skip |    Time | Status |
     | TOTAL SUMMARY                       |     0 |     0 |     0 |    0 |    0 |   0.00s | PASS   |
     ```
   - **Exit code**: `0` (Success!).
   - **Root Cause**: In `build_suite()` (lines 1277–1289), invalid tier numbers are silently skipped:
     ```python
     for t in tiers:
         if t in tier_map:
             suite.addTests(loader.loadTestsFromTestCase(tier_map[t]))
     ```
     Because no test fails, `result.wasSuccessful()` returns `True`, and the runner exits with code `0`. Any developer or CI system with a typo like `--tier 5` or `--tier 0` receives a green pass with 0 tests executed.

3. **Standard `unittest discover` Bypasses the Harness**:
   - **Command**:
     ```powershell
     python -m unittest discover tests
     ```
   - **Result**: Ran only 10 tests from `test_m1_challenger_oracles.py`.
   - **Root Cause**: Python's standard `unittest` discovery pattern requires importable Python module names (no hyphens) and defaults to `test*.py`. `verify-minecraft-director.py` contains hyphens and cannot be imported as a module by standard discovery runners without explicitly specifying the file path `python -m unittest tests/verify-minecraft-director.py`.

4. **Duplicate Tiers Cause Multiplied Test Execution**:
   - **Command**:
     ```powershell
     python tests/verify-minecraft-director.py --tier 3,3 --list
     ```
   - **Result**: Reports `Total Discovered Tests: 26` (duplicate suite loading).

5. **Graceful Handling of Missing Files During Test Execution**:
   - Probed behavior when `sample-storyboard.md` and `prompt-templates.md` do not exist.
   - `MarkdownDoc` safely defaults `self.raw_text = ""` when `path.exists()` is False.
   - `assertFileExists` catches non-existent files with clean `AssertionError: Required file not found: ...`.
   - No test crashed with unhandled `FileNotFoundError` during assertion execution.

6. **Execution Time Bounds**:
   - Full 130-test execution duration: `0.92s` (well under the 1.5s requirement from `TEST_INFRA.md` line 169 and the 2.0s boundary requirement).
   - Fast sub-tiers: Tier 1 (0.06s), Tier 2 (0.09s), Tier 3 (0.02s). Tier 4 took 0.75s due to regex scanning of the repository, still comfortably within limits.

---

## 2. Logic Chain

1. **From Observation 1.2.1 to Finding**: In line 1330 of `tests/verify-minecraft-director.py`, `Path(args.json).write_text(...)` is invoked directly on user input. When `--json` points to a file within a non-existent directory (e.g. `tests/reports/nested/output.json` or `build/reports/e2e.json`), the OS raises `FileNotFoundError`. The script provides no exception handling or directory creation, causing an unhandled crash after tests have already completed.
2. **From Observation 1.2.2 to Finding**: In `parse_args()` and `build_suite()`, tier specifications are split and converted to `int`, but never validated against the set of valid tiers `{1, 2, 3, 4}`. When an unknown integer (such as `5` or `0`) is supplied, `build_suite()` returns an empty `TestSuite`. Python's `unittest` considers an empty test suite as passed, producing exit code `0`. This creates a severe silent false-pass vulnerability in CI pipelines.
3. **From Observation 1.2.3 to Finding**: `TEST_INFRA.md:94-96` states that the harness supports `python -m unittest discover tests`. However, because the filename contains hyphens (`verify-minecraft-director.py`), Python's import system rejects it as a module during directory discovery (`import tests.verify-minecraft-director` is invalid syntax). Discovery only works when targeting the file path directly.
4. **From Observation 1.2.5 & 1.2.6 to Finding**: Under normal arguments, missing target assets are caught gracefully via `MarkdownDoc` and `assertFileExists`, producing clean diagnostic cards and exit code `1`. The execution latency is tightly bounded at 0.92s.
5. **Synthesis**: While the core test suite logic and diagnostic reporting are high quality, the runner itself crashes under common CI path configurations and silently passes on invalid CLI tier inputs.

---

## 3. Caveats

- Tests currently report 31 failures out of 130 tests because downstream tracks (M2 documentation and M3 storyboard/templates) have not yet completed their implementations. These 31 failures are mathematically correct contract assertions and do not represent defects in the test logic.
- We did NOT directly modify `tests/verify-minecraft-director.py` in accordance with our review-only constraints (`Key Constraints: Review-only — do NOT modify implementation code`).

---

## 4. Conclusion

**Verdict: `CHALLENGE_FAILED`**

The verification harness fails the robustness challenge due to:
1. **Crash vulnerability**: Unhandled `FileNotFoundError` when `--json` targets a non-existent parent directory.
2. **Silent false-pass vulnerability**: Non-existent tiers (e.g. `--tier 5`) execute 0 tests and return exit code `0` with status `PASS`.
3. **Module discovery friction**: Standard `python -m unittest discover tests` ignores the suite due to hyphenated filename.

### Recommended Remediations
1. **Fix `--json` directory creation (`tests/verify-minecraft-director.py:1330`)**:
   ```python
   target_path = Path(args.json)
   target_path.parent.mkdir(parents=True, exist_ok=True)
   target_path.write_text(json.dumps(json_out, indent=2), encoding="utf-8")
   ```
2. **Validate tier inputs (`tests/verify-minecraft-director.py:1298–1303`)**:
   ```python
   invalid_tiers = set(selected_tiers) - {1, 2, 3, 4}
   if invalid_tiers:
       print(f"Error: Invalid tier(s) {sorted(list(invalid_tiers))}. Supported tiers: 1, 2, 3, 4, or 'all'.")
       sys.exit(2)
   selected_tiers = sorted(list(set(selected_tiers)))
   ```
3. **Support standard discovery**:
   Create a symlink or forwarding module `tests/test_verify_minecraft_director.py` that imports and runs `Tier1FeatureCoverage`, `Tier2BoundaryCornerCases`, `Tier3CrossFeatureInteractions`, and `Tier4RealWorldScenarios`.

---

## 5. Verification Method

Independently verify all findings with these exact commands:

1. **Verify Crash on `--json` non-existent directory**:
   ```powershell
   python tests/verify-minecraft-director.py --tier 3 --json tests/reports/nested/output.json
   ```
   *Expected result*: Unhandled `FileNotFoundError` traceback.

2. **Verify Silent False-Pass on invalid tier**:
   ```powershell
   python tests/verify-minecraft-director.py --tier 5
   echo $LASTEXITCODE
   ```
   *Expected result*: Prints `TOTAL SUMMARY: 0 tests, Status PASS` and `$LASTEXITCODE` is `0`.

3. **Verify Standard unittest discovery omission**:
   ```powershell
   python -m unittest discover tests
   ```
   *Expected result*: Runs only 10 tests from `test_m1_challenger_oracles.py`, completely ignoring `verify-minecraft-director.py`.

4. **Verify Execution Latency Bounded (<2s)**:
   ```powershell
   Measure-Command { python tests/verify-minecraft-director.py }
   ```
   *Expected result*: Total execution time under 1.5 seconds.

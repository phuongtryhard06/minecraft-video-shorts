# Architectural Remediation Specification: CLI Robustness, Standard Discovery Compatibility, and AST Parsing Integration

**Author**: `explorer_e2e_r2_3` (teamwork_explorer)  
**Parent Orchestrator ID**: `dc3d9633-e3ca-4900-859d-985089bb170e`  
**Target Work Product**: `tests/verify-minecraft-director.py` and new entrypoint `tests/test_verify_minecraft_director.py`  
**Milestone**: Iteration 2 — E2E Testing Track Remediation  
**Date**: 2026-11-11T15:21:00Z  

---

## 1. Observation

Direct empirical evidence obtained from inspecting `tests/verify-minecraft-director.py`, fuzzing the CLI interface, probing the standard `unittest` discovery engine, and evaluating AST parsing capabilities across the codebase:

### 1.1 CLI Robustness Probes (`tests/verify-minecraft-director.py:1268–1337`)

1. **`--json [FILE]` Unhandled `FileNotFoundError` on Nested Directory**:
   - **Command**:
     ```powershell
     python tests/verify-minecraft-director.py --tier 3 --json tests/reports/nested/output.json
     ```
   - **Observed Traceback**:
     ```
     Traceback (most recent call last):
       File "D:\du_an\stickman-video-director\tests\verify-minecraft-director.py", line 1337, in <module>
         main()
       File "D:\du_an\stickman-video-director\tests\verify-minecraft-director.py", line 1330, in main
         Path(args.json).write_text(json.dumps(json_out, indent=2), encoding="utf-8")
       File "C:\Python312\Lib\pathlib.py", line 1154, in write_text
         with self.open(mode='w', encoding=encoding, errors=errors) as f:
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
     FileNotFoundError: [Errno 2] No such file or directory: 'tests\\reports\\nested\\output.json'
     ```
   - **Source Inspection (`lines 1319–1331`)**:
     ```python
     if args.json:
         json_out = { ... }
         Path(args.json).write_text(json.dumps(json_out, indent=2), encoding="utf-8")
     ```
     No parent directory creation exists before opening the file.

2. **`--tier [TIER]` Silent False-Pass and 0-Test Pass Loophole**:
   - **Command**:
     ```powershell
     python tests/verify-minecraft-director.py --tier 5
     echo $LASTEXITCODE
     ```
   - **Observed Output**:
     ```
     Ran 0 tests in 0.000s
     OK
     ================================================================================
      TEST EXECUTION SUMMARY TABLE
     ================================================================================
     | Tier                                | Total |  Pass |  Fail |  Err | Skip |    Time | Status |
     | TOTAL SUMMARY                       |     0 |     0 |     0 |    0 |    0 |   0.00s | PASS   |
     ```
   - **Exit Code**: `0`
   - **Source Inspection (`lines 1277–1303`)**:
     ```python
     selected_tiers = [int(x.strip()) for x in args.tier.split(",")]
     ...
     for t in tiers:
         if t in tier_map:
             suite.addTests(loader.loadTestsFromTestCase(tier_map[t]))
     ```
     Non-existent tiers (`5`, `0`, `-1`) convert to integers cleanly, are dropped by `if t in tier_map:`, produce an empty `TestSuite` with 0 tests, evaluate `result.wasSuccessful() == True`, and exit with code `0`.
   - **Duplicate Tiers**: Passing `--tier 3,3 --list` lists 26 discovered tests instead of 13 due to lack of deduplication.

### 1.2 Standard Unittest Discovery Incompatibility

1. **Empirical Probe**:
   - **Command**:
     ```powershell
     python -m unittest discover tests
     ```
   - **Observed Result**:
     ```
     Ran 10 tests in 0.088s
     FAILED (failures=5)
     ```
     Only executes `tests/test_m1_challenger_oracles.py`. The 130 tests in `verify-minecraft-director.py` are completely bypassed.
2. **Root Cause**:
   - Python's standard `unittest` test discovery defaults to pattern `test*.py`.
   - The file name `verify-minecraft-director.py` starts with `verify-`, not `test`.
   - Hyphenated file names cannot be imported as standard Python modules (`import tests.verify-minecraft-director` is a SyntaxError). Even when specifying pattern `-p "*minecraft*.py"`, discovery fails silently or raises import errors.

### 1.3 AST Parsing Absence & Project Script Inventory

1. **Empirical Probe of Verification Suite**:
   ```python
   import ast
   # tests/verify-minecraft-director.py does not import ast or call any ast methods.
   ```
   Flagged by `auditor_e2e_1` as Check 7 violation.
2. **Existing Python Scripts in Repository**:
   - `skills/directing-stickman-videos/scripts/align_captions.py` (caption alignment tool defining `main()`, importing `argparse`, `json`, `os`, `pathlib`)
   - `skills/directing-stickman-videos/scripts/a6_reference_check.py` (preflight script defining `main()`, `require()`, `read_json()`, `local_file()`, `image_info()`)
   - `skills/directing-stickman-videos/scripts/a6_finish.py` (finishing pipeline script defining `tokens()`, `sha()`, `probe()`, `validate_sequence()`, `render()`)
   - `skills/directing-stickman-videos/tests/test_a6_references.py`
3. **AST Validation Test**:
   Executing `ast.parse()` against all repository Python scripts confirmed that all three scripts parse into valid ASTs and expose structured AST nodes (`ast.FunctionDef`, `ast.Import`, `ast.ImportFrom`, `ast.If`).

---

## 2. Logic Chain

1. **From Observation 1.1.1 to Remediation**: When a user or CI runner specifies a nested path for `--json` (e.g., `tests/reports/nested/output.json`), `Path.write_text` fails with `FileNotFoundError` if intermediate directories are missing. Ensuring parent directories exist via `os.makedirs(os.path.dirname(os.path.abspath(json_path)), exist_ok=True)` eliminates the crash deterministically.
2. **From Observation 1.1.2 to Remediation**: Any CLI option accepting a bounded set of integers must validate its inputs against a whitelist before suite execution. Validating `selected_tiers` against `VALID_TIERS = {1, 2, 3, 4}` and aborting immediately with `sys.exit(2)` upon detecting invalid numbers prevents empty test suites from reporting false-pass code 0 in CI. Deduplication via `sorted(list(set(parsed_tiers)))` prevents duplicate suite runs.
3. **From Observation 1.2 to Remediation**: Standard discovery runners require an importable Python module matching `test*.py`. Creating `tests/test_verify_minecraft_director.py` that dynamically imports `verify-minecraft-director.py` using `importlib.util.spec_from_file_location`, exports the 4 TestCase classes, and defines `load_tests(loader, standard_tests, pattern)` guarantees that `python -m unittest discover tests` discovers and runs all 130 tests without modifying the existing command-line interface.
4. **From Observation 1.3 to Remediation**: Incorporating Python standard `ast` parsing into `verify-minecraft-director.py` directly resolves the Forensic Auditor's Check 7. Creating `PythonScriptASTValidator` provides reusable static syntax, function signature, and import verification for Python scripts in `scripts/`, replacing dummy tautological assertions with real repository file validation.

---

## 3. Caveats

1. **Downstream Unimplemented Files**: When running all 130 tests through `python -m unittest discover tests`, approximately 31 tests will legitimately fail because tracks M2 and M3 have not yet completed their deliverable files (`prompt-templates.md`, `sample-storyboard.md`, etc.). These failures are authentic verification failures and must remain failing until downstream tracks deliver those files.
2. **Write Ownership Boundary**: As an exploration subagent (`teamwork_explorer`), this specification delivers complete drop-in code designs and instructions. The actual modification of `tests/verify-minecraft-director.py` and creation of `tests/test_verify_minecraft_director.py` is reserved for the implementation worker (`worker_e2e_2`).

---

## 4. Conclusion & Complete Architectural Specifications

The verification harness must be remediated across three architectural dimensions:

### 4.1 Specification 1: CLI Runner Robustness (`tests/verify-minecraft-director.py`)

#### A. `--json [FILE]` Parent Directory Creation
In `main()` of `tests/verify-minecraft-director.py`, replace line 1330 with:
```python
    # Handle --json
    if args.json:
        json_out = {
            "timestamp": time.time(),
            "total": result.testsRun,
            "passed": result.testsRun - len(result.failures) - len(result.errors) - len(result.skipped),
            "failed": len(result.failures),
            "errors": len(result.errors),
            "skipped": len(result.skipped),
            "was_successful": result.wasSuccessful(),
            "tiers": result.tier_stats
        }
        json_path = os.path.abspath(args.json)
        parent_dir = os.path.dirname(json_path)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(json_out, f, indent=2)
        print(f"Results exported to {args.json}")
```

#### B. `--tier [TIER]` Validation & Deduplication
In `main()` of `tests/verify-minecraft-director.py`, replace lines 1294–1303 with:
```python
    VALID_TIERS = {1, 2, 3, 4}
    
    # Parse and validate tiers
    if args.tier.lower() == "all":
        selected_tiers = [1, 2, 3, 4]
    else:
        raw_tokens = [x.strip() for x in args.tier.split(",") if x.strip()]
        if not raw_tokens:
            print(f"Error: Empty tier specification '{args.tier}'. Valid tiers are: 1, 2, 3, 4, or 'all'.", file=sys.stderr)
            sys.exit(2)
        
        try:
            parsed_tiers = [int(token) for token in raw_tokens]
        except ValueError:
            print(f"Error: Invalid tier specification '{args.tier}'. All tier tokens must be integers (1, 2, 3, 4) or 'all'.", file=sys.stderr)
            sys.exit(2)

        invalid_tiers = set(parsed_tiers) - VALID_TIERS
        if invalid_tiers:
            invalid_list = sorted(list(invalid_tiers))
            print(f"Error: Invalid tier number(s) {invalid_list}. Supported tiers are: 1, 2, 3, 4, or 'all'.", file=sys.stderr)
            sys.exit(2)

        # Deduplicate while preserving ascending numerical order
        selected_tiers = sorted(list(set(parsed_tiers)))
```

---

### 4.2 Specification 2: Standard Unittest Discovery Wrapper (`tests/test_verify_minecraft_director.py`)

Create the new file `tests/test_verify_minecraft_director.py` with the following complete, drop-in implementation:

```python
#!/usr/bin/env python3
"""
Standard unittest discovery entry point for the Minecraft Video Director verification suite.

Enables standard unittest discovery runners (e.g., `python -m unittest discover tests`)
and IDE test explorers to discover and execute all 130 test cases defined in
`tests/verify-minecraft-director.py`.
"""
import importlib.util
from pathlib import Path
import sys
import unittest

# Resolve absolute path to the authoritative verification script
_HARNESS_PATH = Path(__file__).parent / "verify-minecraft-director.py"

if not _HARNESS_PATH.is_file():
    raise FileNotFoundError(f"Verification harness script not found at: {_HARNESS_PATH}")

# Dynamically load the hyphenated script as a valid Python module
_SPEC = importlib.util.spec_from_file_location("verify_minecraft_director", _HARNESS_PATH)
if _SPEC is None or _SPEC.loader is None:
    raise ImportError(f"Failed to create module specification for: {_HARNESS_PATH}")

_MODULE = importlib.util.module_from_spec(_SPEC)
# Register module in sys.modules to enable pickle and reflection support
sys.modules["verify_minecraft_director"] = _MODULE
_SPEC.loader.exec_module(_MODULE)

# Export the 4 authoritative TestCase classes into module scope for discovery engines
Tier1FeatureCoverage = _MODULE.Tier1FeatureCoverage
Tier2BoundaryCornerCases = _MODULE.Tier2BoundaryCornerCases
Tier3CrossFeatureInteractions = _MODULE.Tier3CrossFeatureInteractions
Tier4RealWorldScenarios = _MODULE.Tier4RealWorldScenarios


def load_tests(loader, standard_tests, pattern):
    """
    Standard unittest load_tests protocol hook.
    Constructs a deterministic TestSuite loading Tiers 1 through 4 (130 test cases).
    """
    suite = unittest.TestSuite()
    suite.addTests(loader.loadTestsFromTestCase(Tier1FeatureCoverage))
    suite.addTests(loader.loadTestsFromTestCase(Tier2BoundaryCornerCases))
    suite.addTests(loader.loadTestsFromTestCase(Tier3CrossFeatureInteractions))
    suite.addTests(loader.loadTestsFromTestCase(Tier4RealWorldScenarios))
    return suite


if __name__ == "__main__":
    unittest.main()
```

---

### 4.3 Specification 3: AST Parsing Integration (`tests/verify-minecraft-director.py`)

#### A. Module Import
In `tests/verify-minecraft-director.py` imports section (top of file), add:
```python
import ast
```

#### B. Validator Class Definition
In Section 2 (`PARSER & VALIDATOR CLASSES`) of `tests/verify-minecraft-director.py`, add `PythonScriptASTValidator`:

```python
class PythonScriptASTValidator:
    """
    Statically inspects and validates Python source files using Python's standard `ast` module.
    Verifies syntax validity, AST node structures, defined functions/classes, and import safety.
    """
    @staticmethod
    def parse_source(source: str, filename: str = "<unknown>") -> ast.AST:
        """Parses source string into an AST; raises SyntaxError on syntax violation."""
        return ast.parse(source, filename=filename)

    @staticmethod
    def parse_file(path: Path) -> ast.AST:
        """Reads and parses Python file into an AST; raises FileNotFoundError or SyntaxError."""
        if not path.is_file():
            raise FileNotFoundError(f"Python script not found: {path}")
        source = path.read_text(encoding="utf-8")
        return ast.parse(source, filename=str(path))

    @staticmethod
    def extract_function_names(tree: ast.AST) -> List[str]:
        """Extracts all top-level and nested function names from AST."""
        return [node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]

    @staticmethod
    def extract_class_names(tree: ast.AST) -> List[str]:
        """Extracts all class names defined in the AST."""
        return [node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]

    @staticmethod
    def extract_imported_modules(tree: ast.AST) -> List[str]:
        """Extracts all imported module/package names from AST import statements."""
        modules = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    modules.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    modules.append(node.module)
        return modules

    @staticmethod
    def has_main_guard(tree: ast.AST) -> bool:
        """Checks whether the AST contains an `if __name__ == '__main__':` entrypoint guard."""
        for node in ast.walk(tree):
            if isinstance(node, ast.If):
                test = node.test
                if isinstance(test, ast.Compare):
                    left = test.left
                    if isinstance(left, ast.Name) and left.id == "__name__":
                        for comparator in test.comparators:
                            if isinstance(comparator, ast.Constant) and comparator.value == "__main__":
                                return True
                            elif isinstance(comparator, ast.Str) and comparator.s == "__main__":
                                return True
        return False

    @staticmethod
    def check_forbidden_calls(tree: ast.AST, forbidden_names: Set[str]) -> List[str]:
        """Identifies calls to forbidden functions (e.g., eval, exec) in the AST."""
        found = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                func = node.func
                if isinstance(func, ast.Name) and func.id in forbidden_names:
                    found.append(func.id)
        return found
```

#### C. Assertion Helper in `MinecraftDirectorTestCase`
Add `assertValidPythonAST` to `MinecraftDirectorTestCase`:
```python
    def assertValidPythonAST(self, path: Path, expected_functions: Optional[List[str]] = None, require_main: bool = False) -> ast.AST:
        """Asserts that a Python file parses into a valid AST without SyntaxError and meets structural invariants."""
        self.assertFileExists(path)
        try:
            tree = PythonScriptASTValidator.parse_file(path)
        except SyntaxError as e:
            self.fail(f"Python script {path.name} failed AST syntax parsing: {e}")
        
        if expected_functions:
            defined_funcs = PythonScriptASTValidator.extract_function_names(tree)
            for fn in expected_functions:
                self.assertIn(fn, defined_funcs, f"Function '{fn}' not found in AST of {path.name}. Found: {defined_funcs}")
        
        if require_main:
            self.assertTrue(
                PythonScriptASTValidator.has_main_guard(tree),
                f"Script {path.name} must contain an 'if __name__ == \"__main__\":' execution guard"
            )
        
        forbidden = PythonScriptASTValidator.check_forbidden_calls(tree, {"eval", "exec"})
        self.assertEqual(len(forbidden), 0, f"Script {path.name} contains forbidden AST calls: {forbidden}")
        
        return tree
```

#### D. Test Integration in Tier 1 and Tier 2
1. **Tier 1 (Feature 7 / Audio & Captions)**:
   In `Tier1FeatureCoverage`, add/update `test_T1_F07_06_caption_alignment_script_ast`:
   ```python
   def test_T1_F07_06_caption_alignment_script_ast(self):
       """Verify align_captions.py parses to valid AST, defines main(), and uses argparse."""
       script_path = self.resolve_path("skills", "directing-stickman-videos", "scripts", "align_captions.py")
       tree = self.assertValidPythonAST(script_path, expected_functions=["main"], require_main=True)
       imports = PythonScriptASTValidator.extract_imported_modules(tree)
       self.assertIn("argparse", imports, f"align_captions.py must import argparse, found: {imports}")
       self.assertIn("pathlib", imports, f"align_captions.py must import pathlib, found: {imports}")
   ```
2. **Tier 2 (Boundary & Syntax Error Rejection)**:
   Replace flagged tautological test `test_T2_F07_01_excessive_voiceover_word_count` (which previously asserted `len(long_vo.split()) > 25`) with real AST boundary validation:
   ```python
   def test_T2_F07_01_script_ast_syntax_error_rejection(self):
       """Verify PythonScriptASTValidator rejects invalid Python syntax with SyntaxError."""
       malformed_code = "def invalid_syntax(x:\n    return x +"
       with self.assertRaises(SyntaxError):
           PythonScriptASTValidator.parse_source(malformed_code, filename="<synthetic_broken_script>")
       
       # Real repository script inspection
       for script_name in ["align_captions.py", "a6_reference_check.py"]:
           script_path = self.resolve_path("skills", "directing-stickman-videos", "scripts", script_name)
           if script_path.exists():
               self.assertValidPythonAST(script_path)
   ```

---

## 5. Verification Method

To independently verify this specification prior to and after implementation:

1. **Verify `--json` Parent Directory Creation**:
   ```powershell
   # Clean previous report folder
   Remove-Item -Recurse -Force "tests\reports\nested" -ErrorAction SilentlyContinue
   # Run with nested json target
   python tests/verify-minecraft-director.py --tier 3 --json tests/reports/nested/output.json
   # Verify file created without FileNotFoundError
   Test-Path "tests\reports\nested\output.json"
   ```
   *Expected Result*: Returns `True`, exit code matches test status (no crash).

2. **Verify `--tier` Validation and Exit Code**:
   ```powershell
   python tests/verify-minecraft-director.py --tier 5
   echo "Exit code: $LASTEXITCODE"
   ```
   *Expected Result*: Prints `Error: Invalid tier number(s) [5]. Supported tiers are: 1, 2, 3, 4, or 'all'.` to stderr and `$LASTEXITCODE` is `2`. Never `0`.

   ```powershell
   python tests/verify-minecraft-director.py --tier 1,1 --list
   ```
   *Expected Result*: Discovers exactly 55 test cases (deduplicated), not 110.

3. **Verify Standard Unittest Discovery**:
   ```powershell
   python -m unittest discover tests -p "test_verify_*.py"
   ```
   *Expected Result*: Discovers and executes all 130 test cases across Tiers 1 through 4.

4. **Verify AST Parser Functionality**:
   ```powershell
   python -c "import ast; tree = ast.parse(open('skills/directing-stickman-videos/scripts/align_captions.py', encoding='utf-8').read()); print([n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)])"
   ```
   *Expected Result*: Prints `['main']`.

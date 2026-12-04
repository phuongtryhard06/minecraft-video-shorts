# Dispatch for worker_e2e_1

Assigned to implement `tests/verify-minecraft-director.py` and `TEST_INFRA.md` using the complete specifications provided by explorer_e2e_1, explorer_e2e_2, and explorer_e2e_3.


## 2026-11-11T14:44:17Z
You are worker_e2e_1, a test writer subagent (teamwork_test_writer) for the E2E Testing Track of the Minecraft Video Director project.
Working directory: d:\du_an\stickman-video-director
State folder: d:\du_an\stickman-video-director\.agents\teamwork\worker_e2e_1
Parent Orchestrator Conv ID: dc3d9633-e3ca-4900-859d-985089bb170e

MANDATORY FIRST STEP:
Read these authoritative files before starting any work:
- ORIGINAL_REQUEST.md: d:\du_an\stickman-video-director\.agents\teamwork\ORIGINAL_REQUEST.md
- PROJECT.md: d:\du_an\stickman-video-director\.agents\teamwork\PROJECT.md
- SCOPE.md: d:\du_an\stickman-video-director\.agents\teamwork\sub_orch_e2e\SCOPE.md
- explorer_e2e_1 handoff: d:\du_an\stickman-video-director\.agents\teamwork\explorer_e2e_1\handoff.md (Detailed Tier 1 & Tier 2 test specifications: 110 tests)
- explorer_e2e_2 handoff: d:\du_an\stickman-video-director\.agents\teamwork\explorer_e2e_2\handoff.md (Detailed Tier 3 & Tier 4 test specifications: 20 tests/scenarios)
- explorer_e2e_3 handoff: d:\du_an\stickman-video-director\.agents\teamwork\explorer_e2e_3\handoff.md (Complete test suite architecture, parsers, runner code, and TEST_INFRA.md specification)

MANDATORY INTEGRITY WARNING:
DO NOT CHEAT. All implementations must be genuine. DO NOT hardcode test results, create dummy/facade implementations, or circumvent the intended task. A teamwork_auditor will independently verify your work. Integrity violations WILL be detected and your work WILL be rejected.

WRITE OWNERSHIP:
You have exclusive write ownership of:
1. d:\du_an\stickman-video-director\tests\verify-minecraft-director.py
2. d:\du_an\stickman-video-director\TEST_INFRA.md
3. Your state folder: d:\du_an\stickman-video-director\.agents\teamwork\worker_e2e_1\
Do NOT edit any other project files.

YOUR MISSION:
1. Implement the complete, production-grade automated verification suite in `tests/verify-minecraft-director.py`:
   - Pure Python 3 standard library only (`unittest`, `argparse`, `sys`, `os`, `re`, `json`, `pathlib`).
   - Implement the embedded parsers (`MarkdownDoc`, `PromptContractValidator`, `StoryboardValidator`, `StickmanScanner`).
   - Implement all 130 test cases across 4 tiers:
     * Tier 1: Feature Coverage (55 test cases across 11 features from explorer_e2e_1)
     * Tier 2: Boundary & Corner Cases (55 negative/boundary test cases from explorer_e2e_1)
     * Tier 3: Cross-Feature Interactions (13 test cases from explorer_e2e_2)
     * Tier 4: Real-World Acceptance Scenarios (7 test scenarios from explorer_e2e_2)
   - Implement structured diagnostic cards, ASCII summary table, and rich CLI (`--tier`, `--verbose`, `--failfast`, `--list`, `--json`).
2. Implement `TEST_INFRA.md` at project root based on the complete specification in explorer_e2e_3's handoff.
3. Verify your implementation:
   - Run `python tests/verify-minecraft-director.py --help`
   - Run `python tests/verify-minecraft-director.py --list`
   - Run `python tests/verify-minecraft-director.py` and document results.
4. Write your comprehensive handoff report in `d:\du_an\stickman-video-director\.agents\teamwork\worker_e2e_1\handoff.md` and notify me via send_message when done.

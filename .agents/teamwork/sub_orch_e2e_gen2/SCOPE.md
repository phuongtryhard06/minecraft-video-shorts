# Scope: E2E Testing Track

## Objective
Design and implement a comprehensive, opaque-box Python test suite (`tests/verify-minecraft-director.py`) and publish `TEST_READY.md` upon completion.

## Authoritative Inputs
- `d:\du_an\stickman-video-director\.agents\teamwork\ORIGINAL_REQUEST.md`
- `d:\du_an\stickman-video-director\.agents\teamwork\PROJECT.md`
- `d:\du_an\stickman-video-director\.agents\teamwork\explorer_survey_3\handoff.md`

## Requirements
- Requirement-driven, derived strictly from `ORIGINAL_REQUEST.md` and `PROJECT.md`.
- Opaque-box: Validates skill structure, prompt schemas, and storyboards from the specification.
- Create `TEST_INFRA.md`.
- 4-Tier Test Suite Architecture in `tests/verify-minecraft-director.py`:
  * Tier 1: Feature Coverage (>=55 test cases across the 11 inventoried features).
  * Tier 2: Boundary & Corner Cases (>=55 test cases: empty prompts, malformed hex codes, bad aspect ratios, missing camera tags, etc.).
  * Tier 3: Cross-Feature Combinations (>=11 test cases: e.g. 9:16 + BatPunkGirl + kinetic subtitles, 16:9 + Steve/Creeper + 5-tier prompt).
  * Tier 4: Real-World Application Scenarios (>=6 test cases: complete scenario validations).
- Publish `TEST_READY.md` when the test suite is ready.

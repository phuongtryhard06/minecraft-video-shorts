# BRIEFING — 2026-11-11T15:28:00Z

## Mission
Design genuine, substantive test replacements for all 17 flagged facade tests in Tier 2 and Tier 3 of `tests/verify-minecraft-director.py` to remediate the Forensic Auditor INTEGRITY VIOLATION.

## 🔒 My Identity
- Archetype: teamwork_spec_miner
- Roles: Specification Miner / Test Explorer
- Working directory: d:\du_an\stickman-video-director
- State folder: d:\du_an\stickman-video-director\.agents\teamwork\explorer_e2e_r2_1
- Original parent: dc3d9633-e3ca-4900-859d-985089bb170e
- Milestone: Iteration 2 E2E Testing Remediation

## 🔒 Key Constraints
- Must NOT implement changes in `tests/verify-minecraft-director.py` directly (explorer is read-only / spec-miner).
- Must design genuine, substantive test replacements for all 17 flagged tests.
- Every replacement test must either inspect live repository files/schemas OR pass synthetic invalid/boundary payloads to genuine validator classes (`PromptContractValidator`, `StoryboardValidator`, `StickmanScanner`) to empirically verify rejection/detection.
- NO TAUTOLOGIES. NO `assertNotIn(19, [16, 32, 64])`. NO dummy assertions on local constants.
- Deliver full specification in `handoff.md`.

## Current Parent
- Conversation ID: dc3d9633-e3ca-4900-859d-985089bb170e
- Updated: 2026-11-11T15:28:00Z

## Task Summary
- **What to build**: Comprehensive remediation spec and concrete replacement test designs for the 17 flagged facade tests.
- **Success criteria**: 17 substantive test designs with verified inputs, outputs, error behaviors, and exact validator integration logic.
- **Interface contracts**: PROJECT.md, SCOPE.md, validator classes in `tests/verify-minecraft-director.py`.
- **Code layout**: `tests/verify-minecraft-director.py`, `.agents/teamwork/explorer_e2e_r2_1/`.

## Key Decisions Made
- [Initial] Thoroughly analyze auditor report, reviewer notes, and existing validator classes to ensure 100% genuine code execution and schema verification.
- [Specification Architecture] Formulated dual-assertion strategy for all 17 replacement tests: live repository inspection + empirical synthetic payload rejection via validator methods.
- [Engine Upgrades Codified] Codified complete implementations for `StoryboardValidator` (duration math, chronological timestamps, voiceover word budget, safe zone parsing), `PromptContractValidator` (color regex hardening, duration constraint, character rig checking), `StickmanScanner` (plurals, variants, Chinese terms), and AST static analysis.

## Artifact Index
- `DISPATCH.md` — Dispatch prompt record
- `progress.md` — Liveness heartbeat and step tracking
- `handoff.md` — Complete remediation specification

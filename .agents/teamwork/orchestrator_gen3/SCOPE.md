# Scope: Minecraft Video Director Gen3

## Architecture
- Root documentation: `README.md`, `README.en.md`, `README.zh-CN.md` (M2: Completed & Audited CLEAN)
- Skill metadata: `skills/directing-stickman-videos/SKILL.md` (M1: Completed & Audited CLEAN)
- Skill references: `skills/directing-stickman-videos/references/`
  - Completed references (12 files):
    - `audio-sfx-guide.md`
    - `camera-choreography.md`
    - `character-consistency-guide.md`
    - `genre-bible.md`
    - `kinetic-captions.md`
    - `pacing-and-rhythm.md`
    - `shot-type-cheat-sheet.md`
    - `workflow-checklists.md`
    - `thumbnail-publishing-kit.md` (M2: Completed & Audited CLEAN)
    - `prompt-templates.md` (M3: Completed & Audited CLEAN)
    - `sample-storyboard.md` (M3: Completed & Audited CLEAN)
    - Surgical cleanups in `historical-cartoon.md` and `prehistoric-dark-comedy.md` (M3)
  - Final Milestone Scope (Milestone M4):
    - Cleanup legacy residue in `examples.md:5127`
    - Cleanup legacy residue in `storyboard-template.md:14752`
    - Cleanup legacy residue in untransformed directories (`assets/`, `package-lock.json`, `amber-noir.md`)
    - Achieve 131/131 (100%) passing tests on `tests/verify-minecraft-director.py`

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| M2 | Documentation & Publishing Completion | `thumbnail-publishing-kit.md`, `README.md`, `README.en.md`, `README.zh-CN.md` | M1 | DONE |
| M3 | Prompt Templates & Sample Storyboard | `prompt-templates.md`, `sample-storyboard.md` | M2 | DONE |
| M4 | Final E2E Verification & Forensic Audit | Achieve 131/131 passing tests on `tests/verify-minecraft-director.py` | M2, M3 | IN_PROGRESS |

## Interface Contracts & Constraints
- Must NOT read test source code to understand expected behaviour before implementing.
- 5-Tier prompt structure (`[ENVIRONMENT & BIOME]`, `[CHARACTER RIG & VISUAL ANCHOR]`, `[CAMERA CHOREOGRAPHY]`, `[ACTION BLOCKING]`, `[RENDER & LIGHTING]`).
- Audio voiceover only, strictly no speech bubbles, no dialogue boxes.
- Zero occurrences of `stick` or stickman residue anywhere in the codebase.
- Milestone M3 passed Gate with 100% unanimous approval across Reviewers, Challengers, and Forensic Auditor (128/131 tests passing).

# Scope: Minecraft Video Director Gen2

## Architecture
- Root documentation: `README.md`, `README.en.md`, `README.zh-CN.md`
- Skill metadata: `skills/directing-stickman-videos/SKILL.md` (Converted to Minecraft Director)
- Skill references: `skills/directing-stickman-videos/references/`
  - Completed references (10 files):
    - `audio-sfx-guide.md`
    - `camera-choreography.md`
    - `character-consistency-guide.md`
    - `genre-bible.md`
    - `kinetic-captions.md`
    - `pacing-and-rhythm.md`
    - `shot-type-cheat-sheet.md`
    - `workflow-checklists.md`
    - `thumbnail-publishing-kit.md` (M2: Completed & Audited CLEAN)
    - `README.md`, `README.en.md`, `README.zh-CN.md` (M2: Completed & Audited CLEAN)
  - Remaining conversion (Milestone M3):
    - `prompt-templates.md`
    - `sample-storyboard.md`

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| M2 | Documentation & Publishing Completion | `thumbnail-publishing-kit.md`, `README.md`, `README.en.md`, `README.zh-CN.md` | M1 | DONE |
| M3 | Prompt Templates & Sample Storyboard | `prompt-templates.md`, `sample-storyboard.md` | M2 | PLANNED |
| M4 | Final E2E Verification & Forensic Audit | Achieve 131/131 passing tests on `tests/verify-minecraft-director.py` | M2, M3 | PLANNED |

## Interface Contracts & Constraints
- Must NOT read test source code to understand expected behaviour before implementing.
- All references to stickman themes, stick figures, minimalist stick animation replaced with 3D Minecraft storytelling, blocky voxel aesthetics, characters (Steve, Creeper, custom skins like BatPunkGirl), cinematic lighting, kinetic subtitles, and multi-shot pacing.
- Milestone M2 passed gate with 100% unanimous approval across Reviewers, Challengers, and Forensic Auditor.

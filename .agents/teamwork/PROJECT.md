# Project: Minecraft Video Director

## Architecture
- **Skill Core Entrypoint**: `skills/directing-stickman-videos/SKILL.md` acts as executive director and conversational router for generating 3D Minecraft videos.
- **Visual Style Engine**: Modular specifications in `references/style-catalog.md` defining 3 production styles (M1 Classic Voxel, M2 Expressive Comedy, M3 Cyberpunk Action) with voxel grid discipline, character rigging, and lighting parameters.
- **Prompt Architecture Engine**: 5-Tier prompt generation contract in `references/omni-flash-prompt-contract.md` and `references/prompt-templates.md` (Biome/Environment, Character Mesh & Rigging, Camera Choreography, Timed Action Beats `[0–3s]`, `[3–7s]`, `[7–10s]`, Lighting/Render Engine Modifiers).
- **Storytelling & Pacing Engine**: Codified narrative formulas (3D Narrative Shorts, High-Energy Comedic Shorts, Sci-Fi Action Parables) with dual-format pacing (9:16 vertical vs 16:9 widescreen) in `references/storyboard-template.md` and specialized reference guides.
- **Production Deliverables**: Concrete sample storyboard `references/sample-storyboard.md` and production prompt templates `references/prompt-templates.md`.
- **Automated Verification Harness**: Programmatic test suite `tests/verify-minecraft-director.py` ensuring zero stickman residue, 100% schema compliance, and format validation.

## Feature Inventory
| # | Feature | Description | Milestone | Source |
|---|---------|-------------|-----------|--------|
| 1 | Skill Identity & Routing Transformation | Convert `SKILL.md`, `agents/openai.yaml`, and `package.json` to 3D Minecraft Video Director | M1 | Survey (explorer 1 & 3) |
| 2 | 3D Minecraft Visual Style Catalog | Codify Style M1 (Classic Voxel), Style M2 (Expressive Comedy), and Style M3 (Cyberpunk Action) in `style-catalog.md` | M1 | Survey (explorer 2) |
| 3 | 5-Tier 3D Minecraft Prompt Architecture | Standardize 5-tier prompt schema and anti-artifact negative constraints in `omni-flash-prompt-contract.md` | M1 | Survey (explorer 2 & 3) |
| 4 | Character Consistency & Rigging Rules | Codify voxel anatomy, mesh extrusion layers, bendable vs rigid joints, and emissive channels | M1 | Survey (explorer 2) |
| 5 | Dual Aspect Ratio Pacing Rules | Establish 9:16 vertical short-form (1.5–3.0s cuts) vs 16:9 cinematic widescreen (3.0–5.0s cuts) | M2 | Survey (explorer 3) |
| 6 | Storytelling Format Codification | Codify Narrative Shorts, High-Energy Comedic Shorts, and Sci-Fi Action Parables in reference guides | M2 | Survey (explorer 2 & 3) |
| 7 | Voice Continuity & Voxel SFX Guidelines | Update voice profiles, Minecraft dialogue delivery, and mob sound effects in `voice-continuity.md` | M2 | Survey (explorer 1 & 3) |
| 8 | Thumbnail & Publishing Kit | Update YouTube Shorts & TikTok thumbnail rules for 3D Minecraft in `thumbnail-publishing-kit.md` | M2 | Survey (explorer 1 & 2) |
| 9 | Documentation & Localized READMEs | Update `README.md`, `README.en.md`, `README.zh-CN.md`, and `CHANGELOG.zh-CN.md` to Minecraft Director | M2 | Survey (explorer 1) |
| 10 | Production Prompt Templates | Provide ready-to-use structured prompt templates for M1, M2, and M3 in `prompt-templates.md` and `examples.md` | M3 | Survey (explorer 2 & 3) |
| 11 | End-to-End Sample Storyboard | Deliver complete multi-shot storyboard with visual prompts, narration, and kinetic captions in `sample-storyboard.md` | M3 | Survey (explorer 3) |
| 12 | Automated Verification Suite | Create Python test script `tests/verify-minecraft-director.py` validating files, schemas, and zero stickman residue | M4 / E2E Track | Survey (explorer 1 & 3) |
| 13 | E2E Integration & Adversarial Hardening | Verify 100% test pass on verification suite and execute adversarial coverage checks | M4 | Project Pattern |

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| M1 | Core Skill & Prompt Engine | Features 1, 2, 3, 4 (`SKILL.md`, `agents/openai.yaml`, `package.json`, `style-catalog.md`, `omni-flash-prompt-contract.md`) | Survey complete | DONE (Gate passed: Unanimous Reviewer/Challenger APPROVE, Auditor CLEAN, 41/41 tests passing) |
| M2 | Reference Guides & Documentation | Features 5, 6, 7, 8, 9 (`storyboard-template.md`, `getting-started.md`, `voice-continuity.md`, `thumbnail-publishing-kit.md`, format guides, READMEs, changelog) | M1 contracts | IN_PROGRESS (sub_orch_m2: 3e3b1fda-3d34-4cb4-8fd5-9612eef8561f) |
| M3 | Prompt Templates & Sample Storyboard | Features 10, 11 (`prompt-templates.md`, `sample-storyboard.md`, `examples.md`) | M1, M2 | PLANNED |
| M4 | Final Milestone: E2E Test Pass & Hardening | Features 12, 13 (`tests/verify-minecraft-director.py`, 100% pass on E2E test suite, adversarial coverage hardening) | M1, M2, M3, E2E Track | PLANNED |

## Interface Contracts
### Prompt Generation Contract
- Every generation prompt MUST follow the 5-tier structure:
  1. `[ENVIRONMENT & BIOME]`: Specific voxel blocks, biome, interior furnishings, time of day.
  2. `[CHARACTER RIG & VISUAL ANCHOR]`: Skin definition, 3D extruded layers (hair, accessories), joint deformation type (rigid vs smooth).
  3. `[CAMERA CHOREOGRAPHY]`: Specific shot type (Dutch Hero, OTS Standoff, Expressive Medium, Rapid Punch-In, Isometric Tactical), angle, motion vector.
  4. `[ACTION BLOCKING]`: Timed narrative progression partitioned into `[0–3s]`, `[3–7s]`, and `[7–10s]`.
  5. `[RENDER & LIGHTING]`: Ray-traced ambient occlusion, key/rim lighting, volumetric fog, color temperature.
- Anti-artifact negative constraints: No hex/RGB color codes in text; no smooth non-voxel humanoid meshes; no 2D stickman line-art.

### Storyboard Contract
- Each shot in `sample-storyboard.md` MUST specify:
  - `Shot ID`, `Timestamp`, `Duration`, `Aspect Ratio` (9:16 default for Shorts).
  - `Visual Prompt` conforming strictly to the 5-tier Prompt Generation Contract.
  - `Voiceover / Spoken Dialogue`: Character line and delivery tone.
  - `Kinetic Subtitle Spec`: Word-by-word timing, font (Lilita One / Montserrat Black), fill color, black outline width, scale bounce animation flag, safe-zone positioning (upper-third for 9:16).
  - `SFX / Audio Cues`: Minecraft native sound effects (creeper fuse, cat purr, piston, explosion, etc.).

### Verification Contract (`tests/verify-minecraft-director.py`)
- Python script executable via `python tests/verify-minecraft-director.py`.
- Validates:
  1. Presence of all essential skill files (`SKILL.md`, `references/style-catalog.md`, `references/omni-flash-prompt-contract.md`, `references/prompt-templates.md`, `references/sample-storyboard.md`, etc.).
  2. Zero stickman terms in core skill files and references (excluding legacy changelog/historical notes if explicitly exempted).
  3. Conformity of prompt templates to the 5-tier schema.
  4. Conformity of sample storyboard to shot-by-shot visual prompt, voiceover, and kinetic subtitle schemas.
  5. Returns exit code 0 on complete pass, non-zero on any failure.

## Code Layout
- `skills/directing-stickman-videos/`:
  - `SKILL.md`: Root skill director and routing instructions.
  - `agents/openai.yaml`: OpenAI assistant definition.
  - `package.json`: Runtime configuration and script aliases.
  - `references/`:
    - `style-catalog.md`: Minecraft 3D visual styles (M1, M2, M3).
    - `omni-flash-prompt-contract.md`: 5-Tier Minecraft prompt specification.
    - `prompt-templates.md`: Ready-to-use production prompt templates.
    - `sample-storyboard.md`: End-to-end multi-shot storyboard with kinetic captions.
    - `storyboard-template.md`: Storyboard design framework.
    - `examples.md`: Example scripts and prompts across all 3 styles.
    - `getting-started.md`: Onboarding and workflow guide.
    - `voice-continuity.md`: Voiceover and audio continuity guide.
    - `thumbnail-publishing-kit.md`: Thumbnail visual direction guide.
    - `cozy-storytelling.md`: Format specification for 3D Narrative Shorts (Style M2).
    - `prehistoric-dark-comedy.md`: Format specification for High-Energy Comedic Shorts (Style M1).
    - `historical-cartoon.md`: Format specification for Sci-Fi / Action Parables (Style M3).
    - `mode-execution-boundaries.md`: Operational boundaries.
- `tests/`:
  - `verify-minecraft-director.py`: Programmatic verification suite.
- Root Documentation:
  - `README.md`, `README.en.md`, `README.zh-CN.md`, `CHANGELOG.zh-CN.md`.

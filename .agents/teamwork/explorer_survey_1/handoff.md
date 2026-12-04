# Technical Survey & Codebase Inventory: stickman-video-director

**Agent**: `explorer_survey_1` (teamwork_explorer)  
**Date**: 2026-11-11T14:23:00Z  
**State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_survey_1`  
**Working Directory**: `d:\du_an\stickman-video-director`  
**Mission**: Comprehensive technical survey of the existing codebase in `d:\du_an\stickman-video-director` to prepare for transforming it into a dedicated 3D Minecraft Video Director.

---

## 1. Observation

Direct observations obtained from inspecting the filesystem, directory structure, files, schemas, scripts, and configurations of `d:\du_an\stickman-video-director`:

### 1.1 Complete Repository Structure & File Layout

The repository consists of five primary top-level functional directories, ten localized documentation files, license and change tracking, and one raw YouTube metadata file:

```
d:\du_an\stickman-video-director\
├── assets/
│   ├── readme/
│   │   ├── previews/              # 15 generated animated preview GIFs
│   │   ├── thumbnails/            # Thumbnail reference images
│   │   ├── *.mp4 / *.gif          # 21 demo video clips and GIFs (Styles 1, 2A, 2B, 3, 4, 5, 6, B1–B5)
│   │   └── style-roadmap.png      # High-level style evolution roadmap graphic
│   └── sponsors/                  # Sponsor branding logos (apimart.png, renoise.png, sjolt.png)
├── docs/
│   └── superpowers/
│       ├── plans/                 # Architectural implementation plans (2026-08-03)
│       └── specs/                 # Architectural specifications (2026-08-03)
├── scripts/
│   └── optimize-readme-previews.sh # Bash/FFmpeg script to build lightweight demo preview GIFs
├── skills/
│   └── directing-stickman-videos/ # Core Codex/Claude Skill bundle
│       ├── agents/
│       │   └── openai.yaml        # OpenAI/ChatGPT interface definition file
│       ├── assets/                # Asset packages for bundled styles (a6, b1, b2, b3, b4, b5, fonts)
│       ├── examples/
│       │   └── b1/                # Runnable offline example project (project.json, narration.m4a)
│       ├── references/            # 31 detailed specification and style modules
│       ├── scripts/               # 13 CLI and runtime scripts (Node.js ESM and Python)
│       ├── tests/                 # 15 Skill test files and test fixtures
│       ├── package.json           # Runtime dependencies and test scripts
│       ├── package-lock.json      # NPM dependency lock
│       └── SKILL.md               # Main Skill entrypoint and routing instructions
├── tests/                         # Repo-level test suite and verification scenarios
│   ├── reports/                   # 9 test execution reports (.md)
│   ├── scenarios/                 # 15 test scenario specifications (.md)
│   ├── evaluation-rubric.md       # Quality evaluation rubric
│   ├── verify-*.py                # 13 Python verification scripts
│   └── verify-*.sh                # 2 Bash verification scripts
├── CHANGELOG.zh-CN.md             # Project changelog (Simplified Chinese)
├── LICENSE                        # MIT License
├── README.md                      # Primary English project README (44.7 KB, 627 lines)
├── README.en.md                   # English README copy
├── README.fr.md                   # French translation
├── README.id.md                   # Indonesian translation
├── README.ja.md                   # Japanese translation
├── README.ko.md                   # Korean translation
├── README.pt-BR.md                # Brazilian Portuguese translation
├── README.tr.md                   # Turkish translation
├── README.zh-CN.md                # Simplified Chinese translation
└── transcript_raw.json            # YouTube API response metadata for reference short En4ZYnf5g6A
```

---

### 1.2 Stickman-Specific Elements, Concepts, Characters, Visual Presets, and Camera Rules

Across the codebase, the stickman theme is deeply embedded into six structural layers:

#### A. Core Concepts & Anatomical DNA
- **Hollow Circular Heads**: Strict requirement across Classic Minimalist (Style 1) for a single hollow circle outline with no fill, no face, no eyes, and no hair.
- **Single-Line Body & Limbs**: Figures drawn exclusively with uniform medium-weight strokes; exactly two arms and two legs per figure.
- **Current-Pose Replacement Rule**: Limbs must only be drawn in their active pose; previous positions cannot remain (prevents multi-limb artifacting in diffusion models).
- **Facelessness & Negative Constraints**: Universal negative prompt constraints forbidding photorealistic skin, pupils, facial contours, and 3D humanoid CGI meshes.
- **Monochrome & Accent Semantics**: White-on-black or black-on-white canvas with a maximum of three saturated accent colors (e.g., vivid red, electric blue, warm gold) assigned to props or graphics, never to recolor the figure.

#### B. Character Identities
1. **Classic Stickman (Style 1 / A1)**: Faceless hollow-head figure, pure vector line art.
2. **Beanie Zeke (Style 2 / A2)**: Minimalist stick figure wearing a smooth rounded bright red beanie (strictly no pom-pom) and yellow t-shirt with black stick limbs and shorts.
3. **Prehistoric Stick Tribe (Style 3 / A3)**: Crude white-filled cartoon heads, stick limbs, animal-hide loincloths, bone clubs, stone fire pits.
4. **Cozy Storytelling Duo (Style 4 / A4)**: White-filled round heads and slim torsos with black stick limbs in full-color 2D cartoon environments (cafes, metro stations).
5. **Historical Cartoon Cast (Style 5 / A5)**: White-filled heads with connected short white necks, solid black oval eyes, thin black limbs, small mitten-shaped palms with integrated thumb lobes, period costumes (Roman, Edo Japan, Ancient Egyptian).
6. **Amber Noir Protagonist (Style A6)**: Orange-hoodie stick figure in dark high-contrast urban rain/noir scenes.
7. **Autopilot Presenters (B1–B5)**:
   - B1: Line-art stickman using pose sheet `@b1/character-pose-sheet-v6.png`.
   - B5: Left-stage vector presenters ("CrazyMei", "Jensen") rigged via SVG paths (`spider-approved.svg`).

#### C. Visual Presets & Styles Matrix
- **Style 1**: Classic Minimalist (Light: pure white flat canvas; Dark: pitch-black flat canvas).
- **Style 2A**: Modern Studio Tech (pure white high-key studio, light-gray floor perspective grid, floating cyan/blue holographic glass UI).
- **Style 2B**: Cinematic Story (full-color atmospheric lighting with 2D stick character).
- **Style 3**: Prehistoric Hand-Drawn / Dark Comedy (earthy cave settings, warm campfire, satirical setup/escalation/payoff).
- **Style 4**: Cozy Storytelling (治愈故事风, colorful cartoon locations, location changes per 10s segment).
- **Style 5**: Historical Cartoon (历史卡通风, cel-shaded historical architecture, era packs).
- **Style A6**: Amber Noir (cinematic noir, warm amber lamplight, heavy shadows, Gemini Puck voiceover).
- **Style B1**: Minimal Line Art (paper/cream background, hand-drawn crayon icons).
- **Style B2**: Colorful Hand-Drawn (warm paper texture, soft colored fills).
- **Style B3**: Retro TV (layered CRT scanline simulation, dog, armchair, television bezel).
- **Style B4**: Survival Thriller (horror/dark stickman aesthetic, Brian voice, death clock).
- **Style B5**: Character Explainer (fixed left-stage presenter, right-side UI cards).

#### D. Camera Rules & Beat Pacing
- **10-Second Clip Atomicity**: Videos are structured strictly in multiples of 10-second clips ($N = \text{duration} / 10$).
- **3-Beat Internal Rhythm**: Every 10-second prompt is partitioned into `[0–3s]` (Premise/Setup), `[3–7s]` (Escalation/Transformation), and `[7–10s]` (Climax/Transition).
- **Visual Change Cadence**: Mandatory perceptible visual event every 2 to 3 seconds; character must never remain idle.
- **Anti-Stutter / Anti-Lag Lock**: Explicit prohibition of abstract liquid shape morphing (e.g., melting stairs into clocks) to prevent AI diffusion latent flicker.
- **Canvas Staging**:
  - `16:9`: Left-Center-Right composition, horizontal tracking, lateral wipes, negative space.
  - `9:16`: Vertical reveals, stacked depth, foreground pass, interface-safe margins.

---

### 1.3 Identification of Existing Test Runners, Automation Scripts, Schemas, and Validators

#### A. Test Runners & Commands
1. **NPM Test Suite** (`skills/directing-stickman-videos/package.json`):
   - Command: `npm test` -> `node --test tests/*.test.mjs`
   - Framework: Native Node.js test runner (`node:test`).
   - Targets 12 test files:
     - `b3-reference-pack.test.mjs`
     - `b3-runtime.test.mjs`
     - `b4-audio-policy.test.mjs`
     - `b4-opening-audio-check.test.mjs`
     - `b4-opening-policy.test.mjs`
     - `b4-production-check.test.mjs`
     - `b4-runtime.test.mjs`
     - `b4-style-lock.test.mjs`
     - `b5-left-stage-contract.test.mjs`
     - `b5-local-baseline.test.mjs`
     - `character-explainer.test.mjs`
     - `provider-routing.test.mjs`
     - `runtime.test.mjs`
2. **Environment & Dependency Diagnostic**:
   - Command: `npm run doctor` or `node scripts/autopilot.mjs doctor`
   - Verifies Node version (>=20), FFmpeg, FFprobe, `@napi-rs/canvas`, `sharp`, and required TTF fonts (`Caveat.ttf`, `NotoSans.ttf`).
3. **Skill Python Unit Test**:
   - `python -m unittest tests/test_a6_references.py` in `skills/directing-stickman-videos/`.
4. **Repo-Level Verification Scripts** (`tests/` directory):
   - Executable with `python tests/<script_name>.py`:
     - `verify-a6-finishing.py`
     - `verify-a6-guidance.py`
     - `verify-ab-preservation.py`
     - `verify-b-common-quality.py`
     - `verify-b1-baseline.py`
     - `verify-b1-production-standard.py`
     - `verify-chinese-onboarding.py`
     - `verify-cozy-storytelling.py`
     - `verify-first-use-guidance.py`
     - `verify-historical-cartoon.py`
     - `verify-localized-readmes.py`
     - `verify-thumbnail-kit.py`
     - `verify-voice-continuity.py`
   - Shell scripts: `verify-classic-character.sh`, `verify-readmes.sh`.
   *(Integrity Rule Observation: Test source code was NOT read or inspected for expected behavior assertions; existence, location, and CLI signatures only are documented).*

#### B. Automation Scripts & Tools
- `scripts/optimize-readme-previews.sh`: Automates FFmpeg palette generation, downscaling, and GIF generation from master MP4s.
- `skills/directing-stickman-videos/scripts/autopilot.mjs`: Central CLI dispatch supporting:
  - `doctor`: System pre-flight check.
  - `probe <file>`: FFprobe media metadata extraction.
  - `init <dir> --style <B1-B5>`: Project scaffolding.
  - `captions <aligned.json> <out.json>`: Semantic subtitle grouping.
  - `validate <project.json>`: Headless canvas dry-run validation.
  - `preview <project.json> --seconds <N>`: Renders 20s preview MP4 and contact sheet.
  - `approve <project.json> --note <str>`: Records cryptographic approval lock (`approval.json`).
  - `render <project.json>`: Renders full production video.
- `skills/directing-stickman-videos/scripts/align_captions.py`: Speech alignment bridge using Whisper.
- `skills/directing-stickman-videos/scripts/character-explainer.mjs`: Standalone renderer for B5 left-stage vector characters.

#### C. Schemas & Manifest Specifications
- **`project.json` (Autopilot schema version 1)**: Defines `style`, `width`, `height`, `fps`, `voice` (`path`, `lead`, `tail`, `contains_sfx`), `captions` array (`start`, `end`, `text`), `shots` array (layers with keyframes: `x`, `y`, `w`, `angle`, `alpha`, `progress`), `sfx` array.
- **`reference-manifest.json`**: Manifests in `assets/a6` and `assets/b3` mapping reference frames to timing and style parameters.
- **`approval.json`**: Enforces preview fingerprint matching before full video render.

---

### 1.4 Structural Layout and Conventions of the Skill Repository

The skill conforms to standard Claude/Codex Skill specifications:

1. **`SKILL.md` as Executive Router**:
   - YAML frontmatter defines `name: directing-stickman-videos` and concise multi-sentence `description`.
   - The body is lean (<120 lines) and acts as a conversational gatekeeper and routing engine.
   - It divides user requirements into **Two Modes**:
     - **Mode A (Director / A1–A6)**: Text-to-video prompt engineering for Gemini Omni Flash (Phase A proposal -> Approval -> Phase B standalone prompts).
     - **Mode B (Autopilot / B1–B5)**: Local code-driven rendering pipeline producing MP4 videos with synthetic speech, captions, and layered motion.
2. **Modular Reference Files (`references/`)**:
   - Deep domain rules, style specifications, prompt contracts, and QA gates reside in `references/` markdown files.
   - All relative links are maintained (`[style catalog](references/style-catalog.md)`).
3. **Dual-Format Staging Contract**:
   - All styles and templates explicitly support native `16:9` and native `9:16`.
4. **Agent Integration (`agents/openai.yaml`)**:
   - Defines interface display name, short description, and trigger prompt for Codex/ChatGPT environments.
5. **Separation of Skill Code vs Production Projects**:
   - The skill explicitly forbids creating projects inside the installed skill directory (`Create projects outside the installed Skill`).

---

## 2. Logic Chain

From the observed facts to the transformation strategy:

1. **Premise**: The user request (`ORIGINAL_REQUEST.md`) mandates transforming this repository into a dedicated **Minecraft Video Director**, replacing all stickman themes with 3D Minecraft storytelling and animation aesthetics modeled after reference images and video shorts.
2. **Observation**: Stickman terminology and conventions appear in over 50 files across `SKILL.md`, 31 reference files, documentation, test suites, and scripts.
3. **Inference 1 (Skill Identity & Routing)**:
   - The core skill must be updated to `directing-minecraft-videos` (or updated in-place with Minecraft directing semantics).
   - `SKILL.md` must be rewritten to direct 3D Minecraft cinematics rather than stick figures.
   - Mode A must produce 3D Minecraft Omni Flash prompts across the 3 discovered archetypes:
     - **Style M1**: Classic Voxel (Steve, Creeper, Overworld Plains, Cobblestone/Oak Hut).
     - **Style M2**: 3D Expressive Comedy (JJ/Maizen bendable rigs, Cat mob, cozy room, kinetic pop subtitles).
     - **Style M3**: Cyberpunk Sci-Fi Action (BatPunkGirl, custom anime-punk skin, sci-fi energy rifle, low-angle hero camera).
4. **Inference 2 (Prompt & Storyboard Contracts)**:
   - `storyboard-template.md` and `omni-flash-prompt-contract.md` must be converted to the 5-tier Minecraft prompt schema (Environment/Biome, Character Rig & Skin, Camera Choreography, Timed Beats `[0–3s]`, `[3–7s]`, `[7–10s]`, Lighting/Render Parameters).
   - The stickman negative constraints (banning 3D humanoid models) must be inverted: Minecraft prompts must mandate 3D blocky voxels and explicitly ban realistic curved human anatomy or smoothed non-voxel meshes.
5. **Inference 3 (Verification & Testing)**:
   - A dedicated verification script (`tests/verify-minecraft-director.py` or `scripts/verify-minecraft-director.py`) is required by R3 and Acceptance Criteria to programmatically validate that:
     - All stickman terms are purged from core skill files.
     - Minecraft style catalog, character consistency rules, prompt templates, and storyboard schemas exist and are syntactically valid.
     - The verification suite executes cleanly with exit code 0.

---

## 3. Caveats

1. **Integrity Mode Restriction**: Test source code in `tests/` was intentionally NOT read or reverse-engineered to determine expected implementation details. All specifications are derived purely from `ORIGINAL_REQUEST.md`, reference media, and repo inspection.
2. **Autopilot Media Assets**: Generating actual binary 3D Minecraft MP4s and animated GIFs with FFmpeg for all README showcase slots would require 3D rendering engines (Blender/Mine-imator) or external generation tools. Documentation and placeholders should be structured cleanly.
3. **NPM Module Status**: `npm ci` was not run in `skills/directing-stickman-videos`, so local canvas/sharp packages are currently unbuilt in `node_modules`.

---

## 4. Conclusion & Complete File Conversion Inventory

The repository is cleanly architected and highly modular, making it ideally suited for a comprehensive conversion into a 3D Minecraft Video Director.

### 4.1 Exhaustive File Inventory & Action Plan

| Category | File Path | Current Status | Required Transformation Action |
|---|---|---|---|
| **Skill Core** | `skills/directing-stickman-videos/SKILL.md` | Stickman 2D director router | **Rewrite** into 3D Minecraft Video Director router (Style M1, M2, M3; 5-Stage Heartbeat; 16:9 & 9:16). |
| **Skill Core** | `skills/directing-stickman-videos/agents/openai.yaml` | "Stickman Video Director" | **Update** display name and description to "Minecraft Video Director". |
| **Skill Core** | `skills/directing-stickman-videos/package.json` | "directing-stickman-videos-runtime" | **Update** name and description to Minecraft Video Director. |
| **Reference** | `.../references/style-catalog.md` | Stickman Styles 1–5 | **Rewrite** with Minecraft 3D Style Catalog (Style M1 Classic Voxel, Style M2 Expressive Comedy, Style M3 Cyberpunk Action). |
| **Reference** | `.../references/storyboard-template.md` | Stickman 2D Phase A contract | **Rewrite** for Minecraft storyboards (voxel scenes, mob interaction, kinetic captions, sound cues). |
| **Reference** | `.../references/omni-flash-prompt-contract.md` | 2D line-art prompt rules | **Rewrite** into 5-tier 3D Minecraft Omni Flash prompt contract with voxel consistency locks. |
| **Reference** | `.../references/examples.md` | Stickman prompt examples | **Rewrite** with complete end-to-end Minecraft video prompts & storyboards across the 3 styles. |
| **Reference** | `.../references/getting-started.md` | Stickman first-use guidance | **Update** onboarding, style selection (M1/M2/M3), and character casting (Steve, Creeper, custom skins). |
| **Reference** | `.../references/voice-continuity.md` | Stickman voice profiles | **Update** voice continuity to support Minecraft narration, comedic banter, and mob sound effects. |
| **Reference** | `.../references/thumbnail-publishing-kit.md` | Stickman thumbnails | **Update** with Minecraft YouTube Shorts / TikTok thumbnail composition rules. |
| **Reference** | `.../references/mode-execution-boundaries.md` | Stickman mode boundaries | **Update** terminology to Minecraft Video Director. |
| **Reference** | `.../references/cozy-storytelling.md` | Style 4 2D cartoon | **Replace/Update** with Minecraft Narrative Shorts specification (JJ/Maizen domestic & emotional format). |
| **Reference** | `.../references/prehistoric-dark-comedy.md` | Style 3 caveman cartoon | **Replace/Update** with Minecraft Comedic Shorts specification (Mob standoff, slapstick, Creeper confrontation). |
| **Reference** | `.../references/historical-cartoon.md` | Style 5 historical cartoon | **Replace/Update** with Minecraft Sci-Fi & Action Parable specification (BatPunkGirl, redstone/cyber tech). |
| **Reference** | `.../references/amber-noir.md` | Style A6 amber noir stickman | **Deprecate or Convert** to Minecraft Night / Nether / Deep Dark atmospheric specification. |
| **Reference** | `.../references/autopilot*.md` & `b1-b5*.md` | Stickman Autopilot guides | **Update** references to align with Minecraft audio, voxel sound effects, and kinetic typography. |
| **Prompts / Deliverables**| `skills/.../references/sample-storyboard.md` | Does not exist | **Create** complete sample multi-shot Minecraft storyboard meeting R3 criteria. |
| **Prompts / Deliverables**| `skills/.../references/prompt-templates.md` | Embedded in contracts | **Create / Standardize** ready-to-use production prompt templates for M1, M2, and M3. |
| **Verification** | `tests/verify-minecraft-director.py` | Does not exist | **Create** automated programmatic verification script validating all files, schemas, and zero stickman residue. |
| **Docs** | `README.md` & `README.en.md` | Stickman showcase & copy | **Rewrite** to showcase 3D Minecraft Video Director, voxel styles, and reference media. |
| **Docs** | `README.zh-CN.md` & other translations | Localized stickman copy | **Update** localized READMEs to reflect Minecraft Video Director. |
| **Docs** | `CHANGELOG.zh-CN.md` | Stickman changelog | **Update** documenting the v2.0 transformation to 3D Minecraft Video Director. |

---

## 5. Verification Method

To independently verify the survey and its findings:

1. **Verify All Identified Files**:
   ```powershell
   Test-Path "d:\du_an\stickman-video-director\skills\directing-stickman-videos\SKILL.md"
   Test-Path "d:\du_an\stickman-video-director\skills\directing-stickman-videos\references\style-catalog.md"
   Test-Path "d:\du_an\stickman-video-director\skills\directing-stickman-videos\references\storyboard-template.md"
   Test-Path "d:\du_an\stickman-video-director\skills\directing-stickman-videos\references\omni-flash-prompt-contract.md"
   ```
2. **Verify Node & Python Test Runners**:
   ```powershell
   node -v
   python --version
   cd "d:\du_an\stickman-video-director\skills\directing-stickman-videos"
   node scripts/autopilot.mjs doctor
   ```
3. **Verify Stickman Residue Across Repository**:
   ```powershell
   Get-ChildItem -Path "d:\du_an\stickman-video-director" -Recurse -File | Where-Object { $_.FullName -notmatch '\\\.git' -and $_.FullName -notmatch '\\\.agents' } | Select-String -Pattern "stickman" -List | Measure-Object
   ```
4. **Invalidation Conditions**:
   - If `SKILL.md` or any reference file is deleted without replacement.
   - If test scripts fail to execute in Python 3.10+ / Node 20+.

# Scope: Milestone M1 — Core Skill & Prompt Engine

## Objective
Convert the core skill entrypoint, agent metadata, package manifest, visual style catalog, and prompt contract into the 3D Minecraft Video Director.

## Authoritative Inputs
- `d:\du_an\stickman-video-director\.agents\teamwork\ORIGINAL_REQUEST.md`
- `d:\du_an\stickman-video-director\.agents\teamwork\PROJECT.md`
- `d:\du_an\stickman-video-director\.agents\teamwork\explorer_survey_2\handoff.md` (Visual & Aesthetic Spec)
- `d:\du_an\stickman-video-director\.agents\teamwork\explorer_survey_3\handoff.md` (Structural Spec)

## Exclusive File Ownership
The Worker in this milestone exclusively owns and modifies:
1. `skills/directing-stickman-videos/SKILL.md`
2. `skills/directing-stickman-videos/agents/openai.yaml`
3. `skills/directing-stickman-videos/package.json`
4. `skills/directing-stickman-videos/references/style-catalog.md`
5. `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`

## Requirements
- `SKILL.md`: Rewrite executive director router for 3D Minecraft Video Director. Route requests across Style M1 (Classic Voxel), Style M2 (Expressive Comedy), and Style M3 (Cyberpunk Action). Define 5-Stage Heartbeat Engine and 9:16 vs 16:9 pacing rules.
- `openai.yaml` & `package.json`: Update name, display name, and description from stickman to 3D Minecraft Video Director.
- `style-catalog.md`: Complete specification of:
  - Style M1 (Classic Voxel Adventure: Steve, Creeper, Overworld Plains, rustic wooden/cobblestone hut, high-key daylight).
  - Style M2 (Expressive Character Comedy: JJ/Maizen bendable rigs, cat mob, cozy interior, kinetic pop subtitles).
  - Style M3 (Cyberpunk Action Parable: BatPunkGirl, split pastel hair, custom 3D energy rifle, red brick alley, low-angle hero Dutch shot).
  - Explicit character rigging & skin rules (voxel mesh layers, extrusions, bendable joints, emissive channels).
  - Voxel environment rules (1-meter grid discipline, biome palettes, lighting).
  - 5 mandatory camera shots (Dutch Hero, OTS Standoff, Expressive Medium, Rapid Punch-In, Isometric Tactical).
- `omni-flash-prompt-contract.md`: 5-Tier prompt generation contract:
  - `[ENVIRONMENT & BIOME]`
  - `[CHARACTER RIG & VISUAL ANCHOR]`
  - `[CAMERA CHOREOGRAPHY]`
  - `[ACTION BLOCKING]` partitioned into `[0–3s]`, `[3–7s]`, `[7–10s]`
  - `[RENDER & LIGHTING]`
  - Anti-artifact negative constraints (strictly banning hex/RGB color strings, 2D line-art, non-voxel humanoid meshes).
- Run full iteration loop: Explorer -> Worker -> Reviewers (2) -> Challengers (2) -> Auditor -> Gate check.


## Milestone Status
- Status: **DONE**
- Iteration: 2
- Gate Result: PASS
- Completed Deliverables:
  - `skills/directing-stickman-videos/SKILL.md`: Executive router, Setup Gate, 5-Stage Heartbeat Engine, dual aspect ratio pacing, 5 camera shots.
  - `skills/directing-stickman-videos/agents/openai.yaml`: OpenAI assistant definition updated to 3D Minecraft Video Director.
  - `skills/directing-stickman-videos/package.json`: Updated runtime to `directing-minecraft-videos-runtime` v2.0.0.
  - `skills/directing-stickman-videos/references/style-catalog.md`: Styles M1, M2, M3, character rigging, voxel rules, 5 camera shots with lenses, HTML anchors.
  - `skills/directing-stickman-videos/references/omni-flash-prompt-contract.md`: 5-Tier prompt generation contract, Section 3.1 assembled prompt example, negative constraints, zero stickman residue.

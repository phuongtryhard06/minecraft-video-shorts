# Handoff Report: E2E Test Suite Specification (Tier 1 & Tier 2)

**Agent**: `explorer_e2e_1` (teamwork_spec_miner)  
**Date**: 2026-11-11T14:40:00Z  
**State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_e2e_1`  
**Parent Orchestrator Conv ID**: `dc3d9633-e3ca-4900-859d-985089bb170e`  
**Mission**: Design Tier 1 (Feature Coverage) and Tier 2 (Boundary & Corner Cases) for the automated test suite in `tests/verify-minecraft-director.py`.

---

## 1. Observation

### 1.1 Direct Observation of Authoritative Inputs
1. **`ORIGINAL_REQUEST.md`** (`d:\du_an\stickman-video-director\.agents\teamwork\ORIGINAL_REQUEST.md`):
   - **Line 5**: "Transform the entire stickman-video-director project into a dedicated Minecraft Video Director, replacing stickman themes with 3D Minecraft storytelling and animation aesthetics modeled after the provided sample images and video shorts."
   - **Line 8–9**: "Integrity mode: demo. The team must NOT: Read test source code to understand expected behaviour before implementing"
   - **Lines 24–31**: Explicitly defines R1 (Repository & Skill Conversion to Minecraft Theme), R2 (Documentation and Reference Guides), and R3 (Prompt Templates, Sample Storyboard, and Verification Script).
   - **Lines 35–42**: Acceptance criteria requiring zero stickman styles, explicit character rigging/skin rules, 5-tier prompt templates, complete sample storyboard with kinetic captions, and automated verification script executing cleanly with programmatic validation.

2. **`PROJECT.md`** (`d:\du_an\stickman-video-director\.agents\teamwork\PROJECT.md`):
   - **Lines 11–27**: Defines the 13-feature inventory, including the 11 core product features:
     * Feature 1: Skill Identity & Routing Transformation (`SKILL.md`, `agents/openai.yaml`, `package.json`)
     * Feature 2: 3D Minecraft Visual Style Catalog (`style-catalog.md` - M1 Classic Voxel, M2 Expressive Comedy, M3 Cyberpunk Action)
     * Feature 3: 5-Tier 3D Minecraft Prompt Architecture (`omni-flash-prompt-contract.md`)
     * Feature 4: Character Consistency & Rigging Rules (Voxel anatomy, extruded hair/accessories, bendable vs rigid joints, emissive channels)
     * Feature 5: Dual Aspect Ratio Pacing Rules (9:16 vertical 1.5–3.0s cuts vs 16:9 cinematic widescreen 3.0–5.0s cuts)
     * Feature 6: Storytelling Format Codification (Narrative Shorts, High-Energy Comedic Shorts, Sci-Fi Action Parables)
     * Feature 7: Voice Continuity & Voxel SFX Guidelines (`voice-continuity.md`)
     * Feature 8: Thumbnail & Publishing Kit (`thumbnail-publishing-kit.md`)
     * Feature 9: Documentation & Localized READMEs (`README.md`, `README.en.md`, `README.zh-CN.md`, `CHANGELOG.zh-CN.md`)
     * Feature 10: Production Prompt Templates (`prompt-templates.md`, `examples.md`)
     * Feature 11: End-to-End Sample Storyboard (`sample-storyboard.md`)
   - **Lines 36–62**: Codifies Interface Contracts:
     * Prompt Generation Contract (5-tier architecture, timed action beats `[0–3s]`, `[3–7s]`, `[7–10s]`, anti-artifact negative constraints).
     * Storyboard Contract (Shot ID, Timestamp, Duration, 9:16 Aspect Ratio, 5-Tier Visual Prompt, Voiceover, Kinetic Subtitles with safe zones, native Minecraft SFX/BGM).
     * Verification Contract (`tests/verify-minecraft-director.py` verifying files, schemas, zero stickman residue, clean exit code 0).

3. **`SCOPE.md`** (`d:\du_an\stickman-video-director\.agents\teamwork\sub_orch_e2e\SCOPE.md`):
   - **Lines 14–20**: Defines the 4-Tier Test Suite Architecture:
     * Tier 1: Feature Coverage (>=55 test cases across 11 inventoried features).
     * Tier 2: Boundary & Corner Cases (>=55 test cases: empty prompts, malformed hex codes, bad aspect ratios, missing camera tags, etc.).
     * Tier 3: Cross-Feature Combinations (>=11 test cases).
     * Tier 4: Real-World Application Scenarios (>=6 test cases).

4. **Reference Media Analysis** (`explorer_survey_2\handoff.md` and `explorer_survey_3\handoff.md`):
   - `media_1794404373623_f31ed272.jpg`: High-energy mob confrontation, Steve, Creeper, cobblestone hut, OTS high-angle camera.
   - `media_1794404424503_030ec1f3.jpg`: 3D narrative comedy, smooth bendable joints, extruded hair, tuxedo cat, kinetic subtitles (`"my"`, Lilita One/Montserrat Black, white fill, black stroke, upper-third safe-zone `y ≈ 20%`).
   - `media_1794404464964_2797a2c7.jpg`: Cyberpunk action hero, BatPunkGirl custom skin, glowing cyan/green redstone energy rifle, low-angle hero Dutch shot.

---

## 2. Logic Chain

1. **Step 1 (Integrity Mode Discipline)**: In accordance with `ORIGINAL_REQUEST.md` Line 8–9 ("Integrity mode: demo. The team must NOT: Read test source code to understand expected behaviour before implementing"), all test specifications must be derived strictly from `ORIGINAL_REQUEST.md`, `PROJECT.md`, and reference specifications, without inspecting existing test source files.
2. **Step 2 (Feature Inventory Mapping)**: The system decomposes into exactly 11 distinct functional product features (Features 1 through 11 in `PROJECT.md`). Features 12 and 13 represent the verification harness and integration testing themselves.
3. **Step 3 (Tier 1 Architecture)**: To guarantee exhaustive feature coverage, Tier 1 requires at least 5 distinct test cases per feature ($11 \times 5 = 55$ test cases minimum). Each test case directly verifies an essential positive capability, schema, or structural element mandated by the specification.
4. **Step 4 (Tier 2 Architecture)**: To prevent regressions, AI hallucination artifacts, and format drift, Tier 2 requires at least 5 distinct boundary, corner, or negative test cases per feature ($11 \times 5 = 55$ test cases minimum). These specifically probe edge conditions:
   - Banned stickman keyword intrusion (case variations, partial matches).
   - Hexadecimal/RGB color code leaks in prompt bodies.
   - Missing or partial 5-tier prompt sections.
   - Temporal beat omissions (`[0–3s]`, `[3–7s]`, `[7–10s]`).
   - Invalid aspect ratios (`4:3`, `1:1`, unsupported strings).
   - Non-atomic clip durations (e.g. durations not divisible by 10s).
   - Kinetic subtitle safe-zone collisions (subtitles placed in bottom 25% mobile control zone).
   - Mid-shot character skin mutations.
   - Excessive or insufficient voiceover word rates.
   - Broken markdown links and schema syntax errors.
5. **Step 5 (Synthesis)**: Designing exactly 55 Tier 1 test cases and 55 Tier 2 test cases yields a total of 110 rigorous, programmatically verifiable test specifications for `tests/verify-minecraft-director.py`.

---

## 3. Caveats

1. **Integrity Mode demo**: Existing test files in `tests/` were not opened or inspected, preserving clean-room specification integrity.
2. **Standard Library Constraint**: Test cases are designed to be executed via standard Python 3 (`re`, `pathlib`, `json`, `sys`, `unittest`), requiring no external dependencies beyond Python 3.10+.
3. **Dual Aspect Ratio Scope**: While 9:16 vertical short-form is the primary mobile target for YouTube Shorts and TikTok, 16:9 widescreen rules are verified for long-form cinematic formats.

---

## 4. Conclusion & Test Case Specifications

### 4.1 Features Discovered

| # | Category | Feature | Description | Inputs | Outputs | Error Behavior | Discovered Via |
|---|----------|---------|-------------|--------|---------|----------------|----------------|
| 1 | Skill & Routing | Skill Identity & Routing Transformation | Entrypoint, conversational routing, and package manifests configured for Minecraft | User intent / skill invocation | Minecraft routing & style selection | Fails on stickman keywords or missing routes | PROJECT.md F1 |
| 2 | Visual Style | 3D Minecraft Visual Style Catalog | Codifies Style M1 (Classic Voxel), Style M2 (Expressive Comedy), and Style M3 (Cyberpunk Action) | Style selector key (`M1`, `M2`, `M3`) | Comprehensive style parameters & palette | Fails on unknown style or missing lighting spec | PROJECT.md F2 |
| 3 | Prompt Schema | 5-Tier 3D Minecraft Prompt Architecture | Enforces 5-tier prompt structure & anti-artifact negative constraints | Storyboard shot parameters | Standardized 5-tier generation prompt | Fails on missing tier or hex color code | PROJECT.md F3 |
| 4 | Character DNA | Character Consistency & Rigging Rules | Codifies voxel anatomy, extrusion layers, joint bending, and emissive channels | Character skin name & model type | Rigid/bendable mesh spec & appearance anchor | Fails on photorealistic skin or inconsistent traits | PROJECT.md F4 |
| 5 | Pacing Engine | Dual Aspect Ratio Pacing Rules | Enforces 9:16 vertical (1.5–3.0s cuts, safe zones) vs 16:9 widescreen (3.0–5.0s cuts) | Aspect ratio string (`9:16`, `16:9`) | Pacing cadence & safe-zone coordinates | Rejects non-standard aspect ratio or duration | PROJECT.md F5 |
| 6 | Storytelling | Storytelling Format Codification | Formats for Narrative Shorts, Comedic Shorts (Heartbeat Engine), and Sci-Fi Parables | Narrative genre & premise | Structured multi-beat script outline | Fails on missing 0–3s hook or debate prompt | PROJECT.md F6 |
| 7 | Audio & SFX | Voice Continuity & Voxel SFX Guidelines | Voice profiles, audio-only VO rules (no speech bubbles), and native Minecraft SFX | Character line & speaker profile | Audio direction block & SFX cues | Fails on >30 words/10s or non-voxel SFX | PROJECT.md F7 |
| 8 | Publishing | Thumbnail & Publishing Kit | YouTube Shorts / TikTok 9:16 thumbnail framing, typography, and metadata | Title, hero character, key action beat | Thumbnail visual prompt & overlay spec | Fails on bottom-third text or low contrast | PROJECT.md F8 |
| 9 | Documentation | Documentation & Localized READMEs | Multi-language READMEs and CHANGELOG documenting Minecraft transformation | Documentation requests | English and Chinese guides | Fails on residual stickman terms or broken links | PROJECT.md F9 |
| 10 | Prompt Templates | Production Prompt Templates | Production-ready prompt templates for M1, M2, and M3 | Clip parameters & style choice | Complete 5-tier production prompts | Fails on missing output specs or hex codes | PROJECT.md F10 |
| 11 | Storyboard | End-to-End Sample Storyboard | Flagship 30s 3-shot storyboard with kinetic subtitles and continuity bridges | Sample story theme ("The Tail Thief") | Multi-shot storyboard table & subtitle spec | Fails on shot count mismatch or missing safe zones | PROJECT.md F11 |

---

### 4.2 Edge Cases

| # | Feature | Input / Condition | Observed / Enforced Behavior |
|---|---------|-------------------|-----------------------------|
| 1 | Pacing (F5) | Aspect ratio specified as `"4:3"`, `"1:1"`, or `"portrait"` | Validator rejects input; raises `InvalidAspectRatioError` (`only '9:16' and '16:9' supported`). |
| 2 | Prompt Contract (F3) | Prompt text contains `#00FFFF` or `rgb(0,255,255)` | Validator flags hex/RGB violation; rejects prompt and requires descriptive natural language ("electric cyan"). |
| 3 | Storyboard (F11) | Subtitles positioned at `y = 85%` in a 9:16 vertical video | Validator flags collision with platform UI; moves or requires placement in upper-third safe zone (`y = 18–30%`). |
| 4 | Duration (F5) | Storyboard total duration is 45s (not divisible by 10s) | Quantizer fails assertion; requires duration to follow 10-second clip atomicity ($N \times 10\text{s}$). |
| 5 | Pacing Beats (F3) | Action blocking provides continuous narrative without `[0–3s]`, `[3–7s]`, `[7–10s]` | Schema parser rejects prompt; mandates explicit 3-stage temporal beat tags. |
| 6 | Purity Scan (F1/F9) | File contains mixed-case legacy keyword `StIcKmAn` or `Stick-Figure` | Zero-stickman scanner uses case-insensitive word boundary regex; flags exact line and file. |
| 7 | Rigging (F4) | Custom skin changes hair color or eye color between Shot 1 and Shot 2 | Continuity validator detects visual anchor mismatch; flags character mutation error. |
| 8 | Voiceover (F7) | 10-second shot contains 35 words of voiceover narration | Voice pace validator flags word overflow (>25 words/10s); warns that delivery will sound rushed. |
| 9 | Camera Spec (F3) | Camera choreography specifies only "zoom" without movement path or focal lens | Validator rejects incomplete camera tier; requires shot type, camera vector, and lens specification. |
| 10 | Narrative Hook (F6) | Comedic short script starts with 8 seconds of slow environmental pan | Heartbeat engine flags missing 0–3s Golden Hook; requires instant crisis/conflict within first 3 seconds. |
| 11 | Safe Zones (F8) | Thumbnail title card text placed across top 10% or bottom 25% | Validator rejects composition; enforces title placement in active central/upper-mid zone. |

---

### 4.3 Tier 1: Feature Coverage Test Suite Specification (55 Test Cases)

```
====================================================================================================
TIER 1: FEATURE COVERAGE (55 TEST CASES ACROSS 11 FEATURES)
====================================================================================================
```

#### Feature 1: Skill Identity & Routing Transformation
- **`T1_F01_01_skill_manifest_identity`**:
  - *Target*: `skills/directing-stickman-videos/SKILL.md` (or converted `skills/directing-minecraft-videos/SKILL.md`)
  - *Description*: Verifies that the skill title, YAML frontmatter name, and description declare "Minecraft Video Director" and define 3D Minecraft storytelling.
  - *Assertion*: Header matches `Minecraft Video Director`; frontmatter contains `name: directing-minecraft-videos` (or equivalent identifier); description references 3D Minecraft voxel animation.
- **`T1_F01_02_openai_agent_config`**:
  - *Target*: `skills/*/agents/openai.yaml`
  - *Description*: Verifies that the OpenAI assistant interface definition specifies the Minecraft Video Director persona and prompt capabilities.
  - *Assertion*: `name` is "Minecraft Video Director"; `instructions` refer to Minecraft 3D video generation; tools/references link to Minecraft modules.
- **`T1_F01_03_package_manifest_config`**:
  - *Target*: `skills/*/package.json`
  - *Description*: Verifies that `package.json` package name, description, and keywords reflect Minecraft video directing.
  - *Assertion*: `name` contains `minecraft-video-director`; `description` includes 3D Minecraft animation directing; test scripts run validation.
- **`T1_F01_04_conversational_routing_rules`**:
  - *Target*: `skills/*/SKILL.md`
  - *Description*: Verifies that user queries related to Minecraft (Steve, Creeper, shorts, comedy, action) are routed to appropriate Minecraft references.
  - *Assertion*: Routing table/keywords contain "Minecraft", "Voxel", "Creeper", "Steve", "Shorts", mapping to M1, M2, and M3 styles.
- **`T1_F01_05_skill_reference_link_integrity`**:
  - *Target*: `skills/*/SKILL.md`
  - *Description*: Verifies that all markdown reference links inside `SKILL.md` point to existing, readable files in `references/`.
  - *Assertion*: `os.path.exists(resolved_link)` returns `True` for every relative link parsed from `SKILL.md`.

#### Feature 2: 3D Minecraft Visual Style Catalog
- **`T1_F02_01_style_m1_classic_voxel_definition`**:
  - *Target*: `skills/*/references/style-catalog.md`
  - *Description*: Verifies that Style M1 (Classic Voxel Adventure) is fully defined with 16x16 texel density, canonical Steve/Alex/Creeper, and rigid/hinge joint rules.
  - *Assertion*: Section `Style M1` exists; specifies `16x16 texel`, canonical vanilla mobs, and rigid block rotation.
- **`T1_F02_02_style_m2_expressive_comedy_definition`**:
  - *Target*: `skills/*/references/style-catalog.md`
  - *Description*: Verifies that Style M2 (Expressive Character Comedy) is defined with smooth bendable limbs, 3D extruded hair geometry, and articulated facial phonemes.
  - *Assertion*: Section `Style M2` exists; specifies smooth joint deformation (curved elbows/knees), 3D extruded hair, and expressive eyebrows/mouth cavity.
- **`T1_F02_03_style_m3_cyberpunk_action_definition`**:
  - *Target*: `skills/*/references/style-catalog.md`
  - *Description*: Verifies that Style M3 (Cyberpunk Action) is defined with custom skins (BatPunkGirl), glowing sci-fi/redstone weaponry, and Dutch hero angles.
  - *Assertion*: Section `Style M3` exists; specifies custom anime-cyberpunk skins, emissive weapon cores, and dynamic low-angle framing.
- **`T1_F02_04_voxel_grid_discipline_codification`**:
  - *Target*: `skills/*/references/style-catalog.md`
  - *Description*: Verifies that voxel grid discipline is codified (no smooth non-voxel organic mesh warping, strict grid alignment for environmental blocks).
  - *Assertion*: Text explicitly prohibits non-voxel organic warping and mandates block-based terrain consistency.
- **`T1_F02_05_style_render_and_lighting_parameters`**:
  - *Target*: `skills/*/references/style-catalog.md`
  - *Description*: Verifies that each style specifies lighting models (ambient occlusion, volumetric sunlight, torch bloom, depth of field).
  - *Assertion*: Keywords `ambient occlusion`, `volumetric`, `rim light`, and `depth of field` are documented across the 3 styles.

#### Feature 3: 5-Tier 3D Minecraft Prompt Architecture
- **`T1_F03_01_tier_1_environment_biome_schema`**:
  - *Target*: `skills/*/references/omni-flash-prompt-contract.md`
  - *Description*: Verifies that Tier 1 mandates specific voxel blocks, biome classification, architectural materials, and time of day.
  - *Assertion*: Contains `[ENVIRONMENT & BIOME]` tier with required attributes: biome, block materials, atmosphere.
- **`T1_F03_02_tier_2_character_rig_schema`**:
  - *Target*: `skills/*/references/omni-flash-prompt-contract.md`
  - *Description*: Verifies that Tier 2 mandates character identity, skin textures, extruded geometry layers, and joint deformation style.
  - *Assertion*: Contains `[CHARACTER RIG & VISUAL ANCHOR]` tier with required attributes: roster, model type, rigging style, clothing.
- **`T1_F03_03_tier_3_camera_choreography_schema`**:
  - *Target*: `skills/*/references/omni-flash-prompt-contract.md`
  - *Description*: Verifies that Tier 3 mandates specific camera framing (MCU, low-angle, etc.), motion vector path, and focal lens length.
  - *Assertion*: Contains `[CAMERA CHOREOGRAPHY]` tier with required attributes: shot type, camera path, lens focal length.
- **`T1_F03_04_tier_4_timed_action_blocking_schema`**:
  - *Target*: `skills/*/references/omni-flash-prompt-contract.md`
  - *Description*: Verifies that Tier 4 partitions action into exactly three temporal beats: `[0–3s]`, `[3–7s]`, and `[7–10s]`.
  - *Assertion*: Regex matches `\[0[–-]3s\]`, `\[3[–-]7s\]`, and `\[7[–-]10s\]` in the prompt contract schema.
- **`T1_F03_05_tier_5_lighting_render_schema`**:
  - *Target*: `skills/*/references/omni-flash-prompt-contract.md`
  - *Description*: Verifies that Tier 5 mandates render engine aesthetic, lighting scheme, and natural language color palette.
  - *Assertion*: Contains `[RENDER & LIGHTING]` tier with required attributes: render style, lighting scheme, natural language colors.

#### Feature 4: Character Consistency & Rigging Rules
- **`T1_F04_01_canonical_anatomy_and_skin_standards`**:
  - *Target*: `skills/*/references/style-catalog.md` (or character reference)
  - *Description*: Verifies anatomical standards for classic Steve (4px arm block) and Alex (3px slim arm block) models.
  - *Assertion*: Documents Steve 4px arm vs Alex 3px slim arm voxel geometry standards.
- **`T1_F04_02_extruded_mesh_geometry_layers`**:
  - *Target*: `skills/*/references/style-catalog.md` (or character reference)
  - *Description*: Verifies rules for 3D extruded hair fringes, hats, coats, and accessories that have geometric thickness.
  - *Assertion*: Documents outer layer extrusion depth rules (1-pixel layer offset for hair and clothing).
- **`T1_F04_03_bendable_vs_rigid_joint_rigging`**:
  - *Target*: `skills/*/references/style-catalog.md` (or character reference)
  - *Description*: Verifies clear distinction between Vanilla rigid box joints (Style M1) and bendable organic deformation rigs (Style M2).
  - *Assertion*: Explicitly codifies when to apply rigid block hinges vs smooth mesh elbow/knee bending.
- **`T1_F04_04_canonical_mob_rigging_standards`**:
  - *Target*: `skills/*/references/style-catalog.md` (or character reference)
  - *Description*: Verifies standard mob proportions for Creepers (4-leg pivot base, pixel mottled texture) and Cats (tuxedo coat, 4-leg crouch/pounce).
  - *Assertion*: Defines Creeper and Cat mob voxel dimensions and articulation rules.
- **`T1_F04_05_emissive_material_channels`**:
  - *Target*: `skills/*/references/style-catalog.md` (or character reference)
  - *Description*: Verifies emissive texture channel rules for glowing weapons, sci-fi conduit lines, and glowing eyes.
  - *Assertion*: Documents bloom/emissive shader parameters for high-tech redstone and cyber-voxel items.

#### Feature 5: Dual Aspect Ratio Pacing Rules
- **`T1_F05_01_vertical_9_16_clip_atomicity`**:
  - *Target*: `skills/*/references/storyboard-template.md`
  - *Description*: Verifies that 9:16 vertical short-form format enforces 10-second atomic clips ($N \times 10\text{s}$, typically 30s or 60s).
  - *Assertion*: Specifies 10-second clip length and 30s/60s standard Short durations.
- **`T1_F05_02_vertical_9_16_micro_beat_pacing`**:
  - *Target*: `skills/*/references/storyboard-template.md`
  - *Description*: Verifies that 9:16 vertical video mandates rapid visual refocus or action beat changes every 1.5–2.5 seconds.
  - *Assertion*: Documents visual event cadence of 1.5–2.5 seconds to maintain high viewer retention.
- **`T1_F05_03_vertical_9_16_safe_zone_spec`**:
  - *Target*: `skills/*/references/storyboard-template.md`
  - *Description*: Verifies safe-zone specifications for 9:16: top 15% clear, active stage 15%–75%, bottom 25% clear of essential focus.
  - *Assertion*: Documents top 15% header safe zone, active character zone 15%–75%, and bottom 25% platform UI safe zone.
- **`T1_F05_04_horizontal_16_9_cinematic_pacing`**:
  - *Target*: `skills/*/references/storyboard-template.md`
  - *Description*: Verifies that 16:9 widescreen format allows longer 3.0–5.0s visual cuts with wide panoramic pauses.
  - *Assertion*: Documents 3.0–5.0s pacing cuts and multi-shot cinematic structures for 60s, 90s, or 180s+ videos.
- **`T1_F05_05_horizontal_16_9_spatial_staging`**:
  - *Target*: `skills/*/references/storyboard-template.md`
  - *Description*: Verifies Rule of Thirds blocking, horizontal tracking dollies, and lower-third caption placement for 16:9.
  - *Assertion*: Documents Rule of Thirds framing, lateral camera movement, and lower-third (`y = 80–88%`) captions.

#### Feature 6: Storytelling Format Codification
- **`T1_F06_01_format_3d_narrative_shorts`**:
  - *Target*: `skills/*/references/cozy-storytelling.md`
  - *Description*: Verifies that 3D Narrative Shorts format is codified with domestic harmony setup, playful disruption, reaction, and heartwarming resolution.
  - *Assertion*: Documents beat progression (Setup -> Disruption -> Reaction -> Emotional Climax -> Resolution).
- **`T1_F06_02_format_high_energy_comedic_shorts`**:
  - *Target*: `skills/*/references/prehistoric-dark-comedy.md`
  - *Description*: Verifies that High-Energy Comedic Shorts format is codified around mob encounters and slapstick physics.
  - *Assertion*: Documents comedic structure featuring Minecraft mobs, escalating chaos, and slapstick failure.
- **`T1_F06_03_five_stage_heartbeat_engine`**:
  - *Target*: `skills/*/references/prehistoric-dark-comedy.md`
  - *Description*: Verifies the 5-Stage Heartbeat Engine: (1) Golden Hook `0–3s`, (2) Disrupting Assumptions `3–7s`, (3) Escalating Chaos `7–10s`, (4) Slapstick Climax, (5) Elevation / Debate Prompt.
  - *Assertion*: All 5 stages explicitly identified and defined with their timing and narrative functions.
- **`T1_F06_04_format_scifi_action_parables`**:
  - *Target*: `skills/*/references/historical-cartoon.md`
  - *Description*: Verifies that Sci-Fi / Action Parables format is codified with cyber-voxel city, tactical dilemma, hero lore, and high-tech redstone weaponry.
  - *Assertion*: Documents action narrative structure with high-tech redstone, custom skins, and tactical dilemmas.
- **`T1_F06_05_format_to_style_mapping`**:
  - *Target*: `skills/*/references/` format guides
  - *Description*: Verifies that each format guide clearly cross-references its primary visual style (Narrative -> M2, Comedy -> M1, Sci-Fi -> M3).
  - *Assertion*: Format guides cross-reference `Style M1`, `Style M2`, and `Style M3`.

#### Feature 7: Voice Continuity & Voxel SFX Guidelines
- **`T1_F07_01_voice_profile_schema`**:
  - *Target*: `skills/*/references/voice-continuity.md`
  - *Description*: Verifies that voice profiles include Speaker, Age, Gender, Accent, Timbre, Texture, Delivery Pace (WPM), and Mic Processing.
  - *Assertion*: Voice profile template specifies all mandatory attributes including WPM delivery rate.
- **`T1_F07_02_audio_only_narration_policy`**:
  - *Target*: `skills/*/references/voice-continuity.md`
  - *Description*: Verifies strict policy that dialogue and narration are delivered as audio voiceover only, with zero on-screen speech bubbles.
  - *Assertion*: Prohibits speech bubbles, comic dialogue callouts, and on-screen text bubbles.
- **`T1_F07_03_voiceover_word_cadence_calibration`**:
  - *Target*: `skills/*/references/voice-continuity.md`
  - *Description*: Verifies voiceover pacing rate calibrated to 18–25 words per 10-second clip (110–140 words per minute).
  - *Assertion*: Explicitly specifies 18–25 words per 10-second clip budget.
- **`T1_F07_04_native_minecraft_sfx_catalog`**:
  - *Target*: `skills/*/references/voice-continuity.md`
  - *Description*: Verifies catalog of authentic Minecraft sound effects (creeper fuse hiss, cat purr/mrrp, piston snap, explosion thump, bow draw).
  - *Assertion*: Lists canonical Minecraft SFX cues with contextual usage guidelines.
- **`T1_F07_05_bgm_continuity_across_clips`**:
  - *Target*: `skills/*/references/voice-continuity.md`
  - *Description*: Verifies background music continuity rules ensuring smooth musical progression across multi-clip shot boundaries.
  - *Assertion*: Documents BGM lock across clips to prevent jarring musical cuts or volume jumps.

#### Feature 8: Thumbnail & Publishing Kit
- **`T1_F08_01_vertical_thumbnail_dimensions_and_ratio`**:
  - *Target*: `skills/*/references/thumbnail-publishing-kit.md`
  - *Description*: Verifies 9:16 vertical thumbnail framing and resolution guidelines for YouTube Shorts and TikTok.
  - *Assertion*: Specifies 9:16 aspect ratio (e.g. 1080x1920) for vertical thumbnail covers.
- **`T1_F08_02_thumbnail_character_staging_rules`**:
  - *Target*: `skills/*/references/thumbnail-publishing-kit.md`
  - *Description*: Verifies character face positioning in upper-half active zone with dramatic expressive reaction (wide eyes, shock, smirk).
  - *Assertion*: Mandates character face in active central/upper-half zone with high emotional expressiveness.
- **`T1_F08_03_thumbnail_title_card_typography`**:
  - *Target*: `skills/*/references/thumbnail-publishing-kit.md`
  - *Description*: Verifies high-contrast typography specifications: bold rounded sans-serif, vivid fill, thick solid black stroke outline.
  - *Assertion*: Documents font styling with heavy black outline and high-contrast color fills.
- **`T1_F08_04_thumbnail_visual_hook_principles`**:
  - *Target*: `skills/*/references/thumbnail-publishing-kit.md`
  - *Description*: Verifies visual hook principles: high-contrast mob confrontation, glowing weapon, or unexpected domestic twist.
  - *Assertion*: Codifies thumbnail hook archetypes matching reference media (OTS mob standoff, glowing sci-fi hero, shocked face).
- **`T1_F08_05_publishing_metadata_and_tagging`**:
  - *Target*: `skills/*/references/thumbnail-publishing-kit.md`
  - *Description*: Verifies guidance for hook titles, description prompts, and relevant Minecraft hashtags (`#Minecraft`, `#MinecraftAnimation`, `#Shorts`).
  - *Assertion*: Documents metadata formatting rules for Shorts/TikTok publication.

#### Feature 9: Documentation & Localized READMEs
- **`T1_F09_01_primary_readme_minecraft_branding`**:
  - *Target*: `README.md`
  - *Description*: Verifies that primary `README.md` introduces Minecraft Video Director, outlines 3D visual styles, and provides quick start instructions.
  - *Assertion*: Title is "Minecraft Video Director"; documents M1/M2/M3 styles; outlines prompt generation workflow.
- **`T1_F09_02_english_readme_sync`**:
  - *Target*: `README.en.md`
  - *Description*: Verifies that `README.en.md` exists and mirrors `README.md` content and structure.
  - *Assertion*: File exists, size > 1KB, title contains "Minecraft Video Director".
- **`T1_F09_03_chinese_readme_localization`**:
  - *Target*: `README.zh-CN.md`
  - *Description*: Verifies that `README.zh-CN.md` provides complete Simplified Chinese documentation for Minecraft Video Director.
  - *Assertion*: File contains localized Minecraft terminology (我的世界视频导演, 经典方块, 表情动画, 赛博朋克).
- **`T1_F09_04_changelog_transformation_record`**:
  - *Target*: `CHANGELOG.zh-CN.md`
  - *Description*: Verifies that `CHANGELOG.zh-CN.md` logs the architectural transformation to Minecraft Video Director.
  - *Assertion*: Documents the release/overhaul to 3D Minecraft Video Director with detailed feature list.
- **`T1_F09_05_documentation_feature_cross_links`**:
  - *Target*: `README.md` and localized READMEs
  - *Description*: Verifies that documentation links to the visual style catalog, prompt contract, and sample storyboard.
  - *Assertion*: Links to `style-catalog.md`, `omni-flash-prompt-contract.md`, and `sample-storyboard.md` resolve to valid files.

#### Feature 10: Production Prompt Templates
- **`T1_F10_01_style_m1_production_template`**:
  - *Target*: `skills/*/references/prompt-templates.md`
  - *Description*: Verifies complete production prompt template for Style M1 (Classic Voxel Adventure) with all 5 tiers.
  - *Assertion*: Contains complete M1 prompt template with Environment, Character Rig, Camera, Action Beats, and Render tiers.
- **`T1_F10_02_style_m2_production_template`**:
  - *Target*: `skills/*/references/prompt-templates.md`
  - *Description*: Verifies complete production prompt template for Style M2 (Expressive Character Comedy) with bendable rigs and facial phonemes.
  - *Assertion*: Contains complete M2 prompt template with domestic interior, extruded hair, and comic shock action beats.
- **`T1_F10_03_style_m3_production_template`**:
  - *Target*: `skills/*/references/prompt-templates.md`
  - *Description*: Verifies complete production prompt template for Style M3 (Cyberpunk Action) with BatPunkGirl, glowing energy rifle, and Dutch hero shot.
  - *Assertion*: Contains complete M3 prompt template with cyber-voxel city, custom skin, and diagonal weapon blocking.
- **`T1_F10_04_examples_multi_shot_demonstrations`**:
  - *Target*: `skills/*/references/examples.md`
  - *Description*: Verifies that `examples.md` provides multi-shot prompt examples demonstrating spatial and character continuity.
  - *Assertion*: Contains at least 2 multi-shot sequence examples with clip-to-clip transitions.
- **`T1_F10_05_prompt_output_specification_block`**:
  - *Target*: `skills/*/references/prompt-templates.md`
  - *Description*: Verifies that all prompt templates include the Output Specification block (Duration: 10s, Aspect Ratio: 9:16 or 16:9, FPS: 24, Audio Track).
  - *Assertion*: Output specification block present in every template with duration, aspect ratio, and framerate.

#### Feature 11: End-to-End Sample Storyboard
- **`T1_F11_01_storyboard_header_contract`**:
  - *Target*: `skills/*/references/sample-storyboard.md`
  - *Description*: Verifies storyboard header contract specifies Title, Target Duration (30s), Aspect Ratio (9:16), Voice Profile, and Visual Style.
  - *Assertion*: Header section contains Title, Duration, Aspect Ratio, Voice Profile Lock, and Visual Palette.
- **`T1_F11_02_three_shot_duration_breakdown`**:
  - *Target*: `skills/*/references/sample-storyboard.md`
  - *Description*: Verifies exactly three consecutive 10-second shots spanning 30 seconds (`[00:00–00:10]`, `[00:10–00:20]`, `[00:20–00:30]`).
  - *Assertion*: Table contains Shot 01, Shot 02, and Shot 03 with exact 10-second non-overlapping timestamps.
- **`T1_F11_03_five_tier_visual_prompt_per_shot`**:
  - *Target*: `skills/*/references/sample-storyboard.md`
  - *Description*: Verifies each shot contains a complete visual prompt conforming to the 5-tier architecture.
  - *Assertion*: Every shot row contains Environment, Character Blocking, Camera Motion, and Render parameters.
- **`T1_F11_04_voiceover_script_per_shot`**:
  - *Target*: `skills/*/references/sample-storyboard.md`
  - *Description*: Verifies each shot specifies spoken dialogue/narration with word count between 18 and 22 words and designated delivery tone.
  - *Assertion*: Every shot contains audio-only dialogue line; word count falls within 15–25 words.
- **`T1_F11_05_kinetic_subtitle_spec_and_timing`**:
  - *Target*: `skills/*/references/sample-storyboard.md`
  - *Description*: Verifies kinetic subtitle specification with word-by-word timing, Lilita One / Montserrat font, white fill, black stroke, and upper-third position (`y ≈ 20%`).
  - *Assertion*: Subtitle column documents millisecond timestamps, upper-third position, and font outline styling.

---

### 4.4 Tier 2: Boundary & Corner Cases Test Suite Specification (55 Test Cases)

```
====================================================================================================
TIER 2: BOUNDARY, CORNER, AND NEGATIVE CASES (55 TEST CASES ACROSS 11 FEATURES)
====================================================================================================
```

#### Feature 1: Skill Identity & Routing Transformation
- **`T2_F01_01_zero_banned_stickman_keywords`**:
  - *Condition*: Scan `SKILL.md`, `openai.yaml`, and `package.json` against all terms in `BANNED_STICKMAN_TERMS`.
  - *Expected Failure*: Any occurrence of `stickman`, `stick-figure`, `hollow circular head`, `mitten-shaped palms`, etc., causes immediate test failure with file path and line number.
- **`T2_F01_02_banned_keywords_case_insensitivity`**:
  - *Condition*: Inject mixed-case strings (`StIckMan`, `STICK-FIGURE`, `hOLLow Head`) into test buffer.
  - *Expected Failure*: Regex scanner uses `re.IGNORECASE`; catches all case mutations without exception.
- **`T2_F01_03_openai_yaml_syntax_validity`**:
  - *Condition*: Parse `agents/openai.yaml` using strict YAML parser (`yaml.safe_load`).
  - *Expected Failure*: Syntax errors, unclosed strings, tab characters in indentation, or malformed YAML keys cause test failure.
- **`T2_F01_04_package_json_validity_and_dependencies`**:
  - *Condition*: Parse `package.json` using `json.loads`.
  - *Expected Failure*: Trailing commas, unescaped quotes, or invalid JSON syntax trigger parse error.
- **`T2_F01_05_dead_markdown_link_detection`**:
  - *Condition*: Extract all markdown links `[text](path)` from `SKILL.md` and verify file existence on disk.
  - *Expected Failure*: Any link targeting a deleted or renamed stickman reference file fails test assertion.

#### Feature 2: 3D Minecraft Visual Style Catalog
- **`T2_F02_01_rejection_of_photorealistic_human_meshes`**:
  - *Condition*: Feed prompt containing "photorealistic human skin, realistic pores, non-voxel anime face" into style validator.
  - *Expected Failure*: Validator flags violation of Minecraft voxel geometry; enforces negative constraint assertion.
- **`T2_F02_02_undefined_style_key_rejection`**:
  - *Condition*: Request generation using non-existent style key (e.g. `M4`, `Style 2A`, `Style 7`).
  - *Expected Failure*: Validator raises `KeyError` or returns schema error: `unsupported style key; allowed: ['M1', 'M2', 'M3']`.
- **`T2_F02_03_non_power_of_two_texel_rejection`**:
  - *Condition*: Define custom texture with non-standard texel density (e.g. 19x19 or 47x47 pixels).
  - *Expected Failure*: Texture validator flags non-power-of-two texel dimension; requires 16x16 or 32x32 standard.
- **`T2_F02_04_missing_lighting_tier_in_style`**:
  - *Condition*: Style specification omits lighting parameters (no mention of ambient occlusion, sunlight, or shadow model).
  - *Expected Failure*: Style completeness validator fails with `missing mandatory lighting parameters in style M[N]`.
- **`T2_F02_05_legacy_stickman_style_names_presence`**:
  - *Condition*: Scan `style-catalog.md` for legacy style names ("Classic Light/Dark", "Modern Studio Tech", "Amber Noir").
  - *Expected Failure*: Banned legacy style scanner detects leftover stickman style headers; fails with line number trace.

#### Feature 3: 5-Tier 3D Minecraft Prompt Architecture
- **`T2_F03_01_hexadecimal_color_code_rejection`**:
  - *Condition*: Prompt text contains literal hex color codes (e.g. `#00FFFF`, `#FF0000`, `#1A1A1A`).
  - *Expected Failure*: Hex pattern regex `#[0-9a-fA-F]{6}` matches; rejects prompt to prevent video generation texture corruption.
- **`T2_F03_02_rgb_color_syntax_rejection`**:
  - *Condition*: Prompt text contains `rgb(0, 255, 255)` or `rgba(255, 0, 0, 0.5)`.
  - *Expected Failure*: RGB pattern regex matches; flags technical color notation in creative prompt body.
- **`T2_F03_03_missing_single_tier_rejection`**:
  - *Condition*: Prompt template provides 4 of the 5 tiers, omitting `[ACTION BLOCKING]`.
  - *Expected Failure*: Tier checklist validator reports `FAILED: Missing mandatory tier [ACTION BLOCKING]`.
- **`T2_F03_04_incomplete_temporal_beat_partitioning`**:
  - *Condition*: Action blocking provides narrative text without `[0–3s]`, `[3–7s]`, or `[7–10s]` timestamps.
  - *Expected Failure*: Temporal beat parser fails; enforces presence of all three 10-second subdivisions.
- **`T2_F03_05_baked_in_text_subtitles_in_video_prompt`**:
  - *Condition*: Video visual prompt requests "displaying subtitles on screen: 'Hello World'".
  - *Expected Failure*: Negative constraint guard flags text rendering command in generative prompt; requires subtitles in post-production storyboard tier only.

#### Feature 4: Character Consistency & Rigging Rules
- **`T2_F04_01_mid_sequence_hair_color_mutation`**:
  - *Condition*: Character defined with split-blonde/pink hair in Shot 1, but prompt in Shot 2 describes brunette hair.
  - *Expected Failure*: Continuity consistency check flags character visual anchor mutation across shot boundaries.
- **`T2_F04_02_banned_stickman_limb_descriptors`**:
  - *Condition*: Character prompt includes `thin black exposed limbs`, `single-line arms`, or `mitten-shaped hands`.
  - *Expected Failure*: Anatomical DNA validator detects banned stickman limb keywords; rejects prompt.
- **`T2_F04_03_non_voxel_curved_mesh_rejection`**:
  - *Condition*: Character prompt specifies "curved anime hourglass torso with smooth non-blocky shoulders".
  - *Expected Failure*: Mesh validator rejects non-voxel humanoid geometry; requires block-based box torso.
- **`T2_F04_04_empty_held_item_or_roster_entry`**:
  - *Condition*: Character roster item specifies character name but leaves clothing and model type empty (`""`).
  - *Expected Failure*: JSON schema validator fails required field validation (`clothing_and_textures is empty`).
- **`T2_F04_05_missing_emissive_spec_for_scifi_weapon`**:
  - *Condition*: Style M3 prompt describes futuristic energy rifle but omits glow/emissive channel specification.
  - *Expected Failure*: Cyberpunk style validator flags missing emissive core definition on sci-fi weapon prop.

#### Feature 5: Dual Aspect Ratio Pacing Rules
- **`T2_F05_01_invalid_aspect_ratio_values`**:
  - *Condition*: Prompt output specification defines aspect ratio as `"4:3"`, `"1:1"`, or `"16:10"`.
  - *Expected Failure*: Schema enum validation fails; only `"9:16"` and `"16:9"` are accepted.
- **`T2_F05_02_non_quantized_video_duration`**:
  - *Condition*: Video duration set to 25s, 47s, or 63s (not divisible by 10 seconds).
  - *Expected Failure*: Duration quantizer rejects value; enforces $N \times 10\text{s}$ atomicity constraint.
- **`T2_F05_03_subtitle_collision_with_bottom_mobile_ui`**:
  - *Condition*: 9:16 vertical video places kinetic subtitle position at $y > 75\%$ (e.g. `y = 85%`).
  - *Expected Failure*: Safe zone validator flags collision with TikTok/Shorts caption, audio title, and like button overlay.
- **`T2_F05_04_static_pacing_without_visual_events`**:
  - *Condition*: 9:16 vertical action beat specifies character standing motionless for the entire 10 seconds.
  - *Expected Failure*: Pacing engine flags static clip; enforces visual change or camera motion every 1.5–2.5 seconds.
- **`T2_F05_05_missing_aspect_ratio_property`**:
  - *Condition*: Output specification block omits `aspect_ratio` key entirely.
  - *Expected Failure*: Schema validator reports missing required property `output_specification.aspect_ratio`.

#### Feature 6: Storytelling Format Codification
- **`T2_F06_01_missing_golden_hook_in_comedic_short`**:
  - *Condition*: High-energy comedic short begins with 5 seconds of calm walking before any conflict is introduced.
  - *Expected Failure*: Heartbeat engine validator fails; flags missing crisis/conflict within the initial `[0–3s]` window.
- **`T2_F06_02_missing_stage_5_debate_prompt`**:
  - *Condition*: Comedic short concludes after the explosion without asking a viewer engagement question.
  - *Expected Failure*: Format compliance check fails; requires Stage 5 call-to-action or debate prompt.
- **`T2_F06_03_zero_emotional_shift_in_narrative_short`**:
  - *Condition*: Narrative short script contains no emotional arc (character neutral in beat 1, neutral in beat 3, neutral in beat 5).
  - *Expected Failure*: Narrative arc validator flags missing emotional contrast / facial reaction shift.
- **`T2_F06_04_missing_tactical_stakes_in_action_parable`**:
  - *Condition*: Sci-fi parable script describes hero walking down an alley with no core dilemma, sentry threat, or stakes.
  - *Expected Failure*: Parable validator flags weak narrative tension; requires clear tactical or moral obstacle.
- **`T2_F06_05_legacy_narrative_terms_in_format_guides`**:
  - *Condition*: Scan `cozy-storytelling.md`, `prehistoric-dark-comedy.md`, and `historical-cartoon.md` for stickman references.
  - *Expected Failure*: Scanner flags references to caveman stick tribes, Beanie Zeke, or stick figures.

#### Feature 7: Voice Continuity & Voxel SFX Guidelines
- **`T2_F07_01_excessive_voiceover_word_count`**:
  - *Condition*: 10-second shot contains a voiceover narration script with 36 English words.
  - *Expected Failure*: Pacing validator calculates 216 WPM; rejects line as exceeding the 25-word maximum ceiling.
- **`T2_F07_02_insufficient_voiceover_word_count`**:
  - *Condition*: 10-second dialogue shot contains only 2 words ("Steve said.") without pause or atmospheric reason.
  - *Expected Failure*: Pacing validator warns/fails on insufficient dialogue coverage (<8 words) during dialogue beat.
- **`T2_F07_03_non_minecraft_sfx_rejection`**:
  - *Condition*: Sound effects column specifies "canned laugh track", "rubber duck squeak", or "car horn honk".
  - *Expected Failure*: SFX validator flags non-Minecraft sound cue; requires authentic Minecraft sound events.
- **`T2_F07_04_broken_bgm_continuity_between_shots`**:
  - *Condition*: Shot 1 specifies "orchestral heavy metal" and Shot 2 suddenly specifies "acoustic lullaby" with no narrative transition.
  - *Expected Failure*: Audio continuity checker flags jarring genre clash; requires seamless score continuation.
- **`T2_F07_05_speech_bubble_prompt_rejection`**:
  - *Condition*: Visual prompt or voiceover specifies "speech bubble popping over Steve's head saying 'Watch out!'".
  - *Expected Failure*: Audio policy validator rejects visual speech bubble; enforces audio-only VO with kinetic captions.

#### Feature 8: Thumbnail & Publishing Kit
- **`T2_F08_01_thumbnail_text_occlusion_in_bottom_quarter`**:
  - *Condition*: Thumbnail text overlay placed in bottom 25% of the 9:16 vertical canvas.
  - *Expected Failure*: Thumbnail layout validator flags occlusion by mobile video title and channel username.
- **`T2_F08_02_low_contrast_thumbnail_text`**:
  - *Condition*: Thumbnail text specified with white font on light clouds with 0px outline stroke.
  - *Expected Failure*: Legibility validator flags insufficient contrast ratio; enforces minimum 6px black stroke outline.
- **`T2_F08_03_stickman_graphics_in_thumbnail`**:
  - *Condition*: Thumbnail visual prompt specifies a stick figure pointing at a Minecraft block.
  - *Expected Failure*: Purity scanner detects stickman graphical instruction; rejects prompt.
- **`T2_F08_04_excessive_thumbnail_text_word_count`**:
  - *Condition*: Thumbnail title card specifies 12 words of text covering the character's face.
  - *Expected Failure*: Thumbnail kit validator flags text clutter (>5 words); requires concise punchy hook phrase.
- **`T2_F08_05_missing_character_focus_in_thumbnail`**:
  - *Condition*: Thumbnail prompt describes a generic empty forest landscape with no character or mob.
  - *Expected Failure*: Click-through optimization validator fails; mandates expressive character or mob focal point.

#### Feature 9: Documentation & Localized READMEs
- **`T2_F09_01_stickman_residue_in_english_readmes`**:
  - *Condition*: Scan `README.md` and `README.en.md` for `stickman`, `stick figure`, or `hollow head`.
  - *Expected Failure*: Scanner detects residual stickman mentions; reports exact line number and fails test.
- **`T2_F09_02_stickman_residue_in_chinese_readme`**:
  - *Condition*: Scan `README.zh-CN.md` for 火柴人 (stickman) or 简笔画 (stick figure).
  - *Expected Failure*: Localized scanner detects Chinese stickman terms; fails test with line reference.
- **`T2_F09_03_broken_relative_links_in_readmes`**:
  - *Condition*: Extract all relative markdown file links from `README.md` and `README.zh-CN.md`.
  - *Expected Failure*: Any relative path targeting a non-existent file triggers a link resolution failure.
- **`T2_F09_04_untranslated_placeholders_in_chinese_readme`**:
  - *Condition*: Scan `README.zh-CN.md` for English boilerplate placeholders (`TODO`, `Insert translation here`).
  - *Expected Failure*: Completeness scanner flags unlocalized placeholder strings.
- **`T2_F09_05_package_json_and_readme_version_drift`**:
  - *Condition*: Extract version string from `package.json` and compare with version header in `README.md`.
  - *Expected Failure*: Mismatched version numbers trigger synchronization failure.

#### Feature 10: Production Prompt Templates
- **`T2_F10_01_hex_code_inside_template_markdown_blocks`**:
  - *Condition*: Regex scan all markdown code blocks in `references/prompt-templates.md` for `#[0-9a-fA-F]{6}`.
  - *Expected Failure*: Detection of hex color codes inside sample prompts triggers immediate failure.
- **`T2_F10_02_missing_negative_constraints_block_in_template`**:
  - *Condition*: Production prompt template omits section 8 ("Negative Constraints").
  - *Expected Failure*: Template validator flags missing guardrails; requires explicit negative prompt exclusions.
- **`T2_F10_03_invalid_output_duration_in_template`**:
  - *Condition*: Output specification block in template specifies `Duration: 15 seconds`.
  - *Expected Failure*: Validator rejects duration; requires exactly `10 seconds` per generated clip.
- **`T2_F10_04_missing_camera_motion_vector_in_template`**:
  - *Condition*: Camera choreography tier specifies "Close-Up" but provides no camera path or movement vector.
  - *Expected Failure*: Choreography validator fails; mandates active camera trajectory (dolly, tilt, pan).
- **`T2_F10_05_stickman_terminology_in_examples`**:
  - *Condition*: Scan `references/examples.md` for stickman keywords or references.
  - *Expected Failure*: Zero-stickman scanner detects legacy example prompt; fails with line number.

#### Feature 11: End-to-End Sample Storyboard
- **`T2_F11_01_shot_count_mismatch_with_declared_duration`**:
  - *Condition*: Header declares `Duration: 30 seconds`, but table contains only 2 shots (20 seconds).
  - *Expected Failure*: Duration integrity check fails: `declared 30s requires exactly 3 shots, found 2`.
- **`T2_F11_02_non_chronological_subtitle_timestamps`**:
  - *Condition*: Shot 2 subtitle timestamp lists `[14.20–13.80]` (end time before start time).
  - *Expected Failure*: Subtitle timing parser flags inverted timestamp range; fails syntax assertion.
- **`T2_F11_03_missing_continuity_bridge_between_shots`**:
  - *Condition*: Storyboard omits spatial and motion continuity specifications between Shot 1 and Shot 2.
  - *Expected Failure*: Continuity validator flags missing bridge specification (`spatial anchor or motion vector missing`).
- **`T2_F11_04_thin_stroke_subtitle_outline_in_spec`**:
  - *Condition*: Subtitle styling specifies `1px black outline` on a white font.
  - *Expected Failure*: Mobile legibility validator fails; mandates minimum 6px outline stroke for short-form kinetic text.
- **`T2_F11_05_stickman_remnant_in_storyboard_text`**:
  - *Condition*: Storyboard narration or visual prompt refers to a stickman character.
  - *Expected Failure*: Zero-stickman scanner flags keyword in storyboard; causes test failure.

---

## 5. Verification Method

To independently verify the completeness, consistency, and feasibility of this specification:

1. **Test Count & Structural Integrity**:
   - Inspect Section 4.3: Exactly 55 Tier 1 test cases ($11 \text{ features} \times 5 \text{ tests}$) are defined with explicit target files, descriptions, and assertions.
   - Inspect Section 4.4: Exactly 55 Tier 2 test cases ($11 \text{ features} \times 5 \text{ tests}$) are defined with explicit input conditions and expected failure behaviors.
   - Total test cases documented: **110 test cases**.
2. **File & Path Verification**:
   - Verify that this handoff report exists and is readable at:  
     `d:\du_an\stickman-video-director\.agents\teamwork\explorer_e2e_1\handoff.md`
   - Verify that progress heartbeat is updated at:  
     `d:\du_an\stickman-video-director\.agents\teamwork\explorer_e2e_1\progress.md`
3. **Downstream Implementation Verification**:
   - The test implementer agent (`worker_e2e_1` / `worker_e2e_2`) can directly translate these 110 specifications into Python unit test functions and assertion blocks inside `tests/verify-minecraft-director.py`.
   - Running `python tests/verify-minecraft-director.py` will execute these checks programmatically.

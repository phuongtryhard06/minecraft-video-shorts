# Handoff Report — Milestone M3 Cross-Reference Consistency & Residue Exploration

**Agent**: `explorer_m3_3` (Milestone M3 Cross-Reference Consistency & Residue Explorer)  
**State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m3_3`  
**Milestone**: M3 (Prompt Templates & Sample Storyboard)  
**Target Deliverables**:
- `skills/directing-stickman-videos/references/prompt-templates.md`
- `skills/directing-stickman-videos/references/sample-storyboard.md`

---

## 1. Observation

### 1.1 Test Suite Status & Baseline Failure Analysis
Executing `python tests/verify-minecraft-director.py` across all four tiers yielded:
```text
+-------------------------------------+-------+-------+-------+------+------+---------+--------+
| Tier                                | Total |  Pass |  Fail |  Err | Skip |    Time | Status |
+-------------------------------------+-------+-------+-------+------+------+---------+--------+
| Tier 1: Feature Coverage            |    55 |    45 |    10 |    0 |    0 |   0.02s | FAIL   |
| Tier 2: Boundary & Corner Cases     |    56 |    51 |     5 |    0 |    0 |   0.08s | FAIL   |
| Tier 3: Cross-Feature Interactions  |    13 |     8 |     5 |    0 |    0 |   0.01s | FAIL   |
| Tier 4: Real-World Scenarios        |     7 |     2 |     5 |    0 |    0 |   0.25s | FAIL   |
+-------------------------------------+-------+-------+-------+------+------+---------+--------+
| TOTAL SUMMARY                       |   131 |   106 |    25 |    0 |    0 |   0.33s | FAIL   |
+-------------------------------------+-------+-------+-------+------+------+---------+--------+
```

Every single one of the 25 failing tests was categorized by exact location and failure signature:

1. **Missing Milestone M3 Deliverables (21 of 25 Failures)**:
   - **`prompt-templates.md` (8 failures)**:
     - `test_T1_F10_01_style_m1_production_template`: File not found at `skills/directing-stickman-videos/references/prompt-templates.md`.
     - `test_T1_F10_02_style_m2_production_template`: Missing "M2" / "Expressive".
     - `test_T1_F10_03_style_m3_production_template`: Missing "M3" / "Cyberpunk".
     - `test_T1_F10_05_prompt_output_specification_block`: Missing "duration", "aspect ratio", "fps", "output".
     - `test_T2_F10_02_missing_negative_constraints_block_in_template`: Missing negative constraints block.
     - `test_t3_08_character_extrusion_m3_prompt_templates`: Cross-feature extrusion check for M3 template.
     - `test_scenario_t4_02_production_prompt_templates_catalog_audit`: Production prompt templates multi-style audit.
     - `test_scenario_t4_06_end_to_end_logline_to_package_simulation`: Missing `[ENVIRONMENT` tier marker.
   - **`sample-storyboard.md` (11 failures)**:
     - `test_T1_F11_01_storyboard_header_contract`: File not found at `skills/directing-stickman-videos/references/sample-storyboard.md`.
     - `test_T1_F11_02_three_shot_duration_breakdown`: Expected >= 3 multi-shot rows.
     - `test_T1_F11_03_five_tier_visual_prompt_per_shot`: Visual prompt conforming to 5 tiers per shot.
     - `test_T1_F11_04_voiceover_script_per_shot`: Spoken dialogue script per shot.
     - `test_T1_F11_05_kinetic_subtitle_spec_and_timing`: Subtitle timing and safe-zone spec.
     - `test_T2_F11_03_missing_continuity_bridge_between_shots`: Missing "bridge" or "continuity" text.
     - `test_t3_05_916_shorts_sample_storyboard_kinetic_safe_zone`: Missing "9:16" aspect ratio.
     - `test_t3_06_sample_storyboard_continuity_bridges`: Continuity bridge validation.
     - `test_t3_10_voice_continuity_storyboard_word_budget`: 18–25 words per 10s shot budget check.
     - `test_t3_13_storyboard_thumbnail_keyframe_selection`: Climax frame selection handoff.
     - `test_scenario_t4_01_sample_storyboard_production_audit`: End-to-end production audit.
   - **Both Target Files Shared (2 failures)**:
     - `test_scenario_t4_05_reference_guides_schema_conformance`: Requires presence of all 13 reference guides including `prompt-templates.md` and `sample-storyboard.md`.

2. **Existing Legacy Residue Hazards in Non-M3 Files (4 of 25 Failures)**:
   - `test_T1_F06_04_format_scifi_action_parables`: `skills/directing-stickman-videos/references/historical-cartoon.md:13` contains banned term `'stick figures'`.
   - `test_T2_F06_04_missing_tactical_stakes_in_action_parable`: `skills/directing-stickman-videos/references/historical-cartoon.md:13` contains banned term `'stick figures'`.
   - `test_T2_F06_05_legacy_narrative_terms_in_format_guides`: `skills/directing-stickman-videos/references/prehistoric-dark-comedy.md:13` contains banned term `'stick figure'`.
   - `test_T2_F10_05_stickman_terminology_in_examples`: `skills/directing-stickman-videos/references/examples.md:5127` contains banned term `'stick figures'`.
   - `test_scenario_t4_03_total_codebase_zero_stickman_audit`: Reports 138 stickman matches across untransformed legacy directories (`assets/`, `package-lock.json`, `examples/b1/`, `amber-noir.md:13`, `autopilot.md`, etc.).

---

### 1.2 Cross-Reference & Anchor Analysis
Direct inspection of repository files revealed the following cross-reference relationships:

1. **`SKILL.md` (Root Director)**:
   - `SKILL.md` establishes a two-phase contract: Phase A (Storyboard Proposal) -> Phase B (Standalone Prompts).
   - Lines 13–22 define the official sibling reference paths:
     - `references/style-catalog.md#style-m1`
     - `references/prehistoric-dark-comedy.md`
     - `references/style-catalog.md#style-m2`
     - `references/cozy-storytelling.md`
     - `references/style-catalog.md#style-m3`
     - `references/historical-cartoon.md`
     - `references/omni-flash-prompt-contract.md`
     - `references/storyboard-template.md`
     - `references/voice-continuity.md`
     - `references/thumbnail-publishing-kit.md`
     - `references/mode-execution-boundaries.md`
   - Target files `prompt-templates.md` and `sample-storyboard.md` are the concrete production deliverables implementing the contracts in `omni-flash-prompt-contract.md` and `storyboard-template.md`.

2. **`README.md` (and `README.en.md`, `README.zh-CN.md`)**:
   - `README.md` lines 235–247 document the reference architecture table.
   - `test_T1_F09_05_documentation_feature_cross_links` passed cleanly, validating that existing relative links resolve.
   - Any links referencing `prompt-templates.md` or `sample-storyboard.md` in `README.md` or other reference guides must use exact relative paths: `references/prompt-templates.md` and `references/sample-storyboard.md` (or sibling `./prompt-templates.md` and `./sample-storyboard.md`).

3. **`thumbnail-publishing-kit.md`**:
   - Lines 26–30: Explicitly establishes delivery sequence: *Phase A Storyboard -> Phase B Production Prompts -> Thumbnail & Publishing Kit*.
   - Line 52: Links to `style-catalog.md`.
   - Line 131: Links to `omni-flash-prompt-contract.md`.
   - Section 6 / Item 1 & 2: Pulls the "Climax Payoff Frame" directly from the final third of the storyboard (Shot 3, timestamp `~26.5s`) for high-CTR thumbnail staging.

4. **Internal Anchors & Heading Format Across 10 Converted Files**:
   - All converted reference files use Standard Markdown `#` for H1 Title, `## N. Section Title` for H2, and `### N.M Sub-section Title` for H3.
   - Where deep links are referenced (e.g. `style-catalog.md#style-m1`), explicit HTML anchors (`<a id="style-m1"></a>`) or GFM slug anchors are used.
   - Sibling references within the `references/` directory use direct filenames (e.g., `omni-flash-prompt-contract.md`, `voice-continuity.md`, `storyboard-template.md`) or parent paths when referenced from root (`references/filename.md`).

---

### 1.3 Critical Residue Hazards Identified

#### Hazard A: The "Negative Prohibition" Residue Trap (HIGH SEVERITY)
In `historical-cartoon.md:13`, `prehistoric-dark-comedy.md:13`, and `amber-noir.md:13`, the previous authors wrote:
- `historical-cartoon.md:13`: `Strictly purge all references to Roman legionaries, ancient historical packs, 2D cel-shaded stick figures, mitten hands...` -> **TRIPPED TEST: matches banned regex `stick figures`**.
- `prehistoric-dark-comedy.md:13`: `Strictly forbid 2D hand-drawn line art, circular stick figure heads...` -> **TRIPPED TEST: matches banned regex `stick figure`**.
- `amber-noir.md:13`: `Strictly purge all references to Google Flow, Veo 3.1 Fast, Renoise MCP, Gemini Puck, 2D black stick silhouettes, or Amber Noir illustration art...` -> **TRIPPED TEST: matches banned regex `Amber Noir` and `stick`**.

**Mechanism of Failure**: The programmatic scanner (`assertFileCleanOfStickman`) runs case-insensitive regex checks (`re.search(pat, content, re.IGNORECASE)`) across the file content. It does **NOT** distinguish between positive mentions and negative prohibitions!
**Resolution Rule**: Never write the words `stickman`, `stick figure`, `stick figures`, `stickmen`, `stick limbs`, `amber noir`, or `hollow circle` even inside negative constraint blocks. Use voxel-safe negative descriptors:
`Strictly no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe characters, no wireframe limbs, no hollow circle heads, no hairline extremities, no non-voxel circular geometry, no flat unshaded sketch drawings, no monochrome line art, no flat unshaded backgrounds...`

#### Hazard B: Dialogue Bubble & Text Box Banning
- Any prompt asking the video diffusion model to render visual words, comic bubbles, or text balloons causes immediate test failure and visual distortion.
- Prompts must include verbatim:
  `Audio voiceover only, strictly no speech bubbles, no dialogue boxes.`
- The negative constraints block must include:
  `no visible words, no on-screen text, no baked-in subtitles, no captions, no speech bubbles, no comic dialog balloons`

#### Hazard C: Hexadecimal & RGB Color Code Rejection
- `PromptContractValidator` in `tests/verify-minecraft-director.py` runs `HEX_COLOR_REGEX` (`#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{4}|[0-9a-fA-F]{3})\b`) and `RGB_COLOR_REGEX` (`\brgba?\s*\([^)]*\)`).
- Hex colors and RGB codes are strictly forbidden in prompt bodies.
- Markdown anchor links (`[text](#anchor)`) are protected by lookbehinds `(?<!\]\()(?<!href=[\x22\x27])`, but prompt bodies must use natural descriptive color terms only (e.g. *vibrant cyan, deep indigo denim, honey gold, weathered red brick, lime green, obsidian charcoal*).
- In `sample-storyboard.md`, the Kinetic Subtitle column specification may document CSS `#FFFFFF` and `#000000` because that column is parsed as post-production typography styling, but prompt bodies in Tier 5 must have ZERO hex codes.

#### Hazard D: CommonMark §4.5 Code Fence Nesting
- Section 7 in `thumbnail-publishing-kit.md` previously broke because an outer 3-backtick fence (` ```markdown `) swallowed an inner 3-backtick fence (` ```text `), causing Section 8 to be hidden inside an unclosed code block.
- In `prompt-templates.md` and `sample-storyboard.md`, whenever wrapping example code or prompt blocks inside markdown, always use 4 backticks (` ````text ` or ` ````markdown `) if the block itself contains backticks, and ensure `in_code=False` at EOF.

---

### 1.4 Detailed Schema Specifications for Milestone M3 Deliverables

#### 1.4.1 Production Prompt Templates Specification (`prompt-templates.md`)
Per `PROJECT.md` (Feature 10) and `omni-flash-prompt-contract.md`, `prompt-templates.md` must provide complete, production-ready templates for all three styles:

1. **Header & TOC**: Clear CommonMark navigation anchors.
2. **Output Specification Block** in every template:
   - `Duration: 10 seconds` (or `10s`)
   - `Aspect Ratio: 9:16` (Shorts default) or `16:9` (Cinematic)
   - `Target Resolution & FPS: 1080p at 24 FPS`
   - `Audio Synchronization: Synchronized audio voiceover track`
3. **5 Mandatory Tiers**:
   - `[ENVIRONMENT & BIOME]`: Biome name, 1-meter voxel materials, lighting/particles.
   - `[CHARACTER RIG & VISUAL ANCHOR]`: Character names, proportions (8×8×8 head, 8×12×4 torso, 4×12×4 limbs), 3D extruded secondary geometry (0.5–1.0 voxels for hair, hoodie rims, waist wraps), articulation model (rigid vanilla vs smooth bendable joints), emissive channels.
   - `[CAMERA CHOREOGRAPHY]`: Explicit selection of one of the 5 mandatory shots:
     - Dutch Hero Shot (low-angle 24mm wide angle, 25°–35° upward tilt, 5°–10° Dutch roll)
     - Over-The-Shoulder (OTS) Standoff (35mm lens, eye+0.5m, looking down 15°–25°)
     - Expressive Comedy Medium (50mm portrait lens, eye-level waist-up framing)
     - Rapid Punch-In Impact Zoom (4-frame instant crash zoom to 85mm/105mm extreme close-up)
     - Isometric Tactical Bird's-Eye (85mm telephoto, 45° elevated overview)
     - **Active Motion Vector**: Dolly push, lateral tracking, tilt, or crane trajectory.
   - `[ACTION BLOCKING]`: Exactly three chronological beats:
     - `[0–3s]`: Premise / spatial setup / inherited pose.
     - `[3–7s]`: Core dynamic movement / tool swing / chase / confrontation.
     - `[7–10s]`: Climax payoff / shock reaction / transition freeze.
   - `[RENDER & LIGHTING]`: Ray-traced ambient occlusion, directional lighting, rim highlights, volumetric god rays, descriptive color language only.
4. **Audio & Voiceover Integration**:
   - `Audio voiceover only, strictly no speech bubbles, no dialogue boxes.`
   - Spoken dialogue line: 18–25 words per 10s shot.
   - Voice profile lock from `voice-continuity.md`.
   - Native Minecraft SFX and continuous BGM.
5. **Anti-Artifact Negative Constraints Block**:
   - Full standardized negative block appended to every template.
6. **Required Templates**:
   - Template 1: **Style M1 (Classic Voxel Adventure)** — Steve, Creeper mob encounter, Overworld Plains, OTS Standoff / Dutch Hero.
   - Template 2: **Style M2 (Expressive Character Comedy)** — Smooth bendable limbs, 3D extruded hair geometry, articulated eyebrows & mouth phonemes (`CRINGE`/`AA`), domestic interior, Tuxedo Cat companion, Expressive Medium & Rapid Punch-In zoom.
   - Template 3: **Style M3 (Cyberpunk Action Parable)** — BatPunkGirl (Jennifer), split-dye hair, 3D extruded jacket and tied waist flannel, glowing emissive cyan irises, custom 3D voxel energy rifle, urban brick alleyway, Dramatic Low-Angle Dutch Hero Shot.
7. **Multi-Shot Continuity & Stitching Section**:
   - Details spatial coordinate lock, held item persistence, and audio crossfades across shots.

---

#### 1.4.2 End-to-End Sample Storyboard Specification (`sample-storyboard.md`)
Per `PROJECT.md` (Feature 11), `TEST_INFRA.md` (Section 4.1), and `storyboard-template.md`:

1. **Header Metadata Attributes**:
   Must contain explicit declarations matching parser keys:
   - `Title: The Overworld Ambush / 主世界伏击`
   - `Duration: 30s` (or `30 seconds`)
   - `Aspect Ratio: 9:16` (Vertical Mobile Shorts / TikTok)
   - `Visual Style: Style M1 (Classic Voxel Adventure)` (or M2 / M3)
   - `Voice Profile: The Veteran Adventurer (24yo Male, clear warm mid-register, energetic delivery at ~135 WPM, dry studio microphone)`
   - `Core Premise & Hook: Steve celebrates mining raw gold outside his cottage, unaware that a Creeper has silently flanked him.`
   - `BGM Score: Nostalgic C418 acoustic piano melody transitioning into tense dramatic strings.`

2. **5-Stage Heartbeat Narrative Architecture**:
   - Shot 01 (00:00–00:10): Stage 1 (Golden Hook) & Stage 2 (Disrupting Assumptions).
   - Shot 02 (00:10–00:20): Stage 3 (Escalating Chaos / Conflict).
   - Shot 03 (00:20–00:30): Stage 4 (Slapstick Climax) & Stage 5 (Elevation & Interactive Discussion).

3. **Mandatory 8-Column Markdown Table**:
   The table headers must match `REQUIRED_STORYBOARD_COLUMNS`:
   ```markdown
   | Shot ID | Narrative Stage | Voxel Scene | Character Blocking | Camera Motion | English Voiceover | Kinetic Subtitle | Synchronized SFX & BGM |
   ```

4. **Shot Breakdown & Strict Duration Math**:
   - Exactly 3 shot rows:
     - `Shot 01 (00:00–00:10)` — Duration 10.0s
     - `Shot 02 (00:10–00:20)` — Duration 10.0s
     - `Shot 03 (00:20–00:30)` — Duration 10.0s
   - Total shot duration = 10 + 10 + 10 = 30.0s (strictly matches declared `Duration: 30s`).

5. **Bracketed Kinetic Subtitle Timestamps**:
   Timestamps in the Kinetic Subtitle column must be chronological, non-inverted, and contiguous:
   - Shot 01: `[00.00-10.00]`
   - Shot 02: `[10.00-20.00]`
   - Shot 03: `[20.00-30.00]`

6. **Kinetic Subtitle Safe-Zone & Typography Specifications**:
   - Safe-zone: strictly upper-third (`y = 18–30%`, e.g. `y=22%`), directly above character heads.
   - Strictly NO bottom UI placement: reject `y > 75%` or `lower-third`.
   - Typography: `Lilita One` or `Montserrat Black`, fill `#FFFFFF`, 10px solid black stroke outline (`#000000`), syllable scale-bounce pop-in (`0.85 -> 1.15 -> 1.0`).

7. **Voiceover Dialogue & Word Count Limits**:
   - Spoken dialogue strictly 18 to 25 words per 10-second shot (~120–150 WPM):
     - Shot 01: 20 words (e.g., *"Rule number one of the Overworld: never celebrate your mining haul until the porch door is shut behind you!"*)
     - Shot 02: 21 words (e.g., *"One backward glance, one terrifying hiss, and suddenly your cozy homestead turns into an explosive battleground you never prepared for!"*)
     - Shot 03: 22 words (e.g., *"An MLG water bucket saves the day, but that explosion took half the roof! Would you have survived that clutch?"*)

8. **Shot-to-Shot Continuity Bridges Section**:
   - Must contain an explicit section titled `## Continuity Bridges` (matching test search for "bridge" or "continuity").
   - Documents Shot 1 -> Shot 2 and Shot 2 -> Shot 3:
     - Spatial Anchor: Exact block coordinates and facing direction handoff.
     - Motion Vector: Momentum and velocity continuity.
     - Audio Vector: Crossfade and sound event decay.

9. **Publishing Keyframe Handoff**:
   - Explicitly designates Shot 03 at timestamp `[26.5s]` (the peak water bucket splash and Creeper detonation flash) as the keyframe anchor for `thumbnail-publishing-kit.md`.

---

## 2. Logic Chain

1. **Test Failure Attribution**:
   - Observation 1.1 establishes that 21 of the 25 current test failures in `tests/verify-minecraft-director.py` are caused directly by the absence of `prompt-templates.md` and `sample-storyboard.md`.
   - The remaining 4 failures are caused by legacy residue tokens in `historical-cartoon.md:13`, `prehistoric-dark-comedy.md:13`, `examples.md:5127`, and legacy asset directories scanned by `SCENARIO-T4-03`.
   - Delivering `prompt-templates.md` and `sample-storyboard.md` conforming to the specifications in Section 1.4 will immediately resolve 21 test failures across Tier 1 (9 tests), Tier 2 (2 tests), Tier 3 (5 tests), and Tier 4 (5 tests).

2. **Residue Prevention Logic**:
   - Observation 1.3 reveals that `historical-cartoon.md` and `prehistoric-dark-comedy.md` failed because their authors attempted to write negative prohibitions using banned words (e.g. `2D cel-shaded stick figures`).
   - The test scanner uses case-insensitive substring matching without semantic parsing.
   - Therefore, the Worker must **never** include the substring `stick` in any form (`stickman`, `stick figure`, `stick figures`, `stickmen`, `stick limbs`), nor `amber noir`, in `prompt-templates.md` or `sample-storyboard.md`.

3. **Dialogue Bubble Logic**:
   - Observation 1.3 confirms that diffusion models generate gibberish if asked for on-screen dialogue.
   - Video generation prompts must strictly mandate audio-only voiceover with `Audio voiceover only, strictly no speech bubbles, no dialogue boxes.`
   - Visual text and captions are handled exclusively via the post-production kinetic subtitle specification.

4. **Storyboard Schema Alignment**:
   - Observation 1.4.2 shows that `StoryboardValidator` parses the table using `REQUIRED_STORYBOARD_COLUMNS`.
   - Using the exact 8 canonical column names (`Shot ID`, `Narrative Stage`, `Voxel Scene`, `Character Blocking`, `Camera Motion`, `English Voiceover`, `Kinetic Subtitle`, `Synchronized SFX & BGM`) guarantees 100% regex match without ambiguity.
   - Enforcing 10s shot increments, contiguous bracketed timestamps (`[00.00-10.00]`), and 18–25 words per shot satisfies all duration math and word budget validators.

---

## 3. Caveats

1. **Milestone Boundary**:
   - This exploration focuses strictly on Milestone M3 deliverables: `prompt-templates.md` and `sample-storyboard.md`.
   - The 4 residue test failures in `historical-cartoon.md`, `prehistoric-dark-comedy.md`, `examples.md`, and unowned legacy directories (`assets/`, `package-lock.json`) are documented for orchestrator awareness. Remediating them may either be tasked to M3 worker as quick cleanups or scheduled for Milestone M4 (Final E2E Verification & Forensic Audit).
2. **Read-Only Invariant**:
   - In accordance with the system prompt and mission constraints, `explorer_m3_3` has executed read-only inspection and has not modified any source code or reference files.
3. **No Direct Test Code Inspection**:
   - Requirements and validator behaviors were derived strictly from `ORIGINAL_REQUEST.md`, `SCOPE.md`, `PROJECT.md`, `TEST_INFRA.md`, previous milestone reports (`auditor_m2_it2`, `worker_e2e_2`, `explorer_e2e_r2_2`), and live CLI test runner output, upholding the opaque-box development principle.

---

## 4. Conclusion

1. **Feasibility**: Milestone M3 is completely specified, unblocked, and ready for worker implementation.
2. **Contract Certainty**:
   - The 5-tier architecture, 3-beat partitioning (`[0–3s]`, `[3–7s]`, `[7–10s]`), zero-hex rule, and negative constraints for `prompt-templates.md` are 100% codified.
   - The 8-column table, 30s / 3-shot structure, bracketed timestamps, upper-third safe-zone (`y=18–30%`), 18–25 word voiceover budget, and continuity bridge requirements for `sample-storyboard.md` are 100% codified.
3. **Residue Immunity**: The Worker must strictly avoid using the word `stick` in any form, even in negative prohibitions.

---

## 5. Verification Method

To independently verify the observations, cross-references, and test baseline:

1. **Verify Baseline Test Failures**:
   ```powershell
   python tests/verify-minecraft-director.py
   ```
   *Expected: Total 131 tests, 106 passing, 25 failing. All 21 M3-related failures match Section 1.1.*

2. **Verify Tier 1 M3 Failures**:
   ```powershell
   python tests/verify-minecraft-director.py --tier 1
   ```
   *Expected: 45 passed, 10 failed (9 M3 tests + 1 residue test).*

3. **Verify Tier 2 M3 Failures**:
   ```powershell
   python tests/verify-minecraft-director.py --tier 2
   ```
   *Expected: 51 passed, 5 failed (2 M3 tests + 3 residue tests).*

4. **Verify Tier 3 M3 Failures**:
   ```powershell
   python tests/verify-minecraft-director.py --tier 3
   ```
   *Expected: 8 passed, 5 failed (all 5 M3 tests).*

5. **Verify Tier 4 M3 Failures**:
   ```powershell
   python tests/verify-minecraft-director.py --tier 4
   ```
   *Expected: 2 passed, 5 failed (4 M3 tests + 1 codebase residue test).*

6. **Verify Residue Match in `historical-cartoon.md`**:
   ```powershell
   Select-String -Path "skills\directing-stickman-videos\references\historical-cartoon.md" -Pattern "stick figures"
   ```
   *Expected: Match on line 13.*

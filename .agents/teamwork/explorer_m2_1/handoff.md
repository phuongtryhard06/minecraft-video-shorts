# Investigation & Complete Specification Handoff Report: 3D Minecraft Thumbnail & Publishing Kit (M2)

**Agent**: `explorer_m2_1` (Teamwork Explorer)  
**Parent / Caller**: `cb9cd7b2-a182-4e5c-9980-d11958bcbb83`  
**Milestone**: M2 — Documentation & Publishing Completion  
**Assigned Target File**: `skills/directing-stickman-videos/references/thumbnail-publishing-kit.md`  
**State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m2_1`  
**Date**: 2026-11-12T00:03:00Z  

---

## 1. Observation

Direct textual, architectural, and structural observations extracted from investigating `skills/directing-stickman-videos/references/thumbnail-publishing-kit.md` (32 lines total) against the authoritative project mandate (`ORIGINAL_REQUEST.md`, `SCOPE.md`, `SKILL.md`, `style-catalog.md`, `omni-flash-prompt-contract.md`, `mode-execution-boundaries.md`, `getting-started.md`):

### 1.1 Legacy Stickman Residue in Current File
- **Direct Stickman Mention (Line 16)**:
  > Verbatim: `"Preserve the actual character drawing grammar, costume and period/scene design. Match lettering to the selected visual language, not one generic font or stick figure across all styles."`
  - Explicitly references `"stick figure"`, directly violating the zero-stickman requirement of the Minecraft conversion.

### 1.2 Deprecated Dual-Mode Architecture Residue
- **Legacy Mode Terminology (Lines 3, 7, 14)**:
  > Line 3 verbatim: `"One optional finishing step shared by A · Director and B · Autopilot, not a third mode or installation."`  
  > Line 7 verbatim: `"Do not equate script/proposal approval, A prompt handoff, B sample approval or a successful render with final-video approval."`  
  > Line 14 verbatim: `"Use the existing brief, script, audience, topic/conflict, selected A/B style, palette, character anchors and approved images."`
  - This directly contradicts `skills/directing-stickman-videos/references/mode-execution-boundaries.md` (Section 1, Line 21):
    > Verbatim: `"Purged Legacy Pipelines: All references to legacy dual-mode execution (A · Director vs B · Autopilot), procedural stickman animation scripts, local voice synthesis IDs (e.g. ElevenLabs Brian), and third-party Renoise plugins are permanently abolished."`
  - The current skill operates purely on a two-phase contract: **Phase A (Director's Storyboard Proposal)** and **Phase B (Standalone 5-Tier Production Prompts)**.

### 1.3 Aspect Ratio and Format Deficiencies
- **Single Landscape 16:9 Bias (Line 20)**:
  > Line 20 verbatim: `"Thumbnail image: unless the user requests a different target, generate one landscape 16:9 PNG/JPEG, targeting 1280×720 or a supported 16:9 size."`
  - Totally ignores vertical `9:16` (1080×1920) cover frames, which is the default format for short-form video (YouTube Shorts, TikTok, Instagram Reels) codified in `SKILL.md` (Line 29) and `storyboard-template.md`.
  - Lacks platform UI safe-zone rules for mobile video feeds (YouTube Shorts right-hand engagement icons, bottom title/handle overlays; TikTok bottom/right UI overlays).

### 1.4 Complete Absence of 3D Minecraft Directorial Specifications
- **No 3D Minecraft Visual Composition Rules**:
  - The file lacks any mention of voxel blocks, 1-meter grid discipline, blocky character rigs, Steve, Creeper, custom skins (JJ, BatPunkGirl), emissive blooms, high-contrast lighting, Complementary Shaders aesthetic, or facial expression visemes.
- **No Minecraft Title Generation Formulas**:
  - Line 21 merely states: `"Five title variants: offer five distinct, accurate titles covering search intent, curiosity and broad appeal."`
  - It provides zero Minecraft-specific formulas (e.g. The Impossible Clutch, The Fatal Mistake, The Forbidden Craft/Trap, The Mob Lore Paradox, The Secret Redstone Mechanism).
- **Incomplete Publishing Metadata Standards**:
  - Mentions `"Description and SEO"`, `"Pinned comment"`, and `"Pre-publish checklist"`, but lacks Minecraft hashtag banks (`#Minecraft #MinecraftShorts #MinecraftAnimation`), character/biome keyword indexing, and exact markdown artifact schema.

---

## 2. Logic Chain

The step-by-step reasoning from our direct observations to the target specification:

1. **Premise 1 (Authoritative Mandate)**:
   Per `ORIGINAL_REQUEST.md` (R1 & R2) and `SCOPE.md`, the entire project must be converted to a dedicated 3D Minecraft Video Director. All occurrences of stickman themes, stick figures, and legacy mode artifacts (`A · Director`, `B · Autopilot`) must be permanently purged.
2. **Premise 2 (Directorial Consistency across Skill Files)**:
   In `getting-started.md` (Line 145), users are instructed:
   > `"Following Phase B prompt delivery, consult references/thumbnail-publishing-kit.md to produce high-CTR thumbnail composition prompts, mobile safe-zone checks, Lilita One typographic overlays, and 5 SEO title variants."`
   Therefore, `thumbnail-publishing-kit.md` must provide the exact operational guidance for thumbnail composition prompts, mobile safe zones, typography, and 5 title variants.
3. **Premise 3 (Visual Style Alignment)**:
   In `style-catalog.md` and `SKILL.md`, the director routes across three distinct visual styles:
   - **Style M1 · Classic Voxel Adventure** (Steve, Creeper, Taiga/Plains, rustic cabin, high-key sun).
   - **Style M2 · Expressive Character Comedy** (JJ / animated boy, tux cat, 3D extruded hair, articulated eyebrows, shock mouth viseme, warm domestic interior).
   - **Style M3 · Cyberpunk Action Parable** (BatPunkGirl, split-dye hair, glowing cyan irises, energy sniper rifle, urban red brick alley, Dutch Hero tilt).
   Therefore, thumbnail visual prompts must directly mirror these 3 visual styles and their distinct lighting/camera languages.
4. **Premise 4 (Dual Aspect Ratio Support & Platform Safe Zones)**:
   Because Minecraft short-form content dominates YouTube Shorts and TikTok, thumbnails must support **9:16 vertical cover frames (1080×1920)** as first-class citizens alongside **16:9 landscape thumbnails (1280×720 / 1920×1080)** for widescreen YouTube videos. Each aspect ratio imposes distinct platform safe zones (e.g., avoiding the bottom-right timestamp on 16:9 YouTube, and avoiding the bottom 25% and right 20% on 9:16 Shorts/TikTok).
5. **Premise 5 (High-CTR Title Engineering)**:
   YouTube Shorts and TikTok algorithms prioritize immediate curiosity gaps, high stakes, and cliffhangers. Titles must follow 5 proven Minecraft formula templates with character length constraints (40–60 characters) to avoid mobile truncation.
6. **Premise 6 (Structured 5-Item Deliverables & Publishing Artifact)**:
   The kit must deliver a complete 5-item package: (1) 3D Thumbnail Prompt, (2) 5 Title Variants, (3) Description & SEO Hashtags, (4) Pinned Comment Discussion Hook, and (5) Pre-Publish Mobile Quality Checklist. It must also provide a standardized schema for `publishing/metadata.md`.

---

## 3. Caveats

1. **Strict Test Isolation**: Per user instruction, `tests/` directory was NOT read or inspected. All requirements and designs were derived purely from project documentation, reference guides, and skill specifications.
2. **Assistant-and-Tools Boundary**: The director skill generates structured thumbnail generation prompts and metadata; it does NOT execute unauthorized paid image API calls or automatically upload content to social platforms.
3. **Typography Overlay Rendering**: Typographic overlay text (`Lilita One` / `Montserrat Black`) is designed to be added either via graphic design software (Photoshop, Canva, Figma) or integrated diffusion typography models (Ideogram v2, Flux.1 Schnell).

---

## 4. Conclusion & Complete Specification Blueprint

We have designed the complete, production-ready specification for converting `thumbnail-publishing-kit.md` into the **3D Minecraft Thumbnail & Publishing Kit**. The worker agent should replace the existing file with the exact specification blueprint below.

### 4.1 Target Replacement Blueprint for `skills/directing-stickman-videos/references/thumbnail-publishing-kit.md`

```markdown
# 3D Minecraft Thumbnail & Publishing Kit

This finishing reference guides the production of high-CTR 3D Minecraft cover thumbnails, viral title formulas, SEO metadata packages, and publishing checklists. It operates seamlessly following Phase B prompt delivery or upon explicit user request.

Deliver all deliverables in the user's chosen publishing language (default: English; with optional bilingual explanations in the conversation language).

---

## 1. Directorial Scope & Execution Boundaries

1. **When to Offer**:
   - Following the delivery of Phase B production prompts, proactively offer the 3D Minecraft Thumbnail & Publishing Pack.
   - If the user explicitly requests thumbnail design or title generation earlier (e.g. during Phase A), provide draft deliverables based on the approved storyboard script.
   - If the user declines or defers, acknowledge and stop; do not re-prompt repeatedly.
2. **Directorial Boundaries**:
   - The director generates production-ready image generation prompts for diffusion models (Midjourney v6, DALL-E 3, SDXL, Ideogram v2, Flux.1) and complete text metadata packages.
   - It does not execute unauthorized paid API calls or perform automated account uploads.
   - All legacy dual-mode execution (`A · Director` vs `B · Autopilot`) and stickman animation residue are permanently abolished.

---

## 2. Dual Aspect Ratio Specifications & Mobile Safe Zones

Thumbnails must be tailored strictly to the video's distribution format:

| Parameter | Vertical 9:16 (Shorts / TikTok / Reels) | Horizontal 16:9 (Cinematic YouTube / Landscape) |
|---|---|---|
| **Target Resolution** | `1080×1920` (or `720×1280`) | `1280×720` (or `1920×1080`) |
| **Primary Platform** | YouTube Shorts, TikTok, Instagram Reels | Standard YouTube, Widescreen Web |
| **Focal Action Center** | Middle 60% vertical window (`y = 20%–75%`, `x = 10%–80%`) | Rule-of-Thirds intersection (Left or Right third) |
| **Critical Dead Zones (Do NOT place text or faces)** | • Top 15% (`y = 0%–15%`): Platform header & search<br>• Bottom 25% (`y = 75%–100%`): Title, creator handle, audio marquee<br>• Right Margin (`x = 80%–100%`): Like, comment, share, remix icons | • Bottom-Right Corner (`x = 85%–100%`, `y = 80%–100%`): Timestamp badge (`0:30`, `1:00`)<br>• Top/Bottom edges (`5%` margin) |
| **Typographic Overlay Zone** | Upper-Middle Third (`y = 18%–32%`), centered or left-aligned above character eye level | Upper-Left or Upper-Center Third (`x = 10%–60%`, `y = 12%–35%`) |

---

## 3. 3D Minecraft Visual Composition & Lighting Rules

Every thumbnail image prompt must follow the voxel aesthetic standards codified in `references/style-catalog.md`:

### 3.1 Core Composition Principles
1. **Rule of High-Contrast Tension**: Place opposing forces on complementary focal axes (e.g., Steve bracing on the left third looking diagonally toward an encroaching Creeper or ticking TNT block on the right).
2. **Exaggerated 3D Facial Rigging**:
   - Tilt 3D extruded rectangular eyebrows into sharp angles (shock, terror, mischief, intense focus).
   - Recess the 3D mouth cavity into an extreme viseme (`AA` wide rectangular drop for panic; `CRINGE` wavy jaw for comedic failure; confident smirk for victory).
   - Large expressive pupils tracking directly toward the viewer or the imminent threat.
3. **Depth Separation & Silhouette Lighting**:
   - High-contrast rim lighting outlining character voxel edges (cool cyan or warm golden rim).
   - Ray-traced ambient occlusion grounding voxel feet into block terrain.
   - Shallow depth of field (DoF): crisp foreground character, softly blurred voxel background architecture.
4. **Voxel Grid & Texture Fidelity**:
   - Strict 1-meter cubic grid architecture (oak logs, cobblestone, red brick).
   - Nearest-neighbor crisp pixel textures (16×16 or 32×32); strictly zero muddy blur, smooth organic curves, or non-voxel spheres.

### 3.2 Style-Specific Thumbnail Blueprints

- **Style M1 · Classic Voxel Adventure (Survival Standoff)**:
  - *Subject*: Steve (cyan tunic, denim trousers) facing down a Creeper or mob ambush.
  - *Camera*: Low-angle OTS Standoff or Dutch tilt looking upward from ground level.
  - *Lighting*: High-key sunset or midnight torchlight with volumetric amber glow and deep cast shadows.
  - *Color Palette*: Vivid cyan, earthy moss green, deep cobblestone gray, blazing torch orange.
- **Style M2 · Expressive Character Comedy (Comedic Chaos)**:
  - *Subject*: JJ / animated boy in knit sweater with wide-open jaw, tuxedo cat swatting at an exploding cake or redstone lever.
  - *Camera*: Expressive Medium Two-Shot with Rapid Punch-In framing; character leaning forward into lens.
  - *Lighting*: Warm studio key light, soft ambient occlusion, bright colorful domestic interior.
  - *Color Palette*: Magenta, teal, emerald green, warm oak honey, stark white.
- **Style M3 · Cyberpunk Action Parable (Tactical Showdown)**:
  - *Subject*: BatPunkGirl in tailored blazer and red flannel waist-wrap aiming glowing cyan energy sniper rifle.
  - *Camera*: The Dramatic Dutch Hero Shot (24mm wide angle, hip height, 30° upward tilt, 8° Dutch roll).
  - *Lighting*: Dark overcast skybox with volumetric neon rain mist, glowing emissive cyan irises, pulsing lime-green weapon rails.
  - *Color Palette*: Weathered red brick, deep matte black, neon cyan, glowing lime green.

---

## 4. Typographic Overlay Guidelines (Thumbnail Text)

Text on thumbnails must be engineered for instant mobile legibility at thumbnail sizes (as small as 100px wide):

1. **Word Count Limit**: Strictly **2 to 4 punchy words**. Never write full sentences.
   - Examples: `"HE'S BEHIND YOU!"`, `"WORST CLUTCH EVER!"`, `"DO NOT CRAFT THIS!"`, `"100 DAYS BEDROCK"`.
2. **Font Selection**:
   - Primary: **Lilita One** or **Montserrat Black** (ultra-bold, blocky display font with heavy weight).
   - Alternative: **Impact** (all-caps condensed bold).
3. **Color & Stroke Treatment**:
   - Fill: Pure White (`#FFFFFF`) or Vivid Golden Yellow (`#FFD700`).
   - Stroke: Heavy solid black outline (**10px to 16px** stroke width).
   - Drop Shadow: Hard black drop shadow (4px offset, 80% opacity) for instant contrast against bright voxel blocks.
4. **Safe-Zone Placement**:
   - For 9:16 Shorts: Position horizontally centered in the upper-middle third (`y = 18%–30%`), safely above character heads.
   - For 16:9 Landscape: Position in the upper-left or upper-center third. Never place text in the bottom-right quadrant (blocked by video duration badge).

---

## 5. High-CTR Minecraft Title Generation Formulas

Generate **five distinct title variants** across these five proven short-form and long-form formulas:

| Formula Archetype | Narrative Hook Mechanism | Formula Template | Example Title |
|---|---|---|---|
| **1. The Impossible Clutch / Challenge** | Extreme gameplay stakes, survival impossibility, numeric constraints. | `I Survived [Crisis] With ONLY [Weak Item]!` | *"I Survived 100 Creepers With ONLY a Stick!"* |
| **2. The Fatal Mistake / Rule Subversion** | Counter-intuitive warning, curiosity gap, impending disaster. | `Rule #1 of [Biome/Mob]: NEVER Do This...` | *"Rule #1 of the Nether: NEVER Look Here..."* |
| **3. The Forbidden Craft / Secret Item** | Mystery, secret game lore, forbidden mechanics. | `Minecraft Banned This Recipe For a Reason...` | *"Minecraft Banned This Recipe For a Reason..."* |
| **4. The Comedic Betrayal / Pet Antics** | Relatable slapstick, companion mischief, unexpected betrayal. | `My [Pet/Mob] Just Did the Unthinkable!` | *"My Cat Just Committed a High-Stakes Heist!"* |
| **5. The High-Stakes Paradox** | Absurd experimentation, extreme contrast, scientific curiosity. | `What Happens If You [Crazy Action]?` | *"What Happens If You Trap 1,000 Creepers?"* |

### Title Length & Packaging Rules:
- Keep title length strictly between **40 and 60 characters** to prevent mobile truncation.
- Capitalize key power words for visual rhythm (e.g. `NEVER`, `ONLY`, `SECRET`).
- Maintain 100% fidelity to the actual approved storyboard; do not invent events or clickbait that the video does not contain.

---

## 6. Standardized 5-Item Publishing Deliverables Package

When providing the complete thumbnail and publishing kit, deliver these five items:

### Item 1: 3D Thumbnail Image Prompt
A standalone, fully-rendered image generation prompt conforming to the 5-Tier Minecraft visual standard (Aspect Ratio, Biome/Setting, Character DNA & Rig, Camera Angle, Lighting & Color Descriptors, Typographic Overlay instruction, and Anti-Artifact Negative Constraints).

### Item 2: Five High-CTR Title Variants
The 5 distinct title options mapped across the 5 formulas (The Impossible Clutch, The Fatal Mistake, The Forbidden Craft, The Comedic Betrayal, The High-Stakes Paradox).

### Item 3: Description & SEO Metadata Draft
- **Video Summary Hook**: A 2–3 sentence high-energy synopsis designed to engage viewers and satisfy search crawlers.
- **Timestamped Chapters** (for videos >30s): Precise chapter breakdowns matching the 5-Stage Heartbeat Engine (e.g. `0:00 The Golden Hook`, `0:10 Disrupting Assumptions`, `0:20 Escalating Chaos`, `0:40 The Climax Payoff`).
- **Target Tag Bank**: 15–20 high-relevance search keywords (e.g. `Minecraft, 3D Minecraft, Minecraft Animation, Minecraft Shorts, Steve, Creeper, Minecraft Comedy, Minecraft Story`).
- **Hashtags**: 5–8 platform hashtags formatted for mobile feeds (e.g. `#Minecraft #MinecraftShorts #MinecraftAnimation #Steve #Creeper #GamingShorts`).

### Item 4: Pinned Comment Discussion Hook
One irresistible, open-ended question designed to drive high comment engagement and trigger algorithmic boost.
- Example: *"Would you have survived that 1-voxel clutch, or are you dropping your loot? Be honest in the comments!"*

### Item 5: Pre-Publish Mobile Quality Checklist
A comprehensive pre-publish audit covering:
- [ ] Aspect Ratio verification (`9:16` for Shorts/TikTok or `16:9` for Widescreen).
- [ ] Safe-zone clearance (no key faces or text obscured by platform UI overlays or timestamp badges).
- [ ] 100px mobile thumbnail readability test (bold Lilita One lettering legible at miniature scale).
- [ ] Character rig fidelity (correct voxel proportions, 3D extruded hair/accessories, no 2D stickman residue).
- [ ] Title-to-storyboard narrative alignment (zero unsupported clickbait).
- [ ] SEO tag & hashtag completeness.

---

## 7. Publishing Artifact Packaging (`publishing/metadata.md`)

When file output is supported or requested by the user, export the complete publishing kit to `publishing/metadata.md` within the project workspace using this standardized schema:

```markdown
# Publishing Metadata & Cover Kit

## Video Details
- **Project Title**: [English Working Title]
- **Target Platform**: YouTube Shorts / TikTok / YouTube Widescreen
- **Aspect Ratio**: 9:16 (1080×1920) or 16:9 (1920×1080)
- **Visual Style**: Style M1 / Style M2 / Style M3

---

## 1. Thumbnail Generation Prompt
` ` `text
[PROMPT]: 3D Minecraft animation thumbnail, [Aspect Ratio 9:16 or 16:9].
[ENVIRONMENT]: [Voxel Biome, blocks, lighting].
[CHARACTERS]: [Character DNA, 3D extruded geometry, facial viseme expression].
[CAMERA]: [Dramatic camera shot, lens, depth of field].
[LIGHTING & RENDER]: Blender Cycles voxel aesthetic, Complementary Shaders, high-contrast rim lighting, ray-traced ambient occlusion.
[TEXT OVERLAY]: Bold text "[TEXT]" in Lilita One font with 12px solid black outline in upper safe zone.
[NEGATIVE CONSTRAINTS]: Strictly 3D Minecraft voxel aesthetic; no 2D line figures, no 2D sketch lines, no flat unshaded illustrations, no non-voxel spheres, no wireframe limbs, no photorealistic skin, no blurry textures.
` ` `

---

## 2. High-CTR Title Variants
1. **[Formula 1 - Clutch]**: [Title 1]
2. **[Formula 2 - Mistake]**: [Title 2]
3. **[Formula 3 - Forbidden]**: [Title 3]
4. **[Formula 4 - Comedy]**: [Title 4]
5. **[Formula 5 - Paradox]**: [Title 5]

---

## 3. Description & SEO Keywords
### Description
[2–3 sentence engaging summary hook].

### Chapters
- 0:00 The Golden Hook
- 0:10 Disrupting Assumptions
- 0:20 Escalating Chaos
- 0:40 The Climax Payoff
- 0:50 Discussion & Outro

### Tags
[tag1, tag2, tag3, tag4, tag5, tag6, tag7, tag8, tag9, tag10]

### Hashtags
#Minecraft #MinecraftShorts #MinecraftAnimation #[StyleTag] #[MobTag]

---

## 4. Pinned Comment Discussion Hook
"[Engaging question directly prompting viewer debate]"

---

## 5. Pre-Publish Quality Audit
- [x] Visual safe-zone verification passed (UI clearance confirmed).
- [x] Mobile readability confirmed (Lilita One 3-word punchline legible at 100px).
- [x] Character voxel rig and facial expression match approved storyboard.
- [x] Spoken dialogue & audio continuity locked.
- [x] Zero stickman residue and zero legacy dual-mode references.
```

---

## 8. Anti-Stickman & Anti-Legacy Enforcement Rules

Every thumbnail prompt and publishing deliverable must rigorously enforce these constraints:

1. **Zero Stickman Residue**:
   - Strictly no 2D stick figures, no line-drawn characters, no minimalist circle heads, no wireframe limbs, and no flat sketch illustrations.
   - All characters must be full 3D Minecraft voxel rigs with extruded geometry layers and authentic pixel textures.
2. **Zero Legacy Dual-Mode Residue**:
   - Permanently ban all references to `A · Director`, `B · Autopilot`, Renoise scripts, ElevenLabs legacy IDs, and automated local rendering daemons.
3. **Zero Color Hex/RGB Code Injections**:
   - Prompts must use natural language color descriptors only (e.g., *vibrant cyan, deep indigo denim, mottled lime green, warm honey gold*); never inject `#HEX` or `rgb()` notation into visual prompts.
```

---

## 5. Verification Method

To independently verify the implementation of this specification:

### 5.1 Textual & Keyword Verification
Run the following inspection commands to ensure 100% compliance and zero legacy residue:

```powershell
# 1. Verify ZERO stickman residue in the target file
Select-String -Path "skills\directing-stickman-videos\references\thumbnail-publishing-kit.md" -Pattern "stickman|stick figure|stick-figure|minimalist|hand-drawn"

# 2. Verify ZERO legacy dual-mode residue in the target file
Select-String -Path "skills\directing-stickman-videos\references\thumbnail-publishing-kit.md" -Pattern "Autopilot|A · Director|B · Autopilot|A1|B1|B5|Renoise"

# 3. Verify presence of essential 3D Minecraft specifications
Select-String -Path "skills\directing-stickman-videos\references\thumbnail-publishing-kit.md" -Pattern "Minecraft|voxel|Lilita One|9:16|16:9|Creeper|Steve|BatPunkGirl|safe zones"
```
**Expected Results**:
- Commands 1 & 2 must return **ZERO matches** (exit code clean, no matching lines).
- Command 3 must return multiple matching sections confirming full specification coverage.

### 5.2 Cross-Reference Integrity
Verify that `skills/directing-stickman-videos/SKILL.md` (Line 21) and `skills/directing-stickman-videos/references/getting-started.md` (Line 145) link properly to `thumbnail-publishing-kit.md` without broken anchors or terminology drift.

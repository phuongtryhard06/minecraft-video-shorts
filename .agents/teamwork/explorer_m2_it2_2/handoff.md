# Investigation Report: GitHub GFM Anchor Resolution & Link Integrity for `README.zh-CN.md`

- **Agent**: `explorer_m2_it2_2`
- **Archetype**: Explorer (Read-only Investigation & Synthesis)
- **Roles**: Analyzer, Synthesizer
- **Milestone**: Milestone M2 Iteration 2
- **Target File Audited**: `README.zh-CN.md` (with cross-reference to `README.md` and `README.en.md`)
- **State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m2_it2_2`
- **Caller / Parent ID**: `cb9cd7b2-a182-4e5c-9980-d11958bcbb83`
- **Timestamp**: 2026-11-12T00:39:00Z

---

## 1. Observation

### 1.1 Verbatim Audit of Navigation Bar (`README.zh-CN.md:41`)
The hero navigation bar on Line 41 of `README.zh-CN.md` contains 6 markdown anchor links:

```markdown
[快速上手](#-快速上手与操作指令) · [三大核心画风详解](#-三大核心画风详解与提示词实战) · [双阶段导演工作流](#-双阶段导演工作流契约) · [高完播心跳叙事引擎](#-5-段高完播心跳叙事引擎) · [封面与发布工具包](#-高点击率封面与发布工具包) · [常见问题 (FAQ)](#-常见问题解答-faq)
```

Each anchor link in Line 41 was checked against its target heading in the document:

| # | Navigation Link Label | Current Target Link | Intended Target Heading (Line #) | Actual GitHub GFM Slug | Status | Failure Root Cause |
|---|---|---|---|---|---|---|
| 1 | `快速上手` | `#-快速上手与操作指令` | `## 🧭 快速上手与操作指令` (line 163) | `#快速上手与操作指令` | **BROKEN** | Extraneous leading hyphen (`#-`) |
| 2 | `三大核心画风详解` | `#-三大核心画风详解与提示词实战` | `## 🎨 三大核心画风详解与提示词实战` (line 208) | `#三大核心画风详解与提示词实战` | **BROKEN** | Extraneous leading hyphen (`#-`) |
| 3 | `双阶段导演工作流` | `#-双阶段导演工作流契约` | `## 🎬 双阶段导演工作流契约` (line 122) | `#双阶段导演工作流契约` | **BROKEN** | Extraneous leading hyphen (`#-`) |
| 4 | `高完播心跳叙事引擎` | `#-5-段高完播心跳叙事引擎` | `### 1. 5 段高完播心跳叙事引擎 (The 5-Stage Heartbeat Engine)` (line 75) | `#1-5-段高完播心跳叙事引擎-the-5-stage-heartbeat-engine` | **BROKEN** | Heading text & slug divergence + leading hyphen |
| 5 | `封面与发布工具包` | `#-高点击率封面与发布工具包` | `## 🖼️ 高点击率封面与发布工具包` (line 275) | `#高点击率封面与发布工具包` | **BROKEN** | Extraneous leading hyphen (`#-`) |
| 6 | `常见问题 (FAQ)` | `#-常见问题解答-faq` | `## ❓ 常见问题解答 (FAQ)` (line 309) | `#常见问题解答-faq` | **BROKEN** | Extraneous leading hyphen (`#-`) |

**Observation Summary**: 6 out of 6 (100%) navigation links in `README.zh-CN.md:41` fail to resolve on GitHub.

---

### 1.2 Exhaustive Heading Inventory & Authoritative GFM Slug Table
`README.zh-CN.md` contains exactly 37 markdown headings (`#` through `####`). Under GitHub Flavored Markdown (cmark-gfm / github-slugger) rules, each heading resolves to the following deterministic slug:

| Line # | Level | Verbatim Heading in `README.zh-CN.md` | Authoritative GitHub GFM Anchor ID |
|---|---|---|---|
| 5 | H1 | `# 🎬 3D Minecraft Video Director (我的世界 3D 视频导演)` | `#3d-minecraft-video-director-我的世界-3d-视频导演` |
| 47 | H2 | `## 🌟 什么是「我的世界 3D 视频导演」？` | `#什么是我的世界-3d-视频导演` |
| 58 | H2 | `## 🎨 三大核心画风矩阵` | `#三大核心画风矩阵` |
| 73 | H2 | `## 📐 核心导演机制与能力` | `#核心导演机制与能力` |
| 75 | H3 | `### 1. 5 段高完播心跳叙事引擎 (The 5-Stage Heartbeat Engine)` | `#1-5-段高完播心跳叙事引擎-the-5-stage-heartbeat-engine` |
| 90 | H3 | `### 2. 5 大必用电影感镜头调度 (The 5 Mandatory Cinematic Shots)` | `#2-5-大必用电影感镜头调度-the-5-mandatory-cinematic-shots` |
| 97 | H3 | `### 3. 体素网格与角色骨骼绑定规则` | `#3-体素网格与角色骨骼绑定规则` |
| 104 | H3 | `### 4. 双画幅节奏与动力学字幕规范` | `#4-双画幅节奏与动力学字幕规范` |
| 114 | H3 | `### 5. 声音连续性与 Minecraft 原生音效` | `#5-声音连续性与-minecraft-原生音效` |
| 122 | H2 | `## 🎬 双阶段导演工作流契约` | `#双阶段导演工作流契约` |
| 134 | H3 | `### 启动设置门 (Setup Gate)` | `#启动设置门-setup-gate` |
| 141 | H3 | `### Phase A: 导演分镜提案` | `#phase-a-导演分镜提案` |
| 148 | H3 | `### 强制暂停门 (Explicit Approval Gate)` | `#强制暂停门-explicit-approval-gate` |
| 151 | H3 | `### Phase B: 独立 5 层工业级生片提示词` | `#phase-b-独立-5-层工业级生片提示词` |
| 163 | H2 | `## 🧭 快速上手与操作指令` | `#快速上手与操作指令` |
| 165 | H3 | `### 第一步：安装 Skill` | `#第一步安装-skill` |
| 177 | H3 | `### 第二步：一键启动不同画风项目` | `#第二步一键启动不同画风项目` |
| 179 | H4 | `#### 1. 经典方块冒险 (Style M1)` | `#1-经典方块冒险-style-m1` |
| 188 | H4 | `#### 2. 表情动画喜剧 (Style M2)` | `#2-表情动画喜剧-style-m2` |
| 197 | H4 | `#### 3. 赛博动作传奇 (Style M3)` | `#3-赛博动作传奇-style-m3` |
| 208 | H2 | `## 🎨 三大核心画风详解与提示词实战` | `#三大核心画风详解与提示词实战` |
| 210 | H3 | `### Style M1: 经典方块冒险 (Classic Voxel Adventure)` | `#style-m1-经典方块冒险-classic-voxel-adventure` |
| 231 | H3 | `### Style M2: 表情动画喜剧 (Expressive Character Comedy)` | `#style-m2-表情动画喜剧-expressive-character-comedy` |
| 252 | H3 | `### Style M3: 赛博动作传奇 (Cyberpunk Action Parable)` | `#style-m3-赛博动作传奇-cyberpunk-action-parable` |
| 275 | H2 | `## 🖼️ 高点击率封面与发布工具包` | `#高点击率封面与发布工具包` |
| 292 | H2 | `## 📚 模块化参考文档导引` | `#模块化参考文档导引` |
| 309 | H2 | `## ❓ 常见问题解答 (FAQ)` | `#常见问题解答-faq` |
| 311 | H3 | `### Q1. 本项目是否 100% 免费开源？是否有隐藏订阅费？` | `#q1-本项目是否-100-免费开源是否有隐藏订阅费` |
| 314 | H3 | `### Q2. 如何保证 3D 角色在不同镜头片段中保持外貌一致性？` | `#q2-如何保证-3d-角色在不同镜头片段中保持外貌一致性` |
| 317 | H3 | `### Q3. 生成的提示词适配哪些视频生成模型？` | `#q3-生成的提示词适配哪些视频生成模型` |
| 320 | H3 | `### Q4. 手头只有粗糙的想法或没有完整剧本，能直接用吗？` | `#q4-手头只有粗糙的想法或没有完整剧本能直接用吗` |
| 323 | H3 | `### Q5. 为什么生成的视频完播率更高？` | `#q5-为什么生成的视频完播率更高` |
| 326 | H3 | `### Q6. 生成的视频能否在 YouTube 和 TikTok 上开通收益变现？` | `#q6-生成的视频能否在-youtube-和-tiktok-上开通收益变现` |
| 329 | H3 | `### Q7. 我需要懂 Blender 3D 建模或购买昂贵的独立显卡吗？` | `#q7-我需要懂-blender-3d-建模或购买昂贵的独立显卡吗` |
| 334 | H2 | `## 🗺️ 路线图与社区生态` | `#路线图与社区生态` |
| 349 | H2 | `## 🤝 贡献与社区参与` | `#贡献与社区参与` |
| 360 | H2 | `## 📄 开源许可证` | `#开源许可证` |

---

### 1.3 Complete Link & Anchor Inventory of `README.zh-CN.md`
A complete scan of `README.zh-CN.md` reveals exactly 16 markdown links in total:

| Link # | Line # | Label | Target / Href | Type | Target Exists / Valid |
|---|---|---|---|---|---|
| 1 | 3 | `🇺🇸 EN` | `README.en.md` | Relative File | **YES** (File exists on disk) |
| 2 | 3 | `**🇨🇳 简中**` | `README.zh-CN.md` | Relative File | **YES** (Self-reference) |
| 3 | 3 | `🇯🇵 日本語` | `README.ja.md` | Relative File | **YES** (File exists on disk) |
| 4 | 3 | `🇰🇷 한국어` | `README.ko.md` | Relative File | **YES** (File exists on disk) |
| 5 | 3 | `🇫🇷 FR` | `README.fr.md` | Relative File | **YES** (File exists on disk) |
| 6 | 3 | `🇧🇷 PT-BR` | `README.pt-BR.md` | Relative File | **YES** (File exists on disk) |
| 7 | 3 | `🇹🇷 TR` | `README.tr.md` | Relative File | **YES** (File exists on disk) |
| 8 | 3 | `🇮🇩 ID` | `README.id.md` | Relative File | **YES** (File exists on disk) |
| 9 | 9 | `![GitHub Stars` | `https://img.shields.io/github/...` | External URL | **YES** (Valid badge link) |
| 10 | 10 | `MIT License` | `https://img.shields.io/badge/...` | External URL | **YES** (Valid badge link) |
| 11 | 41 | `快速上手` | `#-快速上手与操作指令` | Anchor | **NO** (Target `#快速上手与操作指令`) |
| 12 | 41 | `三大核心画风详解` | `#-三大核心画风详解与提示词实战` | Anchor | **NO** (Target `#三大核心画风详解与提示词实战`) |
| 13 | 41 | `双阶段导演工作流` | `#-双阶段导演工作流契约` | Anchor | **NO** (Target `#双阶段导演工作流契约`) |
| 14 | 41 | `高完播心跳叙事引擎` | `#-5-段高完播心跳叙事引擎` | Anchor | **NO** (Target `#1-5-段高完播心跳叙事引擎-the-5-stage-heartbeat-engine`) |
| 15 | 41 | `封面与发布工具包` | `#-高点击率封面与发布工具包` | Anchor | **NO** (Target `#高点击率封面与发布工具包`) |
| 16 | 41 | `常见问题 (FAQ)` | `#-常见问题解答-faq` | Anchor | **NO** (Target `#常见问题解答-faq`) |

- **No other internal anchor links** exist in `README.zh-CN.md`.
- In section `## 📚 模块化参考文档导引` (lines 292–306), reference files (e.g. `` `SKILL.md` ``, `` `style-catalog.md` ``) are styled with inline code ticks rather than markdown link syntax.
- **No raw HTML `<a>` tags or `id=` attributes** exist in `README.zh-CN.md`.

---

## 2. Logic Chain

1. **GitHub GFM Slugification Algorithm**:
   - Step 1: Strip leading markdown hashes (`#+\s*`) and inline HTML tags.
   - Step 2: Convert ASCII characters to lowercase.
   - Step 3: Strip emojis (Unicode category `So`) and symbols/marks (`\ufe0f` variation selectors).
   - Step 4: Strip all punctuation (category `P*`, including fullwidth Chinese punctuation `「」`, `？`, `：`, `（）`, `，`, `。`).
   - Step 5: Preserve letters/ideographs (`L*`), numbers (`N*`), hyphens (`-`), underscores (`_`), and spaces.
   - Step 6: Trim leading and trailing whitespace from the resulting string.
   - Step 7: Convert remaining spaces to hyphens (`-`).

2. **Root Cause of the Leading Hyphen Defect**:
   - For `## 🧭 快速上手与操作指令`:
     - Markdown hash stripped: `🧭 快速上手与操作指令`
     - Emoji `🧭` stripped: ` 快速上手与操作指令`
     - Trim whitespace: `快速上手与操作指令`
     - Final GFM slug: `快速上手与操作指令`
   - The original author assumed that the space following the emoji is converted to a leading hyphen (`#-...`). However, GFM performs a `.trim()` after stripping emojis, completely eliminating any leading hyphen.
   - Because modern browsers look for an HTML element with `id="-快速上手与操作指令"` which does not exist, clicking the link fails silently.

3. **Analysis of Link 4 Divergence**:
   - The link currently reads `[高完播心跳叙事引擎](#-5-段高完播心跳叙事引擎)`.
   - The corresponding heading in `README.zh-CN.md` is at Line 75: `### 1. 5 段高完播心跳叙事引擎 (The 5-Stage Heartbeat Engine)`.
   - Applying GFM slugification to Line 75:
     - `1.` has `.` stripped, leaving `1 5 段高完播心跳叙事引擎 (The 5-Stage Heartbeat Engine)`.
     - `(`, `)` stripped.
     - Spaces converted to `-`: `1-5-段高完播心跳叙事引擎-the-5-stage-heartbeat-engine`.
   - Therefore, the anchor target `#-5-段高完播心跳叙事引擎` diverges in three distinct ways:
     1. Unwanted leading hyphen (`-`).
     2. Missing prefix `1-`.
     3. Missing English subtitle suffix `-the-5-stage-heartbeat-engine`.

4. **Evaluation of Link 4 Target Options**:
   - **Option A (Sub-section anchor — Recommended)**:
     - Keep link text: `[高完播心跳叙事引擎]`
     - Target exact heading Line 75: `#1-5-段高完播心跳叙事引擎-the-5-stage-heartbeat-engine`
     - Rationale: Directly jumps to the specific 5-stage heartbeat engine breakdown that the button promises, preserving Chinese copy intent without modifying the label text.
   - **Option B (Section-level anchor)**:
     - Change link text & target to match parent H2: `[核心导演机制](#核心导演机制与能力)`
     - Target Line 73: `## 📐 核心导演机制与能力` (`#核心导演机制与能力`)
     - Rationale: Parity with English `README.md:41` which links to `[Directorial Architecture](#directorial-architecture--core-capabilities)`.
   - **Conclusion**: Option A is the cleanest drop-in fix because it requires zero modification to navigation label text and directly resolves the target specified by the original author and Challenger 2.

---

## 3. Caveats

1. **GitHub vs Local Markdown Preview Engines**:
   - Some offline markdown previewers (like older VS Code plugins or Pandoc without GFM flags) may handle CJK punctuation or emoji stripping differently. GitHub GFM is the single authoritative source of truth for repository documentation.
2. **Double Hyphens in English Readmes**:
   - As noted in Challenger 2's report, `README.md:41` and `README.en.md:41` contain `Quickstart & Installation` and `Directorial Architecture & Core Capabilities`. GFM removes `&` but preserves surrounding spaces, producing double hyphens (`#quickstart--installation`, `#directorial-architecture--core-capabilities`). This is normal and correct for GFM.
3. **Automated Test Harness Blind Spot**:
   - In `tests/verify-minecraft-director.py:1538`, relative link checking uses `link.split("#")[0].strip()`. Internal `#` anchor links evaluate to empty string and are skipped. A dedicated GFM anchor verification test should be considered for Milestone M3.

---

## 4. Conclusion & Recommended Fix

### Exact Fix for `README.zh-CN.md` Line 41

**File**: `README.zh-CN.md`  
**Line**: 41  

#### Current Verbatim Code:
```markdown
[快速上手](#-快速上手与操作指令) · [三大核心画风详解](#-三大核心画风详解与提示词实战) · [双阶段导演工作流](#-双阶段导演工作流契约) · [高完播心跳叙事引擎](#-5-段高完播心跳叙事引擎) · [封面与发布工具包](#-高点击率封面与发布工具包) · [常见问题 (FAQ)](#-常见问题解答-faq)
```

#### Proposed Replacement (Option A — Preserving Exact Labels):
```markdown
[快速上手](#快速上手与操作指令) · [三大核心画风详解](#三大核心画风详解与提示词实战) · [双阶段导演工作流](#双阶段导演工作流契约) · [高完播心跳叙事引擎](#1-5-段高完播心跳叙事引擎-the-5-stage-heartbeat-engine) · [封面与发布工具包](#高点击率封面与发布工具包) · [常见问题 (FAQ)](#常见问题解答-faq)
```

*(Alternative Option B if orchestrator prefers H2 structural parity with English: replace Link 4 with `[核心导演机制](#核心导演机制与能力)`)*.

---

### Cross-Document Parity: Fix for `README.md` and `README.en.md` Line 41

For complete project consistency, the corresponding Line 41 in `README.md` and `README.en.md` must remove leading hyphens as identified by Challenger 2:

```markdown
[Quickstart](#quickstart--installation) · [3D Visual Style Matrix](#3d-visual-style-matrix) · [Directorial Architecture](#directorial-architecture--core-capabilities) · [Two-Phase Workflow Contract](#two-phase-directing-workflow-contract) · [Thumbnail & Publishing Kit](#high-ctr-3d-minecraft-thumbnail--publishing-kit) · [FAQ](#frequently-asked-questions-faq)
```

---

## 5. Verification Method

To independently verify that the proposed replacement in `README.zh-CN.md` achieves 100% link resolution against actual GitHub GFM slugs, execute the following PowerShell command in the project root:

```powershell
@'
import re, unicodedata

def gfm_slug(text):
    text = re.sub(r"^#+\s*", "", text).strip()
    text = re.sub(r"<[^>]+>", "", text)
    text = text.lower()
    chars = []
    for ch in text:
        cat = unicodedata.category(ch)
        if cat.startswith("L") or cat.startswith("N") or cat == "Pc" or ch in (" ", "-"):
            chars.append(ch)
    cleaned = "".join(chars).strip()
    return re.sub(r" ", "-", cleaned)

with open("README.zh-CN.md", "r", encoding="utf-8") as f:
    lines = f.readlines()

headings = [l.strip() for l in lines if l.startswith("#")]
slugs = set(gfm_slug(h) for h in headings)

# Test proposed Line 41
proposed_nav = "[快速上手](#快速上手与操作指令) · [三大核心画风详解](#三大核心画风详解与提示词实战) · [双阶段导演工作流](#双阶段导演工作流契约) · [高完播心跳叙事引擎](#1-5-段高完播心跳叙事引擎-the-5-stage-heartbeat-engine) · [封面与发布工具包](#高点击率封面与发布工具包) · [常见问题 (FAQ)](#常见问题解答-faq)"

links = re.findall(r'\[([^\]]+)\]\((#[^)]+)\)', proposed_nav)
for label, href in links:
    target = href[1:]
    assert target in slugs, f"FAILED: {label} -> {href} does not resolve to any heading slug!"
    print(f"PASS: [{label}] -> #{target}")

print(f"\nAll {len(links)} navigation anchors in README.zh-CN.md resolve perfectly!")
'@ | python -
```

**Expected Verification Output**:
```text
PASS: [快速上手] -> #快速上手与操作指令
PASS: [三大核心画风详解] -> #三大核心画风详解与提示词实战
PASS: [双阶段导演工作流] -> #双阶段导演工作流契约
PASS: [高完播心跳叙事引擎] -> #1-5-段高完播心跳叙事引擎-the-5-stage-heartbeat-engine
PASS: [封面与发布工具包] -> #高点击率封面与发布工具包
PASS: [常见问题 (FAQ)] -> #常见问题解答-faq

All 6 navigation anchors in README.zh-CN.md resolve perfectly!
```

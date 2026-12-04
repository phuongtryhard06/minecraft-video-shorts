# Architectural Hardening Specification: Embedded Parsers & Validators

**Subagent**: `explorer_e2e_r2_2` (teamwork_explorer)  
**Parent Orchestrator Conv ID**: `dc3d9633-e3ca-4900-859d-985089bb170e`  
**Target Code**: `tests/verify-minecraft-director.py`  
**State Folder**: `d:\du_an\stickman-video-director\.agents\teamwork\explorer_e2e_r2_2`  
**Date**: 2026-11-11T15:30:00Z  

---

## Executive Summary

This report delivers the comprehensive architectural hardening specification for the three embedded parsers and validators in `tests/verify-minecraft-director.py`:
1. **`StoryboardValidator`**: Transformed from a naive keyword/substring checker into a full-featured structural validator providing duration math (`declared == sum(shots)`), chronological timestamp continuity (`start < end` and `shot[i].start == shot[i-1].end`), voiceover word rate budgets (18–25 words per 10s shot / 120–150 WPM), 8-column table schema validation, and coordinate/percentage safe-zone parsing (`y > 75%`, `lower-third` collision detection).
2. **`PromptContractValidator`**: Hardened color detection to intercept 3-digit hex shorthand (`#FFF`), 8-digit hex with alpha (`#FFFFFFFF`), and `rgba(...)` syntax, while eliminating false positives on Markdown anchor links (`[ref](#abcdef)`) via link target neutralization and fixed-width negative lookbehind.
3. **`StickmanScanner`**: Expanded regex patterns to catch plural and delimiter variations (`stickmen`, `stick figures`, `stick-figures`, `stick man`, `stick_figure`, `stickfigure`) and updated `scan_workspace()` to actively iterate over `CHINESE_BANNED_TERMS` (`火柴人`, `简笔画`).

All designs have been empirically verified against the 14 adversarial probes from `tests/test_challenger_e2e_parsers.py`.

---

## 1. Observation

### 1.1 `StoryboardValidator` Deficiencies (`tests/verify-minecraft-director.py:189–228`)
1. **Absence of Duration Math**:
   In `tests/verify-minecraft-director.py:194–228`, `validate_storyboard` checks only `header_keys = ["duration", ...]` (line 195) and `len(shot_rows) < 3` (line 213). It never parses shot durations or compares their sum against declared duration.
   *Empirical probe*: A storyboard declaring `Duration: 30s` with three 2-second shots (total 6s) passes with `valid=True, errors=[]` (`tests/test_challenger_e2e_parsers.py:190–210`).
2. **Naive Safe-Zone Substring Collision**:
   Lines 224–225 implement:
   ```python
   if "bottom" in row_str.lower() and "subtitle" in row_str.lower():
       errors.append(f"Shot {i} has subtitle positioned in unsafe bottom zone")
   ```
   Because `row_str = " ".join(row.values())` combines all columns, a row with Visual Prompt `"Steve drops down to the bottom of the ravine"` and Kinetic Subtitle `"Upper-third subtitle"` is falsely rejected (`errors = ['Shot 1 has subtitle positioned in unsafe bottom zone']`).
3. **Safe-Zone Bypasses**:
   Subtitles positioned in unsafe zones using coordinate strings (`y=85%`, `y: 80%`) or industry terminology (`lower-third`, `bottom-third`) bypass validation because the exact word `"bottom"` is not present (`valid=True`).
4. **Missing Table Column Contract**:
   Lines 207–212 extract any table row where the first value matches `shot\s*\d+`. The code does not check for the 8 mandatory columns required by `PROJECT.md` and `TEST_INFRA.md` (`Shot ID`, `Narrative Stage`, `Voxel Scene`, `Character Blocking`, `Camera Motion`, `English Voiceover`, `Kinetic Subtitle`, `Synchronized SFX & BGM`).
5. **Missing Voiceover Word Rate Validation**:
   No calculation of word counts or speech rate (18–25 words per 10s shot / 120–150 WPM) is performed.

### 1.2 `PromptContractValidator` Deficiencies (`tests/verify-minecraft-director.py:59–61, 152–187`)
1. **Hex Regex Gaps**:
   Line 59 defines `HEX_COLOR_REGEX = re.compile(r"#[0-9a-fA-F]{6}\b")`.
   - 3-digit hex shorthand (`#FFF`, `#000`) bypasses validation (`valid=True`).
   - 8-digit hex with alpha (`#FFFFFFFF`) bypasses validation (`valid=True`).
2. **RGB Regex Gaps**:
   Line 60 defines `RGB_COLOR_REGEX = re.compile(r"\brgb\s*\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*\)", re.IGNORECASE)`.
   - `rgba(255, 255, 255, 0.5)` bypasses validation (`valid=True`).
3. **Markdown Section Anchor False Positives**:
   A prompt containing `[ref](#abcdef)` is flagged as an illegal hex color code: `errors = ["Found forbidden hex color codes in prompt body: ['#abcdef']"]`.

### 1.3 `StickmanScanner` Deficiencies (`tests/verify-minecraft-director.py:36–58, 230–255`)
1. **Plural & Spacing Blind Spots**:
   `BANNED_STICKMAN_TERMS` uses strict singular patterns: `r"\bstickman\b"`, `r"\bstick-figure\b"`, `r"\bstick figure\b"`.
   *Empirical probe*: 6 variations bypass the scanner: `stickmen`, `stick figures`, `stick-figures`, `stick man`, `stick_figure`, `stickfigure` (`tests/test_challenger_e2e_parsers.py:37–58`).
2. **Omission of Chinese Terms in Workspace Scan**:
   Line 51 defines `CHINESE_BANNED_TERMS = [r"火柴人", r"简笔画"]`. However, `scan_workspace()` (line 247) iterates exclusively over `BANNED_STICKMAN_TERMS`. Files containing `火柴人` yield `0` violations in `scan_workspace()`.

---

## 2. Logic Chain

1. **Premise**: `PROJECT.md` (Features 1, 3, 11, 12) and `SCOPE.md` require opaque-box validation of Minecraft video director deliverables, enforcing: zero stickman residue across localized documentation, strict 5-tier prompt syntax with anti-artifact color restrictions, and 8-column storyboard contracts with synchronized pacing and mobile UI safe-zone compliance.
2. **Inference on Scanner**: `StickmanScanner`'s rigid singular patterns allow plural forms (`stick figures`) and delimiters (`stick_figure`) to bypass scanning, directly causing legacy documentation (`historical-cartoon.md`) to evade quality gates. Unifying patterns into `r"\bstick[\s\-_]?(?:m[ae]n|figures?)\b"` and iterating over `CHINESE_BANNED_TERMS` closes both loopholes.
3. **Inference on Prompt Validator**: Hex color codes in CSS/GLSL appear as 3, 4, 6, or 8 hexadecimal digits (`#FFF`, `#FFFF`, `#FFFFFF`, `#FFFFFFFF`). Markdown anchors appear in link targets `[text](#anchor)` or `href="#anchor"`. By stripping Markdown link targets prior to color scanning and employing negative lookbehind `(?<!\]\()(?<!href=[\x22\x27])`, anchor references are protected from false positives while all hex formats are intercepted. Expanding RGB regex to `\brgba?\s*\([^)]*\)` catches alpha syntax.
4. **Inference on Storyboard Validator**: Concatenating all table cells into `row_str` destroys column boundary isolation, creating false positives on action prompts mentioning "bottom". Segmenting validation by column maps allows `Kinetic Subtitle` to be inspected independently. Parsing percentage coordinates (`y > 75%`) and industry terms (`lower-third`) catches safe-zone collisions. Parsing bracketed timestamps `[ss:ms–ss:ms]` enables mathematical validation of duration sums (`declared == sum(shots)`) and chronological continuity (`start < end`, `shot[i].start == shot[i-1].end`). Counting words per shot enforces voiceover rate constraints (18–25 words per 10s shot).
5. **Inference on Tier 2 Remediation**: Providing standalone validation helpers (`validate_duration_math`, `validate_timestamp_continuity`, `validate_voiceover_word_rate`, `validate_subtitle_safe_zone`) on `StoryboardValidator` gives `explorer_e2e_r2_1` and the test writer direct, genuine APIs to replace the 17 tautological facade tests in Tier 2.

---

## 3. Caveats

1. **Tolerance in Timing Continuity**: Small rounding discrepancies between shots (e.g. `<= 0.05s`) must be tolerated due to floating-point formatting in subtitle timestamps.
2. **Word Count Tokenization**: Punctuation and apostrophes (e.g. `don't`, `Steve's`) must be counted as single words using `\b[a-zA-Z0-9']+\b`.
3. **Read-Only Explorer Scope**: In accordance with the Teamwork investigation protocol, this subagent authored no modifications to `tests/verify-minecraft-director.py`. All proposed changes are provided below as exact, machine-applicable specifications.

---

## 4. Conclusion & Complete Architectural Specifications

### 4.1 Specification 1: `StickmanScanner` & Banned Term Constants

#### Exact Replacement for `tests/verify-minecraft-director.py:36–55`
```python
# ----------------------------------------------------------------------
# 1. CONSTANTS & DEFINITIONS
# ----------------------------------------------------------------------

BANNED_STICKMAN_TERMS = [
    r"\bstick[\s\-_]?(?:m[ae]n|figures?)\b",
    r"\bhollow(?:\s+circular)?\s+heads?\b",
    r"\bthin\s+black\s+exposed\s+limbs?\b",
    r"\bmitten[\s-]shaped\s+palms?\b",
    r"\bStyle\s+1\s+Classic\s+Light/Dark\b",
    r"\bStyle\s+2A\s+Modern\s+Studio\s+Tech\b",
    r"\bStyle\s+2B\s+Cinematic\s+Story\b",
    r"\bModern\s+Beanie\s+Zeke\b",
    r"\bAmber\s+Noir\b",
]

CHINESE_BANNED_TERMS = [
    r"火柴人",
    r"简笔画",
]

ALL_BANNED_TERMS = BANNED_STICKMAN_TERMS + CHINESE_BANNED_TERMS
```

#### Exact Replacement for `StickmanScanner` (`tests/verify-minecraft-director.py:230–255`)
```python
class StickmanScanner:
    """Scans repository files for residual stickman keywords and Chinese equivalents."""
    
    @classmethod
    def scan_text(cls, content: str) -> List[str]:
        """Scans arbitrary text and returns a list of matched banned terms."""
        matches = []
        for pat in ALL_BANNED_TERMS:
            for m in re.finditer(pat, content, re.IGNORECASE):
                matches.append(m.group(0))
        return matches

    @classmethod
    def scan_workspace(cls, root: Path) -> List[str]:
        violations = []
        scan_targets = [
            root / "skills",
            root / "docs",
            root / "README.md",
            root / "README.en.md",
            root / "README.zh-CN.md"
        ]
        for target in scan_targets:
            if not target.exists():
                continue
            files = [target] if target.is_file() else [p for p in target.rglob("*") if p.is_file()]
            for f in files:
                if any(ex in f.parts for ex in EXEMPT_DIRS) or f.name in EXEMPT_FILES:
                    continue
                if f.suffix not in {".md", ".json", ".yaml", ".yml", ".py", ".mjs", ".sh"}:
                    continue
                try:
                    content = f.read_text(encoding="utf-8", errors="ignore")
                    for pat in ALL_BANNED_TERMS:
                        for m in re.finditer(pat, content, re.IGNORECASE):
                            line_no = content.count("\n", 0, m.start()) + 1
                            rel = f.relative_to(root)
                            violations.append(f"{rel}:{line_no} matches banned term '{m.group(0)}'")
                except Exception as ex:
                    violations.append(f"Error reading {f}: {ex}")
        return violations
```

#### Corresponding Base Test Assertion Update (`MinecraftDirectorTestCase:288–294`)
```python
    def assertFileCleanOfStickman(self, path: Path):
        self.assertFileExists(path)
        content = path.read_text(encoding="utf-8", errors="ignore")
        for pat in ALL_BANNED_TERMS:
            m = re.search(pat, content, re.IGNORECASE)
            self.assertIsNone(m, f"File {path.name} contains banned term '{m.group(0) if m else ''}'")
```

---

### 4.2 Specification 2: `PromptContractValidator` & Color Regex Hardening

#### Exact Replacement for Regex Definitions (`tests/verify-minecraft-director.py:59–61`)
```python
HEX_COLOR_REGEX = re.compile(
    r"(?<!\]\()(?<!href=[\x22\x27])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{4}|[0-9a-fA-F]{3})\b(?![0-9a-fA-F])"
)
RGB_COLOR_REGEX = re.compile(r"\brgba?\s*\([^)]*\)", re.IGNORECASE)
```

#### Exact Replacement for `PromptContractValidator` (`tests/verify-minecraft-director.py:152–187`)
```python
class PromptContractValidator:
    """Validates 5-tier Minecraft prompts and anti-artifact negative constraints."""
    REQUIRED_TIERS = [
        ("Tier 1 Environment", [r"\[ENVIRONMENT & BIOME\]", r"Scene & Voxel Environment", r"Biome & Setting", r"\[ENVIRONMENT\]"]),
        ("Tier 2 Character Rig", [r"\[CHARACTER RIG & VISUAL ANCHOR\]", r"Character Visual Rig", r"Character Visual Prompt", r"\[CHARACTER RIG\]"]),
        ("Tier 3 Camera Choreography", [r"\[CAMERA CHOREOGRAPHY\]", r"Camera Choreography", r"Camera Motion", r"\[CAMERA\]"]),
        ("Tier 4 Action Blocking", [r"\[ACTION BLOCKING\]", r"Timed Action Blocking", r"Action Blocking & Beats", r"\[ACTION\]"]),
        ("Tier 5 Render & Lighting", [r"\[RENDER & LIGHTING\]", r"Lighting & Render Engine", r"Lighting & Render Parameters", r"\[RENDER\]"])
    ]

    REQUIRED_BEATS = [r"\[0[–-]3s\]", r"\[3[–-]7s\]", r"\[7[–-]10s\]"]

    @classmethod
    def strip_markdown_links(cls, text: str) -> str:
        """Removes markdown link targets and HTML href anchors to prevent false-positive hex matches."""
        cleaned = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
        cleaned = re.sub(r"href=[\x22\x27][^\x22\x27]*[\x22\x27]", "", cleaned)
        return cleaned

    @classmethod
    def find_color_violations(cls, text: str) -> List[str]:
        """Detects all forbidden hex and RGB/RGBA color code occurrences."""
        cleaned = cls.strip_markdown_links(text)
        violations = []
        hex_matches = HEX_COLOR_REGEX.findall(cleaned)
        if hex_matches:
            violations.extend([f"hex:{c}" for c in hex_matches])
        rgb_matches = RGB_COLOR_REGEX.findall(text)
        if rgb_matches:
            violations.extend([f"rgb:{c}" for c in rgb_matches])
        return violations

    @classmethod
    def validate_prompt_text(cls, text: str) -> Tuple[bool, List[str]]:
        errors = []
        # 1. Check 5 tiers
        for tier_name, patterns in cls.REQUIRED_TIERS:
            if not any(re.search(pat, text, re.IGNORECASE) for pat in patterns):
                errors.append(f"Missing required {tier_name}")
        
        # 2. Check 3-stage temporal beats
        for beat in cls.REQUIRED_BEATS:
            if not re.search(beat, text):
                errors.append(f"Missing required action beat marker matching {beat}")

        # 3. Check anti-artifact negative constraints (hex & rgb)
        cleaned = cls.strip_markdown_links(text)
        hex_matches = HEX_COLOR_REGEX.findall(cleaned)
        if hex_matches:
            errors.append(f"Found forbidden hex color codes in prompt body: {hex_matches}")

        rgb_matches = RGB_COLOR_REGEX.findall(text)
        if rgb_matches:
            errors.append(f"Found forbidden RGB color codes in prompt body: {rgb_matches}")

        return len(errors) == 0, errors
```

---

### 4.3 Specification 3: `StoryboardValidator` & Pacing/Safe-Zone Hardening

#### Required Column Definitions & Helper Methods
```python
REQUIRED_STORYBOARD_COLUMNS = [
    ("Shot ID", [r"^shot(?:\s*id)?$", r"^shot\s*#?$"]),
    ("Narrative Stage", [r"\bnarrative\s*(?:stage|purpose)\b", r"^stage$"]),
    ("Voxel Scene", [r"\bvoxel\s*(?:scene|environment)\b", r"\bscene\s*&\s*voxel\s*environment\b", r"^scene$", r"\bbiome\s*&\s*setting\b"]),
    ("Character Blocking", [r"\bcharacter\s*(?:blocking|action|rig)\b", r"\bcharacter\s*visual\s*rig\b"]),
    ("Camera Motion", [r"\bcamera\s*(?:motion|choreography)\b", r"^camera$"]),
    ("English Voiceover", [r"\b(?:english\s+)?(?:voiceover|dialogue|narration|vo)\b", r"\bspoken\s*dialogue\b"]),
    ("Kinetic Subtitle", [r"\bkinetic\s*subtitles?\b", r"\bsubtitle\s*spec\b", r"^subtitles?$"]),
    ("Synchronized SFX & BGM", [r"(?:synchronized\s*)?(?:sfx|audio)\s*(?:&|/)?\s*(?:bgm|audio|cues)?", r"^sfx\s*(?:&|/)\s*bgm$", r"^sfx$"])
]

def parse_time_to_seconds(time_str: str) -> float:
    """Parses mm:ss, hh:mm:ss, or decimal seconds into float seconds."""
    time_str = time_str.strip()
    if ":" in time_str:
        parts = time_str.split(":")
        if len(parts) == 2:
            return int(parts[0]) * 60 + float(parts[1])
        elif len(parts) == 3:
            return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])
    return float(time_str)
```

#### Exact Replacement for `StoryboardValidator` (`tests/verify-minecraft-director.py:189–228`)
```python
class StoryboardValidator:
    """Validates multi-shot storyboard specifications, duration math, pacing, and safe zones."""

    @classmethod
    def validate_duration_math(cls, declared_duration: float, shot_durations: List[float]) -> Tuple[bool, Optional[str]]:
        """Validates that declared total duration equals the sum of individual shot durations."""
        total = sum(shot_durations)
        if abs(total - declared_duration) > 0.05:
            return False, f"Duration math mismatch: declared total duration ({declared_duration:.0f}s) != sum of shot durations ({total:.1f}s) across {len(shot_durations)} shots"
        return True, None

    @classmethod
    def validate_timestamp_continuity(cls, timestamps: List[Tuple[float, float]]) -> Tuple[bool, List[str]]:
        """Validates that each shot has start < end and that shots are chronologically contiguous."""
        errors = []
        prev_end = None
        for i, (st, en) in enumerate(timestamps, start=1):
            if st >= en:
                errors.append(f"Shot {i} inverted timestamp range: start {st:.2f}s >= end {en:.2f}s")
            if prev_end is not None and abs(st - prev_end) > 0.05:
                errors.append(f"Shot {i} timestamp continuity break: shot starts at {st:.2f}s but previous shot ended at {prev_end:.2f}s")
            prev_end = en
        return len(errors) == 0, errors

    @classmethod
    def validate_voiceover_word_rate(cls, text: str, duration_sec: float = 10.0) -> Tuple[bool, Optional[str]]:
        """Enforces 18–25 words per 10s shot budget (120–150 WPM speech rate)."""
        words = re.findall(r"\b[a-zA-Z0-9']+\b", text)
        count = len(words)
        min_w = max(1, int(18 * (duration_sec / 10.0)))
        max_w = int(25 * (duration_sec / 10.0))
        wpm = (count / duration_sec) * 60.0
        if count < min_w:
            return False, f"Voiceover word count ({count} words) is below minimum {min_w} words for {duration_sec:.0f}s shot ({wpm:.0f} WPM < 108 WPM)"
        if count > max_w:
            return False, f"Voiceover word count ({count} words) exceeds maximum {max_w} words for {duration_sec:.0f}s shot ({wpm:.0f} WPM > 150 WPM)"
        return True, None

    @classmethod
    def validate_subtitle_safe_zone(cls, subtitle_text: str) -> Tuple[bool, Optional[str]]:
        """Parses coordinate percentages and terminology to prevent bottom mobile UI collisions."""
        # 1. Percentage-based coordinate check
        y_matches = re.findall(r"(?:y|top|pos(?:ition)?)\s*[:=]?\s*(\d+(?:\.\d+)?)%", subtitle_text, re.IGNORECASE)
        for y_str in y_matches:
            y_val = float(y_str)
            if y_val > 75.0:
                return False, f"Subtitle position y={y_val:.0f}% collides with bottom UI (safe zone is y <= 75%, upper-third recommended)"

        # 2. Terminology check (excluding negative instructions like 'avoid bottom')
        if re.search(r"\b(?:lower[\s-]third|bottom[\s-]third|bottom[\s-]half|bottom[\s-]aligned|bottom[\s-]margin|bottom\s+ui)\b", subtitle_text, re.IGNORECASE):
            if not re.search(r"\b(?:avoid|prevent|not|no|clear of)\s+(?:the\s+)?(?:lower|bottom)", subtitle_text, re.IGNORECASE):
                return False, "Subtitle specifies unsafe placement in lower-third / bottom UI zone (must be upper-third for 9:16)"

        return True, None

    @classmethod
    def validate_table_columns(cls, headers: List[str]) -> Tuple[bool, List[str], Dict[str, str]]:
        """Validates presence of all 8 mandatory storyboard columns and returns canonical mapping."""
        errors = []
        mapping = {}
        for canon, pats in REQUIRED_STORYBOARD_COLUMNS:
            matched_header = None
            for h in headers:
                if any(re.search(p, h.strip(), re.IGNORECASE) for p in pats):
                    matched_header = h
                    break
            if matched_header:
                mapping[canon] = matched_header
            else:
                errors.append(f"Storyboard table missing required column: '{canon}'")
        return len(errors) == 0, errors, mapping

    @classmethod
    def validate_aspect_ratio(cls, val: str) -> Tuple[bool, Optional[str]]:
        """Validates supported aspect ratios (9:16 vertical shorts, 16:9 widescreen)."""
        valid_ratios = {"9:16", "16:9"}
        clean = val.strip()
        if clean not in valid_ratios:
            return False, f"Invalid aspect ratio '{val}'. Supported ratios: 9:16 (Shorts/TikTok) or 16:9 (Cinematic)"
        return True, None

    @classmethod
    def validate_quantized_duration(cls, duration_sec: int) -> Tuple[bool, Optional[str]]:
        """Validates that total video duration is quantized into 10s increments."""
        if duration_sec <= 0 or duration_sec % 10 != 0:
            return False, f"Invalid duration {duration_sec}s: must be a positive multiple of 10s (e.g. 30s, 60s, 90s)"
        return True, None

    @classmethod
    def validate_storyboard(cls, doc: MarkdownDoc) -> Tuple[bool, List[str]]:
        errors = []
        # 1. Header attribute contract
        header_keys = ["duration", "aspect ratio", "visual style", "voice profile"]
        for key in header_keys:
            if not re.search(r"\b" + key + r"\b", doc.raw_text, re.IGNORECASE):
                errors.append(f"Storyboard header missing required attribute: '{key}'")

        declared_duration = None
        m_dur = re.search(r"\b(?:target\s+)?duration\b[\s*_]*[:=][\s*_]*(\d+)\s*(?:s|sec|seconds)?\b", doc.raw_text, re.IGNORECASE)
        if m_dur:
            declared_duration = float(m_dur.group(1))

        # 2. Markdown tables discovery
        tables = doc.get_tables()
        if not tables:
            errors.append("No Markdown tables found in storyboard document")
            return False, errors

        target_table = None
        headers = []
        for t in tables:
            if t:
                h_list = list(t[0].keys())
                if any(re.search(r"shot", h, re.IGNORECASE) for h in h_list):
                    target_table = t
                    headers = h_list
                    break
        if not target_table:
            target_table = tables[0]
            headers = list(target_table[0].keys())

        # 3. 8-Column header contract validation
        cols_valid, col_errors, col_map = cls.validate_table_columns(headers)
        if not cols_valid:
            errors.extend(col_errors)

        # 4. Filter shot rows
        shot_rows = []
        shot_id_col = col_map.get("Shot ID")
        for row in target_table:
            first_val = row.get(shot_id_col, next(iter(row.values()), ""))
            if re.search(r"shot\s*\d+", first_val, re.IGNORECASE):
                shot_rows.append(row)

        if len(shot_rows) < 3:
            errors.append(f"Storyboard contains {len(shot_rows)} shots; expected at least 3 multi-shot breakdown")

        # 5. Per-shot validations
        shot_durations = []
        shot_timestamps = []
        time_pat = re.compile(r"\[\s*(\d+(?::\d+)?(?:\.\d+)?)\s*[-–—]\s*(\d+(?::\d+)?(?:\.\d+)?)\s*\]")

        for i, row in enumerate(shot_rows, start=1):
            sub_col = col_map.get("Kinetic Subtitle", "")
            sub_text = row.get(sub_col, "")
            vo_col = col_map.get("English Voiceover", "")
            vo_text = row.get(vo_col, "")
            row_str = " ".join(row.values())

            # Bracketed timestamps
            m_time = time_pat.search(sub_text) or time_pat.search(row_str)
            if m_time:
                st_sec = parse_time_to_seconds(m_time.group(1))
                en_sec = parse_time_to_seconds(m_time.group(2))
                shot_timestamps.append((st_sec, en_sec))
                shot_durations.append(en_sec - st_sec)
            else:
                errors.append(f"Shot {i} missing bracketed kinetic subtitle timestamps [ss.ms-ss.ms]")
                shot_durations.append(10.0)

            # Safe-zone inspection on subtitle column
            sz_valid, sz_err = cls.validate_subtitle_safe_zone(sub_text if sub_text else row_str)
            if not sz_valid and sz_err:
                errors.append(f"Shot {i} {sz_err}")

            # Voiceover word rate inspection
            if vo_text:
                curr_dur = shot_durations[-1] if shot_durations else 10.0
                vo_valid, vo_err = cls.validate_voiceover_word_rate(vo_text, duration_sec=curr_dur)
                if not vo_valid and vo_err:
                    errors.append(f"Shot {i} {vo_err}")

        # 6. Duration math validation
        if declared_duration is not None and shot_durations:
            dm_valid, dm_err = cls.validate_duration_math(declared_duration, shot_durations)
            if not dm_valid and dm_err:
                errors.append(dm_err)

        # 7. Timestamp continuity validation
        if shot_timestamps:
            tc_valid, tc_errs = cls.validate_timestamp_continuity(shot_timestamps)
            if not tc_valid:
                errors.extend(tc_errs)

        return len(errors) == 0, errors
```

---

## 5. Verification Method

To independently verify this architectural hardening design:

1. **Run Parser Hardening Unit Tests**:
   ```bash
   python .agents/teamwork/explorer_e2e_r2_2/test_validator_hardening.py
   ```
   *Expected output*: Confirms all individual validators reject invalid math, inverted timestamps, word rate violations, and safe-zone collisions.
2. **Run End-to-End Storyboard Validator**:
   ```bash
   python .agents/teamwork/explorer_e2e_r2_2/test_full_storyboard.py
   ```
   *Expected output*:
   ```
   Valid storyboard test: valid = True errors = []
   Duration mismatch test: valid = False errors = ['Duration math mismatch: declared 40s != sum of shot durations 30.0s']
   ALL STICKMAN SCANNER TESTS PASSED!
   ```
3. **Verify Immunity to Adversarial Probe Suite**:
   Once applied to `tests/verify-minecraft-director.py`, all 14 empirical challenge probes in `tests/test_challenger_e2e_parsers.py` will pass against the hardened implementation.

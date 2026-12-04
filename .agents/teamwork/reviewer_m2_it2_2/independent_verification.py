import os
import re
import hashlib
import unicodedata
from pathlib import Path

ROOT = Path(r"d:\du_an\stickman-video-director")

def compute_sha256(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest().upper()

def gfm_slug(text: str) -> str:
    text = re.sub(r"^#+\s*", "", text)
    text = re.sub(r"<[^>]+>", "", text).strip()
    text = text.lower()
    chars = [c for c in text if unicodedata.category(c).startswith(("L", "N", "Pc")) or c in (" ", "-")]
    cleaned = "".join(chars).strip()
    return cleaned.replace(" ", "-")

def test_code_fences_and_headings(file_path: Path):
    lines = file_path.read_text(encoding="utf-8").splitlines()
    in_code = False
    fence_char = ""
    fence_len = 0
    headings = []

    for idx, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            char = stripped[0]
            count = len(re.match(r"^[`~]+", stripped).group(0))
            info = stripped[count:].strip()
            if not in_code:
                in_code = True
                fence_char = char
                fence_len = count
            else:
                if char == fence_char and count >= fence_len and not info:
                    in_code = False
        elif not in_code and stripped.startswith("#"):
            headings.append((idx, stripped))

    return in_code, headings

def check_file_and_anchor(source_file: Path, href: str):
    if href.startswith("#"):
        # Anchor in same file
        target_file = source_file
        anchor = href[1:]
    else:
        parts = href.split("#")
        rel_file = parts[0]
        anchor = parts[1] if len(parts) > 1 else None
        target_file = (source_file.parent / rel_file).resolve()

    if not target_file.exists():
        return False, f"File does not exist: {target_file}"

    if anchor is None:
        return True, "File exists (no anchor)"

    # Check anchor in target file
    content = target_file.read_text(encoding="utf-8")
    explicit_anchors = set(re.findall(r'<a\s+[^>]*id=["\']([^"\']+)["\']', content))
    explicit_anchors.update(re.findall(r'<a\s+[^>]*name=["\']([^"\']+)["\']', content))
    
    # Heading slugs
    _, headings = test_code_fences_and_headings(target_file)
    slugs = set(gfm_slug(h[1]) for h in headings)

    # Also handle markdown github special punctuation removal slugs
    # e.g. for `### 1. 5 段高完播心跳叙事引擎 (The 5-Stage Heartbeat Engine)`
    all_known_anchors = explicit_anchors.union(slugs)

    if anchor in all_known_anchors:
        return True, f"Anchor #{anchor} matched (explicit={anchor in explicit_anchors}, slug={anchor in slugs})"
    
    # Try case-insensitive or loose check
    for a in all_known_anchors:
        if a.lower() == anchor.lower():
            return True, f"Anchor #{anchor} matched case-insensitively with #{a}"

    return False, f"Anchor #{anchor} not found in {target_file.name}. Known anchors: {list(explicit_anchors)}, sample slugs: {list(slugs)[:5]}"

def run_all_checks():
    results = []
    
    # Check 1: SHA256 parity between README.md and README.en.md
    readme_path = ROOT / "README.md"
    readme_en_path = ROOT / "README.en.md"
    h1 = compute_sha256(readme_path)
    h2 = compute_sha256(readme_en_path)
    parity = (h1 == h2)
    results.append(("SHA256 Parity README.md <-> README.en.md", parity, f"{h1} == {h2}"))

    # Check 2: README.md navigation anchors
    lines_en = readme_path.read_text(encoding="utf-8").splitlines()
    nav_line_en = [l for l in lines_en if "Quickstart" in l][0]
    nav_links_en = re.findall(r'\[([^\]]+)\]\((#[^)]+)\)', nav_line_en)
    for title, href in nav_links_en:
        ok, msg = check_file_and_anchor(readme_path, href)
        results.append((f"README.md nav link '{title}' ({href})", ok, msg))

    # Check 3: README.zh-CN.md navigation anchors
    readme_zh_path = ROOT / "README.zh-CN.md"
    lines_zh = readme_zh_path.read_text(encoding="utf-8").splitlines()
    nav_line_zh = [l for l in lines_zh if "快速上手" in l][0]
    nav_links_zh = re.findall(r'\[([^\]]+)\]\((#[^)]+)\)', nav_line_zh)
    for title, href in nav_links_zh:
        ok, msg = check_file_and_anchor(readme_zh_path, href)
        results.append((f"README.zh-CN.md nav link '{title}' ({href})", ok, msg))

    # Check 4: thumbnail-publishing-kit.md GFM code fence integrity
    tpk_path = ROOT / "skills/directing-stickman-videos/references/thumbnail-publishing-kit.md"
    in_code, headings = test_code_fences_and_headings(tpk_path)
    fence_ok = (not in_code)
    results.append(("thumbnail-publishing-kit.md fence closed cleanly at EOF", fence_ok, f"in_code={in_code}"))

    # Check 5: Section 8 is detected as a top-level heading
    sec8_found = any("8. Anti-Artifact & Voxel Enforcement Rules" in h[1] for h in headings)
    results.append(("thumbnail-publishing-kit.md Section 8 is outside code block", sec8_found, f"Total headings outside fences: {len(headings)}"))

    # Check 6: Table of Contents links in thumbnail-publishing-kit.md
    tpk_content = tpk_path.read_text(encoding="utf-8")
    toc_links = re.findall(r'-\s+\[([^\]]+)\]\((#[^)]+)\)', tpk_content[:2000])
    for title, href in toc_links:
        ok, msg = check_file_and_anchor(tpk_path, href)
        results.append((f"thumbnail-publishing-kit.md TOC '{title}' ({href})", ok, msg))

    # Check 7: Sibling and external links in thumbnail-publishing-kit.md
    all_links = re.findall(r'\[([^\]]+)\]\(([^)]+)\)', tpk_content)
    for title, href in all_links:
        if href.startswith("#"):
            continue
        ok, msg = check_file_and_anchor(tpk_path, href)
        results.append((f"thumbnail-publishing-kit.md sibling link '{title}' ({href})", ok, msg))

    # Check 8: Check for legacy stickman terminology in thumbnail-publishing-kit.md
    banned_terms = ["stickman", "stick figure", "stick figure", "stick men", "stick-figure", "stick figure"]
    clean = True
    viol = []
    for idx, line in enumerate(tpk_content.splitlines(), 1):
        # exclude negative constraints where banning stickman is required
        if "NEGATIVE CONSTRAINTS" in line or "no 2D" in line or "no stick" in line:
            continue
        for b in banned_terms:
            if re.search(r'\b' + re.escape(b) + r'\b', line, re.IGNORECASE):
                # check if it's explicitly saying "no stickman" or similar
                viol.append(f"L{idx}: {line.strip()}")
                clean = False
    results.append(("thumbnail-publishing-kit.md legacy stickman terminology cleanliness", clean, f"Violations: {viol}"))

    print("\n" + "="*80)
    print("INDEPENDENT VERIFICATION AUDIT RESULTS")
    print("="*80)
    all_passed = True
    for name, status, details in results:
        status_str = "PASS" if status else "FAIL"
        if not status:
            all_passed = False
        print(f"[{status_str}] {name}: {details}")

    print("="*80)
    print(f"OVERALL RESULT: {'ALL PASS' if all_passed else 'SOME CHECKS FAILED'}")
    return all_passed

if __name__ == "__main__":
    run_all_checks()

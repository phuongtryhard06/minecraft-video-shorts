#!/usr/bin/env python3
"""
Comprehensive link, anchor, path, and GFM syntax auditor for
skills/directing-stickman-videos/references/thumbnail-publishing-kit.md
"""

from pathlib import Path
import re

def main():
    root = Path(__file__).resolve().parents[3]
    target_path = root / "skills" / "directing-stickman-videos" / "references" / "thumbnail-publishing-kit.md"
    assert target_path.exists(), f"Target file not found: {target_path}"

    content = target_path.read_text(encoding="utf-8")
    lines = content.splitlines()

    print("=== AUDIT 1: GFM FENCED CODE BLOCK NESTING HAZARD ===")
    in_code = False
    fence_char = ""
    fence_len = 0
    open_line = 0
    swallowed_lines = []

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
                open_line = idx
                print(f"[Line {idx}] Code block OPENED with {count} '{char}' (info string: '{info}')")
            else:
                if char == fence_char and count >= fence_len and not info:
                    in_code = False
                    print(f"[Line {idx}] Code block CLOSED with {count} '{char}' (was opened at line {open_line})")
                else:
                    print(f"[Line {idx}] Inner fence encountered inside code block: '{line}' (count={count}, info='{info}')")

        if in_code and idx > 210:
            swallowed_lines.append((idx, line))

    print(f"End of file: in_code = {in_code}")
    if in_code:
        print(f"CRITICAL DEFECT: Code block opened at line {open_line} is NEVER closed before EOF!")
        print(f"Number of lines swallowed inside unclosed code block: {len(swallowed_lines)}")
        print("First 5 swallowed lines:")
        for idx, line in swallowed_lines[:5]:
            print(f"  Line {idx}: {line}")

    print("\n=== AUDIT 2: RELATIVE FILE PATH RESOLUTION ===")
    # Find all path-like tokens in backticks
    code_spans = re.findall(r"`([^`]+)`", content)
    file_path_spans = [span for span in code_spans if "/" in span or span.endswith(".md")]
    print(f"Found {len(file_path_spans)} file path references in code spans: {file_path_spans}")

    doc_dir = target_path.parent
    skill_root = doc_dir.parent

    for path_str in file_path_spans:
        res_from_doc = doc_dir / path_str
        res_from_skill = skill_root / path_str
        print(f"Path `{path_str}`:")
        print(f"  - Relative to document ({doc_dir}): exists? {res_from_doc.exists()} ({res_from_doc})")
        print(f"  - Relative to skill root ({skill_root}): exists? {res_from_skill.exists()} ({res_from_skill})")

    print("\n=== AUDIT 3: MARKDOWN HYPERLINKS & ANCHORS ===")
    md_links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", content)
    print(f"Active markdown links `[text](target)` found: {len(md_links)}")
    if not md_links:
        print("  NOTICE: File contains ZERO active markdown links. Entire document relies on unlinked text/code spans.")

    headings = [line for line in lines if line.startswith("#")]
    print(f"\nFound {len(headings)} headings:")
    for h in headings:
        # GFM slug generation simulation
        level = len(re.match(r"^#+", h).group(0))
        htext = h[level:].strip()
        slug = re.sub(r"[^\w\s-]", "", htext.lower())
        slug = re.sub(r"[\s]+", "-", slug)
        print(f"  Level {level}: '{htext}' -> Anchor Slug: #{slug}")
        if "`" in h:
            print(f"    WARNING: Heading contains inline backticks: '{htext}'")
        if htext.endswith(":"):
            print(f"    WARNING: Heading ends with trailing colon: '{htext}'")

    print("\n=== AUDIT 4: CROSS-FILE REFERENCES ACROSS SKILL ===")
    refs_to_thumb = []
    for f in (skill_root / "references").glob("*.md"):
        txt = f.read_text(encoding="utf-8")
        if "thumbnail-publishing-kit" in txt:
            for lno, l in enumerate(txt.splitlines(), 1):
                if "thumbnail-publishing-kit" in l:
                    refs_to_thumb.append((f.name, lno, l.strip()))
    for lno, l in enumerate((skill_root / "SKILL.md").read_text(encoding="utf-8").splitlines(), 1):
        if "thumbnail-publishing-kit" in l:
            refs_to_thumb.append(("SKILL.md", lno, l.strip()))

    print(f"Found {len(refs_to_thumb)} references to thumbnail-publishing-kit across skill:")
    for fn, lno, l in refs_to_thumb:
        print(f"  {fn}:{lno} -> {l}")

if __name__ == "__main__":
    main()

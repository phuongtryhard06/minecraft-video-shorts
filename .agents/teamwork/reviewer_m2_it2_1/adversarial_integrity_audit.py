import re
import hashlib
import os

# 1. SHA256 Parity
with open('README.md', 'rb') as f1, open('README.en.md', 'rb') as f2:
    b1 = f1.read()
    b2 = f2.read()
h1 = hashlib.sha256(b1).hexdigest()
h2 = hashlib.sha256(b2).hexdigest()

print(f"README.md SHA256:    {h1}")
print(f"README.en.md SHA256: {h2}")
assert h1 == h2, "SHA256 mismatch between README.md and README.en.md"
assert b1 == b2, "Byte mismatch between README.md and README.en.md"
print("Parity Check: PASS (Identical bytes)")

# 2. thumbnail-publishing-kit.md Section 7 & Section 8 nesting
tpk_path = 'skills/directing-stickman-videos/references/thumbnail-publishing-kit.md'
with open(tpk_path, 'r', encoding='utf-8') as f:
    tpk_content = f.read()
    tpk_lines = tpk_content.splitlines()

# Find Section 7 and Section 8 lines
sec7_idx = None
sec8_idx = None
for i, line in enumerate(tpk_lines):
    if line.startswith('## 7. Publishing Artifact Packaging'):
        sec7_idx = i
    elif line.startswith('## 8. Anti-Artifact & Voxel Enforcement Rules'):
        sec8_idx = i

assert sec7_idx is not None, "Section 7 not found"
assert sec8_idx is not None, "Section 8 not found"
assert sec7_idx < sec8_idx, "Section 7 must appear before Section 8"

print(f"Section 7 line: {sec7_idx + 1}")
print(f"Section 8 line: {sec8_idx + 1}")

# Check fences between Section 7 and Section 8
code_blocks = []
current_fence = None
fence_start = None
for i in range(sec7_idx, sec8_idx):
    line = tpk_lines[i]
    m = re.match(r'^(`{3,})', line.strip())
    if m:
        fence = m.group(1)
        if current_fence is None:
            current_fence = fence
            fence_start = i
            print(f"  Opened outer code block at line {i+1} with {len(fence)} backticks: {line.strip()[:20]}")
        else:
            if len(fence) >= len(current_fence):
                print(f"  Closed code block at line {i+1} with {len(fence)} backticks (required {len(current_fence)}): {line.strip()[:20]}")
                code_blocks.append((fence_start, i, len(current_fence)))
                current_fence = None
            else:
                print(f"  Inner fence at line {i+1} with {len(fence)} backticks (ignored because outer is {len(current_fence)}): {line.strip()[:20]}")

assert current_fence is None, f"Unclosed code fence in Section 7! Outer fence of length {len(current_fence)} was not closed before Section 8!"
print("Section 7 & 8 Code Block Nesting: PASS (Cleanly closed, Section 8 is outside any code block)")

# 3. Check Section 8 contents
sec8_text = "\n".join(tpk_lines[sec8_idx:])
assert "Zero 2D Flat Drawing Residue" in sec8_text, "Missing Zero 2D Flat Drawing Residue in Section 8"
assert "Zero Legacy Pipeline Residue" in sec8_text, "Missing Zero Legacy Pipeline Residue in Section 8"
assert "Zero Color Hex/RGB Code Injections" in sec8_text, "Missing Zero Color Hex/RGB Code Injections in Section 8"
print("Section 8 Content Integrity: PASS (All rules intact)")

# 4. Check for any banned stickman terms in the 4 files
banned_patterns = [
    r'\bstickman\b', r'\bstickmen\b', r'\bstick-figure\b', r'\bstick figure\b',
    r'\bautopilot\b', r'\bcasually explained\b', r'\balan becker\b',
    r'\boversimplified\b', r'\b火柴人\b', r'\b全自动模式\b', r'\b圆白头\b', r'\b极简线稿风\b'
]

files_to_check = ['README.md', 'README.en.md', 'README.zh-CN.md', tpk_path]
violations = []
for fpath in files_to_check:
    with open(fpath, 'r', encoding='utf-8') as f:
        c = f.read()
    for pat in banned_patterns:
        matches = re.finditer(pat, c, re.IGNORECASE)
        for m in matches:
            violations.append(f"{fpath}:{m.start()} matched '{m.group(0)}'")

assert len(violations) == 0, f"Banned patterns found: {violations}"
print("Zero Residue Audit: PASS (No banned stickman keywords)")

# 5. Check Line 41 Nav Links & Targets
for rpath in ['README.md', 'README.en.md', 'README.zh-CN.md']:
    with open(rpath, 'r', encoding='utf-8') as f:
        rlines = f.readlines()
    nav_line = [l for l in rlines if ('Quickstart' in l or '快速上手' in l) and l.startswith('[')][0]
    links = re.findall(r'\[([^\]]+)\]\((#[^)]+)\)', nav_line)
    assert len(links) == 6, f"Expected 6 nav links in {rpath}, got {len(links)}"
    full_text = "".join(rlines)
    for title, href in links:
        aid = href[1:]
        # Must have exact explicit anchor tag
        anchor_tag = f'<a id="{aid}">'
        assert anchor_tag in full_text, f"Missing explicit anchor tag {anchor_tag} in {rpath} for {title}"

print("Dual-Resilient Anchors: PASS (All 6 nav links have explicit <a id='...'> anchors)")
print("\nALL ADVERSARIAL INTEGRITY AUDITS PASSED!")

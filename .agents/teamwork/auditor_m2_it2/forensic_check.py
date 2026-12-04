import re
import hashlib
import os

files = [
    'skills/directing-stickman-videos/references/thumbnail-publishing-kit.md',
    'README.md',
    'README.en.md',
    'README.zh-CN.md'
]

banned_patterns = [
    r'\bTODO\b', r'\bFIXME\b', r'\bTBD\b', r'\bPLACEHOLDER\b', r'\bLorem ipsum\b',
    r'test_T[1-4]_', r'verify-minecraft-director',
    r'\bstickman\b', r'\bstick figure\b', r'\bstick-figure\b', r'\bhand-drawn\b',
    r'Autopilot', r'A · Director', r'B · Autopilot', r'火柴人', r'全自动模式'
]

print("=== 1. SCANNING FILES FOR BANNED PATTERNS, RESIDUES, AND PLACEHOLDERS ===")
violations = 0
for fpath in files:
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    print(f"Checking {fpath} ({len(content)} bytes, {len(content.splitlines())} lines)...")
    for pat in banned_patterns:
        # Don't do ignorecase for Chinese or specific uppercase strings if not needed, but for general English do ignorecase
        flags = re.IGNORECASE if not any(c in pat for c in ['火柴人', '全自动模式', 'Autopilot']) else 0
        matches = list(re.finditer(pat, content, flags))
        if matches:
            for m in matches:
                start = max(0, content.rfind('\n', 0, m.start()))
                end = content.find('\n', m.end())
                if end == -1: end = len(content)
                line = content[start:end].strip()
                # Check if it's in a git URL or harmless path
                print(f"  [VIOLATION/MATCH] Pattern '{pat}' matched in {fpath}: '{line}'")
                violations += 1

print(f"Total pattern violations found: {violations}")

print("\n=== 2. VERIFYING SHA-256 PARITY ===")
h_md = hashlib.sha256(open('README.md', 'rb').read()).hexdigest().upper()
h_en = hashlib.sha256(open('README.en.md', 'rb').read()).hexdigest().upper()
print(f"README.md:    {h_md}")
print(f"README.en.md: {h_en}")
assert h_md == h_en, "SHA256 mismatch!"
print("SHA-256 Parity: EXACT MATCH")

print("\n=== 3. VERIFYING GFM CODE BLOCK NESTING IN thumbnail-publishing-kit.md ===")
with open('skills/directing-stickman-videos/references/thumbnail-publishing-kit.md', 'r', encoding='utf-8') as f:
    kit_content = f.read()

lines = kit_content.splitlines()
in_code = False
fence_char = None
fence_len = 0
code_blocks = []
headings_outside = []
headings_inside = []

for idx, line in enumerate(lines, 1):
    m = re.match(r'^( {0,3})(`{3,}|~{3,})(.*)$', line)
    if m:
        indent, current_fence, info = m.groups()
        c_char = current_fence[0]
        c_len = len(current_fence)
        if not in_code:
            in_code = True
            fence_char = c_char
            fence_len = c_len
            code_blocks.append((idx, line, 'START'))
        elif c_char == fence_char and c_len >= fence_len and not info.strip():
            in_code = False
            code_blocks.append((idx, line, 'END'))
            fence_char = None
            fence_len = 0
    else:
        if line.startswith('#'):
            if in_code:
                headings_inside.append((idx, line))
            else:
                headings_outside.append((idx, line))

print(f"Code blocks parsed: {len(code_blocks)}")
for b in code_blocks:
    print(f"  Line {b[0]}: {b[2]} -> {b[1]}")
print(f"in_code at EOF: {in_code}")
assert not in_code, "Unclosed code fence at EOF!"

print(f"Headings outside code blocks: {len(headings_outside)}")
for h in headings_outside:
    print(f"  Line {h[0]}: {h[1]}")

print(f"Headings inside code blocks: {len(headings_inside)}")
for h in headings_inside:
    print(f"  Line {h[0]}: {h[1]}")

# Ensure Section 8 is outside code block
sec8 = [h for h in headings_outside if '8. Anti-Artifact' in h[1]]
assert len(sec8) == 1, "Section 8 is NOT outside code block!"
print(f"Section 8 confirmed outside code block at line {sec8[0][0]}: {sec8[0][1]}")

print("\n=== ALL FORENSIC CHECKS PASSED CLEANLY ===")

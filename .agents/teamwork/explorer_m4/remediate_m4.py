#!/usr/bin/env python3
"""
remediate_m4.py
Remediation script for Milestone M4 Worker.
Applies surgical cleanups across the 22 files with stickman residue to achieve 131/131 PASS.

Usage:
  python .agents/teamwork/explorer_m4/remediate_m4.py [--apply]
"""

import sys
import re
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent.parent.parent
PROPOSED_EXAMPLES = Path(__file__).resolve().parent / "proposed_examples.md"

def clean_text_general(text: str) -> str:
    cleaned = text
    # Chinese terms
    cleaned = re.sub(r"白底黑火柴人或黑底白火柴人", "Style M1 经典冒险或 Style M2 赛博朋克", cleaned)
    cleaned = re.sub(r"黑底白火柴人", "Style M1 经典体素", cleaned)
    cleaned = re.sub(r"白色火柴人", "3D 体素角色", cleaned)
    cleaned = re.sub(r"火柴人场景", "体素场景与角色", cleaned)
    cleaned = re.sub(r"火柴人", "体素角色", cleaned)
    cleaned = re.sub(r"简笔画", "体素画风", cleaned)

    # Style and character terms
    cleaned = re.sub(r"\bModern\s+Beanie\s+Zeke\b", "Voxel Creator Steve", cleaned, flags=re.I)
    cleaned = re.sub(r"\bAmber\s+Noir\b", "legacy noir", cleaned, flags=re.I)
    cleaned = re.sub(r"\bhollow(?:\s+circular)?\s+heads?\b", "8x8x8 cubic voxel head", cleaned, flags=re.I)
    cleaned = re.sub(r"\bthin\s+black\s+exposed\s+limbs?\b", "4x12x4 voxel limbs", cleaned, flags=re.I)
    cleaned = re.sub(r"\bmitten[\s-]shaped\s+palms?\b", "cubic voxel hands", cleaned, flags=re.I)
    cleaned = re.sub(r"\bStyle\s+1\s+Classic\s+Light/Dark\b", "Style M1 Classic Voxel", cleaned, flags=re.I)
    cleaned = re.sub(r"\bStyle\s+2A\s+Modern\s+Studio\s+Tech\b", "Style M2 Modern Studio Tech", cleaned, flags=re.I)
    cleaned = re.sub(r"\bStyle\s+2B\s+Cinematic\s+Story\b", "Style M3 Cyberpunk BatPunkGirl", cleaned, flags=re.I)

    # General figure / man terms
    cleaned = re.sub(r"\bstick[\s\-_]?figures\b", "voxel characters", cleaned, flags=re.I)
    cleaned = re.sub(r"\bstick[\s\-_]?figure\b", "voxel character", cleaned, flags=re.I)
    cleaned = re.sub(r"\bstickmen\b", "voxel actors", cleaned, flags=re.I)
    cleaned = re.sub(r"\bstickman\b", "minecraft", cleaned, flags=re.I)
    return cleaned

SURGICAL_FIXES = [
    # 1. storyboard-template.md
    ("skills/directing-stickman-videos/references/storyboard-template.md",
     "- [ ] 100% of stickman terms, 2D line art, and legacy style codes are purged.",
     "- [ ] 100% of legacy 2D terms, flat line art, and obsolete style codes are purged."),

    # 2. voice-continuity.md
    ("skills/directing-stickman-videos/references/voice-continuity.md",
     "- [ ] 100% of legacy stickman terms, 2D line-art references, and outdated voice IDs are purged.",
     "- [ ] 100% of legacy 2D terms, flat line-art references, and outdated voice IDs are purged."),

    # 3. mode-execution-boundaries.md
    ("skills/directing-stickman-videos/references/mode-execution-boundaries.md",
     "procedural stickman animation scripts",
     "procedural 2D animation scripts"),
    ("skills/directing-stickman-videos/references/mode-execution-boundaries.md",
     "Confirm 100% absence of stickman terms",
     "Confirm 100% absence of obsolete 2D terms"),

    # 4. amber-noir.md
    ("skills/directing-stickman-videos/references/amber-noir.md",
     "or Amber Noir illustration art",
     "or legacy noir illustration art"),

    # 5. autopilot.md
    ("skills/directing-stickman-videos/references/autopilot.md",
     "mode B of **directing-stickman-videos**",
     "mode B of **directing-minecraft-videos**"),

    # 6. b1-minimal-handdrawn.md
    ("skills/directing-stickman-videos/references/b1-minimal-handdrawn.md",
     "Expressive hand-drawn stick figures with fine",
     "Expressive hand-drawn animated characters with fine"),
    ("skills/directing-stickman-videos/references/b1-minimal-handdrawn.md",
     "## Stick-figure features and acting — B1 only",
     "## Character features and acting — B1 only"),

    # 7. b2-colorful-handdrawn.md
    ("skills/directing-stickman-videos/references/b2-colorful-handdrawn.md",
     "Ordinary round-headed stickmen, sparse dot eyes",
     "Ordinary round-headed animated figures, sparse dot eyes"),

    # 8. b5-accepted-baselines.md
    ("skills/directing-stickman-videos/references/b5-accepted-baselines.md",
     "left anonymous code stickmen / right approved presenter",
     "left anonymous code actors / right approved presenter"),

    # 9. b5-avatar-motion.md
    ("skills/directing-stickman-videos/references/b5-avatar-motion.md",
     "**Left-stage actors are always anonymous stickmen**",
     "**Left-stage actors are always anonymous characters**"),
    ("skills/directing-stickman-videos/references/b5-avatar-motion.md",
     "Anonymous expressive stickmen, clear silhouettes",
     "Anonymous expressive characters, clear silhouettes"),

    # 10. b5-character-explainer.md
    ("skills/directing-stickman-videos/references/b5-character-explainer.md",
     "Turn your favorite avatar into a stickman star.",
     "Turn your favorite avatar into an animated video star."),
    ("skills/directing-stickman-videos/references/b5-character-explainer.md",
     "on a simple stick body",
     "on a simple stylized body"),
    ("skills/directing-stickman-videos/references/b5-character-explainer.md",
     "through energetic anonymous stickmen",
     "through energetic anonymous actors"),
    ("skills/directing-stickman-videos/references/b5-character-explainer.md",
     "always uses anonymous code-animated stickmen;",
     "always uses anonymous code-animated actors;"),

    # 11. b5-left-stage-motion.md
    ("skills/directing-stickman-videos/references/b5-left-stage-motion.md",
     "anonymous left-stage stickmen only",
     "anonymous left-stage actors only"),
    ("skills/directing-stickman-videos/references/b5-left-stage-motion.md",
     "performed the stickman's gag.",
     "performed the character's gag."),
    ("skills/directing-stickman-videos/references/b5-left-stage-motion.md",
     "Direct the anonymous left-stage stickmen as",
     "Direct the anonymous left-stage actors as"),

    # 12. package-lock.json
    ("skills/directing-stickman-videos/package-lock.json",
     '"name": "directing-stickman-videos-runtime"',
     '"name": "directing-minecraft-videos-runtime"'),

    # 13. assets/b1/approved-production-standard.json
    ("skills/directing-stickman-videos/assets/b1/approved-production-standard.json",
     "B1-Stickman-Video-Director-YouTube-Full-v4.mp4",
     "B1-Minecraft-Video-Director-YouTube-Full-v4.mp4"),

    # 14. assets/b5/CREDITS.md
    ("skills/directing-stickman-videos/assets/b5/CREDITS.md",
     "Spider-Man-inspired stickman illustration/rig",
     "Spider-Man-inspired character illustration/rig"),

    # 15. assets/b5/local-baselines/jensen-v13/acceptance.json
    ("skills/directing-stickman-videos/assets/b5/local-baselines/jensen-v13/acceptance.json",
     '"left_cast": "Anonymous code stickmen, not the right-side celebrity"',
     '"left_cast": "Anonymous code actors, not the right-side celebrity"'),

    # 16. assets/b5/local-baselines/jensen-v13/README.md
    ("skills/directing-stickman-videos/assets/b5/local-baselines/jensen-v13/README.md",
     "The left actors remain anonymous stickmen using story-specific force/contact comedy.",
     "The left actors remain anonymous characters using story-specific force/contact comedy."),

    # 17. examples/b1/project.json
    ("skills/directing-stickman-videos/examples/b1/project.json",
     '"Start with a stick figure."',
     '"Start with a simple figure."'),
]

DOC_FILES = [
    "docs/superpowers/plans/2026-08-03-multilingual-readme-showcase.md",
    "docs/superpowers/plans/2026-08-03-stickman-video-director-implementation.md",
    "docs/superpowers/specs/2026-08-03-readme-showcase-localization-design.md",
    "docs/superpowers/specs/2026-08-03-stickman-video-director-design.md"
]

def execute(apply_changes: bool = False):
    print("=== Step 1: Deploy proposed_examples.md to references/examples.md ===")
    ex_target = WORKSPACE_ROOT / "skills/directing-stickman-videos/references/examples.md"
    if not PROPOSED_EXAMPLES.exists():
        print(f"Error: {PROPOSED_EXAMPLES} not found!")
        return
    ex_content = PROPOSED_EXAMPLES.read_text(encoding="utf-8")
    if apply_changes:
        ex_target.write_text(ex_content, encoding="utf-8")
        print(f"  [APPLIED] Wrote proposed_examples.md -> {ex_target}")
    else:
        print(f"  [DRY-RUN] Would overwrite {ex_target} with {len(ex_content)} chars")

    print("\n=== Step 2: Apply Surgical Replacements Across 17 Files ===")
    for rel_path, target, replacement in SURGICAL_FIXES:
        p = WORKSPACE_ROOT / rel_path
        if not p.exists():
            print(f"  [WARNING] File not found: {p}")
            continue
        content = p.read_text(encoding="utf-8")
        if target not in content:
            print(f"  [SKIPPED] Target snippet not found in {rel_path}: '{target[:30]}...'")
            continue
        new_content = content.replace(target, replacement)
        if apply_changes:
            p.write_text(new_content, encoding="utf-8")
            print(f"  [APPLIED] Replaced in {rel_path}: '{target[:30]}' -> '{replacement[:30]}'")
        else:
            print(f"  [DRY-RUN] Would replace in {rel_path}: '{target[:30]}' -> '{replacement[:30]}'")

    print("\n=== Step 3: Clean Documentation Residue in docs/ ===")
    for doc_rel in DOC_FILES:
        p = WORKSPACE_ROOT / doc_rel
        if not p.exists():
            print(f"  [WARNING] File not found: {p}")
            continue
        content = p.read_text(encoding="utf-8")
        cleaned = clean_text_general(content)
        if apply_changes:
            p.write_text(cleaned, encoding="utf-8")
            print(f"  [APPLIED] Cleaned {doc_rel}")
        else:
            print(f"  [DRY-RUN] Would clean {doc_rel}")

if __name__ == "__main__":
    apply_mode = "--apply" in sys.argv
    print(f"Running remediation script in {'APPLY' if apply_mode else 'DRY-RUN'} mode...")
    execute(apply_changes=apply_mode)

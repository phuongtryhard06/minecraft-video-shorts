## 2026-11-11T18:35:08Z
You are explorer_m3_3 (Milestone M3 Cross-Reference Consistency & Residue Explorer).
Working directory: d:\du_an\stickman-video-director
State folder: d:\du_an\stickman-video-director\.agents\teamwork\explorer_m3_3

MANDATORY INPUTS:
- Read ORIGINAL_REQUEST.md: d:\du_an\stickman-video-director\.agents\teamwork\ORIGINAL_REQUEST.md
- Read SCOPE.md: d:\du_an\stickman-video-director\.agents\teamwork\orchestrator_gen3\SCOPE.md

CRITICAL CONSTRAINTS:
- DO NOT modify source or reference files directly. You are a read-only exploration agent.
- DO NOT read test source code under `tests/` to understand expected behavior before implementing. Derive requirements strictly from ORIGINAL_REQUEST.md, SCOPE.md, and existing converted skill files.
- Deliver your findings in `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m3_3\handoff.md`.

MISSION:
Investigate cross-reference consistency, naming contracts, TOC anchors, and residue hazards across the entire repository with specific focus on Milestone M3 deliverables:
1. Examine references between `SKILL.md`, `README.md`, `thumbnail-publishing-kit.md`, and the target files (`prompt-templates.md`, `sample-storyboard.md`).
2. Identify all references, anchors, and table-of-contents links pointing to or from `prompt-templates.md` and `sample-storyboard.md`.
3. Check for any residue pitfalls:
   - Stickman keywords: `stickman`, `stick figure`, `stick figures`, `stick-figure`, `stickmen`, `black lines`, `2d minimalist`, etc.
   - Dialogue bubbles, comic bubbles, speech bubbles, text boxes on screen (must be strictly audio voiceover / kinetic subtitles).
   - Format and heading conventions across all 10 previously completed reference files.
4. Establish clear interface contracts and verification criteria that Worker, Reviewers, Challengers, and Forensic Auditor must uphold for M3.

Update `progress.md` in your state folder during execution and write `handoff.md` when complete. Then notify orchestrator via send_message.

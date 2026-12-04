# Worker Dispatch — Milestone M2 Iteration 2

## Assigned Milestone
Milestone M2: Documentation & Publishing Kit Iteration 2 (Link & Code Fence Remediation)

## Owned Files (Exclusive Write Ownership)
1. `skills/directing-stickman-videos/references/thumbnail-publishing-kit.md`
2. `README.md`
3. `README.en.md`
4. `README.zh-CN.md`

## Mandate & Requirements
Implement the exact fixes recommended by Explorers 1, 2, and 3:
1. **`thumbnail-publishing-kit.md`**:
   - Apply the fixes from `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m2_it2_3\handoff.md` and `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m2_it2_3\proposed_thumbnail-publishing-kit.md`.
   - Upgrade the outer code block in Section 7 from 3 backticks (` ```markdown `) to 4 backticks (` ````markdown ` and ` ```` `) so that inner 3-backtick prompt blocks do not prematurely terminate Section 7 and swallow Section 8.
   - Fix the relative link `references/style-catalog.md` to sibling `style-catalog.md`.
   - Add Table of Contents and sibling links.
2. **`README.md` and `README.en.md`**:
   - Apply the dual-resilient anchor fix from `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m2_it2_1\handoff.md`.
   - Ensure Line 41 navigation links resolve properly in both GitHub and local previewers by adding explicit anchor targets or standardized slug URLs.
   - Maintain byte-for-byte SHA256 parity between `README.md` and `README.en.md`.
3. **`README.zh-CN.md`**:
   - Apply the drop-in fix for Line 41 navigation links from `d:\du_an\stickman-video-director\.agents\teamwork\explorer_m2_it2_2\handoff.md`.
   - Ensure all 6 navigation links target the exact heading slugs:
     `[快速上手](#快速上手与操作指令) · [三大核心画风详解](#三大核心画风详解与提示词实战) · [双阶段导演工作流](#双阶段导演工作流契约) · [高完播心跳叙事引擎](#1-5-段高完播心跳叙事引擎-the-5-stage-heartbeat-engine) · [封面与发布工具包](#高点击率封面与发布工具包) · [常见问题 (FAQ)](#常见问题解答-faq)`
   - Also add explicit HTML anchor tags `<a id="..."></a>` above target headings if recommended to guarantee 100% resolution across all sluggers.

## CRITICAL INTEGRITY WARNING (VERBATIM)
DO NOT CHEAT. All implementations must be genuine. DO NOT hardcode test results, create dummy/facade implementations, or circumvent the intended task. A teamwork_auditor will independently verify your work. Integrity violations WILL be detected and your work WILL be rejected.

CRITICAL CONSTRAINT: You must NOT read test source code (`tests/`) to understand expected behaviour before implementing.

## Verification
Run `python tests/verify-minecraft-director.py` to confirm that all test assertions continue to pass (at least 106 tests) and zero new regressions are introduced.
Deliver your report to `d:\du_an\stickman-video-director\.agents\teamwork\worker_m2_it2\handoff.md`.
Notify the orchestrator via send_message when complete.

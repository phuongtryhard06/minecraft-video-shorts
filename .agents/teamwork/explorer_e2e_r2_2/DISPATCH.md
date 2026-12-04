# Dispatch for explorer_e2e_r2_2

Remediation design for embedded validators and scanner hardening (`PromptContractValidator`, `StoryboardValidator`, `StickmanScanner`). Must review auditor_e2e_1, reviewer_e2e_1/2, and challenger_e2e_2 handoffs.


## 2026-11-11T15:13:19Z
[Message] timestamp=2026-11-11T15:13:19Z sender=dc3d9633-e3ca-4900-859d-985089bb170e priority=MESSAGE_PRIORITY_HIGH content=You are explorer_e2e_r2_2, an exploration subagent (teamwork_explorer) for Iteration 2 of the E2E Testing Track of the Minecraft Video Director project.
Working directory: d:\du_an\stickman-video-director
State folder: d:\du_an\stickman-video-director\.agents\teamwork\explorer_e2e_r2_2
Parent Orchestrator Conv ID: dc3d9633-e3ca-4900-859d-985089bb170e

MANDATORY FIRST STEP:
Read these authoritative files:
- ORIGINAL_REQUEST.md: d:\du_an\stickman-video-director\.agents\teamwork\ORIGINAL_REQUEST.md
- PROJECT.md: d:\du_an\stickman-video-director\.agents\teamwork\PROJECT.md
- SCOPE.md: d:\du_an\stickman-video-director\.agents\teamwork\sub_orch_e2e\SCOPE.md
- DEAD_ENDS.md: d:\du_an\stickman-video-director\.agents\teamwork\sub_orch_e2e\DEAD_ENDS.md
- GATE_STATUS.md: d:\du_an\stickman-video-director\.agents\teamwork\sub_orch_e2e\GATE_STATUS.md
- FULL AUDIT EVIDENCE REPORT: d:\du_an\stickman-video-director\.agents\teamwork\auditor_e2e_1\handoff.md
- Reviewer reports: d:\du_an\stickman-video-director\.agents\teamwork\reviewer_e2e_1\handoff.md, d:\du_an\stickman-video-director\.agents\teamwork\reviewer_e2e_2\handoff.md
- Challenger reports: d:\du_an\stickman-video-director\.agents\teamwork\challenger_e2e_1\handoff.md, d:\du_an\stickman-video-director\.agents\teamwork\challenger_e2e_2\handoff.md
- Current code: d:\du_an\stickman-video-director\tests\verify-minecraft-director.py

MISSION:
Design the architectural hardening of the embedded parsers and validators in `tests/verify-minecraft-director.py`:
1. `StoryboardValidator`:
   - Add duration math validation (total duration must equal shot count * shot duration).
   - Add chronological timestamp continuity validation (`[00:00–00:10]`, `[00:10–00:20]`, etc.).
   - Add voiceover word rate validation (18–25 words per 10s shot / 120–150 WPM).
   - Add 8-column storyboard table validation (Shot ID, Narrative Stage, Voxel Scene, Character Blocking, Camera Motion, English Voiceover, Kinetic Subtitle, Synchronized SFX & BGM).
   - Replace naive safe-zone substring checks with coordinate and percentage-based parsing (detecting `y > 75%`, `lower-third`, `bottom-third` safe zone collisions).
2. `PromptContractValidator`:
   - Harden hex/RGB detection regex to catch 3-digit hex (`#FFF`), 8-digit hex (`#FFFFFFFF`), `rgb(...)`, `rgba(...)`.
   - Prevent false-positives on markdown section anchor links (e.g. `[heading](#heading)`).
3. `StickmanScanner`:
   - Expand regex patterns to catch plurals and spacing variants: `stickmen`, `stick figures`, `stick-figures`, `stick man`, `stick_figure`, `stickfigure`.
   - Ensure `scan_workspace()` actively includes `CHINESE_BANNED_TERMS` in its scan.

Deliver your complete architectural hardening specifications in:
d:\du_an\stickman-video-director\.agents\teamwork\explorer_e2e_r2_2\handoff.md
Update progress.md during work, and notify me via send_message when done.

# CapCut-style Editor Coordination

This is a workspace handoff for the active Antigravity team.

## Current implementation

Codex is expanding the `CapCut Editing Package` tab into an in-app editing workspace. The work is limited to these files:

- `ui/public/index.html`
- `ui/public/capcut.js`
- `ui/public/capcut.css`
- `ui/server.js` (CapCut media upload and project-manifest routes)

The editor provides a per-scene media bin, preview monitor, V1 video / V2 image overlay / A1 voice / A2 music / A3 SFX / T1 text tracks, drag-to-place and drag-to-reposition, timeline seek/playback, split and trim controls, autosave, and JSON/CSV handoff for manual finishing in CapCut.

## Coordination request

Please read this note before changing the four files above. If Antigravity is adding render or scene-generation features, coordinate at the project-manifest boundary: each timeline clip has `assetId`, `assetName`, `assetUrl`, `assetPath`, `kind`, `track`, `start`, `duration`, and `trimStart`; each scene stores `assets.video`, `assets.image`, and `assets.audio`.

Avoid duplicating the CapCut editor UI. Keep existing video-rendering and Blender work independent unless the user asks to connect the render output directly to this media bin.

## Communication status

The Antigravity chat could not be reached through this session's computer-control bridge, so this shared-workspace note is the handoff. The user asked the active Antigravity AI to coordinate and avoid duplicate work.

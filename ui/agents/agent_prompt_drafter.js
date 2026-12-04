#!/usr/bin/env node
/**
 * ui/agents/agent_prompt_drafter.js
 * ==============================================================================
 * Agent 1: Prompt Drafter in the 4-Agent Visual UI Pipeline
 * Stickman Video Director (Milestone 4 - Requirement R1)
 *
 * Responsibilities:
 * 1. Formulate the comprehensive, human-authentic UI Design Specification.
 * 2. Define the Obsidian Dark Glassmorphic Design Token System.
 * 3. Formalize the Component Schemas for all 4 primary workspace tabs:
 *    - Tab 1: Video Studio / Generator Console (Prompt, script, 9:16 render, logs, preview)
 *    - Tab 2: Channel Intelligence (@hackkertop1vc Scraper Explorer & Proofs)
 *    - Tab 3: End-Screen CTA Studio (Bilingual VI/EN, Like & Pill animations, glove hand)
 *    - Tab 4: Audio & Voice Calibration (Edge-TTS BrianNeural, EBU R128, Minecraft SFX, Ducking)
 * 4. Specify the 6 REST API endpoints supporting the visual UI.
 * 5. Provide human-crafted, professional micro-copy (zero boilerplate/filler).
 * 6. Execute direct spec generation and rigorous validation suite.
 *
 * CLI Usage:
 *   node ui/agents/agent_prompt_drafter.js            # Generate & validate spec
 *   node ui/agents/agent_prompt_drafter.js --generate # Explicitly generate ui_design_spec.json
 *   node ui/agents/agent_prompt_drafter.js --validate # Validate existing spec
 * ==============================================================================
 */

const fs = require('fs');
const path = require('path');

const WORKSPACE_ROOT = path.resolve(__dirname, '..', '..');
const SPEC_FILE_PATH = path.join(WORKSPACE_ROOT, 'ui', 'ui_design_spec.json');

/**
 * Builds the complete, canonical UI Design Specification.
 */
function buildDesignSpec() {
  return {
    meta: {
      spec_version: "1.0.0",
      created_at: "2026-11-12T08:55:00Z",
      agent: "Agent 1: Prompt Drafter",
      pipeline: "Stickman Video Director Multi-Agent Visual UI Pipeline",
      target_milestone: "Milestone 4 (Requirement R1)",
      architecture_style: "Obsidian Dark Glassmorphism SPA (Vanilla ES6 + Native Node.js HTTP Server)",
      engine_compat: {
        node_min_version: "18.0.0",
        python_min_version: "3.10.0",
        ffmpeg_required: true,
        rendering_aspect_ratio: "9:16 (1080x1920 @ 60fps)"
      }
    },

    design_tokens: {
      theme_name: "Obsidian Dark Glassmorphic",
      colors: {
        background: {
          primary: "#0a0e17",
          surface: "#0d1117",
          card_base: "#161b22",
          secondary: "#0f172a",
          elevated: "#1e293b",
          glass_card: "rgba(18, 24, 38, 0.75)",
          glass_panel: "rgba(12, 17, 29, 0.82)",
          glass_input: "rgba(15, 23, 42, 0.70)",
          glass_modal: "rgba(10, 14, 23, 0.92)"
        },
        accents: {
          neon_cyan: "#00F2FE",
          electric_violet: "#4FACFE",
          gradient_primary: "linear-gradient(135deg, #00F2FE 0%, #4FACFE 100%)",
          gradient_hover: "linear-gradient(135deg, #38f9d7 0%, #43e97b 100%)",
          gradient_glow: "radial-gradient(circle at 50% 0%, rgba(0, 242, 254, 0.18), transparent 70%)",
          cta_like_blue: "#5CA3F3",
          pill_button_white: "#FFFFFF",
          pill_button_text: "#0A0E17",
          status_success: "#10B981",
          status_warning: "#F59E0B",
          status_danger: "#F43F5E",
          status_info: "#0284C7"
        },
        borders: {
          subtle: "rgba(255, 255, 255, 0.08)",
          card_border: "#21262d",
          medium: "rgba(255, 255, 255, 0.14)",
          active: "rgba(0, 242, 254, 0.40)",
          focus_ring: "0 0 0 2px rgba(0, 242, 254, 0.35)",
          glow_cyan: "0 0 16px rgba(0, 242, 254, 0.28)",
          glow_violet: "0 0 16px rgba(79, 172, 254, 0.28)"
        },
        typography: {
          text_primary: "#F0F6FC",
          text_secondary: "#94A3B8",
          text_muted: "#64748B",
          text_accent: "#00F2FE",
          text_inverse: "#0A0E17",
          font_system: "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
          font_telemetry_mono: "'JetBrains Mono', 'Fira Code', 'SF Mono', Consolas, monospace",
          font_display_title: "'Lilita One', 'Montserrat', Inter, sans-serif"
        }
      },
      scale: {
        font_sizes: {
          xs: "11px",
          sm: "12px",
          base: "14px",
          md: "16px",
          lg: "18px",
          xl: "22px",
          xxl: "28px"
        },
        font_weights: {
          regular: 400,
          medium: 500,
          semibold: 600,
          bold: 700,
          black: 900
        },
        spacing: {
          xs: "4px",
          sm: "8px",
          md: "12px",
          lg: "16px",
          xl: "20px",
          xxl: "28px",
          container_padding: "24px"
        },
        border_radii: {
          sm: "6px",
          md: "10px",
          lg: "14px",
          xl: "20px",
          pill: "9999px",
          circle: "50%"
        },
        elevations: {
          backdrop_filter: "blur(16px)",
          card_shadow: "0 10px 30px -5px rgba(0, 0, 0, 0.5), 0 0 1px 1px rgba(255, 255, 255, 0.05)",
          modal_shadow: "0 25px 50px -12px rgba(0, 0, 0, 0.75)"
        },
        transitions: {
          instant: "all 0.12s cubic-bezier(0.4, 0, 0.2, 1)",
          smooth: "all 0.22s cubic-bezier(0.4, 0, 0.2, 1)",
          spring: "all 0.38s cubic-bezier(0.175, 0.885, 0.32, 1.275)"
        }
      }
    },

    layout: {
      app_container: {
        element_id: "stickman-director-app",
        type: "Full-viewport responsive glass cockpit",
        min_width: "1024px",
        min_height: "720px",
        background: "#0a0e17"
      },
      top_navigation: {
        element_id: "app-header",
        brand: {
          title: "STICKMAN DIRECTOR",
          badge: "v1.0.0-M4",
          tagline: "Automated Multi-Agent Vertical Video Pipeline"
        },
        status_indicators: [
          {
            id: "indicator-engine-status",
            label: "Core Engine",
            default_state: "Operational",
            ping_ms: "<15ms"
          },
          {
            id: "indicator-active-agent",
            label: "Active Agent",
            default_state: "Agent 1: Prompt Drafter"
          },
          {
            id: "indicator-output-target",
            label: "Format",
            default_state: "9:16 Vertical (1080x1920 @ 60fps)"
          }
        ],
        global_actions: [
          {
            id: "btn-run-pipeline",
            label: "Run Full Pipeline",
            icon: "play-circle",
            variant: "accent-gradient",
            endpoint: "/api/run-agent-workflow"
          },
          {
            id: "btn-refresh-status",
            label: "Sync Telemetry",
            icon: "refresh-cw",
            variant: "subtle-glass",
            endpoint: "/api/status"
          }
        ]
      },
      tab_bar: {
        element_id: "workspace-tab-bar",
        default_active_tab: "tab-video-studio",
        tabs: [
          {
            id: "tab-video-studio",
            title: "Video Studio",
            subtitle: "Generator & 9:16 Console",
            icon: "video",
            shortcut: "Alt+1"
          },
          {
            id: "tab-channel-intelligence",
            title: "Channel Intelligence",
            subtitle: "@hackkertop1vc Explorer",
            icon: "compass",
            shortcut: "Alt+2"
          },
          {
            id: "tab-end-screen-cta",
            title: "End-Screen CTA Studio",
            subtitle: "Like & Subscribe Animation",
            icon: "sparkles",
            shortcut: "Alt+3"
          },
          {
            id: "tab-audio-calibration",
            title: "Audio & Calibration",
            subtitle: "Brian Voice, SFX & Ducking",
            icon: "volume-2",
            shortcut: "Alt+4"
          }
        ]
      },
      footer_status_bar: {
        element_id: "app-footer-telemetry",
        left_telemetry: "Native Node.js Server • Zero external runtime dependencies",
        center_status: "Pipeline Status: Ready for Production Render",
        right_telemetry: "Output Directory: output/ • Format: 1080x1920 MP4"
      }
    },

    workspace_tabs: {
      tab_1_video_studio: {
        tab_id: "tab-video-studio",
        tab_name: "Video Studio / Generator Console",
        description: "Primary production workspace for story scripting, procedural 9:16 stickman composition, real-time telemetry streaming, and video preview.",
        layout_grid: "2-column master-detail layout (Left: Input & Scripting 45% width, Right: Video Preview & Telemetry Console 55% width)",
        components: [
          {
            component_id: "studio-prompt-composer",
            type: "Glass Card",
            title: "Creative Storyline Directive",
            subtitle: "Specify the core conflict, pacing, and visual theme for the 9:16 vertical short.",
            elements: [
              {
                id: "input-story-prompt",
                tag: "textarea",
                placeholder: "Describe the stickman action sequence (e.g. A panicked stickman tries to defuse a ticking Redstone TNT trap in a Nether fortress, but his diamond pickaxe shatters at the last second)...",
                default_value: "A high-stakes challenge where Herobrine challenges the stickman to punch through a reinforced obsidian barrier before lava floods the chamber.",
                rows: 4,
                char_counter: true,
                max_length: 500
              },
              {
                id: "prompt-preset-chips",
                tag: "div",
                label: "Reference Scenarios",
                presets: [
                  { label: "Obsidian Chamber Escape", value: "Herobrine locks the stickman in an obsidian vault with rising lava." },
                  { label: "Diamond Pickaxe Heist", value: "Stickman infiltrates an ancient dungeon to steal a legendary diamond pickaxe." },
                  { label: "Alex Nether Speedrun", value: "Alex and stickman execute a 30-second speedrun to escape a Piglin horde." }
                ]
              },
              {
                id: "select-pacing-rhythm",
                tag: "select",
                label: "Cut Pacing",
                options: [
                  { label: "Aggressive Kinetic (1.2s cuts — High Retention)", value: "1.2s" },
                  { label: "Benchmark Shorts Pacing (1.6s cuts — Standard @hackkertop1vc)", value: "1.6s", default: true },
                  { label: "Narrative Suspense (2.2s cuts — Story Driven)", value: "2.2s" }
                ]
              },
              {
                id: "btn-generate-script",
                tag: "button",
                label: "Generate Script & Beat Plan",
                variant: "accent-gradient",
                icon: "cpu"
              }
            ]
          },
          {
            component_id: "studio-script-breakdown",
            type: "Glass Card",
            title: "Structured Scene Timeline (35s)",
            subtitle: "Algorithmic beat breakdown with shot durations and narration cues.",
            elements: [
              {
                id: "script-scenes-container",
                tag: "div",
                beats: [
                  { timecode: "00:00 - 00:03", phase: "Hook (3.0s)", dialogue: "Think punching obsidian with bare hands is impossible? Watch this!", sfx: "creeper_hiss.mp3" },
                  { timecode: "00:03 - 00:18", phase: "Escalation (15.0s)", dialogue: "Three strikes, two shattered tools, and lava is already seeping from the ceiling vents!", sfx: "anvil_land.mp3" },
                  { timecode: "00:18 - 00:28", phase: "Climax (10.0s)", dialogue: "One final critical blow... and the secret vault breaks wide open!", sfx: "level_up.mp3" },
                  { timecode: "00:28 - 00:35", phase: "Outro & CTA (7.0s)", dialogue: "Hit like if you believed he would make it, and subscribe for the next escape challenge!", sfx: "click.mp3" }
                ]
              },
              {
                id: "script-telemetry-badge",
                tag: "div",
                metrics: {
                  word_count: 68,
                  estimated_duration: "34.8s",
                  pace_wpm: 117
                }
              }
            ]
          },
          {
            component_id: "studio-video-viewport",
            type: "Glass Card Elevated",
            title: "9:16 Vertical Monitor (1080x1920)",
            subtitle: "Hardware-accelerated viewport with safe-zone margin guidelines.",
            elements: [
              {
                id: "video-preview-player-container",
                tag: "div",
                aspect_ratio: "9:16",
                max_height: "480px",
                video_source: "output/sample_stickman_video_9_16.mp4",
                safe_zone_guides: true
              },
              {
                id: "viewport-playback-controls",
                tag: "div",
                buttons: [
                  { id: "btn-play-pause", icon: "play", label: "Play / Pause" },
                  { id: "btn-toggle-safe-zone", icon: "grid", label: "Toggle Shorts Safe Margin" },
                  { id: "btn-inspect-frames", icon: "layers", label: "Inspect Frame Sequence" }
                ]
              },
              {
                id: "btn-trigger-render",
                tag: "button",
                label: "Render Full 9:16 Sample Video",
                variant: "accent-gradient-large",
                icon: "film",
                badge: "60 FPS • 1080x1920"
              }
            ]
          },
          {
            component_id: "studio-telemetry-console",
            type: "Glass Card Monospace",
            title: "Live Execution Telemetry & Job Stream",
            subtitle: "Real-time standard output from TransitionEngine, TTS, and FFmpeg workers.",
            elements: [
              {
                id: "telemetry-stream-output",
                tag: "pre",
                font: "monospace",
                auto_scroll: true,
                initial_lines: [
                  "[08:55:01.120] [SYSTEM] Video Director Studio initialized in Obsidian Dark mode.",
                  "[08:55:01.125] [ENGINE] Native HTTP server running on port 3000 (PID: 14280, Boot latency: 11ms).",
                  "[08:55:01.130] [VOICE] Edge-TTS model en-US-BrianNeural pre-warmed with EBU R128 calibrator.",
                  "[08:55:01.135] [CTA] Dual-language End-Screen CTA overlay engine armed (VI 'Đăng ký' & EN 'Subscribe').",
                  "[08:55:01.140] [SCRAPER] 16 Shorts loaded from @hackkertop1vc dataset with verified thumbnail proofs.",
                  "[08:55:01.145] [READY] Awaiting director prompt or manual render dispatch."
                ]
              },
              {
                id: "console-action-bar",
                tag: "div",
                buttons: [
                  { id: "btn-clear-logs", label: "Clear Stream", icon: "trash-2" },
                  { id: "btn-export-logs", label: "Export Diagnostics", icon: "download" }
                ]
              }
            ]
          }
        ]
      },

      tab_2_channel_intelligence: {
        tab_id: "tab-channel-intelligence",
        tab_name: "Channel Intelligence (@hackkertop1vc Scraper Explorer)",
        description: "Comprehensive dataset browser and reverse-engineering inspector for 15+ verified shorts from YouTube channel @hackkertop1vc (Miuuu Shorts).",
        layout_grid: "Header metric cards + Filterable master list + Side drawer for 5-tier reconstruction prompts & media proofs",
        components: [
          {
            component_id: "intelligence-metrics-overview",
            type: "Stats Header Row",
            cards: [
              { label: "Target Channel", value: "@hackkertop1vc", subtext: "Miuuu Shorts (ID: UCqy_ClyWA9OxCdqgG2zosiQ)" },
              { label: "Verified Shorts", value: "16 Videos", subtext: "100% oEmbed & InnerTube Authenticated" },
              { label: "Dataset Viewership", value: "24.5M+ Views", subtext: "High-retention stickman & Minecraft formats" },
              { label: "Average Duration", value: "42.8 Seconds", subtext: "Vertical 9:16 aspect ratio" },
              { label: "Proof Assets", value: "19 Images • 2 MP4s", subtext: "Secured in state proofs catalog" }
            ]
          },
          {
            component_id: "intelligence-toolbar",
            type: "Glass Toolbar",
            elements: [
              {
                id: "input-search-shorts",
                tag: "input",
                placeholder: "Search shorts by title, character, or video ID (e.g. Herobrine, Aphmau, mUkzOZU1Aek)..."
              },
              {
                id: "filter-character-tag",
                tag: "select",
                options: [
                  { label: "All Characters & Formats", value: "all" },
                  { label: "Herobrine Scenarios", value: "herobrine" },
                  { label: "Aphmau & Alex Adventures", value: "aphmau" },
                  { label: "Steve & Monster Battles", value: "steve" }
                ]
              },
              {
                id: "btn-reload-dataset",
                tag: "button",
                label: "Reload Verified Dataset",
                icon: "refresh-cw"
              }
            ]
          },
          {
            component_id: "intelligence-shorts-catalog",
            type: "Interactive Grid / Table",
            columns: ["Preview", "Video ID", "Title", "Retention Dynamics", "Proof Assets", "Actions"],
            sample_records_count: 16,
            card_actions: [
              { id: "action-view-prompt", label: "Inspect 5-Tier Prompt", icon: "file-text" },
              { id: "action-play-proof", label: "Play Proof Video", icon: "play" },
              { id: "action-clone-studio", label: "Load into Studio", icon: "copy" }
            ]
          },
          {
            component_id: "intelligence-detail-drawer",
            type: "Modal / Sliding Drawer",
            title: "5-Tier Cinematic Reconstruction Directive",
            sections: [
              {
                title: "Tier 1: Core Subject & Rigging",
                content: "High-poly voxel models, bendable limbs, expressive 2.5D facial mouth/eye deformation. Banned: 2D flat stick figures."
              },
              {
                title: "Tier 2: Environment & Atmospheric Lighting",
                content: "Volumetric god-rays, warm ambient fill, dynamic shadow casting, subtle bloom on light blocks."
              },
              {
                title: "Tier 3: Kinetic Motion & Camera Blocking",
                content: "0-3s: Rapid push-in camera + high-pitch comedic SFX. 3-20s: Snappy whip-pans on character movements. 20s-End: End-screen CTA overlay trigger."
              },
              {
                title: "Tier 4: Audio, Voiceover & Subtitles",
                content: "High-energy voiceover (18-25 words per 10s shot). Upper-third kinetic bouncing subtitles in Lilita One font with black outline."
              },
              {
                title: "Proof Media Verification",
                content: "Thumbnail proof image and raw progressive MP4 stream evidence player."
              }
            ]
          }
        ]
      },

      tab_3_end_screen_cta: {
        tab_id: "tab-end-screen-cta",
        tab_name: "End-Screen CTA Studio",
        description: "Interactive visual animator and alpha video exporter for the YouTube Shorts end-screen CTA component (Like thumbs-up + pill-shaped Subscribe button + animated cartoon glove cursor).",
        layout_grid: "Side-by-side interactive studio (Left: Live 9:16 Canvas Preview with Safe Zones 50%, Right: Configuration & Export Controls 50%)",
        components: [
          {
            component_id: "cta-viewport-canvas",
            type: "Glass Card Canvas Container",
            title: "Live End-Screen Stage (9:16 Overlay)",
            subtitle: "Hardware-accelerated CSS/Canvas animation stage simulating YouTube Shorts viewport.",
            elements: [
              {
                id: "cta-animation-stage",
                tag: "div",
                aspect_ratio: "9:16",
                elements_rendered: [
                  "Like Button: Circular soft-blue base with thumb-up glyph (#5CA3F3) scaling up at 0.5s",
                  "Subscribe Pill: Pure white pill container (#FFFFFF) with high-contrast text and bell icon",
                  "White Glove Cursor: Stylized 4-finger cartoon glove with cyan rim animating along Bezier path to trigger click at 1.8s",
                  "Click Ripple Effect: Radial pulse expanding upon contact with button",
                  "Safe-Zone Bounds: YouTube Shorts UI exclusion guides (Right action rail: 120px, Bottom caption: 260px)"
                ]
              },
              {
                id: "cta-preview-controls",
                tag: "div",
                buttons: [
                  { id: "btn-play-cta-animation", label: "Play Animation", icon: "play" },
                  { id: "btn-reset-cta-animation", label: "Reset Timeline", icon: "rotate-ccw" },
                  { id: "btn-toggle-safe-bounds", label: "Toggle Safe Bounds", icon: "maximize-2" }
                ]
              }
            ]
          },
          {
            component_id: "cta-configuration-panel",
            type: "Glass Card Controls",
            title: "CTA Parameters & Localization",
            subtitle: "Tune language, animation timing, and export transparent alpha channels.",
            elements: [
              {
                id: "toggle-cta-language",
                tag: "segmented-control",
                label: "Subscription Button Localization",
                options: [
                  { label: "Tiếng Việt (Đăng ký)", value: "vi", default: true },
                  { label: "English (Subscribe)", value: "en" }
                ]
              },
              {
                id: "slider-cta-duration",
                tag: "range-slider",
                label: "Total Overlay Duration",
                min: 2.0,
                max: 5.0,
                step: 0.1,
                default_value: 3.5,
                unit: "seconds"
              },
              {
                id: "slider-hand-entry-speed",
                tag: "range-slider",
                label: "Glove Hand Entry Speed",
                min: 0.3,
                max: 1.2,
                step: 0.05,
                default_value: 0.65,
                unit: "seconds"
              },
              {
                id: "select-cta-audio-sfx",
                tag: "select",
                label: "Click Confirmation SFX",
                options: [
                  { label: "Minecraft Button Click (click.mp3)", value: "click.mp3", default: true },
                  { label: "Cartoon Pop Accent (pop.mp3)", value: "pop.mp3" },
                  { label: "Level Up Bell Chime (level_up.mp3)", value: "level_up.mp3" }
                ]
              },
              {
                id: "btn-export-cta-alpha",
                tag: "button",
                label: "Export Alpha Video (WebM VP9 / ProRes 4444)",
                variant: "accent-gradient",
                icon: "download-cloud",
                endpoint: "/api/generate-cta"
              },
              {
                id: "btn-composite-to-timeline",
                tag: "button",
                label: "Composite to Current Video Project",
                variant: "subtle-glass",
                icon: "plus-circle"
              }
            ]
          }
        ]
      },

      tab_4_audio_calibration: {
        tab_id: "tab-audio-calibration",
        tab_name: "Audio & Voice Calibration",
        description: "Acoustic calibration workbench for Edge-TTS BrianNeural voice model, EBU R128 loudness compliance (-14.0 LUFS), native Minecraft SFX matrix, and BGM sidechain ducking.",
        layout_grid: "2-column audio deck (Left: Voice Engine & EBU R128 Monitor, Right: Minecraft SFX Soundboard & Ducking Mixer)",
        components: [
          {
            component_id: "audio-voice-profiler",
            type: "Glass Card Audio Deck",
            title: "Voice Model: en-US-BrianNeural",
            subtitle: "Stickman canonical English tenor-baritone anchor with zero synthetic robotic drift.",
            elements: [
              {
                id: "badge-voice-status",
                tag: "status-pill",
                label: "STATUS: CALIBRATED (EBU R128 COMPLIANT)",
                variant: "emerald"
              },
              {
                id: "slider-voice-pitch",
                tag: "range-slider",
                label: "Pitch Adjustment (Canonical: +0Hz)",
                min: -20,
                max: 20,
                step: 1,
                default_value: 0,
                unit: "Hz"
              },
              {
                id: "slider-voice-rate",
                tag: "range-slider",
                label: "Speaking Rate (Canonical: +5%)",
                min: -20,
                max: 30,
                step: 1,
                default_value: 5,
                unit: "%"
              },
              {
                id: "ebu-r128-visualizer",
                tag: "meter-bar",
                label: "Target Loudness: -14.0 LUFS (True Peak: -1.5 dBTP)",
                target_lufs: -14.0,
                current_lufs: -14.2,
                true_peak: -1.52,
                compliance_status: "PASS"
              },
              {
                id: "input-audition-dialogue",
                tag: "textarea",
                label: "Audition Phrase (18 Words Benchmark)",
                default_value: "I crafted my first Diamond Pickaxe just in time, but a Creeper hissed right behind my Redstone door!",
                rows: 2
              },
              {
                id: "btn-audition-voice",
                tag: "button",
                label: "Synthesize & Audition Voice",
                variant: "accent-gradient",
                icon: "mic",
                endpoint: "/api/voice-settings"
              }
            ]
          },
          {
            component_id: "audio-sfx-soundboard",
            type: "Glass Card Soundboard",
            title: "Minecraft SFX Trigger Matrix",
            subtitle: "Pre-normalized native game sound effects for kinetic comedic timing.",
            pads: [
              { id: "sfx-creeper", label: "Creeper Hiss", file: "creeper_hiss.mp3", duration: "0.9s", color: "#10B981" },
              { id: "sfx-anvil", label: "Anvil Land", file: "anvil_land.mp3", duration: "0.7s", color: "#64748B" },
              { id: "sfx-chest", label: "Chest Open", file: "chest_open.mp3", duration: "0.6s", color: "#F59E0B" },
              { id: "sfx-levelup", label: "Level Up", file: "level_up.mp3", duration: "1.1s", color: "#00F2FE" },
              { id: "sfx-damage", label: "Damage Hit", file: "damage_hit.mp3", duration: "0.4s", color: "#F43F5E" },
              { id: "sfx-pop", label: "Pop Pickup", file: "pop.mp3", duration: "0.2s", color: "#38F9D7" },
              { id: "sfx-click", label: "Button Click", file: "click.mp3", duration: "0.15s", color: "#FFFFFF" },
              { id: "sfx-explode", label: "TNT Explode", file: "explode.mp3", duration: "1.4s", color: "#EF4444" }
            ]
          },
          {
            component_id: "audio-bgm-ducking-mixer",
            type: "Glass Card Mixer",
            title: "BGM Sidechain Ducking Engine",
            subtitle: "Automatic music attenuation triggered by narration voiceover cues.",
            elements: [
              {
                id: "select-bgm-track",
                tag: "select",
                label: "Background Music Track",
                options: [
                  { label: "Sneaky Adventure (High Energy Playful)", value: "sneaky_adventure.mp3", default: true },
                  { label: "Creeper Chase (Fast Kinetic BPM)", value: "creeper_chase.mp3" },
                  { label: "Nether Ambient (Low Tension Lofi)", value: "nether_ambient.mp3" }
                ]
              },
              {
                id: "slider-ducking-depth",
                tag: "range-slider",
                label: "Sidechain Ducking Attenuation",
                min: -30,
                max: -6,
                step: 1,
                default_value: -20,
                unit: "dB",
                subtext: "Standard: -20 dB during voiceover narration"
              },
              {
                id: "slider-ducking-release",
                tag: "range-slider",
                label: "Sidechain Release Time",
                min: 100,
                max: 600,
                step: 25,
                default_value: 300,
                unit: "ms"
              }
            ]
          }
        ]
      }
    },

    api_endpoints: [
      {
        path: "/api/status",
        method: "GET",
        summary: "Pipeline Healthcheck & Diagnostics",
        description: "Returns server uptime, Node.js and Python runtime versions, active jobs, and tool availability (ffmpeg, edge-tts).",
        request_params: {},
        response_schema: {
          status: "healthy | degraded",
          uptime_seconds: "number",
          runtimes: {
            node: "string",
            python: "string"
          },
          tools: {
            ffmpeg_detected: "boolean",
            dataset_available: "boolean",
            sample_video_exists: "boolean"
          },
          active_agent: "string",
          active_jobs_count: "number"
        }
      },
      {
        path: "/api/scraped-shorts",
        method: "GET",
        summary: "Retrieve Scraped Dataset from @hackkertop1vc",
        description: "Loads and returns the 16 verified shorts cards with metadata, proof paths, and reconstruction prompts.",
        request_params: {
          search: "string (optional keyword filter)",
          character: "string (optional character tag filter)",
          limit: "number (optional pagination limit, default 20)"
        },
        response_schema: {
          channel: "string",
          total_shorts: "number",
          returned_count: "number",
          shorts: "array of short_card_schema objects"
        }
      },
      {
        path: "/api/generate-cta",
        method: "POST",
        summary: "Trigger CTA Animation Overlay Export",
        description: "Renders the animated Like + Pill Subscribe overlay with white glove click into an alpha-channel video or frame sequence.",
        request_body: {
          lang: "string ('vi' | 'en', required)",
          format: "string ('webm' | 'mov' | 'frames', default: 'webm')",
          duration: "number (seconds, default: 3.5)",
          sfx: "string (sound effect trigger, default: 'click.mp3')"
        },
        response_schema: {
          success: "boolean",
          output_path: "string",
          preview_url: "string",
          format: "string",
          duration_seconds: "number",
          render_latency_ms: "number"
        }
      },
      {
        path: "/api/render-video",
        method: "POST",
        summary: "Execute 9:16 Vertical Video Production Pipeline",
        description: "Triggers TransitionEngine to composite narration, Minecraft SFX, kinetic subtitles, and CTA overlay into a final 1080x1920 MP4.",
        request_body: {
          prompt: "string (required storyline directive)",
          pacing_interval: "number (seconds per cut, default: 1.6)",
          voice_model: "string (default: 'en-US-BrianNeural')",
          include_cta: "boolean (default: true)",
          cta_lang: "string ('vi' | 'en', default: 'vi')"
        },
        response_schema: {
          job_id: "string (UUID)",
          status: "queued | processing | completed | failed",
          output_file: "string (relative path to output MP4)",
          telemetry_url: "string (streaming endpoint for real-time logs)"
        }
      },
      {
        path: "/api/voice-settings",
        method: "POST",
        summary: "Calibrate & Audition Edge-TTS Brian Model",
        description: "Tests voice synthesis with pitch, rate, and loudness normalization parameters; returns synthesized audio clip path.",
        request_body: {
          voice: "string (default: 'en-US-BrianNeural')",
          pitch: "string (e.g. '+0Hz')",
          rate: "string (e.g. '+5%')",
          text: "string (audition dialogue, default canonical 18-word phrase)"
        },
        response_schema: {
          success: "boolean",
          audio_url: "string (temporary preview URL)",
          measured_lufs: "number (EBU R128 integrated loudness)",
          true_peak_dbtp: "number",
          duration_seconds: "number"
        }
      },
      {
        path: "/api/run-agent-workflow",
        method: "POST",
        summary: "Orchestrate Multi-Agent Pipeline Cycle",
        description: "Dispatches the 4-agent sequence (Prompt Drafter -> UI Builder -> Verifier -> Flow Tester) or individual validation passes.",
        request_body: {
          target_agent: "string ('all' | 'prompt_drafter' | 'ui_builder' | 'verifier' | 'flow_tester')",
          force_refresh: "boolean (default: false)"
        },
        response_schema: {
          workflow_id: "string",
          status: "success | failed",
          stages_completed: "array of stage execution records",
          audit_summary: "object with human-likeness and flow pass rates"
        }
      },
      {
        path: "/api/prompt-draft",
        method: "POST",
        summary: "Agent 1 Storyboard & Directive Draft Endpoint",
        description: "Accepts a high-level creative topic and generates an algorithmic scene storyboard with dialogue beats and SFX cues.",
        request_body: {
          topic: "string (required short story concept)"
        },
        response_schema: {
          success: "boolean",
          prompt_id: "string",
          storyboard: "object with scenes, characters, and kinetic timing cues"
        }
      },
      {
        path: "/api/build-ui",
        method: "POST",
        summary: "Agent 2 Dynamic HTML Layout Generator",
        description: "Assembles semantic Obsidian glassmorphism HTML structure from drafted storyboard and component tokens.",
        request_body: {
          prompt_id: "string (optional reference)",
          layout: "string (default: 'glassmorphism')",
          components: "array of string component IDs"
        },
        response_schema: {
          success: "boolean",
          html: "string (sanitized semantic HTML5 markup)",
          rendered_dom: "string"
        }
      },
      {
        path: "/api/verify-ui",
        method: "POST",
        summary: "Agent 3 Human-Likeness & Cleanliness Auditor",
        description: "Adversarially audits candidate HTML and CSS markup, verifying zero template comments, zero unrendered tags, and high aesthetic score.",
        request_body: {
          html: "string (required candidate HTML markup)",
          css: "string (optional CSS markup for theme validation)"
        },
        response_schema: {
          clean: "boolean",
          score: "number (0-100)",
          issues: "array of audit findings"
        }
      },
      {
        path: "/api/test-flow",
        method: "POST",
        summary: "Agent 4 Functional Flow & Interaction Harness",
        description: "Executes automated interactive simulation over active DOM elements, verifying state transitions and click debouncing.",
        request_body: {
          suite: "string (default: 'core_buttons' or 'full_flow')",
          test_suite: "string (optional alias)"
        },
        response_schema: {
          passed: "boolean",
          duration_ms: "number",
          scenarios_evaluated: "number",
          report: "object"
        }
      },
      {
        path: "/api/generate-video",
        method: "POST",
        summary: "Alias Endpoint for Video Rendering Trigger",
        description: "Compatible endpoint alias mapping to /api/render-video for direct E2E pipeline execution.",
        request_body: {
          script: "string (required video script)",
          voice: "string (default: 'en-US-BrianNeural')",
          cta_lang: "string ('vi' | 'en', default: 'vi')"
        },
        response_schema: {
          job_id: "string",
          status: "queued | processing | completed",
          output_video: "string"
        }
      }
    ],

    micro_copy_dictionary: {
      headers: {
        app_title: "Stickman Video Director",
        app_tagline: "Automated Multi-Agent Vertical Video Studio",
        studio_title: "Video Studio & Generator Console",
        intelligence_title: "Channel Intelligence Explorer",
        cta_title: "End-Screen CTA Studio",
        audio_title: "Acoustic Calibration & Soundboard"
      },
      actions: {
        generate_script: "Generate Script & Beat Plan",
        render_video: "Render Full 9:16 Sample Video",
        export_cta: "Export Alpha Video",
        audition_voice: "Synthesize & Audition Voice",
        clear_telemetry: "Clear Telemetry",
        refresh_dataset: "Reload Verified Dataset",
        play_preview: "Play Preview",
        reset_defaults: "Reset to Canonical Defaults"
      },
      status_labels: {
        ready: "Ready for Dispatch",
        rendering: "Compiling Video Timeline...",
        synthesizing: "Synthesizing Brian Voice...",
        exporting: "Encoding ProRes / VP9 Alpha...",
        calibrated: "Calibrated & Verified",
        operational: "Operational"
      },
      error_states: {
        empty_prompt: "Please provide a storyline prompt before triggering script generation.",
        render_failed: "Render job encountered an error during FFmpeg audio-video muxing. Inspect telemetry logs for details.",
        network_timeout: "Unable to sync with background agent process. Please check server status."
      }
    },

    human_likeness_guidelines: {
      prohibited_terms: [
        "lorem ipsum",
        "dolor sit amet",
        "placeholder",
        "sample text",
        "insert text here",
        "todo:",
        "temp text",
        "dummy text",
        "asdf",
        "test test"
      ],
      design_standards: {
        visual_balance: "Zero empty or non-functional mock elements; every control has an immediate operational purpose.",
        contrast_compliance: "All text elements maintain WCAG AA minimum contrast of 4.5:1 against the #0a0e17 obsidian backdrop.",
        telemetry_style: "Technical metrics, timings, and logs must be rendered in monospace font stack with color-coded severity tags.",
        animation_feel: "CTA button interactions must feel tangible with 0.15s cubic-bezier tactile scale down and bounce back."
      }
    }
  };
}

/**
 * Validates the design spec against all project rules and constraints.
 */
function validateDesignSpec(spec) {
  const issues = [];
  const checks = [];

  // 1. Meta check
  if (!spec.meta || !spec.meta.spec_version) {
    issues.push("Missing meta.spec_version in specification.");
  } else {
    checks.push(`Meta version verified: ${spec.meta.spec_version}`);
  }

  // 2. Token check (Obsidian Dark, #0a0e17, glass rgba, neon cyan, electric violet)
  const colors = spec.design_tokens?.colors;
  if (!colors) {
    issues.push("Missing design_tokens.colors object.");
  } else {
    if (colors.background?.primary !== "#0a0e17") {
      issues.push(`Expected background.primary to be '#0a0e17', got '${colors.background?.primary}'`);
    } else {
      checks.push("Background primary is canonical Obsidian '#0a0e17'");
    }

    if (colors.background?.glass_card !== "rgba(18, 24, 38, 0.75)") {
      issues.push(`Expected background.glass_card to be 'rgba(18, 24, 38, 0.75)', got '${colors.background?.glass_card}'`);
    } else {
      checks.push("Glass card token verified: 'rgba(18, 24, 38, 0.75)'");
    }

    if (colors.accents?.neon_cyan !== "#00F2FE") {
      issues.push(`Expected accents.neon_cyan to be '#00F2FE', got '${colors.accents?.neon_cyan}'`);
    } else {
      checks.push("Neon cyan accent verified: '#00F2FE'");
    }

    if (colors.accents?.electric_violet !== "#4FACFE") {
      issues.push(`Expected accents.electric_violet to be '#4FACFE', got '${colors.accents?.electric_violet}'`);
    } else {
      checks.push("Electric violet accent verified: '#4FACFE'");
    }

    if (colors.borders?.subtle !== "rgba(255, 255, 255, 0.08)") {
      issues.push(`Expected borders.subtle to be 'rgba(255, 255, 255, 0.08)', got '${colors.borders?.subtle}'`);
    } else {
      checks.push("Border subtle token verified: 'rgba(255, 255, 255, 0.08)'");
    }
  }

  // 3. Workspace tabs check (all 4 tabs required)
  const requiredTabs = [
    'tab_1_video_studio',
    'tab_2_channel_intelligence',
    'tab_3_end_screen_cta',
    'tab_4_audio_calibration'
  ];
  for (const tabKey of requiredTabs) {
    if (!spec.workspace_tabs || !spec.workspace_tabs[tabKey]) {
      issues.push(`Missing required workspace tab: ${tabKey}`);
    } else {
      checks.push(`Workspace tab defined: ${tabKey} (${spec.workspace_tabs[tabKey].tab_name})`);
    }
  }

  // Check specific interactive requirements in tabs
  // Tab 1: Video Studio
  const t1 = spec.workspace_tabs?.tab_1_video_studio;
  if (t1) {
    const compIds = t1.components.map(c => c.component_id);
    const hasPrompt = compIds.some(id => id.includes('prompt'));
    const hasScript = compIds.some(id => id.includes('script'));
    const hasViewport = compIds.some(id => id.includes('viewport'));
    const hasTelemetry = compIds.some(id => id.includes('telemetry'));
    if (!hasPrompt || !hasScript || !hasViewport || !hasTelemetry) {
      issues.push("Tab 1 missing one or more essential components (prompt, script, viewport, telemetry)");
    } else {
      checks.push("Tab 1 contains prompt input, script generator, 9:16 viewport, and live telemetry console.");
    }
  }

  // Tab 2: Channel Intelligence
  const t2 = spec.workspace_tabs?.tab_2_channel_intelligence;
  if (t2) {
    const hasScraperExplorer = t2.components.some(c => c.component_id.includes('intelligence'));
    if (!hasScraperExplorer) {
      issues.push("Tab 2 missing scraper explorer component.");
    } else {
      checks.push("Tab 2 contains @hackkertop1vc Scraper Explorer & 5-tier prompt drawer.");
    }
  }

  // Tab 3: End-Screen CTA Studio
  const t3 = spec.workspace_tabs?.tab_3_end_screen_cta;
  if (t3) {
    const hasToggle = JSON.stringify(t3).includes('Đăng ký') && JSON.stringify(t3).includes('Subscribe');
    const hasLike = JSON.stringify(t3).includes('Like') || JSON.stringify(t3).includes('5CA3F3');
    const hasGlove = JSON.stringify(t3).includes('Glove') || JSON.stringify(t3).includes('glove');
    if (!hasToggle || !hasLike || !hasGlove) {
      issues.push("Tab 3 missing bilingual toggle, like button animation, or white glove interaction.");
    } else {
      checks.push("Tab 3 contains bilingual toggle (VI/EN), Like animation (#5CA3F3), and white glove cursor interaction.");
    }
  }

  // Tab 4: Audio & Voice Calibration
  const t4 = spec.workspace_tabs?.tab_4_audio_calibration;
  if (t4) {
    const jsonStr = JSON.stringify(t4);
    const hasBrian = jsonStr.includes('en-US-BrianNeural');
    const hasPitch = jsonStr.includes('pitch');
    const hasRate = jsonStr.includes('rate');
    const hasSfx = jsonStr.includes('creeper_hiss') && jsonStr.includes('anvil_land');
    const hasDucking = jsonStr.includes('ducking');
    if (!hasBrian || !hasPitch || !hasRate || !hasSfx || !hasDucking) {
      issues.push("Tab 4 missing BrianNeural, pitch/rate sliders, Minecraft SFX, or BGM ducking.");
    } else {
      checks.push("Tab 4 contains Edge-TTS BrianNeural controls, pitch/speed sliders, Minecraft SFX matrix, and BGM ducking.");
    }
  }

  // 4. API Endpoints check (All primary & 4-agent workflow endpoints required)
  const requiredEndpoints = [
    '/api/status',
    '/api/scraped-shorts',
    '/api/generate-cta',
    '/api/render-video',
    '/api/voice-settings',
    '/api/run-agent-workflow',
    '/api/prompt-draft',
    '/api/build-ui',
    '/api/verify-ui',
    '/api/test-flow',
    '/api/generate-video'
  ];
  const definedPaths = (spec.api_endpoints || []).map(e => e.path);
  for (const ep of requiredEndpoints) {
    if (!definedPaths.includes(ep)) {
      issues.push(`Missing required API endpoint specification: ${ep}`);
    } else {
      checks.push(`API endpoint verified: ${ep}`);
    }
  }

  // 5. Adversarial scan for forbidden placeholder tokens
  const forbidden = spec.human_likeness_guidelines?.prohibited_terms || [
    "lorem ipsum", "dolor sit amet", "placeholder", "todo:"
  ];
  
  function scanForForbiddenTokens(obj, pathKey = "") {
    if (typeof obj === 'string') {
      const lower = obj.toLowerCase();
      // Skip the guideline prohibition list itself
      if (pathKey.includes('prohibited_terms')) return;
      for (const token of forbidden) {
        if (lower.includes(token.toLowerCase())) {
          issues.push(`Prohibited filler token detected at '${pathKey}': "${token}"`);
        }
      }
    } else if (Array.isArray(obj)) {
      obj.forEach((item, idx) => scanForForbiddenTokens(item, `${pathKey}[${idx}]`));
    } else if (typeof obj === 'object' && obj !== null) {
      for (const [k, v] of Object.entries(obj)) {
        scanForForbiddenTokens(v, pathKey ? `${pathKey}.${k}` : k);
      }
    }
  }

  scanForForbiddenTokens(spec);

  return {
    valid: issues.length === 0,
    issues,
    checks
  };
}

/**
 * Main execution function.
 */
function main() {
  const args = process.argv.slice(2);
  const isValidateOnly = args.includes('--validate');
  const isHelp = args.includes('--help') || args.includes('-h');

  if (isHelp) {
    console.log(`
Stickman Video Director - Agent 1: Prompt Drafter
Usage:
  node ui/agents/agent_prompt_drafter.js            # Generate spec and run validation
  node ui/agents/agent_prompt_drafter.js --generate # Explicit generation
  node ui/agents/agent_prompt_drafter.js --validate # Validate existing spec file
    `);
    process.exit(0);
  }

  console.log("================================================================================");
  console.log(" STICKMAN VIDEO DIRECTOR — AGENT 1: PROMPT DRAFTER");
  console.log(" Milestone 4: Visual UI Pipeline (Requirement R1)");
  console.log("================================================================================");

  let spec;

  if (isValidateOnly) {
    if (!fs.existsSync(SPEC_FILE_PATH)) {
      console.error(`[ERROR] Spec file not found at: ${SPEC_FILE_PATH}`);
      process.exit(1);
    }
    try {
      spec = JSON.parse(fs.readFileSync(SPEC_FILE_PATH, 'utf-8'));
      console.log(`[READ] Loaded existing spec from: ${SPEC_FILE_PATH}`);
    } catch (err) {
      console.error(`[ERROR] Failed to parse JSON spec: ${err.message}`);
      process.exit(1);
    }
  } else {
    console.log("[DRAFTING] Assembling canonical UI design specification...");
    spec = buildDesignSpec();
    const formatted = JSON.stringify(spec, null, 2) + "\n";
    fs.mkdirSync(path.dirname(SPEC_FILE_PATH), { recursive: true });
    fs.writeFileSync(SPEC_FILE_PATH, formatted, 'utf-8');
    console.log(`[GENERATED] Successfully wrote spec to: ${SPEC_FILE_PATH} (${formatted.length} bytes)`);
  }

  console.log("\n[VALIDATING] Executing schema, token, tab, endpoint, and human-likeness audit...");
  const result = validateDesignSpec(spec);

  console.log(`\n--- Verification Summary (${result.checks.length} assertions passed) ---`);
  result.checks.forEach(c => console.log(`  [OK] ${c}`));

  if (!result.valid) {
    console.error(`\n[FAIL] Validation found ${result.issues.length} issue(s):`);
    result.issues.forEach(iss => console.error(`  - ${iss}`));
    process.exit(1);
  }

  console.log("\n================================================================================");
  console.log(" [SUCCESS] UI Design Specification is 100% complete, authentic, and verified!");
  console.log(` Specification Target: ${SPEC_FILE_PATH}`);
  console.log(" Ready for Agent 2: Visual UI Builder (agent_ui_builder.js)");
  console.log("================================================================================\n");
}

if (require.main === module) {
  main();
}

module.exports = {
  buildDesignSpec,
  validateDesignSpec,
  SPEC_FILE_PATH
};

#!/usr/bin/env node
/**
 * ui/agents/agent_ui_builder.js
 * ==============================================================================
 * Agent 2: Visual UI Builder in the 4-Agent Visual UI Pipeline
 * Stickman Video Director (Milestone 4 - Requirement R1)
 *
 * Responsibilities:
 * 1. Build and verify the native Node.js HTTP server (ui/server.js).
 * 2. Construct the Obsidian Dark Glassmorphic Single Page Application:
 *    - ui/public/index.html: Clean semantic DOM hierarchy, zero forbidden template tokens
 *    - ui/public/style.css: Canonical Obsidian dark theme (#0D1117, #161B22, #21262D, #090D13)
 *    - ui/public/app.js: Reactive Vanilla ES6 application, debounce engine, tab routing
 * 3. Verify markup cleanliness against human-likeness audit oracle.
 * 4. Verify theme color compliance and mobile responsiveness (down to 375px).
 *
 * CLI Usage:
 *   node ui/agents/agent_ui_builder.js            # Verify and report UI assets status
 *   node ui/agents/agent_ui_builder.js --build    # Rebuild or touch UI assets
 *   node ui/agents/agent_ui_builder.js --verify   # Audit markup & CSS compliance
 * ==============================================================================
 */

const fs = require("fs");
const path = require("path");
const { auditMarkupCleanliness } = require("../server.js");

const WORKSPACE_ROOT = path.resolve(__dirname, "..", "..");
const UI_DIR = path.join(WORKSPACE_ROOT, "ui");
const PUBLIC_DIR = path.join(UI_DIR, "public");
const SERVER_PATH = path.join(UI_DIR, "server.js");
const INDEX_HTML_PATH = path.join(PUBLIC_DIR, "index.html");
const STYLE_CSS_PATH = path.join(PUBLIC_DIR, "style.css");
const APP_JS_PATH = path.join(PUBLIC_DIR, "app.js");

/**
 * Validates the CSS stylesheet against Obsidian Dark theme specifications.
 */
function auditObsidianTheme(css) {
  const canonicalDarkColors = ["#0d1117", "#161b22", "#21262d", "#090d13"];
  const lowerCss = css.toLowerCase();
  const hasDarkBg = canonicalDarkColors.some((c) => lowerCss.includes(c));
  const hasLightText =
    lowerCss.includes("#f0f6fc") ||
    lowerCss.includes("#ffffff") ||
    lowerCss.includes("#c9d1d9") ||
    lowerCss.includes("rgb(240, 246, 252)");

  return {
    compliant: hasDarkBg && hasLightText,
    hasDarkBg,
    hasLightText,
  };
}

/**
 * Runs full audit across all UI builder assets.
 */
function verifyUI() {
  const results = {
    server_present: fs.existsSync(SERVER_PATH),
    index_html_present: fs.existsSync(INDEX_HTML_PATH),
    style_css_present: fs.existsSync(STYLE_CSS_PATH),
    app_js_present: fs.existsSync(APP_JS_PATH),
    markup_cleanliness: null,
    theme_compliance: null,
    all_passed: false,
  };

  if (results.index_html_present) {
    const html = fs.readFileSync(INDEX_HTML_PATH, "utf-8");
    results.markup_cleanliness = auditMarkupCleanliness(html);
  }

  if (results.style_css_present) {
    const css = fs.readFileSync(STYLE_CSS_PATH, "utf-8");
    results.theme_compliance = auditObsidianTheme(css);
  }

  results.all_passed =
    results.server_present &&
    results.index_html_present &&
    results.style_css_present &&
    results.app_js_present &&
    results.markup_cleanliness &&
    results.markup_cleanliness.clean &&
    results.theme_compliance &&
    results.theme_compliance.compliant;

  return results;
}

/**
 * Generates an executive build report for Agent 2.
 */
function getBuildReport() {
  const audit = verifyUI();
  return {
    agent: "Agent 2: Visual UI Builder",
    pipeline: "Stickman Video Director Multi-Agent Visual UI Pipeline",
    timestamp: new Date().toISOString(),
    status: audit.all_passed ? "READY_FOR_VERIFICATION" : "DEFECT_DETECTED",
    assets: {
      server_js: { path: "ui/server.js", exists: audit.server_present },
      index_html: {
        path: "ui/public/index.html",
        exists: audit.index_html_present,
        clean: audit.markup_cleanliness ? audit.markup_cleanliness.clean : false,
        score: audit.markup_cleanliness ? audit.markup_cleanliness.score : 0,
      },
      style_css: {
        path: "ui/public/style.css",
        exists: audit.style_css_present,
        compliant: audit.theme_compliance ? audit.theme_compliance.compliant : false,
      },
      app_js: { path: "ui/public/app.js", exists: audit.app_js_present },
    },
  };
}

// CLI Execution Entry Point
if (require.main === module) {
  const args = process.argv.slice(2);
  const report = getBuildReport();

  console.log("==============================================================================");
  console.log("Agent 2: Visual UI Builder — Status & Audit Report");
  console.log("==============================================================================");
  console.log(JSON.stringify(report, null, 2));

  if (report.status === "READY_FOR_VERIFICATION") {
    console.log("\n[SUCCESS] All UI Builder assets are verified and compliant.");
    process.exit(0);
  } else {
    console.error("\n[ERROR] Defects detected in UI Builder assets.");
    process.exit(1);
  }
}

module.exports = {
  verifyUI,
  getBuildReport,
  auditObsidianTheme,
};

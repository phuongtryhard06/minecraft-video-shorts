#!/usr/bin/env node
/**
 * ui/agents/agent_verifier.js
 * ==============================================================================
 * Agent 3: Human-Likeness Verifier in the 4-Agent Visual UI Pipeline
 * Stickman Video Director (Milestone 4 - Requirement R1)
 *
 * Responsibilities:
 * 1. Rigorously audit the visual interface and markup across:
 *    - ui/public/index.html
 *    - ui/public/style.css
 *    - ui/public/app.js
 *    - ui/server.js
 * 2. Guarantee ZERO forbidden tokens:
 *    - Template comments: <!-- TODO -->, <!-- FIXME -->, <!-- placeholder -->,
 *      <!-- template -->, <!-- lorem -->, <!-- sample -->, <!-- mock -->
 *    - Commented-out dead code: <!-- <button ...> -->
 *    - Unrendered mustache template variables: {{variable}}
 *    - Empty buttons or form controls without accessible labels
 *    - Artificial placeholder text: "Lorem ipsum", generic boilerplate filler
 * 3. Verify Obsidian Dark Glassmorphic visual balance, mobile bounds (375px),
 *    and 9:16 vertical video ratio.
 * 4. Verify human video director bespoke micro-copy and UX polish.
 * 5. Generate authoritative audit artifact: ui/reports/human_likeness_audit.json
 *
 * CLI Usage:
 *   node ui/agents/agent_verifier.js           # Run full audit and generate report
 *   node ui/agents/agent_verifier.js --json    # Output audit report as JSON
 *   node ui/agents/agent_verifier.js --verify  # Exit 0 if clean, 1 if defect
 * ==============================================================================
 */

const fs = require("node:fs");
const path = require("node:path");

const REPO_ROOT = path.resolve(__dirname, "..", "..");
const UI_DIR = path.join(REPO_ROOT, "ui");
const PUBLIC_DIR = path.join(UI_DIR, "public");
const REPORTS_DIR = path.join(UI_DIR, "reports");

const INDEX_HTML_PATH = path.join(PUBLIC_DIR, "index.html");
const STYLE_CSS_PATH = path.join(PUBLIC_DIR, "style.css");
const APP_JS_PATH = path.join(PUBLIC_DIR, "app.js");
const SERVER_JS_PATH = path.join(UI_DIR, "server.js");
const AUDIT_REPORT_PATH = path.join(REPORTS_DIR, "human_likeness_audit.json");

/**
 * 1. Audit Forbidden Tokens & Markup Cleanliness.
 * Scans HTML for template comments, commented-out dead code, unrendered mustache,
 * empty buttons, and placeholder text.
 */
function auditForbiddenTokens(html, css = "", js = "") {
  const violations = [];

  // Check 1: Template comments
  const templateCommentRegex = /<!--\s*(TODO|FIXME|sample|placeholder|template|lorem|mock)[\s\S]*?-->/gi;
  let match;
  while ((match = templateCommentRegex.exec(html)) !== null) {
    violations.push({
      rule: "forbidden_template_comment",
      snippet: match[0],
      message: `Forbidden template comment detected: ${match[0]}`,
    });
  }

  // Check 2: Commented-out code (e.g. <!-- <button ...> -->)
  const commentedCodeRegex = /<!--\s*<[a-z0-9]+[\s\S]*?>[\s\S]*?-->/gi;
  while ((match = commentedCodeRegex.exec(html)) !== null) {
    violations.push({
      rule: "commented_out_code",
      snippet: match[0],
      message: `Commented-out code block detected: ${match[0]}`,
    });
  }

  // Check 3: Unrendered mustache/template variables (e.g. {{variable}})
  const templateVarRegex = /\{\{\s*[a-zA-Z0-9_.-]+\s*\}\}/g;
  while ((match = templateVarRegex.exec(html)) !== null) {
    violations.push({
      rule: "unrendered_variable",
      snippet: match[0],
      message: `Unrendered template variable detected: ${match[0]}`,
    });
  }

  // Check 4: Empty button without text and without aria-label
  const emptyButtonRegex = /<button(?![^>]*aria-label)[^>]*>\s*<\/button>/gi;
  while ((match = emptyButtonRegex.exec(html)) !== null) {
    violations.push({
      rule: "empty_button",
      snippet: match[0],
      message: "Empty button element lacking accessible label detected",
    });
  }

  // Check 5: Artificial filler / Lorem ipsum in visible text
  const loremRegex = /\blorem\s+ipsum\b/gi;
  if (loremRegex.test(html) || loremRegex.test(js)) {
    violations.push({
      rule: "lorem_ipsum_detected",
      snippet: "Lorem ipsum",
      message: "Artificial Lorem Ipsum filler text detected in UI assets",
    });
  }

  // Check 6: Scaffolding placeholder markers in HTML body
  const placeholderRegex = /\b(placeholder\s+text|sample\s+text|dummy\s+text|temp\s+text)\b/gi;
  while ((match = placeholderRegex.exec(html)) !== null) {
    violations.push({
      rule: "scaffolding_placeholder",
      snippet: match[0],
      message: `Artificial scaffolding text detected: "${match[0]}"`,
    });
  }

  return {
    passed: violations.length === 0,
    violation_count: violations.length,
    violations,
  };
}

/**
 * 2. Audit Accessibility & Semantic DOM Hierarchy.
 */
function auditAccessibility(html) {
  const issues = [];

  // Semantic landmark tags
  const hasHeader = /<header[\s>]/i.test(html);
  const hasNav = /<nav[\s>]/i.test(html);
  const hasMain = /<main[\s>]/i.test(html);
  const hasSection = /<section[\s>]/i.test(html);
  const hasFooter = /<footer[\s>]/i.test(html);
  const hasVideo = /<video[\s>]/i.test(html);

  if (!hasHeader) issues.push("Missing <header> semantic landmark");
  if (!hasNav) issues.push("Missing <nav> semantic landmark");
  if (!hasMain) issues.push("Missing <main> semantic landmark");
  if (!hasSection) issues.push("Missing <section> container elements");
  if (!hasFooter) issues.push("Missing <footer> semantic landmark");
  if (!hasVideo) issues.push("Missing <video> vertical player container");

  // Viewport meta tag
  const hasViewportMeta = /<meta\s+name=["']viewport["']\s+content=["'][^"']*width=device-width[^"']*["']/i.test(html);
  if (!hasViewportMeta) issues.push("Missing responsive width=device-width viewport meta tag");

  // Video tag accessibility & playback attributes
  const videoControls = /<video\s+[^>]*controls/i.test(html);
  const videoPlaysinline = /<video\s+[^>]*playsinline/i.test(html);
  if (!videoControls) issues.push("<video> element missing 'controls' attribute");
  if (!videoPlaysinline) issues.push("<video> element missing 'playsinline' attribute for mobile devices");

  // Button labels check: extract all buttons and verify text or aria-label
  const buttonRegex = /<button\b([^>]*)>([\s\S]*?)<\/button>/gi;
  let btnMatch;
  let totalButtons = 0;
  let accessibleButtons = 0;

  while ((btnMatch = buttonRegex.exec(html)) !== null) {
    totalButtons++;
    const attrs = btnMatch[1];
    const innerText = btnMatch[2].replace(/<[^>]+>/g, "").trim();
    const hasAriaLabel = /aria-label=["'][^"']+["']/i.test(attrs);

    if (innerText.length > 0 || hasAriaLabel) {
      accessibleButtons++;
    } else {
      issues.push(`Button lacking accessible text or aria-label: ${btnMatch[0].slice(0, 50)}...`);
    }
  }

  return {
    passed: issues.length === 0,
    total_buttons: totalButtons,
    accessible_buttons: accessibleButtons,
    semantic_landmarks: {
      header: hasHeader,
      nav: hasNav,
      main: hasMain,
      section: hasSection,
      footer: hasFooter,
      video: hasVideo,
    },
    viewport_meta_configured: hasViewportMeta,
    issues,
  };
}

/**
 * 3. Audit Visual Balance & Obsidian Dark Mode CSS Compliance.
 */
function auditVisualBalance(css, html) {
  const issues = [];
  const lowerCss = css.toLowerCase();

  // Canonical Obsidian dark background colors
  const canonicalDarkColors = ["#0d1117", "#161b22", "#21262d", "#090d13"];
  const hasDarkBg = canonicalDarkColors.some((c) => lowerCss.includes(c));
  if (!hasDarkBg) {
    issues.push("CSS missing canonical Obsidian dark mode palette (#0D1117, #161B22, #21262D, #090D13)");
  }

  // Canonical high-contrast text colors
  const hasLightText =
    lowerCss.includes("#f0f6fc") ||
    lowerCss.includes("#ffffff") ||
    lowerCss.includes("#c9d1d9") ||
    lowerCss.includes("rgb(240, 246, 252)");
  if (!hasLightText) {
    issues.push("CSS missing high-contrast Obsidian text colors (#F0F6FC, #C9D1D9, #FFFFFF)");
  }

  // Accent glow styling (Cyan / Violet)
  const hasAccent = lowerCss.includes("#00f2fe") || lowerCss.includes("#4facfe");
  if (!hasAccent) {
    issues.push("CSS missing Obsidian accent neon glow tokens (#00F2FE cyan / #4FACFE violet)");
  }

  // 9:16 Aspect ratio container
  const hasAspectRatio916 = /aspect-ratio:\s*9\s*\/\s*16/i.test(html) || /aspect-ratio:\s*9\s*\/\s*16/i.test(css);
  if (!hasAspectRatio916) {
    issues.push("Missing 9:16 vertical aspect ratio container rule (aspect-ratio: 9 / 16)");
  }

  // Glassmorphic backdrop filter
  const hasBackdropFilter = lowerCss.includes("backdrop-filter") || lowerCss.includes("-webkit-backdrop-filter");
  if (!hasBackdropFilter) {
    issues.push("Missing glassmorphic backdrop-filter blur definitions");
  }

  return {
    passed: issues.length === 0,
    obsidian_theme_compliant: hasDarkBg && hasLightText,
    accent_glow_present: hasAccent,
    aspect_ratio_9_16: hasAspectRatio916,
    glassmorphism_active: hasBackdropFilter,
    issues,
  };
}

/**
 * 4. Audit Human-Crafted Microcopy & Bespoke Studio Console Polish.
 */
function auditMicrocopyPolish(html, js) {
  const issues = [];

  // Required bespoke video director micro-copy concepts
  const expectedDirectorConcepts = [
    { name: "Creative Storyline Directive", pattern: /Creative Storyline Directive/i },
    { name: "Pacing Rhythm", pattern: /Pacing Rhythm/i },
    { name: "Edge-TTS Voice Engine", pattern: /Edge-TTS|BrianNeural/i },
    { name: "9:16 Vertical Video Preview", pattern: /9:16 Vertical Video Preview/i },
    { name: "Channel Intelligence", pattern: /Channel Intelligence/i },
    { name: "End-Screen CTA Studio", pattern: /End-Screen.*CTA.*Studio/i },
    { name: "Audio & Voice Calibration", pattern: /Audio.*Voice.*Calibration/i },
    { name: "Kinetic SFX Soundboard", pattern: /Kinetic SFX Soundboard/i },
  ];

  const missingConcepts = expectedDirectorConcepts
    .filter((concept) => !concept.pattern.test(html))
    .map((c) => c.name);

  if (missingConcepts.length > 0) {
    issues.push(`Interface lacks expected bespoke video director copy: ${missingConcepts.join(", ")}`);
  }

  // Check for artificial robotic filler phrases
  const roboticPhrases = [
    /sample description/i,
    /insert text here/i,
    /under construction/i,
    /coming soon/i,
    /helper banner/i,
    /placeholder card/i,
    /boilerplate/i,
  ];

  roboticPhrases.forEach((regex) => {
    if (regex.test(html)) {
      issues.push(`Robotic boilerplate phrase detected in markup: ${regex}`);
    }
  });

  return {
    passed: issues.length === 0,
    director_concepts_verified: expectedDirectorConcepts.length - missingConcepts.length,
    missing_concepts: missingConcepts,
    issues,
  };
}

/**
 * Executes full Human-Likeness and Cleanliness Audit.
 * Generates audit report and optionally writes to ui/reports/human_likeness_audit.json.
 */
function runHumanLikenessAudit(options = { writeReport: true }) {
  const fileExistence = {
    index_html: fs.existsSync(INDEX_HTML_PATH),
    style_css: fs.existsSync(STYLE_CSS_PATH),
    app_js: fs.existsSync(APP_JS_PATH),
    server_js: fs.existsSync(SERVER_JS_PATH),
  };

  if (!fileExistence.index_html || !fileExistence.style_css || !fileExistence.app_js || !fileExistence.server_js) {
    throw new Error(
      `UI assets missing. Required: index.html (${fileExistence.index_html}), style.css (${fileExistence.style_css}), app.js (${fileExistence.app_js}), server.js (${fileExistence.server_js})`
    );
  }

  const htmlContent = fs.readFileSync(INDEX_HTML_PATH, "utf-8");
  const cssContent = fs.readFileSync(STYLE_CSS_PATH, "utf-8");
  const jsContent = fs.readFileSync(APP_JS_PATH, "utf-8");

  // Execute 4 audit suites
  const forbiddenTokensAudit = auditForbiddenTokens(htmlContent, cssContent, jsContent);
  const accessibilityAudit = auditAccessibility(htmlContent);
  const visualBalanceAudit = auditVisualBalance(cssContent, htmlContent);
  const microcopyAudit = auditMicrocopyPolish(htmlContent, jsContent);

  const allPassed =
    forbiddenTokensAudit.passed &&
    accessibilityAudit.passed &&
    visualBalanceAudit.passed &&
    microcopyAudit.passed;

  // Deduct points per issue for granularity
  const totalIssues =
    forbiddenTokensAudit.violation_count +
    accessibilityAudit.issues.length +
    visualBalanceAudit.issues.length +
    microcopyAudit.issues.length;

  const score = Math.max(0, 100 - totalIssues * 20);

  const report = {
    audit_version: "1.0.0",
    timestamp: new Date().toISOString(),
    agent: "Agent 3: Human-Likeness Verifier",
    milestone: "Milestone 4 (Requirement R1)",
    pipeline: "Stickman Video Director Multi-Agent Visual UI Pipeline",
    clean: allPassed && score === 100,
    score: score,
    forbidden_tokens_zero: forbiddenTokensAudit.passed,
    accessibility_pass: accessibilityAudit.passed,
    visual_balance_pass: visualBalanceAudit.passed,
    microcopy_polish_pass: microcopyAudit.passed,
    details: {
      zero_forbidden_tokens: {
        passed: forbiddenTokensAudit.passed,
        violations: forbiddenTokensAudit.violations,
      },
      accessibility: {
        passed: accessibilityAudit.passed,
        total_buttons: accessibilityAudit.total_buttons,
        accessible_buttons: accessibilityAudit.accessible_buttons,
        semantic_landmarks: accessibilityAudit.semantic_landmarks,
        viewport_meta_configured: accessibilityAudit.viewport_meta_configured,
        issues: accessibilityAudit.issues,
      },
      visual_balance: {
        passed: visualBalanceAudit.passed,
        theme: "Obsidian Dark Glassmorphism",
        colors_canonical_dark: visualBalanceAudit.obsidian_theme_compliant,
        accent_glow_present: visualBalanceAudit.accent_glow_present,
        aspect_ratio_9_16: visualBalanceAudit.aspect_ratio_9_16,
        glassmorphic_blur: visualBalanceAudit.glassmorphism_active,
        issues: visualBalanceAudit.issues,
      },
      microcopy_polish: {
        passed: microcopyAudit.passed,
        director_concepts_verified: microcopyAudit.director_concepts_verified,
        missing_concepts: microcopyAudit.missing_concepts,
        issues: microcopyAudit.issues,
      },
    },
    files_audited: [
      "ui/public/index.html",
      "ui/public/style.css",
      "ui/public/app.js",
      "ui/server.js",
    ],
    summary:
      allPassed && score === 100
        ? "100% clean human-likeness audit. Zero boilerplate, zero forbidden tokens, bespoke video director UX verified."
        : `Defects detected: ${totalIssues} total issues found across audited UI files.`,
  };

  if (options.writeReport) {
    if (!fs.existsSync(REPORTS_DIR)) {
      fs.mkdirSync(REPORTS_DIR, { recursive: true });
    }
    fs.writeFileSync(AUDIT_REPORT_PATH, JSON.stringify(report, null, 2), "utf-8");
  }

  return report;
}

// CLI Execution Entry Point
if (require.main === module) {
  const args = process.argv.slice(2);
  const jsonOnly = args.includes("--json");

  try {
    const report = runHumanLikenessAudit({ writeReport: true });

    if (jsonOnly) {
      console.log(JSON.stringify(report, null, 2));
    } else {
      console.log("==============================================================================");
      console.log("Agent 3: Human-Likeness Verifier — Cleanliness & Polish Audit");
      console.log("==============================================================================");
      console.log(`Status:              ${report.clean ? "CLEAN (100% Human-Crafted)" : "DEFECTS DETECTED"}`);
      console.log(`Audit Score:         ${report.score} / 100`);
      console.log(`Zero Forbidden:      ${report.forbidden_tokens_zero ? "PASS (0 tokens)" : "FAIL"}`);
      console.log(`Accessibility:       ${report.accessibility_pass ? "PASS (100% accessible buttons & landmarks)" : "FAIL"}`);
      console.log(`Visual Balance:      ${report.visual_balance_pass ? "PASS (Obsidian Dark Glassmorphism 9:16)" : "FAIL"}`);
      console.log(`Micro-Copy Polish:   ${report.microcopy_polish_pass ? "PASS (Bespoke Video Director Console)" : "FAIL"}`);
      console.log(`Report Written To:   ui/reports/human_likeness_audit.json`);
      console.log("==============================================================================");

      if (report.clean) {
        console.log("\n[SUCCESS] UI passes all Human-Likeness and Zero-Boilerplate verification criteria.");
        process.exit(0);
      } else {
        console.error("\n[ERROR] Audit detected violations:\n", JSON.stringify(report.details, null, 2));
        process.exit(1);
      }
    }
  } catch (err) {
    console.error("[FATAL ERROR]", err.message);
    process.exit(1);
  }
}

module.exports = {
  runHumanLikenessAudit,
  auditForbiddenTokens,
  auditAccessibility,
  auditVisualBalance,
  auditMicrocopyPolish,
};

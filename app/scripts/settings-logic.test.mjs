// Settings-logic verification: defaults + sanitize round-trip.
// Run: npm run test:logic
import { execSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
const appDir = join(dirname(fileURLToPath(import.meta.url)), "..");
execSync("npx esbuild src/settings.ts --bundle --platform=node --format=esm --outfile=/tmp/easyrf-settings.mjs --log-level=error", { cwd: appDir });

// In-memory localStorage for Node.
const store = new Map();
globalThis.localStorage = {
  getItem: (k) => (store.has(k) ? store.get(k) : null),
  setItem: (k, v) => { store.set(k, String(v)); },
  removeItem: (k) => { store.delete(k); },
};

const m = await import("/tmp/easyrf-settings.mjs");
execSync("npx esbuild src/codeEditorConfig.ts --bundle --platform=node --format=esm --outfile=/tmp/easyrf-cecfg.mjs --log-level=error", { cwd: appDir });
const ceCfg = await import("/tmp/easyrf-cecfg.mjs");
const { DEFAULT_SETTINGS, loadSettings, saveSettings, sanitizeNotifications, sanitizeDockLayout } = m;
let n = 0;
const eq = (a, b, msg) => {
  n++;
  if (JSON.stringify(a) !== JSON.stringify(b)) {
    console.error("FAIL", msg, JSON.stringify(a), "!==", JSON.stringify(b));
    process.exitCode = 1;
  } else {
    console.log("ok", msg);
  }
};
const okCE = (cond, msg) => {
  n++;
  if (!cond) { console.error("FAIL", msg); process.exitCode = 1; }
  else console.log("ok", msg);
};

// --- defaults carry every editor key the UI binds (no `as any` drift) ---
const editorKeys = [
  "fontSize", "fontFamily", "lineHeight", "cursorStyle", "cursorBlinking",
  "wordWrap", "minimap", "spellcheck", "completion", "completionArgs", "autoImport",
  "inlayHints", "customWords", "formatOnSave", "trimTrailingWhitespace", "mouseWheelZoom",
  "renderWhitespace", "rulers", "glyphMargin", "codeLens", "errorLens", "fontLigatures",
  "stickyScroll", "bracketColorization", "indentGuides", "tabSize", "insertSpaces",
  "trimAutoWhitespace", "smoothScrolling", "lineNumbers", "inlineCompletions", "colorPreview",
  "autoCloseEnd", "alignOnSave", "cellNavOnTab", "semanticHighlight", "vimMode",
  "formatter", "perLangTabSize", "useEditorconfig", "unicodeHighlight",
  "blameLens", "coverageLens", "flakyLens", "dryRunLint", "dropPaste", "keywordTiming",
  "docPreview", "tagLens", "locatorLens",
];
for (const k of editorKeys) {
  eq(k in DEFAULT_SETTINGS.editor, true, `default editor has ${k}`);
}

// --- empty storage -> defaults ---
store.clear();
eq(loadSettings().editor.fontSize, DEFAULT_SETTINGS.editor.fontSize, "empty storage returns defaults");
eq(loadSettings().updates.autoCheck, true, "updates.autoCheck defaults on");

// --- useful editor features default ON ---
for (const k of [
  "inlayHints", "inlayVariables", "inlayArgs",
  "docPreview", "tagLens", "locatorLens", "keywordTiming", "flakyLens",
  "colorPreview", "colorPreviewExtended", "colorDecorators",
  "completionBrowserApi", "completionJs", "quickfixNaming",
  "stickyScroll", "bracketColorization", "bracketPairGuides",
  "bracketPairsHorizontal", "activeIndentHighlight", "selectionHighlight",
  "foldingHighlight", "editorLinks", "currentBlockHighlight", "todoHighlight",
  "signatureStatus", "showWordCount", "sortNatural",
  "autoSelectWordForTransform", "unfoldOnClickAfterEndOfLine",
  "copyWithSyntaxHighlighting", "fontLigatures", "cursorSmoothCaret",
]) {
  eq(DEFAULT_SETTINGS.editor[k], true, `useful default ON: ${k}`);
}
// Opt-in/destructive features stay OFF by default.
for (const k of [
  "formatOnSave", "alignOnSave", "alignLive", "vimMode", "columnSelection",
  "blameLens", "coverageLens", "layerValidation", "typewriterMode",
  "organizeImportsOnSave", "normalizeSmartQuotes", "unicodeNormalizeOnSave",
  "inlineCompletions", "saveCleanupPlus",
]) {
  eq(DEFAULT_SETTINGS.editor[k], false, `risky/opt-in default OFF: ${k}`);
}
eq(DEFAULT_SETTINGS.editor.acceptSuggestionOnEnter, "off", "acceptSuggestionOnEnter defaults off");

// --- rev 1 profile gets the rev 2 useful defaults once ---
store.clear();
const rev1 = JSON.parse(JSON.stringify(DEFAULT_SETTINGS));
rev1.schemaRev = 1;
rev1.editor.inlayHints = false;
rev1.editor.docPreview = false;
rev1.editor.completionJs = false;
saveSettings(rev1);
const migrated = loadSettings();
eq(migrated.schemaRev, 3, "schemaRev bumps to 3");
eq(migrated.editor.inlayHints, true, "rev1 migration enables inlayHints");
eq(migrated.editor.docPreview, true, "rev1 migration enables docPreview");
eq(migrated.editor.completionJs, true, "rev1 migration enables completionJs");
// Rev 0 profile keeps the old columnSelection repair.
store.clear();
const rev0 = JSON.parse(JSON.stringify(DEFAULT_SETTINGS));
delete rev0.schemaRev;
rev0.editor.columnSelection = true;
saveSettings(rev0);
eq(loadSettings().editor.columnSelection, false, "rev0 columnSelection reset still applies");
// Rev 2 profile gets risky defaults turned off once by rev 3 migration.
store.clear();
const rev2old = JSON.parse(JSON.stringify(DEFAULT_SETTINGS));
rev2old.schemaRev = 2;
rev2old.editor.saveCleanupPlus = true;
rev2old.editor.acceptSuggestionOnEnter = "on";
rev2old.editor.inlineCompletions = true;
rev2old.editor.inlayHints = false;
saveSettings(rev2old);
const rev3 = loadSettings();
eq(rev3.schemaRev, 3, "schemaRev bumps to 3");
eq(rev3.editor.saveCleanupPlus, false, "rev3 turns off saveCleanupPlus");
eq(rev3.editor.acceptSuggestionOnEnter, "off", "rev3 turns off acceptSuggestionOnEnter");
eq(rev3.editor.inlineCompletions, false, "rev3 turns off inlineCompletions");
eq(rev3.editor.inlayHints, false, "rev3 keeps other explicit choices");
// After rev 3, an explicit OFF/ON choice is preserved.
const rev3b = JSON.parse(JSON.stringify(rev3));
rev3b.editor.inlayHints = false;
rev3b.editor.inlineCompletions = true;
saveSettings(rev3b);
const kept = loadSettings();
eq(kept.editor.inlayHints, false, "rev3 explicit OFF is preserved");
eq(kept.editor.inlineCompletions, true, "rev3 explicit ON is preserved");
eq(kept.editor.saveCleanupPlus, false, "rev3 explicit saveCleanupPlus OFF is preserved");

// --- non-boolean settings reject booleans (old Enable-all corruption) ---
const corrupt = JSON.parse(JSON.stringify(DEFAULT_SETTINGS));
corrupt.editor.minimapScale = true;
corrupt.editor.letterSpacing = true;
corrupt.editor.cursorWidth = true;
corrupt.editor.wordSeparators = true;
corrupt.editor.acceptSuggestionOnEnter = true;
corrupt.editor.colorPickerActivation = true;
saveSettings(corrupt);
const fixed = loadSettings();
eq(fixed.editor.minimapScale, DEFAULT_SETTINGS.editor.minimapScale, "minimapScale boolean repaired");
eq(fixed.editor.letterSpacing, DEFAULT_SETTINGS.editor.letterSpacing, "letterSpacing boolean repaired");
eq(fixed.editor.cursorWidth, DEFAULT_SETTINGS.editor.cursorWidth, "cursorWidth boolean repaired");
eq(fixed.editor.wordSeparators, DEFAULT_SETTINGS.editor.wordSeparators, "wordSeparators boolean repaired");
eq(fixed.editor.acceptSuggestionOnEnter, DEFAULT_SETTINGS.editor.acceptSuggestionOnEnter, "acceptSuggestionOnEnter boolean repaired");
eq(fixed.editor.colorPickerActivation, DEFAULT_SETTINGS.editor.colorPickerActivation, "colorPickerActivation boolean repaired");

// --- save -> load round-trip preserves typed values ---
const custom = JSON.parse(JSON.stringify(DEFAULT_SETTINGS));
custom.editor.fontFamily = "JetBrains Mono";
custom.editor.fontSize = 16;
custom.editor.vimMode = true;
custom.editor.formatter = "robotidy";
custom.editor.rulers = [100, 120];
custom.appearance.theme = "dracula";
custom.panels.hidden = ["git", "terminal"];
custom.updates.autoCheck = false;
saveSettings(custom);
const back = loadSettings();
eq(back.updates.autoCheck, false, "round-trip updates.autoCheck");
eq(back.editor.fontFamily, "JetBrains Mono", "round-trip fontFamily");
eq(back.editor.fontSize, 16, "round-trip fontSize");
eq(back.editor.vimMode, true, "round-trip vimMode");
eq(back.editor.formatter, "robotidy", "round-trip formatter");
eq(back.editor.rulers, [100, 120], "round-trip rulers");
eq(back.appearance.theme, "dracula", "round-trip theme");
eq(back.panels.hidden, ["git", "terminal"], "round-trip panels.hidden");

// --- sanitize clamps/falls back instead of persisting garbage ---
const dirty = JSON.parse(JSON.stringify(DEFAULT_SETTINGS));
dirty.editor.fontSize = 999;
dirty.editor.cursorStyle = "wavy";
dirty.editor.tabSize = 99;
dirty.editor.rulers = [100, -5, "x", 500];
dirty.editor.formatter = "prettier";
dirty.notifications.durationMs = 99999;
saveSettings(dirty);
const clean = loadSettings();
eq(clean.editor.fontSize, 28, "fontSize clamped to 28");
eq(clean.editor.cursorStyle, DEFAULT_SETTINGS.editor.cursorStyle, "bad cursorStyle falls back");
eq(clean.editor.tabSize, 8, "tabSize clamped to 8");
eq(clean.editor.rulers, [100], "rulers filtered to (0,300)");
eq(clean.editor.formatter, DEFAULT_SETTINGS.editor.formatter, "bad formatter falls back");
eq(clean.notifications.durationMs, 10000, "notifications clamped to 10000");

// --- panels.hidden drops unknown ids; dock layout stays valid ---
const badPanels = JSON.parse(JSON.stringify(DEFAULT_SETTINGS));
badPanels.panels.hidden = ["git", "nope-not-a-panel", "terminal"];
saveSettings(badPanels);
eq(loadSettings().panels.hidden, ["git", "terminal"], "unknown panels filtered");
const dock = sanitizeDockLayout({ zones: { left: ["explorer", "bogus"], right: [], bottom: [] } });
eq(dock.zones.left.includes("explorer"), true, "dock keeps explorer");
eq(dock.zones.left.includes("bogus"), false, "dock drops bogus panel");
eq(sanitizeNotifications({ position: "mars", durationMs: 1, design: "hologram" }).position, "bottom-right", "bad toast position falls back");
eq(sanitizeNotifications({ position: "top-left", durationMs: 4000, design: "hologram" }).design, "glass", "bad toast design falls back");
for (const d of ["glass", "solid", "outline", "pill", "filled", "minimal", "neon", "soft", "rail", "banner", "center", "compact", "titled", "panel", "mono", "underline", "striped", "ghost"]) {
  eq(sanitizeNotifications({ position: "top-left", durationMs: 4000, design: d }).design, d, `keeps toast design ${d}`);
}


// --- curated Code Editor catalog: 8 groups / 65 meaningful switches ---
const ceGroups = ceCfg.CODE_EDITOR_GROUPS;
const ceItems = ceGroups.flatMap((g) => g.items);
eq(ceGroups.length, 8, "Code Editor has 8 groups");
eq(ceItems.length, 65, "Code Editor has 65 switches");
okCE(new Set(ceItems.map((i) => i.key)).size === ceItems.length, "Code Editor keys are unique");
okCE(ceItems.every((i) => i.key in DEFAULT_SETTINGS.editor), "All visible Code Editor keys exist in defaults");
for (const removed of [
  "lineOperations", "textTransforms", "commentToggle", "multiCursorPower", "sortSections",
  "skeletonSnippets", "quickfixImports", "trustedWorkspace", "formatOnType",
  "minimapScale", "letterSpacing", "automaticLayout", "largeFileOptimizations",
]) {
  okCE(!ceItems.some((i) => i.key === removed), `Removed/micro switch hidden: ${removed}`);
}
for (const k of ["completion", "hover", "diagnostics", "codeLens", "glyphMargin", "lightbulb", "rfActions", "dataActions"]) {
  okCE(ceItems.some((i) => i.key === k), `Subsystem master visible: ${k}`);
}
const byKey = (k) => ceItems.find((i) => i.key === k);
eq(byKey("tagLens")?.requiresKeys, ["hover"], "tagLens depends on hover");
eq(byKey("locatorLens")?.requiresKeys, ["hover"], "locatorLens depends on hover");
eq(byKey("dryRunLint")?.label, "Empty test hints", "dryRunLint renamed honestly");
okCE(ceItems.filter((i) => i.requiresKeys).every((i) => ceItems.some((v) => v.key === i.requiresKeys[0])), "requiresKeys targets visible switches");

console.log(`settings-logic: all ${n} assertions passed`);

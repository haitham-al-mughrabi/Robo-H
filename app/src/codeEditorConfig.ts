import type { EditorSettings } from "./settings";

export type CodeEditorItem = {
  key: keyof EditorSettings;
  label: string;
  doc: string;
  requires?: string;
  /** Setting keys that must be ON for this feature to have any effect. */
  requiresKeys?: Array<keyof EditorSettings>;
};

export type CodeEditorGroup = {
  id: string;
  title: string;
  blurb: string;
  items: CodeEditorItem[];
};

export type CodeEditorValueControl =
  | { kind: "number"; min: number; max: number; step?: number }
  | { kind: "select"; options: Array<{ value: string; label?: string }> }
  | { kind: "text"; maxLength?: number; placeholder?: string };

/**
 * Visible non-boolean settings. The settings UI renders matching inputs/selects
 * instead of checkboxes, and bulk Enable/Disable never overwrites them.
 */
export const CODE_EDITOR_VALUE_CONTROLS: Partial<Record<keyof EditorSettings, CodeEditorValueControl>> = {
  acceptSuggestionOnEnter: {
    kind: "select",
    options: [
      { value: "off", label: "Never (Enter always newlines)" },
      { value: "smart", label: "Smart" },
      { value: "on", label: "Always accept" },
    ],
  },
  lineEndingNormalize: {
    kind: "select",
    options: [
      { value: "off", label: "Off" },
      { value: "LF", label: "LF" },
      { value: "CRLF", label: "CRLF" },
    ],
  },
};

export function codeEditorValueControl(key: keyof EditorSettings): CodeEditorValueControl | undefined {
  return CODE_EDITOR_VALUE_CONTROLS[key];
}

/**
 * Curated, workflow-relevant editor switches (65 items in 8 groups).
 * Low-level Monaco knobs and per-command gates intentionally stay out of the
 * UI; palette/context-menu actions are always available under their subsystem
 * master (e.g. rfActions, dataActions, diagnostics, codeLens, glyphMargin).
 */
export const CODE_EDITOR_GROUPS: CodeEditorGroup[] = [
  {
    id: "completions",
    title: "Completions & Arguments",
    blurb: "What the suggestion widget offers, where suggestions come from, and argument help. Master: Completion.",
    items: [
      { key: "completion", label: "Completion (master)", doc: "Master switch for the suggestion widget. When OFF, no keyword/variable/setting/JS suggestions are shown. All source switches below need this ON." },
      { key: "completionWorkspace", label: "Workspace keywords + variables", doc: "Project index keywords and variables from .robot/.resource/.py files. Accepting a cross-file item inserts an import only when Auto-import is also ON. Needs Completion.", requires: "Needs Completion", requiresKeys: ["completion"] },
      { key: "completionStdlib", label: "Stdlib keywords (BuiltIn etc.)", doc: "BuiltIn, Collections, String, DateTime and OperatingSystem keywords (~150) so Log, Should Be Equal, etc. work even before indexing finishes. Needs Completion.", requires: "Needs Completion", requiresKeys: ["completion"] },
      { key: "completionBrowserApi", label: "Browser + API keywords", doc: "Browser (Playwright, default UI library) and Requests-style API keywords (GET/POST/...). Needs Completion.", requires: "Needs Completion", requiresKeys: ["completion"] },
      { key: "completionRobot", label: "Robot structure", doc: "Sections, Settings names, [Tags]/[Arguments], control structures (FOR/IF/TRY/END), BDD prefixes, END closer, Alias.Keyword, scope=, timeouts and robot: tags. Needs Completion.", requires: "Needs Completion", requiresKeys: ["completion"] },
      { key: "completionJs", label: "JavaScript help", doc: "JS keywords, DOM globals (document/window/...), object members and snippets inside `Evaluate JavaScript` / `Wait For Function` calls. Needs Completion.", requires: "Needs Completion", requiresKeys: ["completion"] },
      { key: "completionArgs", label: "Argument suggestions + placeholders", doc: "In argument cells after a keyword: suggests remaining named arguments (`timeout=`, `wait_until=load`), enum/boolean values after `name=`, and inserts known args as tab-stop placeholders when accepting the keyword. Needs Completion.", requires: "Needs Completion", requiresKeys: ["completion"] },
      { key: "completionSnippets", label: "Snippets (RF + JS)", doc: "Template snippets such as FOR loops and JS snippets inside Evaluate JavaScript. Needs Completion.", requires: "Needs Completion", requiresKeys: ["completion"] },
      { key: "autoImport", label: "Auto-import on accept", doc: "When accepting a workspace keyword/variable from another file, inserts the matching Resource / Variables import into *** Settings ***. Needs Completion + Workspace.", requires: "Needs Completion + Workspace", requiresKeys: ["completion", "completionWorkspace"] },
      { key: "inlineCompletions", label: "Ghost keyword-tail completion", doc: "Shows a faint inline tail when the current cell is a prefix of a workspace keyword; Tab accepts. Deterministic, not AI. Needs Completion.", requires: "Needs Completion", requiresKeys: ["completion"] },
    ],
  },
  {
    id: "hover",
    title: "Hover, Signatures & Inlays",
    blurb: "Documentation popups, argument signatures and inline hints while reading or typing.",
    items: [
      { key: "hover", label: "Hover docs", doc: "Hover popup for keywords (doc + args + source:line), variables, settings, control structures, import paths, tags and locators. When OFF, no hover popups; Go to Definition still works." },
      { key: "docPreview", label: "Structured doc preview", doc: "Renders [Documentation] as structured markdown in hover and preview: Name:/Module:/Type:/Description: fields become badges and description body. Needs Hover.", requires: "Needs Hover", requiresKeys: ["hover"] },
      { key: "signatureHelp", label: "Signature help (args while typing)", doc: "Shows `Keyword  arg1  arg2` with the active parameter highlighted as you type past the keyword. Triggered on space or `=`. Works for workspace keywords and built-in BuiltIn/Browser signatures." },
      { key: "inlayHints", label: "Inlay hints (master)", doc: "Master for inline `= value` and argument-name hints. When OFF, both sub-hints below are hidden even if enabled." },
      { key: "inlayVariables", label: "Inlay: variable values", doc: "Shows `${VAR} = value` from the workspace index. Skips definition rows, long values and self-references. Needs Inlay hints.", requires: "Needs Inlay hints", requiresKeys: ["inlayHints"] },
      { key: "inlayArgs", label: "Inlay: expected arg names", doc: "Shows expected argument names after a known keyword (e.g. `Log  message`). Works for workspace and built-in BuiltIn/Browser signatures. Needs Inlay hints.", requires: "Needs Inlay hints", requiresKeys: ["inlayHints"] },
    ],
  },
  {
    id: "navigation",
    title: "Navigation & Structure",
    blurb: "Jump to definitions and usages, outline, rename and fold. Navigation actions are always available in the palette and context menu.",
    items: [
      { key: "definition", label: "Go to definition (F12 / Ctrl+Click)", doc: "Jumps to keyword and variable definitions and resolves Resource/Library/Variables paths. When OFF, F12 and Ctrl+Click do nothing." },
      { key: "references", label: "References peek (Shift+F12)", doc: "Same-file peek for variables, keywords and words under the cursor. Project-wide Find Usages remains available when OFF." },
      { key: "renameProvider", label: "Inline rename (F2)", doc: "F2 renames a variable (${OLD} -> ${NEW}) or keyword everywhere in the current file (up to 200 edits). Cross-file rename remains available when OFF." },
      { key: "documentSymbols", label: "Document symbols (Outline)", doc: "Outline, breadcrumbs and Go to Symbol (Cmd+Shift+O) for sections, tests, keywords and variables. When OFF, the outline is empty." },
      { key: "workspaceSymbols", label: "Workspace symbols (Cmd+T)", doc: "Fuzzy search keywords and variables across all files. Needs the workspace index. When OFF, Cmd+T returns nothing." },
      { key: "folding", label: "Code folding", doc: "Fold sections, test/keyword blocks and FOR/IF/WHILE/TRY...END regions, plus gutter folding controls. When OFF, no folding ranges." },
    ],
  },
  {
    id: "diagnostics",
    title: "Diagnostics, Lenses & Gutters",
    blurb: "Squiggles, quick fixes, CodeLens and margin decorations. Master switches: Diagnostics, Lightbulb, CodeLens and Glyph margin.",
    items: [
      { key: "diagnostics", label: "RF diagnostics (master)", doc: "Unknown keywords, too few arguments, unclosed FOR/IF/TRY, duplicate names and bad settings/timeouts as `rf` squiggles. Needs to be ON for diagnostics-driven quick fixes." },
      { key: "errorLens", label: "ErrorLens (inline messages)", doc: "Mirrors rf/dry/layer/conflict/spell markers as faded inline text after the line. Markers still appear in Problems when OFF." },
      { key: "lightbulb", label: "Lightbulb + quick fixes (master)", doc: "Shows the quick-fix lightbulb for all available fixes: import missing keyword/variable, add missing args, naming, missing END/deprecated syntax, create keyword stub, remove unused import, merge conflicts and spelling. Individual fixes are not separately gated." },
      { key: "unusedVariables", label: "Unused variable hints", doc: "Hints for `${var}` defined in *** Variables *** but never used in the file, shown as `pro` markers + Problems." },
      { key: "dryRunLint", label: "Empty test hints", doc: "Info markers on tests that have no steps and would fail `--dryrun`. Runs independently of RF diagnostics." },
      { key: "conflictMarkers", label: "Merge-conflict markers", doc: "Error squiggles and whole-line/gutter highlight for <<<<<<< hunks. Needed for merge-conflict quick fixes." },
      { key: "glyphMargin", label: "Glyph margin (master for gutters)", doc: "Master left margin for all gutter icons: run/test status, breakpoints, bookmarks, SCM and conflict markers. When OFF, all gutter icons disappear." },
      { key: "testGutter", label: "Test gutter ✓/✗ + timings", doc: "Glyph ▶/✓/✗, inline elapsed time, overview-ruler status and bold definition lines for tests/keywords from the last run. Click ▶ to rerun. Needs Glyph margin.", requires: "Needs Glyph margin", requiresKeys: ["glyphMargin"] },
      { key: "scmGutter", label: "Git gutter (added/modified)", doc: "Green/blue/red margin markers for added/modified/deleted lines versus HEAD. Needs Glyph margin + a git repo.", requires: "Needs Glyph margin + git", requiresKeys: ["glyphMargin"] },
      { key: "codeLens", label: "CodeLens (master)", doc: "Master for CodeLens rows above lines. When OFF, Run tests and keyword-reference lenses disappear even if their sub-switches are ON." },
      { key: "codeLensTests", label: "CodeLens: Run tests", doc: "Shows `▶ Run \"Test\" • ✓ 12ms` above each Test/Task. Click to run it. Needs CodeLens.", requires: "Needs CodeLens", requiresKeys: ["codeLens"] },
      { key: "codeLensKeywords", label: "CodeLens: keyword refs", doc: "Shows `N refs • ▶ Run` above each Keyword definition. Needs CodeLens.", requires: "Needs CodeLens", requiresKeys: ["codeLens"] },
      { key: "tagLens", label: "Tag counts on hover", doc: "Hovering a [Tags] row shows how often each tag appears in this file and offers a clickable link to open that tag in the Tags panel. Needs Hover.", requires: "Needs Hover", requiresKeys: ["hover"] },
      { key: "locatorLens", label: "Locator hint on hover", doc: "Hovering Click / Fill Text / ... rows shows the selector, links to open it pre-filled in the Locator Builder, and reminds you to test it in the Browser panel. Needs Hover.", requires: "Needs Hover", requiresKeys: ["hover"] },
      { key: "keywordTiming", label: "Per-keyword timing", doc: "Shows `~12ms in \"Test\"` after keyword definitions from the latest run. Needs run data." },
    ],
  },
  {
    id: "format",
    title: "Formatting & Save Cleanup",
    blurb: "Safe formatting and explicit-save cleanup. External formatters (robotidy/robocop) need Python + the tool installed.",
    items: [
      { key: "formatOnSave", label: "Format on save", doc: "Runs the configured formatter (built-in/robotidy/robocop) on explicit Save / Save All for .robot/.resource files. Never runs on autosave." },
      { key: "formatDocument", label: "Format document provider", doc: "Enables Format Document (safe: trims, de-tabs, normalizes *** Sections ***, final newline). When OFF, the Format Document action does nothing." },
      { key: "trimTrailingWhitespace", label: "Trim trailing whitespace", doc: "Trims trailing spaces/tabs on explicit save and in Format Selection for Robot files; a matching .editorconfig setting overrides per file. Format Document always normalizes lines as part of formatting." },
      { key: "alignOnSave", label: "Align cells on save", doc: "Aligns RF cells to columns on explicit Save / Save All. Can create large diffs — off by default. Runs after Format on save." },
      { key: "saveCleanupPlus", label: "Save cleanup plus", doc: "On explicit save: collapses 3+ consecutive blank lines to one and ensures exactly one trailing newline. Off by default — opt in if you want this automatic edit." },
      { key: "organizeImportsOnSave", label: "Organize imports on save", doc: "Dedupes and removes unused Resource/Library imports on explicit save. Off by default; saves never touch imports unless enabled." },
      { key: "lineEndingNormalize", label: "Line endings on save", doc: "Explicit-save line-ending enforcement: off (current), LF or CRLF. Manual line-ending conversion actions remain available in the palette." },
    ],
  },
  {
    id: "typing",
    title: "Typing & Cell Editing",
    blurb: "Robot-aware Enter and Tab behavior, variable autoclosing, bracket pairs and paste helpers.",
    items: [
      { key: "cellNavOnTab", label: "Tab jumps between cells", doc: "Tab moves to the next RF cell (2+ spaces) and Shift+Tab to the previous one. When the suggestion widget is open and Tab accepts suggestion is ON, Tab accepts first; when no widget is open, Tab jumps cells. When OFF, Tab inserts spaces/tabs." },
      { key: "tabCompletion", label: "Tab accepts suggestion", doc: "When the suggestion widget is visible, Tab accepts the selected item. When OFF, Tab does not accept suggestions (use Enter or the mouse); with no widget open, Tab still jumps cells / indents. Needs Completion.", requires: "Needs Completion", requiresKeys: ["completion"] },
      { key: "acceptSuggestionOnEnter", label: "Enter accepts suggestions", doc: "Whether Enter accepts the open suggestion: never (off, default — Enter creates a newline), smart (accepts only when it does not change the line beyond the word), or always." },
      { key: "autoCloseEnd", label: "Auto-close END on Enter", doc: "Pressing Enter after FOR / WHILE / IF / TRY / GROUP inserts an indented body and END skeleton, placing the cursor inside. When OFF, Enter falls back to Smart Enter if it is ON, otherwise to Monaco's newline." },
      { key: "smartEnter", label: "Smart Enter for ... continuations", doc: "Robot-aware newline: keeps step indentation, continues `...` rows with bare `...` (same indent, 4-space cells, no trailing spaces), empty `...` + Enter dedents to a plain step, and [Arguments]/[Documentation] rows continue with `...`. END/ELSE/etc. never get a `...` prefix. When OFF, Enter is Monaco's newline + auto-indent (FOR/IF/WHILE/TRY/GROUP still use Auto-close END if that is ON)." },
      { key: "autoCloseVariable", label: "Smart ${} autoclosing", doc: "Typing `{` right after `$` inserts the closing `}` and typing `}` jumps past it; typing `$` or `${` around a selection wraps it. Applies to RF/Python/resource files. When OFF, braces are plain characters." },
      { key: "autoClosingBrackets", label: "Auto-close brackets", doc: "Typing `(`, `[` or `{` inserts the matching closer. When OFF, closers must be typed manually." },
      { key: "autoClosingQuotes", label: "Auto-close quotes", doc: "Typing `\"` or `'` inserts the matching closing quote. When OFF, quotes stay single." },
      { key: "dropPaste", label: "Drop .resource + paste TSV", doc: "Dropping a .resource/.robot file inserts an import; pasting TSV from Excel/Sheets auto-converts tabs to RF cells. When OFF, drop/paste is verbatim." },
    ],
  },
  {
    id: "visual",
    title: "Editor Visuals",
    blurb: "Readability and language-aware highlighting. Purely visual — safe to toggle.",
    items: [
      { key: "minimap", label: "Minimap", doc: "Overview minimap in the editor. Auto-disabled for huge files. Micro placement/scale options stay out of Settings to avoid knob clutter." },
      { key: "stickyScroll", label: "Sticky scroll", doc: "Pins the current section/test/keyword header at the top while scrolling. Disabled for huge files." },
      { key: "bracketColorization", label: "Bracket colorization", doc: "Colors nested ()[]{} pairs. Works best with Indent guides ON." },
      { key: "indentGuides", label: "Indent guides", doc: "Vertical lines for indentation and bracket pairs. Visual only." },
      { key: "semanticHighlight", label: "Semantic highlight", doc: "Colors variables, control words, settings, tags and deprecated aliases beyond the TextMate grammar. When OFF, only basic syntax colors." },
      { key: "colorPreview", label: "Color preview + picker", doc: "Shows #rrggbb swatches and the color picker in supported files. When OFF, colors stay plain text." },
      { key: "spellcheck", label: "Spellcheck", doc: "Underlines typos in comments/docs/names (never code, variables, paths or tags). Add words via Custom words; off = no spell squiggles or spelling quick fixes." },
    ],
  },
  {
    id: "advanced",
    title: "Actions & Advanced",
    blurb: "Subsystem masters and editor behavior. Individual palette/context-menu actions are always available under these masters.",
    items: [
      { key: "rfActions", label: "RF actions & refactors (master)", doc: "Master for Robot Framework editor actions: cell/line tools, refactors, extract/inline variable, skeletons, sorting, conversions and other custom RF commands. When OFF, these actions are blocked." },
      { key: "dataActions", label: "Data-file actions (master)", doc: "Master for JSON/YAML/TOML/INI/CSV/Markdown/XML/Python/shell/Docker/lockfile/log transforms and validators. When OFF, data-file actions are blocked." },
      { key: "useEditorconfig", label: "EditorConfig support", doc: "Applies root .editorconfig globs per file for indent_style, indent_size/tab_width and trim_trailing_whitespace without overwriting saved settings. When OFF, Tab size / Insert spaces / Trim settings always win." },
      { key: "contextMenu", label: "Custom context menu", doc: "Grouped right-click menu (Navigate, Refactor, Data, Run, Cells, View + native Cut/Copy/Paste/Format). When OFF, right-click does nothing." },
      { key: "vimMode", label: "Vim mode", doc: "Minimal Normal/Insert handling: h/j/k/l, w/b, 0/$, i/a/o, x/dd/yy/p, u, G/gg and counts. Esc returns to Normal. When ON, single keys in Normal mode are intercepted." },
    ],
  },
];

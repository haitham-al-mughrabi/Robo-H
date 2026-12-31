// Code-editor feature regression checks: RF parsing/diagnostics on pipe +
// space formats, semantic token ordering, color parsing, unused vars, sorting.
// Run: npm run test:logic
import { execSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";
const appDir = join(dirname(fileURLToPath(import.meta.url)), "..");
const build = (src, out) =>
  execSync(`npx esbuild src/${src}.ts --bundle --platform=node --format=esm --outfile=/tmp/${out}.mjs --log-level=error`, { cwd: appDir });

for (const [src, out] of [
  ["robotEditorFeatures", "easyrf-ed-features"],
  ["robotEditorPro", "easyrf-ed-pro"],
  ["robotEditorSemantic", "easyrf-ed-semantic"],
  ["robotEditorPower", "easyrf-ed-power"],
  ["robotEditorRound4", "easyrf-ed-r4"],
  ["robotEditorRound5", "easyrf-ed-r5"],
  ["robotEditorRound8", "easyrf-ed-r8"],
  ["robotEditorRound10", "easyrf-ed-r10"],
  ["robotEditorRound11", "easyrf-ed-r11"],
  ["robotEditorRound13", "easyrf-ed-r13"],
  ["robotEditorRound7", "easyrf-ed-r7"],
  ["robotEditorRound6", "easyrf-ed-r6"],
  ["robotEditorRefactor", "easyrf-ed-refactor"],
  ["robotEditorDebug", "easyrf-ed-debug"],
]) build(src, out);

const f = await import("/tmp/easyrf-ed-features.mjs");
const pro = await import("/tmp/easyrf-ed-pro.mjs");
const sem = await import("/tmp/easyrf-ed-semantic.mjs");
const power = await import("/tmp/easyrf-ed-power.mjs");
const r4 = await import("/tmp/easyrf-ed-r4.mjs");
const r5 = await import("/tmp/easyrf-ed-r5.mjs");
const r8 = await import("/tmp/easyrf-ed-r8.mjs");
const r10 = await import("/tmp/easyrf-ed-r10.mjs");
const r11 = await import("/tmp/easyrf-ed-r11.mjs");
const r13 = await import("/tmp/easyrf-ed-r13.mjs");
const refactor = await import("/tmp/easyrf-ed-refactor.mjs");
const r7 = await import("/tmp/easyrf-ed-r7.mjs");
const r6 = await import("/tmp/easyrf-ed-r6.mjs");
const debug = await import("/tmp/easyrf-ed-debug.mjs");

let n = 0;
const ok = (cond, msg) => { n++; if (!cond) { console.error("FAIL", msg); process.exitCode = 1; } };
const eq = (a, b, msg) => { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { console.error("FAIL", msg, JSON.stringify(a), "!==", JSON.stringify(b)); process.exitCode = 1; } };

// --- pipe-format cells: 1-based start columns must point at the real char ---
eq(f.splitRfCells("| a | b |"), [{ text: "a", startCol: 3 }, { text: "b", startCol: 7 }], "pipe cell startCols are exact");
eq(f.splitRfCells("| Library | Browser | AS | B |").map((c) => c.text), ["Library", "Browser", "AS", "B"], "pipe cells split");
eq(f.splitRfCells("    Log    hi")[1], { text: "hi", startCol: 12 }, "space cell startCol");

// --- pipe definitions vs control rows (END must not become a test named END) ---
const pipeDoc = [
  "*** Test Cases ***",
  "| My Test |",
  "| | Log | hello |",
  "| | FOR | ${x} | IN RANGE | 3 |",
  "| | | Log | ${x} |",
  "| | END |",
].join("\n");
const blocks = f.parseRobotBlocks(pipeDoc).filter((b) => b.kind === "test");
eq(blocks.map((b) => b.name), ["My Test"], "pipe END is not a block definition");
const scan = f.scanControl(pipeDoc);
eq(scan.pairs.length, 1, "pipe control pair found");
eq([scan.pairs[0].type, scan.pairs[0].openLine, scan.pairs[0].closeLine], ["FOR", 4, 6], "pipe control pair lines");
eq(power.findMatchingControl(pipeDoc, 4), 6, "matching control jump in pipe format");
const crumb = power.computeBreadcrumb(pipeDoc, 5);
eq(crumb.testOrKeyword, "My Test", "breadcrumb test in pipe format");
eq(crumb.control, "FOR", "breadcrumb control in pipe format");
eq(f.computeRfDiagnostics(pipeDoc, { keywords: [], variables: [] }).length, 0, "clean pipe file has no diagnostics");

// --- unused scalar ${VAR} is reported (was skipped because name contains '$') ---
const vars = pro.findUnusedVariables("*** Variables ***\n${USED}    x\n${UNUSED}    y\n*** Test Cases ***\nT\n    Log    ${USED}");
eq(vars.map((v) => v.name), ["${UNUSED}"], "unused scalar variable detected");
eq(pro.findUnusedVariables("*** Variables ***\n${A}    1\n*** Test Cases ***\nT\n    Log    ${A}").length, 0, "used scalar variable not flagged");

// --- semantic tokens: sorted, non-negative deltaStart on every line ---
let semProvider = null;
sem.registerSemanticTokens(
  { languages: { registerDocumentSemanticTokensProvider: (_lang, p) => { semProvider = p; } } },
  { settingsRef: { current: { editor: { semanticHighlight: true } } } },
);
const semText = "*** Test Cases ***\n    FOR    ${x}    IN    @{L}";
const semModel = {
  getLineCount: () => 2,
  getValue: () => semText,
  getLineContent: (ln) => semText.split("\n")[ln - 1] ?? "",
};
const semData = Array.from(semProvider.provideDocumentSemanticTokens(semModel).data);
let badDelta = false;
for (let i = 0; i < semData.length; i += 5) {
  if (semData[i] < 0 || semData[i + 1] < 0) badDelta = true;
}
ok(semData.length > 0 && semData.length % 5 === 0, "semantic token data has complete 5-tuples");
ok(!badDelta, "semantic token deltas are non-negative");

// --- extended color parser: alpha kept, invalid rgb rejected ---
const rgba = r5.parseCssColorPure("rgba(10,20,30,0.5)");
ok(rgba && Math.abs(rgba.a - 0.5) < 1e-6, "rgba alpha parsed");
eq(r5.parseCssColorPure("rgb(foo,1,2)"), null, "invalid rgb rejected");
eq(r5.parseCssColorPure("rgb(100%, 0%, 50%)"), { r: 1, g: 0, b: 0.5, a: 1 }, "rgb percent parsed");
ok(r5.parseCssColorPure("hsla(120, 100%, 50%, 0.25)")?.a === 0.25, "hsla alpha parsed");

// --- sort sections preserves trailing newline at EOF ---
const sorted = r4.sortSectionsPure("*** Keywords ***\nK\n*** Settings ***\nLibrary X\n");
eq(sorted, "*** Settings ***\nLibrary X\n*** Keywords ***\nK\n", "sortSections keeps EOF newline");

// --- collapse blank lines handles CRLF ---
eq(r8.collapseBlankRunsPure("a\r\n\r\n\r\nb"), { text: "a\r\n\r\nb", runs: 1 }, "collapse blank runs CRLF");

// --- align trailing comments supports 1-char code ---
eq(r11.alignTrailingCommentsPure("a # one\nlong # two", 1, 2)?.text, "a     # one\nlong  # two", "align trailing comments single-char code");

// --- collectFileTags includes Task Tags ---
eq(f.collectFileTags("*** Settings ***\nTask Tags    smoke    fast\n").sort(), ["fast", "smoke"], "Task Tags collected");

// --- extract variable replaces the occurrence under the cursor ---
const ex = refactor.extractVariableEdit("*** Test Cases ***\nT\n    Log    foo    foo\n", 3, 19, "BAR");
ok(ex && ex.text.includes("Log    foo    ${BAR}"), "extract uses occurrence under cursor");

// --- CRLF files: trim/format/align/blank-collapse keep CRLF and fix spaces ---
eq(f.trimTrailingWhitespace("a  \r\nb\t\r\n"), "a\r\nb\r\n", "trimTrailingWhitespace handles CRLF");
eq(f.formatRobotText("*** settings ***\r\nLibrary  X  \r\n"), "*** Settings ***\r\nLibrary  X\r\n", "formatRobotText handles CRLF");
eq(f.alignRobotLines(["    Log    x  \r", "    Should Be Equal    a    b\r"]).lines[0], "    Log                x\r", "alignRobotLines keeps CRLF");
eq(f.formatRobotText("*** Settings ***\r\nLibrary X"), "*** Settings ***\r\nLibrary X\r\n", "formatRobotText adds CRLF final newline");

// --- diagnostics: local template/setup keywords and library-qualified calls are valid ---
const validKw = "*** Settings ***\nSuite Setup    My Local Kw\n*** Test Cases ***\nT\n    [Template]    My Local Kw\n    arg\n*** Keywords ***\nMy Local Kw\n    [Arguments]    ${x}\n    BuiltIn.Log    ${x}\n";
eq(f.computeRfDiagnostics(validKw, { keywords: [], variables: [] }).length, 0, "local template/setup + BuiltIn.Log accepted");

// --- unused scalar with extended access is used; unused extended arg not flagged ---
eq(pro.findUnusedVariables("*** Variables ***\n${A}    1\n${B}    2\n*** Test Cases ***\nT\n    Log    ${A.ok}").map((v) => v.name), ["${B}"], "extended variable access counts as use");
const extArg = "*** Keywords ***\nK\n    [Arguments]    ${User}\n    Log    ${user.name}\n";
eq(f.computeRfDiagnostics(extArg, { keywords: [], variables: [] }).filter((d) => /never used/.test(d.message)).length, 0, "argument case/extended use recognized");

// --- dry-run flags test with only [Documentation], not one with a step ---
eq(debug.computeDryRunDiagnostics("*** Test Cases ***\nOnly Doc\n    [Documentation]    hi\n    [Tags]    smoke\n").length, 1, "dry-run empty test with only doc/tags flagged");
eq(debug.computeDryRunDiagnostics("*** Test Cases ***\nReal\n    [Documentation]    hi\n    Log    x\n").length, 0, "dry-run test with step not flagged");

// --- convert indentation + number increment edge cases ---
eq(r6.convertIndentToTabsPure("      x", 4), "\t  x", "convert spaces to tabs keeps remainder");
eq(r7.incrementNumberPure("v = -01", 7, -1)?.text, "-02", "negative leading-zero decrement keeps sign+width");

// --- argument completion context: keyword call arguments + continuations ---
const argDoc = [
  "*** Keywords ***",
  "My Kw",
  "    ${x}=    Evaluate JavaScript    css=body    (el) => el.textContent",
  "    ...    assertion_operator=contains    timeout=5s    ",
  "    Log    hello",
  "*** Settings ***",
  "Documentation    x",
].join("\n");
const argLines = argDoc.split("\n");
const evLine = argLines[2];
const kwCol = evLine.indexOf("Evaluate JavaScript") + 1;
const contLine = argLines[3];
const contCol = contLine.length + 1;
const argCtx1 = f.resolveKeywordArgContext(argDoc, 4, contCol, null);
ok(argCtx1 && argCtx1.keywordName === "Evaluate JavaScript" && argCtx1.library === "Browser", "Browser arg context resolved on continuation row");
ok(argCtx1 && argCtx1.cellText === "" && argCtx1.cellStartCol === contCol, "continuation fresh arg cell position");
ok(argCtx1 && argCtx1.usedArgs.includes("css=body") && argCtx1.usedArgs.includes("assertion_operator=contains") && argCtx1.usedArgs.includes("timeout=5s"), "previous args collected across rows");
const argCtx2 = f.resolveKeywordArgContext(argDoc, 3, evLine.indexOf("css=body") + 1, null);
ok(argCtx2 && argCtx2.keywordName === "Evaluate JavaScript", "arg context on call row");
const argCtx3 = f.resolveKeywordArgContext(argDoc, 3, kwCol + 3, null);
eq(argCtx3, null, "keyword cell is not an argument cell");
const argCtx4 = f.resolveKeywordArgContext(argDoc, 4, 6, null);
eq(argCtx4, null, "cursor inside ... marker is not an arg cell");
const argCtx5 = f.resolveKeywordArgContext(argDoc, 5, argLines[4].length + 1, null);
ok(argCtx5 && argCtx5.keywordName === "Log" && argCtx5.library === "BuiltIn", "BuiltIn keyword args resolved");
ok(argCtx5 && argCtx5.args.length > 0, "BuiltIn static args available");
eq(f.resolveKeywordArgContext(argDoc, 7, 20, null), null, "settings section has no keyword arg context");


// --- Format Selection honors trimTrailingWhitespace ---
eq(f.formatRfRangeLines(["a  ", "b\t", "c\r"], true), ["a", "b", "c\r"], "range trim ON trims trailing whitespace");
eq(f.formatRfRangeLines(["a  ", "b\t", "c\r"], false), ["a  ", "b    ", "c\r"], "range trim OFF keeps trailing whitespace");

console.log(`editor-features: all ${n} assertions ${process.exitCode ? "FAILED" : "passed"}`);

import React from "react";

type Ed = Record<string, any>;
const on = (ed: Ed, k: string) => (ed as any)[k] !== false;
const off = (ed: Ed, k: string) => !on(ed, k);

function Box({ children, title }: { children: React.ReactNode; title?: string }) {
  return (
    <div
      title={title}
      style={{ marginTop: 8, border: "1px solid var(--border)", borderRadius: 8, overflow: "hidden", fontSize: 12 }}
    >
      <div
        style={{
          padding: "4px 8px",
          fontSize: 11,
          fontWeight: 700,
          background: "var(--panel)",
          borderBottom: "1px solid var(--border)",
          color: "var(--muted)",
        }}
      >
        Preview — live, follows the switches above
      </div>
      <div style={{ padding: 8, background: "var(--bg)", fontFamily: "var(--mono)" }}>{children}</div>
    </div>
  );
}

function Dim({ children }: { children: React.ReactNode }) {
  return <span style={{ color: "var(--muted)" }}>{children}</span>;
}

function CodeLine({ n, children, hl }: { n: number; children: React.ReactNode; hl?: boolean }) {
  return (
    <div
      style={{
        display: "flex",
        gap: 8,
        padding: "1px 4px",
        background: hl ? "var(--accent-soft, rgba(107,155,255,0.12))" : "transparent",
        borderRadius: 4,
      }}
    >
      <span style={{ width: 18, textAlign: "right", color: "var(--muted)", userSelect: "none" }}>{n}</span>
      <span style={{ whiteSpace: "pre-wrap", flex: 1 }}>{children}</span>
    </div>
  );
}

function Note({ children }: { children: React.ReactNode }) {
  return <div style={{ marginTop: 4, fontSize: 11, color: "var(--muted)" }}>{children}</div>;
}

export function CodeEditorPreview({ groupId, editor }: { groupId: string; editor: Ed }) {
  const ed = editor ?? {};
  switch (groupId) {
    case "completions": {
      if (off(ed, "completion")) {
        return (
          <Box>
            <CodeLine n={1}>{"    Log  hel|"}</CodeLine>
            <Note>No completions — master Completion is OFF.</Note>
          </Box>
        );
      }
      const rows = [
        { show: on(ed, "completionWorkspace"), label: "My Login Keyword", detail: "Python · Keyword · pages.resource" },
        { show: on(ed, "completionStdlib"), label: "Log", detail: "Python · BuiltIn" },
        { show: on(ed, "completionBrowserApi"), label: "Click", detail: "JS · Browser" },
        { show: on(ed, "completionRobot"), label: "FOR", detail: "Robot · Control" },
        { show: on(ed, "completionSnippets"), label: "FOR loop snippet", detail: "Robot · Snippet" },
        { show: on(ed, "completionJs"), label: "document.querySelector", detail: "JS" },
      ].filter((r) => r.show);
      return (
        <Box title="Suggestion widget + argument completion">
          <CodeLine n={1}>{on(ed, "inlineCompletions") ? "    Log  hello  <- ghost tail" : "    Log  hel|"}</CodeLine>
          <CodeLine n={2}>{"    Evaluate JavaScript    |"}</CodeLine>
          <Note>
            {on(ed, "completionArgs") ? "Args: selector= / function= / timeout= / assertion_operator=" : "Argument suggestions OFF"}
            {" · "}
            {on(ed, "autoImport") ? "Auto-import ON" : "Auto-import OFF"}
          </Note>
          <div
            style={{
              marginTop: 6,
              border: "1px solid var(--border)",
              borderRadius: 6,
              overflow: "hidden",
              background: "var(--panel)",
            }}
          >
            {rows.length === 0 && <div style={{ padding: 6 }}><Dim>All sources OFF — widget is empty.</Dim></div>}
            {rows.map((r) => (
              <div key={r.label} style={{ display: "flex", gap: 8, padding: "2px 8px" }}>
                <span>▸ {r.label}</span>
                <span style={{ flex: 1 }} />
                <Dim>{r.detail}</Dim>
              </div>
            ))}
          </div>
        </Box>
      );
    }
    case "hover": {
      const showInlay = on(ed, "inlayHints");
      return (
        <Box title="Hover, signature and inlay hints">
          <CodeLine n={1}>{"*** Variables ***"}</CodeLine>
          <CodeLine n={2}>{"${USER}    Alice"}</CodeLine>
          <CodeLine n={3}>{"*** Test Cases ***"}</CodeLine>
          <CodeLine n={4}>
            {"Login Test"}
            {showInlay && on(ed, "inlayVariables") ? <Dim>{"  = Alice"}</Dim> : null}
          </CodeLine>
          <CodeLine n={5}>
            {"    Log    ${USER}"}
            {showInlay && on(ed, "inlayArgs") ? <Dim>{"  message"}</Dim> : null}
          </CodeLine>
          {off(ed, "hover") ? (
            <Note>Hover popup OFF</Note>
          ) : (
            <Note>
              Hover: Log — BuiltIn · {on(ed, "docPreview") ? "structured doc preview" : "raw doc"}
            </Note>
          )}
          <Note>{on(ed, "signatureHelp") ? "Signature: Log  message  level=INFO …" : "Signature help OFF"}</Note>
        </Box>
      );
    }
    case "navigation": {
      return (
        <Box title="Navigation and structure">
          <CodeLine n={1}>{"*** Test Cases ***"}</CodeLine>
          <CodeLine n={2} hl={on(ed, "documentSymbols")}>{"Login Test"}</CodeLine>
          <CodeLine n={3}>{"    Click    id=login"}</CodeLine>
          <Note>
            {on(ed, "definition") ? "F12 / Ctrl+Click jumps to definition" : "Go to definition OFF"}
            {" · "}
            {on(ed, "references") ? "Shift+F12 peek" : "References peek OFF"}
            {" · "}
            {on(ed, "renameProvider") ? "F2 rename" : "Inline rename OFF"}
          </Note>
          <Note>
            {on(ed, "documentSymbols") ? "Outline populated" : "Outline empty"}
            {" · "}
            {on(ed, "workspaceSymbols") ? "Cmd+T workspace search" : "Workspace symbols OFF"}
            {" · "}
            {on(ed, "folding") ? "Folding ON" : "Folding OFF"}
          </Note>
        </Box>
      );
    }
    case "diagnostics": {
      return (
        <Box title="Diagnostics, quick fixes and lenses">
          <CodeLine n={1}>{on(ed, "codeLens") && on(ed, "codeLensTests") ? "▶ Run \"Login\"  ✓ 12ms" : "    "}</CodeLine>
          <CodeLine n={2}>{"Login Test"}</CodeLine>
          <CodeLine n={3}>{"    Click    id=login"}</CodeLine>
          <CodeLine n={4}>
            {"    Lgo    hello"}
            {on(ed, "errorLens") ? <Dim>{"  ◉ Unknown keyword"}</Dim> : null}
          </CodeLine>
          <Note>
            {on(ed, "diagnostics") ? "rf squiggles ON" : "rf diagnostics OFF"}
            {" · "}
            {on(ed, "lightbulb") ? "💡 quick fixes available" : "Lightbulb OFF"}
            {" · "}
            {on(ed, "glyphMargin") ? "Gutter icons ON" : "Glyph margin OFF — all gutters hidden"}
          </Note>
          <Note>
            {on(ed, "dryRunLint") ? "Empty test hints ON" : "Empty test hints OFF"}
            {" · "}
            {on(ed, "tagLens") ? "Tag hover counts ON" : "Tag hover counts OFF"}
            {" · "}
            {on(ed, "locatorLens") ? "Locator hover hint ON" : "Locator hover hint OFF"}
          </Note>
        </Box>
      );
    }
    case "format": {
      return (
        <Box title="Formatting and explicit-save cleanup">
          <CodeLine n={1}>{"*** settings ***   "}</CodeLine>
          <CodeLine n={2}>{"Library  Browser\t"}</CodeLine>
          <Note>{on(ed, "formatDocument") ? "Format Document: normalizes names + indentation" : "Format Document provider OFF"}</Note>
          <Note>
            {on(ed, "formatOnSave") ? "Format on save ON" : "Format on save OFF"}
            {" · "}
            {on(ed, "trimTrailingWhitespace") ? "Trim trailing whitespace ON" : "Trim trailing whitespace OFF"}
            {" · "}
            {on(ed, "alignOnSave") ? "Align on save ON" : "Align on save OFF"}
          </Note>
          <Note>
            {on(ed, "saveCleanupPlus") ? "Save cleanup plus ON" : "Save cleanup plus OFF"}
            {" · "}
            {on(ed, "organizeImportsOnSave") ? "Organize imports on save ON" : "Organize imports on save OFF"}
            {" · "}
            Line endings: {String((ed as any).lineEndingNormalize ?? "off")}
          </Note>
        </Box>
      );
    }
    case "typing": {
      return (
        <Box title="Typing and cell editing">
          <CodeLine n={1}>{"FOR    ${i}    IN RANGE    3"}</CodeLine>
          <CodeLine n={2}>{"    Log    ${i}"}</CodeLine>
          <CodeLine n={3}>{"END"}</CodeLine>
          <Note>
            {on(ed, "cellNavOnTab") ? "Tab jumps between RF cells" : "Tab inserts spaces/tabs"}
            {" · "}
            {on(ed, "tabCompletion") ? "Tab accepts open suggestion" : "Tab does not accept suggestion"}
            {" · "}
            Enter accepts suggestion: {String((ed as any).acceptSuggestionOnEnter ?? "off")}
          </Note>
          <Note>
            {on(ed, "smartEnter") ? "Smart Enter: … continues, empty … dedents" : "Smart Enter OFF"}
            {" · "}
            {on(ed, "autoCloseEnd") ? "Auto-close END ON" : "Auto-close END OFF"}
            {" · "}
            {on(ed, "autoCloseVariable") ? "${} autoclose ON" : "${} autoclose OFF"}
          </Note>
          <Note>
            Brackets {on(ed, "autoClosingBrackets") ? "ON" : "OFF"} · Quotes {on(ed, "autoClosingQuotes") ? "ON" : "OFF"} · TSV paste {on(ed, "dropPaste") ? "ON" : "OFF"}
          </Note>
        </Box>
      );
    }
    case "visual": {
      return (
        <Box title="Editor visuals">
          <CodeLine n={1} hl={true}>{"*** Settings ***"}</CodeLine>
          <CodeLine n={2}>{"Library    Browser"}</CodeLine>
          <Note>
            Minimap {on(ed, "minimap") ? "ON" : "OFF"} · Sticky scroll {on(ed, "stickyScroll") ? "ON" : "OFF"} · Semantic highlight {on(ed, "semanticHighlight") ? "ON" : "OFF"}
          </Note>
          <Note>
            Indent guides {on(ed, "indentGuides") ? "ON" : "OFF"} · Bracket colors {on(ed, "bracketColorization") ? "ON" : "OFF"} · Color swatches {on(ed, "colorPreview") ? "ON" : "OFF"}
          </Note>
          <Note>{on(ed, "spellcheck") ? "Spellcheck squiggles ON" : "Spellcheck OFF"}</Note>
        </Box>
      );
    }
    case "advanced": {
      return (
        <Box title="Actions, EditorConfig and modes">
          <CodeLine n={1}>{"*** Settings ***"}</CodeLine>
          <CodeLine n={2}>{"Resource    POM/Login.resource"}</CodeLine>
          <Note>
            RF actions {on(ed, "rfActions") ? "ON" : "OFF"} · Data actions {on(ed, "dataActions") ? "ON" : "OFF"}
          </Note>
          <Note>
            EditorConfig {on(ed, "useEditorconfig") ? "ON" : "OFF"} · Context menu {on(ed, "contextMenu") ? "ON" : "OFF"} · Vim mode {on(ed, "vimMode") ? "ON" : "OFF"}
          </Note>
        </Box>
      );
    }
    default:
      return null;
  }
}

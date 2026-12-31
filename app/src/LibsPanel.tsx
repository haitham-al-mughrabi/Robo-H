import { useMemo, useState } from "react";
import { api } from "./api";
import { useT } from "./i18n";
import PanelEmpty from "./PanelEmpty";
import { copyFallback } from "./dialog";
import { getBuiltinDocs, type BuiltinDocLibrary, type BuiltinDocsId } from "./builtinDocs";

type LibKeyword = {
  name: string;
  args: string[];
  doc: string;
  library?: string;
  libraryTitle?: string;
  category?: string;
  importPath?: string;
  example?: string;
};
type LibSpec = { name: string; version: string; doc: string; keywords: LibKeyword[] };

const SUGGESTIONS = ["Browser", "SeleniumLibrary", "Collections", "String", "DateTime", "OperatingSystem", "BuiltIn"];

// Library reference: live keyword browser for any installed Robot library
// (or .py path) via `robot.libdoc`. Search, read plain-text docs, insert
// the keyword name into the open file. Add the `Library` import yourself —
// the Imports panel flags it when missing.
export default function LibsPanel({ root, python, onInsert, onManageLibraries }: {
  root: string;
  python: string;
  onInsert: (text: string) => void;
  onManageLibraries?: () => void;
}) {
  const { t } = useT();
  const [lib, setLib] = useState("Browser");
  const [spec, setSpec] = useState<LibSpec | null>(null);
  const [err, setErr] = useState("");
  const [busy, setBusy] = useState(false);
  const [filter, setFilter] = useState("");
  const [open, setOpen] = useState<string | null>(null);
  const [copied, setCopied] = useState("");
  const [builtinId, setBuiltinId] = useState<BuiltinDocsId | null>(null);
  const [scope, setScope] = useState("all");

  async function load(name?: string) {
    const target = (name ?? lib).trim();
    if (!target || busy) return;
    const norm = target.toLowerCase();
    const builtin: BuiltinDocsId | null =
      norm === "generics" || norm === "generic" || norm === "easyrf generics" ? "generics"
      : norm === "generators" || norm === "generator" || norm === "easyrf generators" ? "generators"
      : null;
    if (builtin) {
      const docs = getBuiltinDocs(builtin);
      setBusy(true);
      setErr("");
      setBuiltinId(builtin);
      setSpec({
        name: builtin === "generics" ? "Generics" : "Generators",
        version: `${docs.libraries.length} libs · ${docs.keywords.length} keywords`,
        doc: t((builtin === "generics" ? "libs.genericsIntro" : "libs.generatorsIntro") as any),
        keywords: docs.keywords,
      });
      setLib(target);
      setOpen(null);
      setScope("all");
      setFilter("");
      setBusy(false);
      return;
    }
    setBusy(true);
    setErr("");
    try {
      const s = await api.libKeywords(python || undefined, target);
      setSpec(s as LibSpec);
      setBuiltinId(null);
      setScope("all");
      setLib(target);
      setOpen(null);
    } catch (e: any) {
      setSpec(null);
      setBuiltinId(null);
      setErr(String(e));
    } finally {
      setBusy(false);
    }
  }

  const builtinDocs = builtinId ? getBuiltinDocs(builtinId) : null;
  const scopeGroups = useMemo((): [string, BuiltinDocLibrary[]][] => {
    if (!builtinDocs) return [];
    const map = new Map<string, BuiltinDocLibrary[]>();
    for (const lib of builtinDocs.libraries) {
      const cat = lib.category || "General";
      const list = map.get(cat);
      if (list) list.push(lib);
      else map.set(cat, [lib]);
    }
    return [...map.entries()].sort(([a], [b]) => a.localeCompare(b));
  }, [builtinDocs]);
  const scopeLib = useMemo(() => {
    if (!builtinDocs || scope === "all") return null;
    return builtinDocs.libraries.find((l) => l.name === scope) ?? null;
  }, [builtinDocs, scope]);
  const filtered = useMemo(() => {
    if (!spec) return [];
    const f = filter.trim().toLowerCase();
    let list = spec.keywords;
    if (builtinId && scope !== "all") list = list.filter((k) => k.library === scope);
    if (f) {
      list = list.filter((k) =>
        `${k.name}\n${k.doc}\n${k.library ?? ""}\n${k.category ?? ""}\n${(k.args ?? []).join(" ")}`
          .toLowerCase()
          .includes(f)
      );
    }
    return list;
  }, [spec, filter, builtinId, scope]);
  const shown = useMemo(() => filtered.slice(0, builtinId ? 500 : 300), [filtered, builtinId]);
  const kwKey = (k: LibKeyword) => `${k.library ?? ""}::${k.name}`;

  async function copy(text: string, key: string) {
    try {
      await navigator.clipboard.writeText(text);
    } catch {
      copyFallback(text);
    }
    setCopied(key);
    setTimeout(() => setCopied(""), 1200);
  }

  if (!root) return <div className="muted">{t("libs.openProject")}</div>;

  return (
    <div className="panel">
      <div className="panel-card panel-toolbar">
      <div className="row wrap" style={{ width: "100%" }}>
        <input value={lib} onChange={(e) => setLib(e.target.value)}
          placeholder={t("libs.libPh")} dir="ltr" style={{ flex: "1 1 140px", minWidth: 0, maxWidth: "100%", fontFamily: "var(--mono)", fontSize: 12 }}
          onKeyDown={(e) => { if (e.key === "Enter") void load(); }} />
        <button className="primary" disabled={busy || !lib.trim()} onClick={() => void load()}>
          {busy ? t("libs.loading") : t("libs.load")}
        </button>
        {onManageLibraries && (
          <button onClick={onManageLibraries} title={t("libs.manage")}>{t("libs.manage")}</button>
        )}
        <input value={filter} onChange={(e) => setFilter(e.target.value)}
          placeholder={t("libs.filterPh")} style={{ flex: "1 1 140px", minWidth: 0, maxWidth: "100%" }} />
        {spec && <span className="muted" style={{ fontSize: 12 }}>{t("libs.count", { n: spec.keywords.length })}</span>}
      </div>
      <div className="row wrap" style={{ width: "100%" }}>
        {SUGGESTIONS.map((s) => (
          <button key={s} className={spec?.name === s ? "active" : ""} onClick={() => void load(s)}
            title={t("libs.loadHint", { n: s })} dir="ltr" style={{ fontFamily: "var(--mono)", fontSize: 11 }}>{s}</button>
        ))}
        <button className={builtinId === "generics" ? "active" : ""} onClick={() => void load("Generics")} title={t("libs.genericsHint" as any)}>
          {t("libs.generics" as any)}
        </button>
        <button className={builtinId === "generators" ? "active" : ""} onClick={() => void load("Generators")} title={t("libs.generatorsHint" as any)}>
          {t("libs.generators" as any)}
        </button>
      </div>
      </div>
      {err && <div style={{ color: "var(--red)", marginBottom: 6 }} dir="auto">{err}</div>}
      {spec && spec.doc && (
        <div className="muted" dir="auto" style={{ fontSize: 11, marginBottom: 8, maxWidth: 900 }}>
          <b dir="ltr">{spec.name}</b>{spec.version && <span className="pill" dir="ltr" style={{ marginInlineStart: 6 }}>{builtinId ? spec.version : `v${spec.version}`}</span>} — {spec.doc.slice(0, 300)}{spec.doc.length > 300 ? "…" : ""}
        </div>
      )}
      {builtinDocs && (
        <div className="panel-card libs-builtin-info">
          <div className="row wrap" style={{ alignItems: "center", gap: 6 }}>
            <span className="pill">{builtinDocs.libraries.length} {t("libs.libraries" as any)}</span>
            <span className="pill">{builtinDocs.keywords.length} {t("libs.keywords" as any)}</span>
            <select
              value={scope}
              onChange={(e) => { setScope(e.target.value); setOpen(null); }}
              aria-label={t("libs.scope" as any)}
              title={t("libs.scopeHint" as any)}
              style={{ flex: "1 1 180px", minWidth: 0, maxWidth: "100%", fontSize: 12 }}
            >
              <option value="all">{t("libs.allLibraries" as any)} ({builtinDocs.libraries.length})</option>
              {scopeGroups.map(([cat, libs]) => (
                <optgroup key={cat} label={cat}>
                  {libs.map((l) => (
                    <option key={l.name} value={l.name}>{l.title && l.title !== l.name ? `${l.title} — ${l.name}` : l.name}</option>
                  ))}
                </optgroup>
              ))}
            </select>
          </div>
          {scopeLib && (
            <div className="libs-lib-info">
              <b>{scopeLib.title && scopeLib.title !== scopeLib.name ? `${scopeLib.title} — ${scopeLib.name}` : scopeLib.name}</b>
              {!!scopeLib.description && <div className="muted">{scopeLib.description}</div>}
              {!!scopeLib.importPath && <code dir="ltr">Library    {scopeLib.importPath}</code>}
              {!!scopeLib.example && <pre className="libs-example" dir="ltr">{scopeLib.example}</pre>}
            </div>
          )}
        </div>
      )}
      {!spec && !err && <PanelEmpty id="libs" title={t("libs.empty")} />}
      {spec && !shown.length && <div className="muted">{t("libs.noMatch")}</div>}
      {shown.map((k) => {
        const key = kwKey(k);
        return (
        <div key={key} className="card" style={{ marginBottom: 6 }}>
          <div className="row wrap" style={{ alignItems: "center" }}>
            <button className="pill" onClick={() => setOpen(open === key ? null : key)}
              title={t("libs.expandHint")} dir="ltr"
              style={{ fontFamily: "var(--mono)", fontSize: 12, cursor: "pointer", minWidth: 0, maxWidth: "100%", overflow: "hidden", textOverflow: "ellipsis" }}>
              {open === key ? "▾ " : "▸ "}{k.name}
            </button>
            {builtinId && k.library && (
              <span className="pill libs-lib-pill" title={k.importPath} dir="ltr">
                {k.category ? `${k.category} · ` : ""}{k.library}
              </span>
            )}
            <span style={{ flex: "1 0 auto", minWidth: 8 }} />
            <button className="primary" onClick={() => onInsert(k.name)} title={t("libs.insertHint", { n: k.name })}>
              + {t("libs.insert")}
            </button>
            <button onClick={() => void copy(k.name, key)} title={t("libs.copyHint")}>
              {copied === key ? t("libs.copied") : "⧉"}
            </button>
          </div>
          <div className="muted" dir="ltr" style={{ fontFamily: "var(--mono)", fontSize: 11, marginTop: 2, overflowWrap: "anywhere" }}>
            {k.args.length ? k.args.join("  |  ") : t("libs.noArgs")}
          </div>
          {open === key && (k.doc || k.importPath || k.example) && (
            <div className="libs-kw-doc" dir="auto">
              {!!k.importPath && <code dir="ltr">Library    {k.importPath}</code>}
              {!!k.doc && <div style={{ fontSize: 12, lineHeight: 1.6, whiteSpace: "pre-wrap", overflowWrap: "anywhere" }}>{k.doc}</div>}
              {!!k.example && <pre className="libs-example" dir="ltr">{k.example}</pre>}
            </div>
          )}
        </div>
        );
      })}
      {spec && filtered.length > shown.length && (
        <div className="muted">{t("libs.andMore", { n: filtered.length - shown.length })}</div>
      )}
    </div>
  );
}

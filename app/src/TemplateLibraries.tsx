import { useEffect, useMemo, useState } from "react";
import { Package, RefreshCw, X } from "lucide-react";
import { api, type LibrarySyncReport, type TemplateLibraries, type TemplateLibrary } from "./api";
import { useT } from "./i18n";
import { confirmNative } from "./dialog";

const CATEGORY_TITLES: Record<string, string> = {
  Core: "Core & Shared",
  FoodAndBeverage: "Food & Beverage",
  HealthAndBeauty: "Health & Beauty",
  HomeServices: "Home Services",
  ArtsAndMedia: "Arts & Media",
  PublicServices: "Public Services",
  Interaction: "Interaction",
  Assertions: "Assertions",
  Capture: "Capture & Inspect",
  Navigation: "Navigation",
  Components: "Components",
  Browser: "Browser & Accessibility",
  Diagnostics: "Diagnostics & Reporting",
  General: "General",
};

function categoryTitle(cat: string) {
  if (!cat) return CATEGORY_TITLES.General;
  return CATEGORY_TITLES[cat] ?? cat.replace(/([a-z])([A-Z])/g, "$1 $2");
}

function matches(item: TemplateLibrary, q: string) {
  if (!q) return true;
  return `${item.title}\n${item.name}\n${item.file}\n${item.category}\n${item.description}`.toLowerCase().includes(q);
}

function LibraryChecklist({
  title,
  items,
  selected,
  onToggle,
  showStatus = false,
  onSelectAll,
  onSelectNone,
}: {
  title: string;
  items: TemplateLibrary[];
  selected: Set<string>;
  onToggle: (file: string) => void;
  showStatus?: boolean;
  onSelectAll?: () => void;
  onSelectNone?: () => void;
}) {
  const { t } = useT();
  const [search, setSearch] = useState("");
  const q = search.trim().toLowerCase();
  const filtered = useMemo(() => items.filter((it) => matches(it, q)), [items, q]);
  const grouped = useMemo(() => {
    const map = new Map<string, TemplateLibrary[]>();
    for (const item of filtered) {
      const key = item.category || "General";
      const list = map.get(key);
      if (list) list.push(item);
      else map.set(key, [item]);
    }
    return [...map.entries()].sort(([a], [b]) => categoryTitle(a).localeCompare(categoryTitle(b)));
  }, [filtered]);
  const selectedCount = useMemo(
    () => items.filter((it) => (showStatus && it.status === "current") || selected.has(it.file)).length,
    [items, selected, showStatus]
  );

  return (
    <div className="lib-picker-group">
      <div className="lib-picker-head">
        <b>{title}</b>
        <span className="muted">{t("libpicker.selected", { n: selectedCount, total: items.length })}</span>
        <span style={{ flex: 1 }} />
        {onSelectAll && <button type="button" className="link-btn" onClick={onSelectAll}>{t("libpicker.selectAll")}</button>}
        {onSelectNone && <button type="button" className="link-btn" onClick={onSelectNone}>{t("libpicker.clear")}</button>}
      </div>
      <input
        className="lib-picker-search"
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        placeholder={t("libpicker.search")}
        aria-label={title}
      />
      <div className="lib-picker-list" role="group" aria-label={title}>
        {grouped.map(([cat, list]) => (
          <div key={cat} className="lib-pick-group">
            <div className="lib-pick-cat">
              <span>{categoryTitle(cat)}</span>
              <span className="lib-pick-cat-count">{list.length}</span>
            </div>
            {list.map((item) => {
              const isCurrent = showStatus && item.status === "current";
              const checked = showStatus ? isCurrent || selected.has(item.file) : selected.has(item.file);
              const statusLabel =
                item.status === "current"
                  ? t("libmgr.status.current")
                  : item.status === "outdated"
                    ? t("libmgr.status.outdated")
                    : t("libmgr.status.missing");
              return (
                <label
                  key={item.file}
                  className={`lib-pick-row${isCurrent ? " current" : ""}${checked ? " on" : ""}`}
                  title={item.description || item.file}
                >
                  <input
                    type="checkbox"
                    checked={checked}
                    disabled={isCurrent}
                    onChange={() => onToggle(item.file)}
                  />
                  <span className="lib-pick-main">
                    <span className="lib-pick-title">
                      <b>{item.title}</b>
                      <span className="lib-pick-file" dir="ltr">{item.file}</span>
                    </span>
                    {item.description && <span className="lib-pick-desc">{item.description}</span>}
                  </span>
                  {showStatus && (
                    <span
                      className={`pill lib-status ${item.status}`}
                      title={item.status === "outdated" ? t("libmgr.status.outdatedHint") : undefined}
                    >
                      {statusLabel}
                    </span>
                  )}
                  <span className="pill" title={t("libpicker.keywordsHint")}>{t("libpicker.keywords", { n: item.keywords })}</span>
                </label>
              );
            })}
          </div>
        ))}
        {!filtered.length && <div className="muted" style={{ padding: 8 }}>{t("libpicker.noMatch")}</div>}
      </div>
    </div>
  );
}

/** Searchable Generic + DataGenerator picker used inside the New Project wizard. */
export function TemplateLibraryPicker({
  data,
  selectedGenerics,
  selectedGenerators,
  onChangeGenerics,
  onChangeGenerators,
}: {
  data: TemplateLibraries;
  selectedGenerics: string[];
  selectedGenerators: string[];
  onChangeGenerics: (next: string[]) => void;
  onChangeGenerators: (next: string[]) => void;
}) {
  const { t } = useT();
  const gSet = useMemo(() => new Set(selectedGenerics), [selectedGenerics]);
  const dSet = useMemo(() => new Set(selectedGenerators), [selectedGenerators]);

  function toggle(set: Set<string>, file: string, setter: (next: string[]) => void, allFiles: string[]) {
    const next = new Set(set);
    if (next.has(file)) next.delete(file);
    else next.add(file);
    setter(allFiles.filter((f) => next.has(f)));
  }

  const allGenerics = useMemo(() => data.generics.map((x) => x.file), [data.generics]);
  const allGenerators = useMemo(() => data.generators.map((x) => x.file), [data.generators]);

  return (
    <div className="lib-picker">
      <div className="opt-head">
        <b>{t("libpicker.title")}</b> <span className="muted">{t("libpicker.note")}</span>
      </div>
      <div className="row wrap" style={{ marginBottom: 6 }}>
        <button type="button" onClick={() => { onChangeGenerics(allGenerics); onChangeGenerators(allGenerators); }}>
          {t("libpicker.selectAll")}
        </button>
        <button type="button" onClick={() => { onChangeGenerics([]); onChangeGenerators([]); }}>
          {t("libpicker.clear")}
        </button>
        <span className="pill">{t("libpicker.genericCount", { n: gSet.size, total: allGenerics.length })}</span>
        <span className="pill">{t("libpicker.generatorCount", { n: dSet.size, total: allGenerators.length })}</span>
      </div>
      <LibraryChecklist
        title={t("libpicker.generics")}
        items={data.generics}
        selected={gSet}
        onToggle={(file) => toggle(gSet, file, onChangeGenerics, allGenerics)}
        onSelectAll={() => onChangeGenerics(allGenerics)}
        onSelectNone={() => onChangeGenerics([])}
      />
      <LibraryChecklist
        title={t("libpicker.generators")}
        items={data.generators}
        selected={dSet}
        onToggle={(file) => toggle(dSet, file, onChangeGenerators, allGenerators)}
        onSelectAll={() => onChangeGenerators(allGenerators)}
        onSelectNone={() => onChangeGenerators([])}
      />
    </div>
  );
}

/** Existing-project manager: add missing libraries or update installed ones. */
export function TemplateLibrariesModal({
  root,
  template,
  onClose,
  onSynced,
}: {
  root: string;
  template: string;
  onClose: () => void;
  onSynced?: () => void;
}) {
  const { t } = useT();
  const [data, setData] = useState<TemplateLibraries | null>(null);
  const [loading, setLoading] = useState(false);
  const [busy, setBusy] = useState(false);
  const [err, setErr] = useState("");
  const [report, setReport] = useState<LibrarySyncReport | null>(null);
  const [selGenerics, setSelGenerics] = useState<Set<string>>(new Set());
  const [selGenerators, setSelGenerators] = useState<Set<string>>(new Set());

  async function load() {
    setLoading(true);
    setErr("");
    try {
      const d = await api.templateLibraries(template, root);
      setData(d);
      setSelGenerics(new Set());
      setSelGenerators(new Set());
    } catch (e: any) {
      setErr(String(e?.message ?? e));
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [root, template]);

  function toggle(set: Set<string>, setter: (next: Set<string>) => void, file: string) {
    const next = new Set(set);
    if (next.has(file)) next.delete(file);
    else next.add(file);
    setter(next);
  }

  function selectWhere(pred: (item: TemplateLibrary) => boolean) {
    if (!data) return;
    setSelGenerics(new Set(data.generics.filter(pred).map((x) => x.file)));
    setSelGenerators(new Set(data.generators.filter(pred).map((x) => x.file)));
  }

  const itemCounts = useMemo(() => {
    const all = data ? [...data.generics, ...data.generators] : [];
    const installed = all.filter((x) => x.installed).length;
    const outdated = all.filter((x) => x.status === "outdated").length;
    const missing = all.filter((x) => x.status === "missing").length;
    return { total: all.length, installed, outdated, missing };
  }, [data]);

  const selectedFiles = useMemo(() => {
    if (!data) return { generics: [] as string[], generators: [] as string[], outdated: false };
    const g = data.generics.filter((x) => x.status !== "current" && selGenerics.has(x.file));
    const d = data.generators.filter((x) => x.status !== "current" && selGenerators.has(x.file));
    return {
      generics: g.map((x) => x.file),
      generators: d.map((x) => x.file),
      outdated: [...g, ...d].some((x) => x.status === "outdated"),
    };
  }, [data, selGenerics, selGenerators]);
  const selectedCount = selectedFiles.generics.length + selectedFiles.generators.length;

  async function applySelected() {
    if (!data || busy || selectedCount === 0) return;
    if (selectedFiles.outdated) {
      const ok = await confirmNative(t("libmgr.confirmApply"), t("libmgr.title"));
      if (!ok) return;
    }
    setBusy(true);
    setErr("");
    setReport(null);
    try {
      const r = await api.syncTemplateLibraries(root, template, selectedFiles.generics, selectedFiles.generators);
      setReport(r);
      await load();
      onSynced?.();
    } catch (e: any) {
      setErr(String(e?.message ?? e));
    } finally {
      setBusy(false);
    }
  }

  async function updateInstalled() {
    if (!data || busy) return;
    const ok = await confirmNative(t("libmgr.confirmUpdate"), t("libmgr.title"));
    if (!ok) return;
    setBusy(true);
    setErr("");
    setReport(null);
    try {
      const r = await api.updateTemplateLibraries(root, template);
      setReport(r);
      await load();
      onSynced?.();
    } catch (e: any) {
      setErr(String(e?.message ?? e));
    } finally {
      setBusy(false);
    }
  }

  const changed = report ? [...report.updated, ...report.copied] : [];
  const reportEmpty = !!report && report.copied.length === 0 && report.updated.length === 0;

  return (
    <div className="modal-back">
      <div className="modal settings-modal libmgr-modal" role="dialog" aria-label={t("libmgr.title")}>
        <div className="libmgr-head">
          <div>
            <h3 style={{ margin: "0 0 3px", display: "flex", alignItems: "center", gap: 8 }}>
              <Package size={17} aria-hidden /> {t("libmgr.title")}
              <span className="pill" dir="ltr">{template}</span>
            </h3>
            <div className="muted" style={{ fontSize: 12 }}>{t("libmgr.sub")}</div>
          </div>
          <button className="icon-btn" onClick={onClose} disabled={busy} title={t("common.close")} aria-label={t("common.close")}>
            <X size={15} aria-hidden />
          </button>
        </div>

        {err && <div style={{ color: "var(--red)", fontSize: 12, margin: "6px 0", whiteSpace: "pre-wrap" }}>{err}</div>}

        {loading && !data && <div className="muted" style={{ padding: 18 }}>{t("libpicker.loading")}</div>}

        {data && !data.available && (
          <div className="muted" style={{ padding: 18 }}>{t("libmgr.unavailable")}</div>
        )}

        {data && data.available && (
          <>
            <div className="libmgr-toolbar">
              <div className="row wrap" style={{ flex: 1 }}>
                <span className="pill">{t("libmgr.installed", { i: itemCounts.installed, n: itemCounts.total })}</span>
                <span className="pill">{t("libmgr.outdatedCount", { n: itemCounts.outdated })}</span>
                <span className="pill">{t("libmgr.missingCount", { n: itemCounts.missing })}</span>
              </div>
              <div className="row wrap">
                <button disabled={busy || loading} onClick={() => void load()} title={t("libmgr.reloadHint")}>
                  <RefreshCw size={13} aria-hidden /> {t("libmgr.reload")}
                </button>
                <button disabled={busy || loading || itemCounts.installed === 0} onClick={() => void updateInstalled()} title={t("libmgr.updateHint")}>
                  {t("libmgr.updateInstalled")}
                </button>
              </div>
            </div>

            <div className="libmgr-actions">
              <button disabled={busy || itemCounts.missing === 0} onClick={() => selectWhere((x) => x.status === "missing")}>
                {t("libmgr.selectMissing")}
              </button>
              <button disabled={busy || itemCounts.outdated === 0} onClick={() => selectWhere((x) => x.status === "outdated")}>
                {t("libmgr.selectOutdated")}
              </button>
              <button disabled={busy || selectedCount === 0} onClick={() => { setSelGenerics(new Set()); setSelGenerators(new Set()); }}>
                {t("libpicker.clear")}
              </button>
              <span style={{ flex: 1 }} />
              <button className="primary" disabled={busy || loading || selectedCount === 0} onClick={() => void applySelected()}>
                {busy ? t("wizard.working") : t("libmgr.apply", { n: selectedCount })}
              </button>
            </div>

            <div className="libmgr-body">
              <LibraryChecklist
                title={t("libpicker.generics")}
                items={data.generics}
                selected={selGenerics}
                showStatus
                onToggle={(file) => toggle(selGenerics, setSelGenerics, file)}
              />
              <LibraryChecklist
                title={t("libpicker.generators")}
                items={data.generators}
                selected={selGenerators}
                showStatus
                onToggle={(file) => toggle(selGenerators, setSelGenerators, file)}
              />
            </div>

            {report && (
              <div className="libmgr-report" role="status">
                <b>{reportEmpty ? t("libmgr.upToDate") : t("libmgr.report", { c: report.copied.length, u: report.updated.length, k: report.unchanged })}</b>
                {changed.length > 0 && (
                  <details>
                    <summary>{t("libmgr.changedFiles", { n: changed.length })}</summary>
                    <pre className="log" dir="ltr" style={{ maxHeight: 110, whiteSpace: "pre-wrap" }}>{changed.join("\n")}</pre>
                  </details>
                )}
              </div>
            )}
          </>
        )}

        <div className="row" style={{ justifyContent: "flex-end", marginTop: 10 }}>
          <button onClick={onClose} disabled={busy}>{t("common.close")}</button>
        </div>
      </div>
    </div>
  );
}

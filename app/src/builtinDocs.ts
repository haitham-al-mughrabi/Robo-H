import genericMd from "../../docs/generic-keywords-reference.md?raw";
import generatorMd from "../../docs/generator-libraries-reference.md?raw";

export type BuiltinDocsId = "generics" | "generators";

export type BuiltinDocKeyword = {
  name: string;
  args: string[];
  doc: string;
  library: string;
  libraryTitle: string;
  category: string;
  importPath: string;
  example?: string;
};

export type BuiltinDocLibrary = {
  name: string;
  title: string;
  category: string;
  importPath: string;
  description: string;
  example?: string;
  keywords: BuiltinDocKeyword[];
};

export type BuiltinDocsSet = {
  id: BuiltinDocsId;
  title: string;
  libraries: BuiltinDocLibrary[];
  keywords: BuiltinDocKeyword[];
};

function cleanInline(s: string): string {
  return s
    .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
    .replace(/`([^`]*)`/g, "$1")
    .replace(/\*\*([^*]+)\*\*/g, "$1")
    .replace(/\s+/g, " ")
    .trim();
}

function splitArgs(raw: string): string[] {
  const s = cleanInline(raw);
  if (!s || s === "—" || s === "-") return [];
  const out: string[] = [];
  let cur = "";
  let depth = 0;
  let quote = "";
  for (let i = 0; i < s.length; i++) {
    const ch = s[i];
    if (quote) {
      cur += ch;
      if (ch === quote && s[i - 1] !== "\\") quote = "";
      continue;
    }
    if (ch === '"' || ch === "'") {
      quote = ch;
      cur += ch;
      continue;
    }
    if ("([{".includes(ch)) { depth++; cur += ch; continue; }
    if (")]}".includes(ch)) { depth = Math.max(0, depth - 1); cur += ch; continue; }
    if (ch === "," && depth === 0) {
      if (cur.trim()) out.push(cur.trim());
      cur = "";
      continue;
    }
    cur += ch;
  }
  if (cur.trim()) out.push(cur.trim());
  return out;
}

function splitCells(line: string): string[] {
  let t = line.trim();
  if (!t.startsWith("|")) return [];
  t = t.endsWith("|") ? t.slice(1, -1) : t.slice(1);
  const cells: string[] = [];
  let cur = "";
  for (let i = 0; i < t.length; i++) {
    if (t[i] === "\\" && t[i + 1] === "|") { cur += "|"; i++; continue; }
    if (t[i] === "|") { cells.push(cur.trim()); cur = ""; continue; }
    cur += t[i];
  }
  cells.push(cur.trim());
  return cells;
}

function categoryOf(importPath: string, id: BuiltinDocsId): string {
  const parts = importPath.replace(/\\/g, "/").split("/");
  const anchor = id === "generics" ? "Generic" : "DataGenerators";
  const idx = parts.indexOf(anchor);
  return idx >= 0 ? (parts[idx + 1] ?? "") : "";
}

function parseDocs(id: BuiltinDocsId, md: string): BuiltinDocsSet {
  const title = id === "generics" ? "EasyRF Generics" : "EasyRF Generators";
  const libraries: BuiltinDocLibrary[] = [];
  let cur: BuiltinDocLibrary | null = null;
  let descParts: string[] = [];
  let inFence = false;
  let fenceLines: string[] = [];

  const finish = () => {
    if (!cur) return;
    if (descParts.length) {
      const desc = descParts.join(" ").replace(/\s+/g, " ").trim();
      if (desc) cur.description = desc;
      descParts = [];
    }
    if (cur.keywords.length || cur.importPath) libraries.push(cur);
    cur = null;
  };

  const lines = md.split("\n");
  for (const raw of lines) {
    const line = raw.replace(/\r$/, "");
    if (inFence) {
      if (line.trim().startsWith("```")) {
        inFence = false;
        if (cur && !cur.example) cur.example = fenceLines.join("\n").trim();
        fenceLines = [];
      } else {
        fenceLines.push(line);
      }
      continue;
    }
    if (line.trim().startsWith("```")) {
      inFence = true;
      fenceLines = [];
      continue;
    }
    if (line.startsWith("## ")) {
      finish();
      continue;
    }
    if (line.startsWith("### ")) {
      finish();
      const heading = line.slice(4).trim();
      if (id === "generators") {
        const m = heading.match(/^\d+\.\s*(.+?)\s+—\s+`([^`]+)`$/);
        if (!m) continue;
        cur = {
          name: m[2].trim(),
          title: cleanInline(m[1]),
          category: "",
          importPath: "",
          description: "",
          keywords: [],
        };
      } else {
        cur = {
          name: "",
          title: cleanInline(heading),
          category: "",
          importPath: "",
          description: "",
          keywords: [],
        };
      }
      descParts = [];
      continue;
    }
    if (!cur) continue;

    const importMatch = line.match(/^\*\*Import:\*\*\s*`([^`]+)`/)
      ?? line.trim().match(/^`(Library\s+[^`]+)`$/);
    if (importMatch) {
      const path = importMatch[1].replace(/^\s*Library\s+/i, "").trim();
      cur.importPath = path;
      cur.category = categoryOf(path, id);
      const base = path.split("/").pop()?.replace(/\.py$/i, "") ?? "";
      if (base) cur.name = base;
      continue;
    }
    if (/^\*\*Example:\*\*/.test(line.trim())) {
      continue;
    }
    if (line.trim().startsWith("|")) {
      const cells = splitCells(line);
      if (cells.length < 3) continue;
      const rawName = cells[0].replace(/\*\*/g, "").trim();
      if (!rawName || /^-+$/.test(rawName) || rawName.toLowerCase() === "keyword") continue;
      const name = cleanInline(rawName);
      const args = splitArgs(cells[1]);
      const desc = cleanInline(cells.slice(2).join(" | "));
      cur.keywords.push({
        name,
        args,
        doc: desc,
        library: cur.name,
        libraryTitle: cur.title,
        category: cur.category,
        importPath: cur.importPath,
        example: cur.example,
      });
      continue;
    }
    if (!cur.importPath) {
      const t = line.trim();
      if (!t || t.startsWith("#") || t.startsWith("|") || t.startsWith(">") || t.startsWith("-")) continue;
      if (/^\*\*/.test(t)) continue;
      descParts.push(cleanInline(t));
    }
  }
  finish();

  // Backfill metadata now that the import path/example were captured after the table/description.
  const keywords: BuiltinDocKeyword[] = [];
  for (const lib of libraries) {
    for (const kw of lib.keywords) {
      kw.library = lib.name;
      kw.libraryTitle = lib.title;
      kw.category = lib.category;
      kw.importPath = lib.importPath;
      kw.example = lib.example;
      keywords.push(kw);
    }
  }
  return { id, title, libraries, keywords };
}

let cache: Record<BuiltinDocsId, BuiltinDocsSet> | null = null;

export function getBuiltinDocs(id: BuiltinDocsId): BuiltinDocsSet {
  if (!cache) {
    cache = {
      generics: parseDocs("generics", genericMd),
      generators: parseDocs("generators", generatorMd),
    };
  }
  return cache[id];
}

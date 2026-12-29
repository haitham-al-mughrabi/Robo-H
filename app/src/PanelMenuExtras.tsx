import { useEffect, useId, useLayoutEffect, useRef, useState, type ReactNode } from "react";
import { createPortal } from "react-dom";
import { Check, ChevronRight, Square } from "lucide-react";
import type { PanelMenuItem } from "./panelMenu";
import { panelMenuItems } from "./panelMenu";
import type { PanelId } from "./settings";

function renderItems(items: PanelMenuItem[], onClose: () => void, depth = 0): ReactNode[] {
  return items.map((it, i) => {
    if (it.type === "sep") return <div key={`${depth}-${i}`} className="dock-sep" />;
    if (it.type === "head") {
      return <div key={`${depth}-${i}`} className="dock-menu-head">{it.label}</div>;
    }
    if (it.submenu && it.submenu.length > 0) {
      return <SubMenu key={`${depth}-${i}`} item={it} onClose={onClose} depth={depth} />;
    }
    return (
      <button
        key={`${depth}-${i}`}
        type="button"
        className={it.danger ? "danger" : ""}
        disabled={it.disabled}
        onClick={() => {
          if (it.disabled) return;
          it.onClick?.();
          onClose();
        }}
      >
        {it.checked !== undefined ? (
          <span className={`menu-check${it.checked ? "" : " off"}`} aria-hidden="true">
            {it.checked ? <Check size={14} strokeWidth={2.5} /> : <Square size={13} />}
          </span>
        ) : it.icon ? (
          <span className="panel-menu-ic" aria-hidden="true">{it.icon}</span>
        ) : null}
        <span className="menu-label">{it.label}</span>
        {it.hint && <span className="menu-hint">{it.hint}</span>}
      </button>
    );
  });
}

const FLYOUT_EVENT = "easyrf:menu-flyout-open";

function SubMenu({ item, onClose, depth }: { item: Extract<PanelMenuItem, { type: "item" }>; onClose: () => void; depth: number }) {
  const [open, setOpen] = useState(false);
  const [pos, setPos] = useState<{ left: number; top: number } | null>(null);
  const btnRef = useRef<HTMLButtonElement | null>(null);
  const flyRef = useRef<HTMLDivElement | null>(null);
  const subId = useId();

  // Only one submenu open at a given nesting level.
  useEffect(() => {
    const onOpen = (e: Event) => {
      const d = (e as CustomEvent<{ id: string; depth: number }>).detail;
      if (d && d.depth === depth && d.id !== subId) setOpen(false);
    };
    window.addEventListener(FLYOUT_EVENT, onOpen);
    return () => window.removeEventListener(FLYOUT_EVENT, onOpen);
  }, [depth, subId]);

  useLayoutEffect(() => {
    if (!open) {
      setPos(null);
      return;
    }
    const place = () => {
      const btn = btnRef.current;
      const fly = flyRef.current;
      if (!btn || !fly) return;
      const b = btn.getBoundingClientRect();
      const rtl = getComputedStyle(document.documentElement).direction === "rtl";
      const fw = fly.offsetWidth;
      const fh = fly.offsetHeight;
      const m = 8;
      const gap = 4;
      const prefer = rtl ? b.left - fw - gap : b.right + gap;
      const flip = rtl ? b.right + gap : b.left - fw - gap;
      let left = prefer;
      if (left < m || left + fw > window.innerWidth - m) {
        if (flip >= m && flip + fw <= window.innerWidth - m) left = flip;
        else left = Math.max(m, Math.min(window.innerWidth - m - fw, left));
      }
      let top = b.top - 6;
      if (top + fh > window.innerHeight - m) top = window.innerHeight - m - fh;
      if (top < m) top = m;
      setPos({ left: Math.round(left), top: Math.round(top) });
    };
    place();
    window.addEventListener("resize", place);
    return () => window.removeEventListener("resize", place);
  }, [open]);

  return (
    <>
      <button
        ref={btnRef}
        type="button"
        className={item.danger ? "danger" : ""}
        disabled={item.disabled}
        aria-haspopup="menu"
        aria-expanded={open}
        onClick={() => setOpen((v) => {
          const next = !v;
          if (next) window.dispatchEvent(new CustomEvent(FLYOUT_EVENT, { detail: { id: subId, depth } }));
          return next;
        })}
      >
        {item.icon ? <span className="panel-menu-ic" aria-hidden="true">{item.icon}</span> : null}
        <span className="menu-label">{item.label}</span>
        {item.hint && <span className="menu-hint">{item.hint}</span>}
        <ChevronRight size={14} className="panel-menu-chev" aria-hidden="true" />
      </button>
      {open && createPortal(
        <div
          ref={flyRef}
          className="dock-menu menu-flyout"
          role="menu"
          style={{
            left: pos?.left ?? 0,
            top: pos?.top ?? 0,
            visibility: pos ? "visible" : "hidden",
          }}
          onContextMenu={(e) => e.preventDefault()}
        >
          {renderItems(item.submenu ?? [], onClose, depth + 1)}
        </div>,
        document.body,
      )}
    </>
  );
}

export function PanelMenuList({ items, onClose }: { items: PanelMenuItem[]; onClose: () => void }) {
  return <>{renderItems(items, onClose)}</>;
}

export default function PanelMenuExtras({ id, onClose }: { id: PanelId; onClose: () => void }) {
  const items = panelMenuItems(id);
  if (!items.length) return null;
  return (
    <>
      <div className="dock-sep" />
      <PanelMenuList items={items} onClose={onClose} />
    </>
  );
}

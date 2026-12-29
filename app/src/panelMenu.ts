import { useEffect, useRef, type ReactNode } from "react";
import type { PanelId } from "./settings";

// Per-panel right-click menu contributions. Panels register a builder that
// reads their live state every time the menu is opened, so deleted local
// settings/actions stay available from the dock context menu.
export type PanelMenuItem =
  | { type: "sep" }
  | { type: "head"; label: string }
  | {
      type: "item";
      label: string;
      icon?: ReactNode;
      onClick?: () => void;
      disabled?: boolean;
      danger?: boolean;
      checked?: boolean;
      hint?: string;
      submenu?: PanelMenuItem[];
    };

type Builder = () => PanelMenuItem[];

const registry = new Map<PanelId, Builder>();

export function registerPanelMenu(id: PanelId, build: Builder) {
  registry.set(id, build);
  return () => {
    if (registry.get(id) === build) registry.delete(id);
  };
}

export function panelMenuItems(id: PanelId): PanelMenuItem[] {
  try {
    return registry.get(id)?.() ?? [];
  } catch {
    return [];
  }
}

/** Register (or refresh) the context-menu items for one dock panel. */
export function usePanelMenu(id: PanelId, build: Builder) {
  const ref = useRef(build);
  ref.current = build;
  useEffect(() => {
    const fn = () => ref.current();
    return registerPanelMenu(id, fn);
  }, [id]);
}

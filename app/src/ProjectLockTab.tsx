import { useEffect, useMemo, useState } from "react";
import { Check, Fingerprint, KeyRound, Lock, LockOpen, Save, ShieldAlert, ShieldCheck, Users } from "lucide-react";
import { api, type LocalUser, type LockMethods, type ProjectLock } from "./api";
import { useT } from "./i18n";
import type { ToastKind } from "./settings";

function ProjectCredRow({ ar, label, icon, has, value, setValue, placeholder, kind, busy, onSet, onClear }: {
  ar: boolean;
  label: string;
  icon: React.ReactNode;
  has: boolean;
  value?: string;
  setValue?: (v: string) => void;
  placeholder?: string;
  kind: "pin" | "password" | "passkey";
  busy: string | null;
  onSet: (value?: string) => void;
  onClear: () => void;
}) {
  return (
    <div className="lock-cred-row">
      <span className="user-cred-ic" aria-hidden>{icon}</span>
      <div className="user-cred-field">
        <label>{label}</label>
        {kind === "passkey" ? (
          <div className="user-cred-passkey">
            {has ? (ar ? "مسجّل — هذا الجهاز" : "Registered — this device") : (ar ? "غير مسجّل" : "Not registered")}
          </div>
        ) : (
          <input
            type={kind === "pin" ? "password" : "password"}
            inputMode={kind === "pin" ? "numeric" : undefined}
            autoComplete="new-password"
            maxLength={kind === "pin" ? 8 : 128}
            value={value ?? ""}
            onChange={(e) => setValue?.(kind === "pin" ? e.target.value.replace(/\D/g, "") : e.target.value)}
            placeholder={placeholder}
          />
        )}
      </div>
      <div className="user-cred-acts">
        <button
          className="primary"
          disabled={!!busy || (kind !== "passkey" && !(value ?? "").trim())}
          onClick={() => onSet(kind === "passkey" ? undefined : value)}
        >
          {busy === kind ? "…" : kind === "passkey"
            ? (has ? (ar ? "إعادة تسجيل" : "Re-register") : (ar ? "تسجيل" : "Register"))
            : (has ? (ar ? "تغيير" : "Change") : (ar ? "تعيين" : "Set"))}
        </button>
        {has && <button disabled={!!busy} onClick={onClear}>{ar ? "إزالة" : "Remove"}</button>}
      </div>
    </div>
  );
}

export default function ProjectLockTab({ root, lock, users, activeUserId, onLockChange, onLockNow, notify }: {
  root: string;
  lock: ProjectLock | null;
  users: LocalUser[];
  activeUserId: string;
  onLockChange: (lock: ProjectLock) => void;
  onLockNow?: () => void;
  notify: (msg: string, kind: ToastKind) => void;
}) {
  const { lang } = useT();
  const ar = lang === "ar";
  const [mode, setMode] = useState<"open" | "locked">(lock?.mode ?? "open");
  const [allowed, setAllowed] = useState<string[]>(lock?.allowed_users ?? []);
  const [methods, setMethods] = useState<LockMethods>(lock?.methods ?? { pin: true, password: true, passkey: true });
  const [pin, setPin] = useState("");
  const [password, setPassword] = useState("");
  const [busy, setBusy] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);
  const [dirty, setDirty] = useState(false);

  // Load the stored lock whenever the open project changes.
  useEffect(() => {
    setMode(lock?.mode ?? "open");
    setAllowed(lock?.allowed_users ?? []);
    setMethods(lock?.methods ?? { pin: true, password: true, passkey: true });
    setDirty(false);
    setPin("");
    setPassword("");
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [root]);

  // A project may open asynchronously; adopt the lock once it arrives if the
  // user hasn't edited anything yet.
  useEffect(() => {
    if (!lock || dirty) return;
    if (lock.updated_at === 0 && lock.mode === "open" && allowed.length === 0 && lock.allowed_users.length === 0) return;
    setMode(lock.mode);
    setAllowed(lock.allowed_users);
    setMethods(lock.methods);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [lock?.updated_at]);

  const activeName = useMemo(() => users.find((u) => u.id === activeUserId)?.name ?? null, [users, activeUserId]);

  if (!root) {
    return (
      <div className="users-tab">
        <div className="settings-tab-head">
          <span className="s-head-ic" aria-hidden><Lock size={17} /></span>
          <div className="tx">
            <div className="ttl">{ar ? "قفل المشروع" : "Project lock"}</div>
            <div className="sub">{ar ? "افتح مشروعًا أولًا لإعداد قفل المشروع." : "Open a project first to configure its lock."}</div>
          </div>
        </div>
        <div className="users-empty">
          {ar ? "لا يوجد مشروع مفتوح حاليًا." : "No project is currently open."}
        </div>
      </div>
    );
  }

  const hasAnyProjectCred = !!lock && (lock.has_project_pin || lock.has_project_password || lock.has_project_passkey);
  const allowedWithCred = allowed.some((id) => {
    const u = users.find((x) => x.id === id);
    return !!u && ((methods.pin && u.has_pin) || (methods.password && u.has_password) || (methods.passkey && u.has_passkey));
  });
  const lockUsable = mode === "open" || allowedWithCred || hasAnyProjectCred;
  const canSave = dirty && (mode === "open" || ((allowed.length > 0 || hasAnyProjectCred) && (methods.pin || methods.password || methods.passkey || hasAnyProjectCred) && lockUsable));

  function updateMode(next: "open" | "locked") {
    setMode(next);
    setDirty(true);
  }
  function toggleUser(id: string) {
    setAllowed((prev) => (prev.includes(id) ? prev.filter((x) => x !== id) : [...prev, id]));
    setDirty(true);
  }
  function toggleMethod(key: keyof LockMethods) {
    setMethods((prev) => ({ ...prev, [key]: !prev[key] }));
    setDirty(true);
  }

  async function save() {
    if (saving) return;
    setSaving(true);
    try {
      const updated = await api.projectLockSet(root, mode, allowed, methods, activeName);
      onLockChange(updated);
      setDirty(false);
      notify(updated.mode === "locked"
        ? (ar ? "تم حفظ قفل المشروع — المشروع محمي الآن." : "Project lock saved — this project is now protected.")
        : (ar ? "تم حفظ الإعدادات — المشروع متاح للجميع." : "Saved — this project is available to anyone."), "success");
    } catch (e: any) {
      notify(String(e?.message ?? e), "error");
    } finally {
      setSaving(false);
    }
  }

  async function setCred(kind: "pin" | "password" | "passkey", value?: string) {
    if (busy) return;
    setBusy(kind);
    try {
      const updated = await api.projectLockSetCredential(root, kind, kind === "passkey" ? null : value, activeName);
      onLockChange(updated);
      if (kind === "pin") setPin("");
      if (kind === "password") setPassword("");
      notify(
        kind === "pin"
          ? (ar ? "تم حفظ رمز PIN للمشروع" : "Project PIN saved")
          : kind === "password"
            ? (ar ? "تم حفظ كلمة مرور المشروع" : "Project password saved")
            : (ar ? "تم تسجيل مفتاح مرور المشروع" : "Project passkey registered"),
        "success",
      );
    } catch (e: any) {
      notify(String(e?.message ?? e), "error");
    } finally {
      setBusy(null);
    }
  }

  async function clearCred(kind: "pin" | "password" | "passkey") {
    if (busy) return;
    setBusy(kind);
    try {
      const updated = await api.projectLockClearCredential(root, kind, activeName);
      onLockChange(updated);
      notify(
        kind === "pin"
          ? (ar ? "تمت إزالة رمز PIN للمشروع" : "Project PIN removed")
          : kind === "password"
            ? (ar ? "تمت إزالة كلمة مرور المشروع" : "Project password removed")
            : (ar ? "تمت إزالة مفتاح مرور المشروع" : "Project passkey removed"),
        "info",
      );
    } catch (e: any) {
      notify(String(e?.message ?? e), "error");
    } finally {
      setBusy(null);
    }
  }

  return (
    <div className="users-tab">
      <div className="settings-tab-head">
        <span className="s-head-ic" aria-hidden><Lock size={17} /></span>
        <div className="tx">
          <div className="ttl">{ar ? "قفل المشروع" : "Project lock"}</div>
          <div className="sub">
            {ar
              ? "اختر من يستطيع الوصول إلى هذا المشروع، وطريقة الفتح. يُحفظ القفل داخل المشروع في ‎.easyrf/lock.json‎."
              : "Choose who can access this project and how it unlocks. The lock is stored inside the project at .easyrf/lock.json."}
          </div>
        </div>
        {onLockNow && lock?.mode === "locked" && (
          <div className="acts">
            <button type="button" onClick={onLockNow} title={ar ? "إغلاق المشروع وإظهار شاشة القفل" : "Close the workspace and show the lock screen"}>
              <Lock size={13} aria-hidden /> {ar ? "اقفل الآن" : "Lock now"}
            </button>
          </div>
        )}
      </div>

      <div className="form-section">
        <h4>{ar ? "الوصول إلى المشروع" : "Project access"}</h4>
        <div className="lock-mode-grid" role="radiogroup" aria-label={ar ? "الوصول إلى المشروع" : "Project access"}>
          <button
            type="button"
            role="radio"
            aria-checked={mode === "open"}
            className={`lock-mode-card${mode === "open" ? " on" : ""}`}
            onClick={() => updateMode("open")}
          >
            <span className="lock-mode-ic" aria-hidden><LockOpen size={17} /></span>
            <span className="lock-mode-tx">
              <b>{ar ? "متاح للجميع" : "Available to anyone"}</b>
              <span>{ar ? "لا يلزم تسجيل دخول لفتح هذا المشروع." : "No sign-in required to open this project."}</span>
            </span>
            {mode === "open" && <Check size={15} aria-hidden />}
          </button>
          <button
            type="button"
            role="radio"
            aria-checked={mode === "locked"}
            className={`lock-mode-card${mode === "locked" ? " on" : ""}`}
            onClick={() => updateMode("locked")}
          >
            <span className="lock-mode-ic" aria-hidden><Lock size={17} /></span>
            <span className="lock-mode-tx">
              <b>{ar ? "مقفل — المستخدمون المحددون" : "Locked — selected users"}</b>
              <span>{ar ? "يتطلب مستخدمًا مسموحًا به أو بيانات اعتماد المشروع." : "Requires an allowed user or a project credential."}</span>
            </span>
            {mode === "locked" && <Check size={15} aria-hidden />}
          </button>
        </div>
      </div>

      {mode === "locked" && (
        <>
          <div className="form-section">
            <h4>{ar ? "من يستطيع الوصول" : "Who can access"} <span className="s-count">{allowed.length}</span></h4>
            {users.length === 0 ? (
              <div className="users-empty">
                {ar
                  ? "لا يوجد مستخدمون محليون. أضف مستخدمًا من تبويب «المستخدمون» أولًا."
                  : "No local users yet. Add one in the Users tab first."}
              </div>
            ) : (
              <div className="lock-user-list">
                {users.map((u) => {
                  const checked = allowed.includes(u.id);
                  const usable = (methods.pin && u.has_pin) || (methods.password && u.has_password) || (methods.passkey && u.has_passkey);
                  return (
                    <label key={u.id} className={`lock-user-row${checked ? " on" : ""}`}>
                      <input type="checkbox" checked={checked} onChange={() => toggleUser(u.id)} />
                      <span className="user-avatar sm" aria-hidden>{u.name.trim().slice(0, 2).toUpperCase() || "?"}</span>
                      <span className="lock-user-tx">
                        <b>{u.name}{u.id === activeUserId ? ` · ${ar ? "الحالي" : "active"}` : ""}</b>
                        <span className="user-badges">
                          <span className={`user-badge${u.has_pin ? " on" : ""}`}>PIN</span>
                          <span className={`user-badge${u.has_password ? " on" : ""}`}>{ar ? "كلمة مرور" : "Password"}</span>
                          <span className={`user-badge${u.has_passkey ? " on" : ""}`}>{ar ? "مفتاح مرور" : "Passkey"}</span>
                          {checked && !usable && (
                            <span className="user-badge warn"><ShieldAlert size={11} aria-hidden /> {ar ? "لا توجد وسيلة مفعّلة" : "No enabled credential"}</span>
                          )}
                        </span>
                      </span>
                    </label>
                  );
                })}
              </div>
            )}
          </div>

          <div className="form-section">
            <h4>{ar ? "طرق فتح المستخدمين" : "User unlock methods"}</h4>
            <div className="lock-methods">
              {([
                { key: "pin" as const, label: "PIN", Icon: KeyRound },
                { key: "password" as const, label: ar ? "كلمة المرور" : "Password", Icon: ShieldCheck },
                { key: "passkey" as const, label: ar ? "مفتاح المرور" : "Passkey", Icon: Fingerprint },
              ]).map(({ key, label, Icon }) => (
                <label key={key} className={`lock-method${methods[key] ? " on" : ""}`}>
                  <input type="checkbox" checked={methods[key]} onChange={() => toggleMethod(key)} />
                  <Icon size={14} aria-hidden />
                  <span>{label}</span>
                </label>
              ))}
            </div>
            <div className="lock-hint">
              {ar
                ? "تُستخدم بيانات الاعتماد الخاصة بكل مستخدم مسموح به حسب الطرق المفعّلة أعلاه."
                : "Each allowed user unlocks with their own credential for the methods enabled above."}
            </div>
          </div>
        </>
      )}

      <div className="form-section">
        <h4>{ar ? "بيانات اعتماد المشروع (اختيارية)" : "Project credentials (optional)"}</h4>
        <div className="lock-hint" style={{ marginBottom: 10 }}>
          {ar
            ? "تعمل بدون اختيار مستخدم — للاسترداد أو للوصول المشترك أو إذا نُقل المشروع إلى جهاز آخر."
            : "Work without selecting a user — for recovery, shared access, or when the project is moved to another device."}
        </div>
        <div className="lock-cred-list">
          <ProjectCredRow
            ar={ar}
            label={ar ? "رمز PIN للمشروع (4–8 أرقام)" : "Project PIN (4–8 digits)"}
            icon={<KeyRound size={13} />}
            has={!!lock?.has_project_pin}
            value={pin}
            setValue={setPin}
            placeholder={ar ? "تعيين رمز PIN للمشروع" : "Set a project PIN"}
            kind="pin"
            busy={busy}
            onSet={(v) => void setCred("pin", v)}
            onClear={() => void clearCred("pin")}
          />
          <ProjectCredRow
            ar={ar}
            label={ar ? "كلمة مرور المشروع (6+)" : "Project password (6+)"}
            icon={<ShieldCheck size={13} />}
            has={!!lock?.has_project_password}
            value={password}
            setValue={setPassword}
            placeholder={ar ? "تعيين كلمة مرور للمشروع" : "Set a project password"}
            kind="password"
            busy={busy}
            onSet={(v) => void setCred("password", v)}
            onClear={() => void clearCred("password")}
          />
          <ProjectCredRow
            ar={ar}
            label={ar ? "مفتاح مرور المشروع (محفوظ مع المشروع)" : "Project passkey (stored with project)"}
            icon={<Fingerprint size={13} />}
            has={!!lock?.has_project_passkey}
            kind="passkey"
            busy={busy}
            onSet={() => void setCred("passkey")}
            onClear={() => void clearCred("passkey")}
          />
        </div>
      </div>

      {!lockUsable && (
        <div className="lock-warning" role="alert">
          <ShieldAlert size={14} aria-hidden />
          <span>
            {ar
              ? "هذا القفل غير قابل للفتح: أضف مستخدمًا مسموحًا لديه بيانات اعتماد مفعّلة، أو أضف بيانات اعتماد للمشروع، أو اجعله متاحًا للجميع."
              : "This lock would be unopenable: add an allowed user with an enabled credential, add a project credential, or make it available to anyone."}
          </span>
        </div>
      )}

      <div className="lock-save-row">
        <span className="muted">
          {lock?.updated_by
            ? (ar ? `آخر تحديث بواسطة ${lock.updated_by}` : `Last updated by ${lock.updated_by}`)
            : (ar ? "لم يُحفظ أي تغيير بعد." : "Changes are not saved until you press Save.")}
        </span>
        <button className="primary" disabled={saving || !canSave} onClick={() => void save()} title={!dirty ? (ar ? "لا تغييرات" : "No changes") : undefined}>
          <Save size={14} aria-hidden /> {saving ? (ar ? "جارٍ الحفظ…" : "Saving…") : (ar ? "حفظ الإعدادات" : "Save settings")}
        </button>
      </div>
    </div>
  );
}

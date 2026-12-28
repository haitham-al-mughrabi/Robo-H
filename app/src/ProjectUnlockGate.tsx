import { useEffect, useMemo, useState } from "react";
import { Fingerprint, KeyRound, Lock, ShieldCheck, UserRound, X } from "lucide-react";
import { api, type LocalUser, type ProjectLock } from "./api";
import { useT } from "./i18n";

type Method = "pin" | "password" | "passkey";

function basename(path: string) {
  return path.split(/[/\\]/).filter(Boolean).pop() || path;
}

export default function ProjectUnlockGate({ path, lock, users, activeUserId, onUnlocked, onCancel }: {
  path: string;
  lock: ProjectLock;
  users: LocalUser[];
  activeUserId: string;
  onUnlocked: () => void;
  onCancel: () => void;
}) {
  const { lang } = useT();
  const ar = lang === "ar";
  const allowedUsers = useMemo(
    () => lock.allowed_users.map((id) => users.find((u) => u.id === id)).filter((u): u is LocalUser => !!u),
    [lock.allowed_users, users],
  );
  const projectMethods = useMemo<Method[]>(() => {
    const out: Method[] = [];
    if (lock.has_project_pin) out.push("pin");
    if (lock.has_project_password) out.push("password");
    if (lock.has_project_passkey) out.push("passkey");
    return out;
  }, [lock.has_project_pin, lock.has_project_password, lock.has_project_passkey]);

  function methodsFor(u: LocalUser): Method[] {
    const out: Method[] = [];
    if (lock.methods.pin && u.has_pin) out.push("pin");
    if (lock.methods.password && u.has_password) out.push("password");
    if (lock.methods.passkey && u.has_passkey) out.push("passkey");
    return out;
  }

  const defaultTarget =
    allowedUsers.find((u) => u.id === activeUserId && methodsFor(u).length > 0)
    ?? allowedUsers.find((u) => methodsFor(u).length > 0)
    ?? (projectMethods.length ? null : allowedUsers[0]);
  const [target, setTarget] = useState<string>(defaultTarget ? `user:${defaultTarget.id}` : (projectMethods.length ? "project" : ""));
  const [method, setMethod] = useState<Method>("pin");
  const [secret, setSecret] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const selectedUser = target.startsWith("user:") ? users.find((u) => u.id === target.slice(5)) ?? null : null;
  const availableMethods = selectedUser ? methodsFor(selectedUser) : (target === "project" ? projectMethods : []);

  useEffect(() => {
    if (!availableMethods.length) return;
    if (!availableMethods.includes(method)) setMethod(availableMethods[0]);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [target, lock.updated_at]);

  async function submit() {
    if (busy || !target || !availableMethods.includes(method)) return;
    if (method !== "passkey" && !secret.trim()) {
      setError(method === "pin"
        ? (ar ? "أدخل رمز PIN." : "Enter the PIN.")
        : (ar ? "أدخل كلمة المرور." : "Enter the password."));
      return;
    }
    setBusy(true);
    setError(null);
    try {
      await api.projectLockUnlock(
        path,
        selectedUser ? selectedUser.id : null,
        method,
        method === "passkey" ? null : secret,
      );
      onUnlocked();
    } catch (e: any) {
      setError(String(e?.message ?? e));
      setSecret("");
    } finally {
      setBusy(false);
    }
  }

  const methodLabel: Record<Method, string> = {
    pin: "PIN",
    password: ar ? "كلمة المرور" : "Password",
    passkey: ar ? "مفتاح المرور" : "Passkey",
  };
  const MethodIcon = method === "pin" ? KeyRound : method === "password" ? ShieldCheck : Fingerprint;

  return (
    <div className="modal-back project-gate-back" role="presentation">
      <div className="modal project-gate" role="dialog" aria-modal="true" aria-label={ar ? "فتح قفل المشروع" : "Unlock project"}>
        <button className="project-gate-x" onClick={onCancel} title={ar ? "إلغاء" : "Cancel"} aria-label={ar ? "إلغاء" : "Cancel"}>
          <X size={15} aria-hidden />
        </button>
        <div className="project-gate-head">
          <span className="project-gate-ic" aria-hidden><Lock size={22} /></span>
          <div>
            <h3>{ar ? "المشروع مقفل" : "Project locked"}</h3>
            <div className="project-gate-name" dir="auto">{basename(path)}</div>
            <div className="project-gate-path" dir="ltr">{path}</div>
          </div>
        </div>

        {!allowedUsers.some((u) => methodsFor(u).length > 0) && !projectMethods.length && (
          <div className="project-gate-error" role="alert">
            {ar
              ? "لا يوجد مستخدم محلي مسموح به لديه بيانات اعتماد مفعّلة على هذا الجهاز، ولا توجد بيانات اعتماد للمشروع. أضف المستخدم المطابق أو افتح القفل من ملف القفل."
              : "No allowed local user has an enabled credential on this device and no project credential is configured. Add the matching local user or update the lock file."}
          </div>
        )}

        <div className="project-gate-section">
          <div className="project-gate-label">{ar ? "افتح باسم" : "Unlock as"}</div>
          <div className="project-gate-targets" role="radiogroup" aria-label={ar ? "افتح باسم" : "Unlock as"}>
            {allowedUsers.map((u) => {
              const key = `user:${u.id}`;
              const ms = methodsFor(u);
              return (
                <button
                  key={u.id}
                  type="button"
                  role="radio"
                  aria-checked={target === key}
                  className={`project-gate-target${target === key ? " on" : ""}`}
                  onClick={() => { setTarget(key); setSecret(""); setError(null); }}
                >
                  <span className="user-avatar sm" aria-hidden>{u.name.trim().slice(0, 2).toUpperCase() || "?"}</span>
                  <span className="project-gate-target-tx">
                    <b>{u.name}</b>
                    <span>{ms.length ? ms.map((m) => methodLabel[m]).join(" · ") : (ar ? "لا توجد بيانات اعتماد مفعّلة" : "No enabled credential")}</span>
                  </span>
                </button>
              );
            })}
            {projectMethods.length > 0 && (
              <button
                type="button"
                role="radio"
                aria-checked={target === "project"}
                className={`project-gate-target${target === "project" ? " on" : ""}`}
                onClick={() => { setTarget("project"); setSecret(""); setError(null); }}
              >
                <span className="user-avatar sm project" aria-hidden><Lock size={13} /></span>
                <span className="project-gate-target-tx">
                  <b>{ar ? "بيانات اعتماد المشروع" : "Project credential"}</b>
                  <span>{projectMethods.map((m) => methodLabel[m]).join(" · ")}</span>
                </span>
              </button>
            )}
          </div>
        </div>

        {target && availableMethods.length > 0 && (
          <div className="project-gate-section">
            {availableMethods.length > 1 && (
              <div className="project-gate-methods" role="tablist" aria-label={ar ? "طريقة الفتح" : "Unlock method"}>
                {availableMethods.map((m) => {
                  const Icon = m === "pin" ? KeyRound : m === "password" ? ShieldCheck : Fingerprint;
                  return (
                    <button
                      key={m}
                      type="button"
                      role="tab"
                      aria-selected={method === m}
                      className={method === m ? "on" : ""}
                      onClick={() => { setMethod(m); setSecret(""); setError(null); }}
                    >
                      <Icon size={13} aria-hidden /> {methodLabel[m]}
                    </button>
                  );
                })}
              </div>
            )}
            {method === "passkey" ? (
              <button
                type="button"
                className="primary project-gate-submit"
                disabled={busy}
                onClick={() => void submit()}
              >
                <Fingerprint size={15} aria-hidden />
                {busy ? (ar ? "جارٍ التحقق…" : "Verifying…") : (ar ? "فتح القفل باستخدام مفتاح المرور" : "Unlock with passkey")}
              </button>
            ) : (
              <form
                className="project-gate-form"
                onSubmit={(e) => { e.preventDefault(); void submit(); }}
              >
                <label htmlFor="project-gate-secret" className="project-gate-label">
                  {selectedUser
                    ? (method === "pin" ? `${selectedUser.name} — PIN` : `${selectedUser.name} — ${ar ? "كلمة المرور" : "Password"}`)
                    : (method === "pin" ? (ar ? "رمز PIN للمشروع" : "Project PIN") : (ar ? "كلمة مرور المشروع" : "Project password"))}
                </label>
                <div className="project-gate-input-row">
                  <span className="project-gate-input-ic" aria-hidden><MethodIcon size={15} /></span>
                  <input
                    id="project-gate-secret"
                    autoFocus
                    type="password"
                    inputMode={method === "pin" ? "numeric" : undefined}
                    autoComplete={method === "pin" ? "off" : "current-password"}
                    maxLength={method === "pin" ? 8 : 128}
                    value={secret}
                    onChange={(e) => { setSecret(method === "pin" ? e.target.value.replace(/\D/g, "") : e.target.value); setError(null); }}
                    placeholder={method === "pin" ? "••••" : "••••••••"}
                  />
                  <button type="submit" className="primary" disabled={busy || !secret.trim()}>
                    {busy ? "…" : (ar ? "فتح القفل" : "Unlock")}
                  </button>
                </div>
              </form>
            )}
          </div>
        )}

        {target && availableMethods.length === 0 && (
          <div className="project-gate-note">
            <UserRound size={13} aria-hidden />
            <span>
              {ar
                ? "لا توجد بيانات اعتماد مفعّلة لهذا الاختيار. اختر مستخدمًا آخر أو بيانات اعتماد المشروع."
                : "No enabled credential for this choice. Pick another user or a project credential."}
            </span>
          </div>
        )}

        {error && <div className="project-gate-error" role="alert">{error}</div>}

        <div className="project-gate-foot">
          <button type="button" onClick={onCancel}>{ar ? "إلغاء" : "Cancel"}</button>
        </div>
      </div>
    </div>
  );
}

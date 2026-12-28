import { useState } from "react";
import { Check, Fingerprint, KeyRound, ShieldCheck, Trash2, UserCheck, UserPlus, Users } from "lucide-react";
import { api, type LocalUser } from "./api";
import { useT } from "./i18n";
import type { ToastKind } from "./settings";
import { confirmNative } from "./dialog";

type Kind = "pin" | "password" | "passkey";

function Badge({ on, label }: { on: boolean; label: string }) {
  return (
    <span className={`user-badge${on ? " on" : ""}`}>
      {on ? <Check size={11} aria-hidden /> : null}
      {label}
    </span>
  );
}

function UserCard({ user, active, onUpdated, onDeleted, onUse, notify }: {
  user: LocalUser;
  active: boolean;
  onUpdated: (u: LocalUser) => void;
  onDeleted: (id: string) => void;
  onUse: () => void;
  notify: (msg: string, kind: ToastKind) => void;
}) {
  const { lang } = useT();
  const ar = lang === "ar";
  const [name, setName] = useState(user.name);
  const [pin, setPin] = useState("");
  const [password, setPassword] = useState("");
  const [busy, setBusy] = useState<string | null>(null);

  async function run(key: string, fn: () => Promise<void>) {
    if (busy) return;
    setBusy(key);
    try {
      await fn();
    } catch (e: any) {
      notify(String(e?.message ?? e), "error");
    } finally {
      setBusy(null);
    }
  }

  async function rename() {
    const next = name.trim();
    if (!next || next === user.name) return;
    await run("rename", async () => {
      const updated = await api.localUserRename(user.id, next);
      onUpdated(updated);
      notify(ar ? "تم تغيير الاسم" : "User renamed", "success");
    });
  }

  async function setCred(kind: Kind, value?: string) {
    const clean = kind === "pin" ? (value?.trim() ?? "") : (value ?? "");
    if (kind !== "passkey" && !clean.trim()) return;
    await run(kind, async () => {
      const updated = await api.localUserSetCredential(user.id, kind, kind === "passkey" ? null : clean);
      onUpdated(updated);
      if (kind === "pin") setPin("");
      if (kind === "password") setPassword("");
      notify(
        kind === "pin"
          ? (ar ? "تم حفظ رمز PIN" : "PIN saved")
          : kind === "password"
            ? (ar ? "تم حفظ كلمة المرور" : "Password saved")
            : (ar ? "تم تسجيل مفتاح المرور لهذا الجهاز" : "Passkey registered for this device"),
        "success",
      );
    });
  }

  async function clearCred(kind: Kind) {
    await run(`clear-${kind}`, async () => {
      const updated = await api.localUserClearCredential(user.id, kind);
      onUpdated(updated);
      notify(
        kind === "pin"
          ? (ar ? "تمت إزالة رمز PIN" : "PIN removed")
          : kind === "password"
            ? (ar ? "تمت إزالة كلمة المرور" : "Password removed")
            : (ar ? "تمت إزالة مفتاح المرور" : "Passkey removed"),
        "info",
      );
    });
  }

  async function remove() {
    const ok = await confirmNative(
      ar
        ? `حذف المستخدم المحلي «${user.name}»؟ قد تُقفل المشاريع التي يعتمد عليها فقط.`
        : `Delete local user “${user.name}”? Projects that only allow this user may become inaccessible.`,
      ar ? "حذف مستخدم محلي" : "Delete local user",
    );
    if (!ok) return;
    await run("delete", async () => {
      await api.localUserDelete(user.id);
      onDeleted(user.id);
      notify(ar ? "تم حذف المستخدم المحلي" : "Local user deleted", "success");
    });
  }

  return (
    <div className={`user-card${active ? " active" : ""}`}>
      <div className="user-card-head">
        <span className="user-avatar" aria-hidden>{user.name.trim().slice(0, 2).toUpperCase() || "?"}</span>
        <div className="user-card-title">
          <input
            className="user-name-input"
            value={name}
            onChange={(e) => setName(e.target.value)}
            onKeyDown={(e) => { if (e.key === "Enter") void rename(); }}
            aria-label={ar ? "اسم المستخدم" : "User name"}
            maxLength={60}
          />
          <div className="user-badges">
            {active && <span className="user-active-pill"><UserCheck size={11} aria-hidden /> {ar ? "المستخدم الحالي" : "Active user"}</span>}
            <Badge on={user.has_pin} label="PIN" />
            <Badge on={user.has_password} label={ar ? "كلمة مرور" : "Password"} />
            <Badge on={user.has_passkey} label={ar ? "مفتاح مرور" : "Passkey"} />
          </div>
        </div>
        <div className="user-card-acts">
          {name.trim() && name.trim() !== user.name && (
            <button onClick={() => void rename()} disabled={!!busy} title={ar ? "حفظ الاسم" : "Save name"}>
              {busy === "rename" ? "…" : (ar ? "حفظ الاسم" : "Save name")}
            </button>
          )}
          {!active && (
            <button onClick={onUse} disabled={!!busy} title={ar ? "استخدم هذا المستخدم في التطبيق" : "Use this user in the app"}>
              <UserCheck size={12} aria-hidden /> {ar ? "استخدام" : "Use"}
            </button>
          )}
          <button className="danger icon-only" onClick={() => void remove()} disabled={!!busy} title={ar ? "حذف المستخدم" : "Delete user"} aria-label={ar ? "حذف المستخدم" : "Delete user"}>
            {busy === "delete" ? "…" : <Trash2 size={13} aria-hidden />}
          </button>
        </div>
      </div>

      <div className="user-cred-grid">
        <div className="user-cred-row">
          <span className="user-cred-ic" aria-hidden><KeyRound size={13} /></span>
          <div className="user-cred-field">
            <label>{ar ? "رمز PIN (4–8 أرقام)" : "PIN (4–8 digits)"}</label>
            <input
              type="password"
              inputMode="numeric"
              autoComplete="new-password"
              maxLength={8}
              value={pin}
              onChange={(e) => setPin(e.target.value.replace(/\D/g, ""))}
              placeholder={user.has_pin ? (ar ? "أدخل رمزًا جديدًا" : "Enter a new PIN") : (ar ? "تعيين رمز PIN" : "Set a PIN")}
            />
          </div>
          <div className="user-cred-acts">
            <button className="primary" disabled={!!busy || pin.length < 4} onClick={() => void setCred("pin", pin)}>
              {busy === "pin" ? "…" : user.has_pin ? (ar ? "تغيير" : "Change") : (ar ? "تعيين" : "Set")}
            </button>
            {user.has_pin && <button disabled={!!busy} onClick={() => void clearCred("pin")}>{ar ? "إزالة" : "Remove"}</button>}
          </div>
        </div>

        <div className="user-cred-row">
          <span className="user-cred-ic" aria-hidden><ShieldCheck size={13} /></span>
          <div className="user-cred-field">
            <label>{ar ? "كلمة المرور (6 أحرف على الأقل)" : "Password (6+ characters)"}</label>
            <input
              type="password"
              autoComplete="new-password"
              maxLength={128}
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder={user.has_password ? (ar ? "أدخل كلمة مرور جديدة" : "Enter a new password") : (ar ? "تعيين كلمة مرور" : "Set a password")}
            />
          </div>
          <div className="user-cred-acts">
            <button className="primary" disabled={!!busy || password.length < 6} onClick={() => void setCred("password", password)}>
              {busy === "password" ? "…" : user.has_password ? (ar ? "تغيير" : "Change") : (ar ? "تعيين" : "Set")}
            </button>
            {user.has_password && <button disabled={!!busy} onClick={() => void clearCred("password")}>{ar ? "إزالة" : "Remove"}</button>}
          </div>
        </div>

        <div className="user-cred-row">
          <span className="user-cred-ic" aria-hidden><Fingerprint size={13} /></span>
          <div className="user-cred-field">
            <label>{ar ? "مفتاح المرور (جهاز)" : "Passkey (this device)"}</label>
            <div className="user-cred-passkey">
              {user.has_passkey
                ? (ar ? `مسجّل — ${user.passkey_label || "هذا الجهاز"}` : `Registered — ${user.passkey_label || "This device"}`)
                : (ar ? "غير مسجّل" : "Not registered")}
            </div>
          </div>
          <div className="user-cred-acts">
            <button disabled={!!busy} onClick={() => void setCred("passkey")}>
              {busy === "passkey" ? "…" : user.has_passkey ? (ar ? "إعادة تسجيل" : "Re-register") : (ar ? "تسجيل" : "Register")}
            </button>
            {user.has_passkey && <button disabled={!!busy} onClick={() => void clearCred("passkey")}>{ar ? "إزالة" : "Remove"}</button>}
          </div>
        </div>
      </div>
    </div>
  );
}

export default function LocalUsersTab({ users, activeUserId, onUsersChange, onActiveUserChange, notify }: {
  users: LocalUser[];
  activeUserId: string;
  onUsersChange: (users: LocalUser[]) => void;
  onActiveUserChange: (id: string) => void;
  notify: (msg: string, kind: ToastKind) => void;
}) {
  const { lang } = useT();
  const ar = lang === "ar";
  const [newName, setNewName] = useState("");
  const [newPin, setNewPin] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [newPasskey, setNewPasskey] = useState(false);
  const [busy, setBusy] = useState(false);

  async function refresh() {
    try {
      onUsersChange(await api.localUsersList());
    } catch (e: any) {
      notify(String(e?.message ?? e), "error");
    }
  }

  async function createUser() {
    const name = newName.trim();
    if (!name || busy) return;
    if (newPin && !/^\d{4,8}$/.test(newPin)) {
      notify(ar ? "رمز PIN يجب أن يكون 4–8 أرقام." : "PIN must be 4–8 digits.", "error");
      return;
    }
    if (newPassword && newPassword.length < 6) {
      notify(ar ? "كلمة المرور يجب أن تكون 6 أحرف على الأقل." : "Password must be at least 6 characters.", "error");
      return;
    }
    setBusy(true);
    try {
      let created = await api.localUserCreate(name);
      if (newPin) created = await api.localUserSetCredential(created.id, "pin", newPin);
      if (newPassword) created = await api.localUserSetCredential(created.id, "password", newPassword);
      if (newPasskey) created = await api.localUserSetCredential(created.id, "passkey", null);
      setNewName("");
      setNewPin("");
      setNewPassword("");
      setNewPasskey(false);
      const list = await api.localUsersList();
      onUsersChange(list);
      if (!activeUserId) onActiveUserChange(created.id);
      notify(ar ? `تمت إضافة المستخدم «${created.name}»` : `Added local user “${created.name}”`, "success");
    } catch (e: any) {
      notify(String(e?.message ?? e), "error");
      await refresh();
    } finally {
      setBusy(false);
    }
  }

  async function updateOne(u: LocalUser) {
    onUsersChange(users.map((x) => (x.id === u.id ? u : x)));
  }

  async function removeOne(id: string) {
    onUsersChange(users.filter((x) => x.id !== id));
    if (activeUserId === id) {
      const fallback = users.find((x) => x.id !== id);
      onActiveUserChange(fallback ? fallback.id : "");
    }
  }

  const activeUser = users.find((u) => u.id === activeUserId) ?? null;

  return (
    <div className="users-tab">
      <div className="settings-tab-head">
        <span className="s-head-ic" aria-hidden><Users size={17} /></span>
        <div className="tx">
          <div className="ttl">{ar ? "المستخدمون المحليون" : "Local users"}</div>
          <div className="sub">
            {ar
              ? "حسابات محلية محفوظة على هذا الجهاز فقط، برموز PIN وكلمات مرور ومفاتيح مرور مسجّلة على الجهاز — بلا خادم أو إنترنت."
              : "Accounts stored only on this device, with PINs, passwords and device-bound passkeys — no server, no network."}
          </div>
        </div>
      </div>

      <div className="form-section">
        <h4>{ar ? "إضافة مستخدم محلي" : "Add local user"}</h4>
        <div className="user-add-grid">
          <label>
            <span>{ar ? "الاسم" : "Name"}</span>
            <input
              value={newName}
              onChange={(e) => setNewName(e.target.value)}
              placeholder={ar ? "مثال: أحمد" : "e.g. Ahmed"}
              maxLength={60}
              onKeyDown={(e) => { if (e.key === "Enter") void createUser(); }}
            />
          </label>
          <label>
            <span>{ar ? "رمز PIN (اختياري)" : "PIN (optional)"}</span>
            <input
              type="password"
              inputMode="numeric"
              autoComplete="new-password"
              maxLength={8}
              value={newPin}
              onChange={(e) => setNewPin(e.target.value.replace(/\D/g, ""))}
              placeholder="4–8"
            />
          </label>
          <label>
            <span>{ar ? "كلمة المرور (اختيارية)" : "Password (optional)"}</span>
            <input
              type="password"
              autoComplete="new-password"
              maxLength={128}
              value={newPassword}
              onChange={(e) => setNewPassword(e.target.value)}
              placeholder="6+"
            />
          </label>
          <label className="user-add-check">
            <input type="checkbox" checked={newPasskey} onChange={(e) => setNewPasskey(e.target.checked)} />
            <span><Fingerprint size={13} aria-hidden /> {ar ? "تسجيل مفتاح مرور لهذا الجهاز" : "Register a passkey for this device"}</span>
          </label>
          <button className="primary user-add-btn" disabled={busy || !newName.trim()} onClick={() => void createUser()}>
            <UserPlus size={14} aria-hidden /> {busy ? (ar ? "جارٍ الإضافة…" : "Adding…") : (ar ? "إضافة مستخدم" : "Add user")}
          </button>
        </div>
      </div>

      <div className="form-section">
        <h4>{ar ? "المستخدمون" : "Users"} <span className="s-count">{users.length}</span></h4>
        {activeUser && (
          <div className="users-active-note">
            <UserCheck size={13} aria-hidden />
            <span>
              {ar ? "المستخدم الحالي للتطبيق: " : "Active app user: "}
              <b>{activeUser.name}</b>
            </span>
          </div>
        )}
        {users.length === 0 ? (
          <div className="users-empty">
            {ar
              ? "لا يوجد مستخدمون محليون بعد. أضف المستخدم الأول لاستخدامه في أقفال المشاريع."
              : "No local users yet. Add your first user to use it with project locks."}
          </div>
        ) : (
          <div className="user-list">
            {users.map((u) => (
              <UserCard
                key={u.id}
                user={u}
                active={u.id === activeUserId}
                onUpdated={(next) => { void updateOne(next); }}
                onDeleted={(id) => { void removeOne(id); }}
                onUse={() => onActiveUserChange(u.id)}
                notify={notify}
              />
            ))}
          </div>
        )}
      </div>
    </div>
  );
}

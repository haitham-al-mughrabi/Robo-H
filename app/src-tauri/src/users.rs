//! Local users and per-project locking.
//!
//! Everything here is local-first:
//! - users live in the app data directory (`users.json`), with salted
//!   PBKDF2-HMAC-SHA256 hashes for PIN/password credentials (never returned to
//!   the frontend) and a device-bound passkey marker;
//! - project lock settings live inside the project at `.easyrf/lock.json`,
//!   so they travel with the project folder.
//!
//! A project can be "open" (available to anyone) or "locked". A locked project
//! can be opened by a selected local user with an enabled credential method
//! (PIN / password / passkey) or with the project's own PIN / password /
//! passkey (useful for recovery and on another device).

use base64::Engine as _;
use rand::rngs::OsRng;
use rand::RngCore;
use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};
use std::fs;
use std::path::{Path, PathBuf};
use std::sync::Mutex;
use std::time::SystemTime;
use tauri::{AppHandle, Manager};

const USER_FILE_VERSION: u32 = 1;
const LOCK_FILE_VERSION: u32 = 1;

static STORE_LOCK: Mutex<()> = Mutex::new(());

/// PBKDF2 work factor. Stored per hash, so changing this later never breaks
/// existing credentials.
const PBKDF2_ITERS: u32 = if cfg!(debug_assertions) { 20_000 } else { 80_000 };

fn now_ts() -> i64 {
    SystemTime::now()
        .duration_since(SystemTime::UNIX_EPOCH)
        .map(|d| d.as_secs() as i64)
        .unwrap_or(0)
}

fn b64(bytes: &[u8]) -> String {
    base64::engine::general_purpose::STANDARD.encode(bytes)
}

fn random_bytes<const N: usize>() -> [u8; N] {
    let mut buf = [0u8; N];
    OsRng.fill_bytes(&mut buf);
    buf
}

fn hex(bytes: &[u8]) -> String {
    let mut out = String::with_capacity(bytes.len() * 2);
    for b in bytes {
        use std::fmt::Write as _;
        let _ = write!(out, "{b:02x}");
    }
    out
}

fn random_id(prefix: &str) -> String {
    format!("{prefix}{}", hex(&random_bytes::<8>()))
}

fn hmac_sha256(key: &[u8], data: &[u8]) -> [u8; 32] {
    let mut k = [0u8; 64];
    if key.len() > 64 {
        let d = Sha256::digest(key);
        k[..32].copy_from_slice(&d);
    } else {
        k[..key.len()].copy_from_slice(key);
    }
    let mut ipad = [0x36u8; 64];
    let mut opad = [0x5cu8; 64];
    for i in 0..64 {
        ipad[i] ^= k[i];
        opad[i] ^= k[i];
    }
    let mut inner = Sha256::new();
    inner.update(ipad);
    inner.update(data);
    let ih = inner.finalize();
    let mut outer = Sha256::new();
    outer.update(opad);
    outer.update(ih);
    let out = outer.finalize();
    let mut r = [0u8; 32];
    r.copy_from_slice(&out);
    r
}

fn pbkdf2_sha256(password: &[u8], salt: &[u8], iterations: u32) -> [u8; 32] {
    let iterations = iterations.max(1);
    let mut msg = Vec::with_capacity(salt.len() + 4);
    msg.extend_from_slice(salt);
    msg.extend_from_slice(&1u32.to_be_bytes());
    let mut u = hmac_sha256(password, &msg);
    let mut out = u;
    for _ in 1..iterations {
        u = hmac_sha256(password, &u);
        for i in 0..32 {
            out[i] ^= u[i];
        }
    }
    out
}

fn ct_eq(a: &[u8], b: &[u8]) -> bool {
    if a.len() != b.len() {
        return false;
    }
    let mut diff = 0u8;
    for i in 0..a.len() {
        diff |= a[i] ^ b[i];
    }
    diff == 0
}

#[derive(Debug, Clone, Serialize, Deserialize)]
struct SecretHash {
    algo: String,
    #[serde(default)]
    iter: u32,
    salt: String,
    hash: String,
}

impl SecretHash {
    fn from_secret(secret: &str) -> Self {
        Self::from_secret_with_iter(secret, PBKDF2_ITERS)
    }

    fn from_secret_with_iter(secret: &str, iter: u32) -> Self {
        let salt = random_bytes::<16>();
        let digest = pbkdf2_sha256(secret.as_bytes(), &salt, iter);
        Self {
            algo: "pbkdf2-sha256".into(),
            iter,
            salt: b64(&salt),
            hash: b64(&digest),
        }
    }

    fn verify(&self, secret: &str) -> bool {
        let salt = match base64::engine::general_purpose::STANDARD.decode(self.salt.as_bytes()) {
            Ok(v) => v,
            Err(_) => return false,
        };
        let expected = match base64::engine::general_purpose::STANDARD.decode(self.hash.as_bytes()) {
            Ok(v) => v,
            Err(_) => return false,
        };
        let got = pbkdf2_sha256(secret.as_bytes(), &salt, self.iter.max(1));
        ct_eq(&got, &expected)
    }
}

#[derive(Debug, Clone, Serialize, Deserialize)]
struct PasskeyRecord {
    #[serde(default)]
    credential_id: String,
    #[serde(default)]
    label: String,
    #[serde(default)]
    created_at: i64,
}

#[derive(Debug, Clone, Serialize, Deserialize, Default)]
struct UserRecord {
    id: String,
    name: String,
    #[serde(default)]
    pin: Option<SecretHash>,
    #[serde(default)]
    password: Option<SecretHash>,
    #[serde(default)]
    passkey: Option<PasskeyRecord>,
    #[serde(default)]
    created_at: i64,
    #[serde(default)]
    updated_at: i64,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
struct UsersFile {
    #[serde(default = "default_version")]
    version: u32,
    #[serde(default)]
    users: Vec<UserRecord>,
}

fn default_version() -> u32 {
    USER_FILE_VERSION
}

impl Default for UsersFile {
    fn default() -> Self {
        Self {
            version: USER_FILE_VERSION,
            users: Vec::new(),
        }
    }
}

impl UserRecord {
    fn public(&self) -> LocalUserPublic {
        LocalUserPublic {
            id: self.id.clone(),
            name: self.name.clone(),
            has_pin: self.pin.is_some(),
            has_password: self.password.is_some(),
            has_passkey: self.passkey.is_some(),
            passkey_label: self.passkey.as_ref().map(|p| p.label.clone()),
            created_at: self.created_at,
            updated_at: self.updated_at,
        }
    }
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct LocalUserPublic {
    pub id: String,
    pub name: String,
    pub has_pin: bool,
    pub has_password: bool,
    pub has_passkey: bool,
    pub passkey_label: Option<String>,
    pub created_at: i64,
    pub updated_at: i64,
}

#[derive(Debug, Clone, Serialize, Deserialize, PartialEq, Eq)]
pub struct LockMethods {
    #[serde(default = "default_true")]
    pub pin: bool,
    #[serde(default = "default_true")]
    pub password: bool,
    #[serde(default = "default_true")]
    pub passkey: bool,
}

fn default_true() -> bool {
    true
}

impl Default for LockMethods {
    fn default() -> Self {
        Self {
            pin: true,
            password: true,
            passkey: true,
        }
    }
}

impl LockMethods {
    fn allows(&self, method: &str) -> bool {
        match method {
            "pin" => self.pin,
            "password" => self.password,
            "passkey" => self.passkey,
            _ => false,
        }
    }
}

#[derive(Debug, Clone, Serialize, Deserialize)]
struct ProjectLockRecord {
    #[serde(default = "default_version")]
    version: u32,
    #[serde(default = "default_mode")]
    mode: String,
    #[serde(default)]
    allowed_users: Vec<String>,
    #[serde(default)]
    methods: LockMethods,
    #[serde(default)]
    project_pin: Option<SecretHash>,
    #[serde(default)]
    project_password: Option<SecretHash>,
    #[serde(default)]
    project_passkey: Option<PasskeyRecord>,
    #[serde(default)]
    updated_at: i64,
    #[serde(default)]
    updated_by: Option<String>,
}

fn default_mode() -> String {
    "open".into()
}

impl Default for ProjectLockRecord {
    fn default() -> Self {
        Self {
            version: LOCK_FILE_VERSION,
            mode: "open".into(),
            allowed_users: Vec::new(),
            methods: LockMethods::default(),
            project_pin: None,
            project_password: None,
            project_passkey: None,
            updated_at: 0,
            updated_by: None,
        }
    }
}

impl ProjectLockRecord {
    fn public(&self) -> ProjectLockPublic {
        ProjectLockPublic {
            mode: if self.mode == "locked" { "locked".into() } else { "open".into() },
            allowed_users: self.allowed_users.clone(),
            methods: self.methods.clone(),
            has_project_pin: self.project_pin.is_some(),
            has_project_password: self.project_password.is_some(),
            has_project_passkey: self.project_passkey.is_some(),
            project_passkey_label: self.project_passkey.as_ref().map(|p| p.label.clone()),
            updated_at: self.updated_at,
            updated_by: self.updated_by.clone(),
        }
    }

    fn has_project_method(&self, method: &str) -> bool {
        match method {
            "pin" => self.project_pin.is_some(),
            "password" => self.project_password.is_some(),
            "passkey" => self.project_passkey.is_some(),
            _ => false,
        }
    }

    fn unlockable(&self, users: &[UserRecord]) -> bool {
        if self.mode != "locked" {
            return true;
        }
        if self.project_pin.is_some() || self.project_password.is_some() || self.project_passkey.is_some() {
            return true;
        }
        self.allowed_users.iter().any(|uid| {
            users
                .iter()
                .find(|u| &u.id == uid)
                .map(|u| {
                    (self.methods.pin && u.pin.is_some())
                        || (self.methods.password && u.password.is_some())
                        || (self.methods.passkey && u.passkey.is_some())
                })
                .unwrap_or(false)
        })
    }
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ProjectLockPublic {
    pub mode: String,
    pub allowed_users: Vec<String>,
    pub methods: LockMethods,
    pub has_project_pin: bool,
    pub has_project_password: bool,
    pub has_project_passkey: bool,
    pub project_passkey_label: Option<String>,
    pub updated_at: i64,
    pub updated_by: Option<String>,
}

impl Default for ProjectLockPublic {
    fn default() -> Self {
        ProjectLockRecord::default().public()
    }
}

fn fallback_data_dir() -> PathBuf {
    std::env::var_os("HOME")
        .or_else(|| std::env::var_os("APPDATA"))
        .or_else(|| std::env::var_os("USERPROFILE"))
        .map(PathBuf::from)
        .unwrap_or_else(std::env::temp_dir)
        .join(".roboh")
}

fn app_users_path(app: &AppHandle) -> Result<PathBuf, String> {
    match app.path().app_data_dir() {
        Ok(dir) => Ok(dir.join("users.json")),
        Err(_) => Ok(fallback_data_dir().join("users.json")),
    }
}

fn lock_path(project_root: &Path) -> PathBuf {
    project_root.join(".easyrf").join("lock.json")
}

fn validate_root(project_root: &str) -> Result<PathBuf, String> {
    let p = PathBuf::from(project_root);
    if !p.is_dir() {
        return Err(format!("project folder not found: {project_root}"));
    }
    Ok(p)
}

fn write_atomic(path: &Path, bytes: &[u8]) -> Result<(), String> {
    if let Some(parent) = path.parent() {
        fs::create_dir_all(parent).map_err(|e| format!("could not create {}: {e}", parent.display()))?;
    }
    let tmp = path.with_extension(format!("tmp-{}", std::process::id()));
    fs::write(&tmp, bytes).map_err(|e| format!("could not write {}: {e}", tmp.display()))?;
    #[cfg(unix)]
    {
        use std::os::unix::fs::PermissionsExt;
        let _ = fs::set_permissions(&tmp, fs::Permissions::from_mode(0o600));
    }
    fs::rename(&tmp, path).map_err(|e| format!("could not save {}: {e}", path.display()))?;
    Ok(())
}

fn read_users(path: &Path) -> Result<UsersFile, String> {
    match fs::read_to_string(path) {
        Ok(raw) => {
            let mut parsed: UsersFile = serde_json::from_str(&raw)
                .map_err(|e| format!("local users file is damaged ({}): {e}", path.display()))?;
            parsed.version = USER_FILE_VERSION;
            Ok(parsed)
        }
        Err(e) if e.kind() == std::io::ErrorKind::NotFound => Ok(UsersFile::default()),
        Err(e) => Err(format!("could not read local users: {e}")),
    }
}

fn write_users(path: &Path, users: &UsersFile) -> Result<(), String> {
    let raw = serde_json::to_string_pretty(users).map_err(|e| e.to_string())?;
    write_atomic(path, raw.as_bytes())
}

fn read_lock_at(root: &Path) -> Result<Option<ProjectLockRecord>, String> {
    let p = lock_path(root);
    match fs::read_to_string(&p) {
        Ok(raw) => {
            let parsed: ProjectLockRecord = serde_json::from_str(&raw)
                .map_err(|e| format!("project lock file is damaged (.easyrf/lock.json): {e}"))?;
            Ok(Some(parsed))
        }
        Err(e) if e.kind() == std::io::ErrorKind::NotFound => Ok(None),
        Err(e) => Err(format!("could not read project lock: {e}")),
    }
}

fn write_lock_at(root: &Path, lock: &ProjectLockRecord) -> Result<(), String> {
    let raw = serde_json::to_string_pretty(lock).map_err(|e| e.to_string())?;
    write_atomic(&lock_path(root), raw.as_bytes())
}

fn clean_name(name: &str) -> Result<String, String> {
    let n = name.trim();
    if n.is_empty() {
        return Err("User name is required.".into());
    }
    if n.chars().count() > 60 {
        return Err("User name is too long (max 60 characters).".into());
    }
    if n.chars().any(|c| c.is_control()) {
        return Err("User name contains control characters.".into());
    }
    Ok(n.to_string())
}

fn validate_pin(value: &str) -> Result<(), String> {
    if !(4..=8).contains(&value.len()) || !value.chars().all(|c| c.is_ascii_digit()) {
        return Err("PIN must be 4–8 digits.".into());
    }
    Ok(())
}

fn validate_password(value: &str) -> Result<(), String> {
    let len = value.chars().count();
    if !(6..=128).contains(&len) {
        return Err("Password must be 6–128 characters.".into());
    }
    Ok(())
}

fn normalize_method(kind: &str) -> Result<&str, String> {
    match kind {
        "pin" | "password" | "passkey" => Ok(kind),
        _ => Err(format!("unknown credential method: {kind}")),
    }
}

fn normalize_methods(m: &LockMethods) -> LockMethods {
    LockMethods {
        pin: m.pin,
        password: m.password,
        passkey: m.passkey,
    }
}

// ---------------------------------------------------------------------------
// Inner operations (pure over explicit paths, easy to unit test)
// ---------------------------------------------------------------------------

fn list_users_at(users_path: &Path) -> Result<Vec<LocalUserPublic>, String> {
    let file = read_users(users_path)?;
    Ok(file.users.iter().map(|u| u.public()).collect())
}

fn create_user_at(users_path: &Path, name: &str) -> Result<LocalUserPublic, String> {
    let _guard = STORE_LOCK.lock().unwrap_or_else(|e| e.into_inner());
    let mut file = read_users(users_path)?;
    let name = clean_name(name)?;
    if file.users.iter().any(|u| u.name.eq_ignore_ascii_case(&name)) {
        return Err(format!("A local user named “{name}” already exists."));
    }
    let now = now_ts();
    let rec = UserRecord {
        id: random_id("u_"),
        name,
        pin: None,
        password: None,
        passkey: None,
        created_at: now,
        updated_at: now,
    };
    let out = rec.public();
    file.users.push(rec);
    file.version = USER_FILE_VERSION;
    write_users(users_path, &file)?;
    Ok(out)
}

fn rename_user_at(users_path: &Path, id: &str, name: &str) -> Result<LocalUserPublic, String> {
    let _guard = STORE_LOCK.lock().unwrap_or_else(|e| e.into_inner());
    let mut file = read_users(users_path)?;
    let name = clean_name(name)?;
    if file
        .users
        .iter()
        .any(|u| u.id != id && u.name.eq_ignore_ascii_case(&name))
    {
        return Err(format!("A local user named “{name}” already exists."));
    }
    let rec = file
        .users
        .iter_mut()
        .find(|u| u.id == id)
        .ok_or_else(|| "Local user not found.".to_string())?;
    rec.name = name;
    rec.updated_at = now_ts();
    let out = rec.public();
    write_users(users_path, &file)?;
    Ok(out)
}

fn delete_user_at(users_path: &Path, id: &str) -> Result<(), String> {
    let _guard = STORE_LOCK.lock().unwrap_or_else(|e| e.into_inner());
    let mut file = read_users(users_path)?;
    let before = file.users.len();
    file.users.retain(|u| u.id != id);
    if file.users.len() == before {
        return Err("Local user not found.".into());
    }
    write_users(users_path, &file)
}

fn set_credential_at(users_path: &Path, id: &str, kind: &str, value: Option<&str>) -> Result<LocalUserPublic, String> {
    let _guard = STORE_LOCK.lock().unwrap_or_else(|e| e.into_inner());
    let mut file = read_users(users_path)?;
    let kind = normalize_method(kind)?;
    let now = now_ts();
    let rec = file
        .users
        .iter_mut()
        .find(|u| u.id == id)
        .ok_or_else(|| "Local user not found.".to_string())?;
    match kind {
        "pin" => {
            let v = value.ok_or_else(|| "PIN is required.".to_string())?;
            validate_pin(v)?;
            rec.pin = Some(SecretHash::from_secret(v));
        }
        "password" => {
            let v = value.ok_or_else(|| "Password is required.".to_string())?;
            validate_password(v)?;
            rec.password = Some(SecretHash::from_secret(v));
        }
        "passkey" => {
            rec.passkey = Some(PasskeyRecord {
                credential_id: random_id("pk_"),
                label: "This device".into(),
                created_at: now,
            });
        }
        _ => unreachable!(),
    }
    rec.updated_at = now;
    let out = rec.public();
    write_users(users_path, &file)?;
    Ok(out)
}

fn clear_credential_at(users_path: &Path, id: &str, kind: &str) -> Result<LocalUserPublic, String> {
    let _guard = STORE_LOCK.lock().unwrap_or_else(|e| e.into_inner());
    let mut file = read_users(users_path)?;
    let kind = normalize_method(kind)?;
    let rec = file
        .users
        .iter_mut()
        .find(|u| u.id == id)
        .ok_or_else(|| "Local user not found.".to_string())?;
    match kind {
        "pin" => rec.pin = None,
        "password" => rec.password = None,
        "passkey" => rec.passkey = None,
        _ => unreachable!(),
    }
    rec.updated_at = now_ts();
    let out = rec.public();
    write_users(users_path, &file)?;
    Ok(out)
}

fn get_lock_at(root: &Path) -> Result<ProjectLockPublic, String> {
    Ok(read_lock_at(root)?.map(|l| l.public()).unwrap_or_default())
}

fn set_lock_at(
    root: &Path,
    users_path: &Path,
    mode: &str,
    allowed_users: Vec<String>,
    methods: LockMethods,
    updated_by: Option<String>,
) -> Result<ProjectLockPublic, String> {
    let _guard = STORE_LOCK.lock().unwrap_or_else(|e| e.into_inner());
    let mode = match mode {
        "open" => "open",
        "locked" => "locked",
        _ => return Err("lock mode must be open or locked".into()),
    };
    let users_file = read_users(users_path)?;
    let mut seen = std::collections::HashSet::new();
    let mut clean_users = Vec::new();
    for raw in allowed_users {
        let id = raw.trim().to_string();
        if id.is_empty() || !seen.insert(id.clone()) {
            continue;
        }
        if mode == "locked" && !users_file.users.iter().any(|u| u.id == id) {
            return Err(format!("Unknown local user: {id}"));
        }
        clean_users.push(id);
    }
    let methods = normalize_methods(&methods);
    let mut lock = read_lock_at(root)?.unwrap_or_default();
    lock.version = LOCK_FILE_VERSION;
    lock.mode = mode.into();
    lock.allowed_users = clean_users;
    lock.methods = methods;
    lock.updated_at = now_ts();
    if let Some(by) = updated_by {
        let by = by.trim();
        if !by.is_empty() {
            lock.updated_by = Some(by.to_string());
        }
    }
    if mode == "locked" {
        if !(lock.methods.pin || lock.methods.password || lock.methods.passkey)
            && !lock.has_project_method("pin")
            && !lock.has_project_method("password")
            && !lock.has_project_method("passkey")
        {
            return Err("Enable at least one unlock method (PIN, password or passkey).".into());
        }
        if lock.allowed_users.is_empty()
            && !lock.has_project_method("pin")
            && !lock.has_project_method("password")
            && !lock.has_project_method("passkey")
        {
            return Err("Add at least one allowed user or a project PIN / password / passkey before locking.".into());
        }
        if !lock.unlockable(&users_file.users) {
            return Err(
                "This lock would have no usable way to unlock it. Add a credential to an allowed user, add a project credential, or keep the project available to anyone."
                    .into(),
            );
        }
    }
    write_lock_at(root, &lock)?;
    Ok(lock.public())
}

fn set_lock_credential_at(
    root: &Path,
    kind: &str,
    value: Option<&str>,
    updated_by: Option<String>,
) -> Result<ProjectLockPublic, String> {
    let _guard = STORE_LOCK.lock().unwrap_or_else(|e| e.into_inner());
    let kind = normalize_method(kind)?;
    let mut lock = read_lock_at(root)?.unwrap_or_default();
    let now = now_ts();
    match kind {
        "pin" => {
            let v = value.ok_or_else(|| "PIN is required.".to_string())?;
            validate_pin(v)?;
            lock.project_pin = Some(SecretHash::from_secret(v));
        }
        "password" => {
            let v = value.ok_or_else(|| "Password is required.".to_string())?;
            validate_password(v)?;
            lock.project_password = Some(SecretHash::from_secret(v));
        }
        "passkey" => {
            lock.project_passkey = Some(PasskeyRecord {
                credential_id: random_id("pk_"),
                label: "This device".into(),
                created_at: now,
            });
        }
        _ => unreachable!(),
    }
    lock.version = LOCK_FILE_VERSION;
    lock.updated_at = now;
    if let Some(by) = updated_by {
        let by = by.trim();
        if !by.is_empty() {
            lock.updated_by = Some(by.to_string());
        }
    }
    write_lock_at(root, &lock)?;
    Ok(lock.public())
}

fn clear_lock_credential_at(
    root: &Path,
    users_path: &Path,
    kind: &str,
    updated_by: Option<String>,
) -> Result<ProjectLockPublic, String> {
    let _guard = STORE_LOCK.lock().unwrap_or_else(|e| e.into_inner());
    let kind = normalize_method(kind)?;
    let mut lock = read_lock_at(root)?.ok_or_else(|| "This project has no lock settings.".to_string())?;
    match kind {
        "pin" => lock.project_pin = None,
        "password" => lock.project_password = None,
        "passkey" => lock.project_passkey = None,
        _ => unreachable!(),
    }
    if lock.mode == "locked" {
        let users_file = read_users(users_path)?;
        if !lock.unlockable(&users_file.users) {
            return Err(
                "Can't remove the last way to unlock this project. Add another credential or switch it to Available to anyone first."
                    .into(),
            );
        }
    }
    lock.updated_at = now_ts();
    if let Some(by) = updated_by {
        let by = by.trim();
        if !by.is_empty() {
            lock.updated_by = Some(by.to_string());
        }
    }
    write_lock_at(root, &lock)?;
    Ok(lock.public())
}

fn verify_error() -> String {
    "Access denied — the credential or user is not valid for this project.".into()
}

fn unlock_at(
    root: &Path,
    users_path: &Path,
    user_id: Option<&str>,
    method: &str,
    secret: Option<&str>,
) -> Result<(), String> {
    let method = normalize_method(method)?;
    let lock = read_lock_at(root)?.unwrap_or_default();
    if lock.mode != "locked" {
        return Ok(());
    }
    if let Some(uid) = user_id.map(str::trim).filter(|s| !s.is_empty()) {
        if !lock.allowed_users.iter().any(|u| u == uid) {
            return Err(verify_error());
        }
        if !lock.methods.allows(method) {
            return Err("That unlock method is disabled for this project.".into());
        }
        let file = read_users(users_path)?;
        let user = file
            .users
            .iter()
            .find(|u| u.id == uid)
            .ok_or_else(verify_error)?;
        match method {
            "pin" => {
                let h = user.pin.as_ref().ok_or_else(|| "This user has no PIN set.".to_string())?;
                let value = secret.unwrap_or("");
                if value.is_empty() || !h.verify(value) {
                    return Err(verify_error());
                }
            }
            "password" => {
                let h = user.password.as_ref().ok_or_else(|| "This user has no password set.".to_string())?;
                let value = secret.unwrap_or("");
                if value.is_empty() || !h.verify(value) {
                    return Err(verify_error());
                }
            }
            "passkey" => {
                if user.passkey.is_none() {
                    return Err("This user has no passkey registered.".into());
                }
            }
            _ => unreachable!(),
        }
        return Ok(());
    }
    // Project-level credential (recovery / shared access).
    match method {
        "pin" => {
            let h = lock
                .project_pin
                .as_ref()
                .ok_or_else(|| "This project has no project-level PIN set.".to_string())?;
            let value = secret.unwrap_or("");
            if value.is_empty() || !h.verify(value) {
                return Err(verify_error());
            }
        }
        "password" => {
            let h = lock
                .project_password
                .as_ref()
                .ok_or_else(|| "This project has no project-level password set.".to_string())?;
            let value = secret.unwrap_or("");
            if value.is_empty() || !h.verify(value) {
                return Err(verify_error());
            }
        }
        "passkey" => {
            if lock.project_passkey.is_none() {
                return Err("This project has no project-level passkey registered.".into());
            }
        }
        _ => unreachable!(),
    }
    Ok(())
}

// ---------------------------------------------------------------------------
// Tauri commands
// ---------------------------------------------------------------------------

#[tauri::command]
pub fn local_users_list(app: AppHandle) -> Result<Vec<LocalUserPublic>, String> {
    let path = app_users_path(&app)?;
    list_users_at(&path)
}

#[tauri::command]
pub fn local_user_create(app: AppHandle, name: String) -> Result<LocalUserPublic, String> {
    let path = app_users_path(&app)?;
    create_user_at(&path, &name)
}

#[tauri::command]
pub fn local_user_rename(app: AppHandle, id: String, name: String) -> Result<LocalUserPublic, String> {
    let path = app_users_path(&app)?;
    rename_user_at(&path, &id, &name)
}

#[tauri::command]
pub fn local_user_delete(app: AppHandle, id: String) -> Result<(), String> {
    let path = app_users_path(&app)?;
    delete_user_at(&path, &id)
}

#[tauri::command]
pub fn local_user_set_credential(
    app: AppHandle,
    id: String,
    kind: String,
    value: Option<String>,
) -> Result<LocalUserPublic, String> {
    let path = app_users_path(&app)?;
    set_credential_at(&path, &id, &kind, value.as_deref())
}

#[tauri::command]
pub fn local_user_clear_credential(app: AppHandle, id: String, kind: String) -> Result<LocalUserPublic, String> {
    let path = app_users_path(&app)?;
    clear_credential_at(&path, &id, &kind)
}

#[tauri::command]
pub fn project_lock_get(project_root: String) -> Result<ProjectLockPublic, String> {
    let root = validate_root(&project_root)?;
    get_lock_at(&root)
}

#[tauri::command]
pub fn project_lock_set(
    app: AppHandle,
    project_root: String,
    mode: String,
    allowed_users: Vec<String>,
    methods: LockMethods,
    updated_by: Option<String>,
) -> Result<ProjectLockPublic, String> {
    let root = validate_root(&project_root)?;
    let users_path = app_users_path(&app)?;
    set_lock_at(&root, &users_path, &mode, allowed_users, methods, updated_by)
}

#[tauri::command]
pub fn project_lock_set_credential(
    project_root: String,
    kind: String,
    value: Option<String>,
    updated_by: Option<String>,
) -> Result<ProjectLockPublic, String> {
    let root = validate_root(&project_root)?;
    set_lock_credential_at(&root, &kind, value.as_deref(), updated_by)
}

#[tauri::command]
pub fn project_lock_clear_credential(
    app: AppHandle,
    project_root: String,
    kind: String,
    updated_by: Option<String>,
) -> Result<ProjectLockPublic, String> {
    let root = validate_root(&project_root)?;
    let users_path = app_users_path(&app)?;
    clear_lock_credential_at(&root, &users_path, &kind, updated_by)
}

#[tauri::command]
pub fn project_lock_unlock(
    app: AppHandle,
    project_root: String,
    user_id: Option<String>,
    method: String,
    secret: Option<String>,
) -> Result<(), String> {
    let root = validate_root(&project_root)?;
    let users_path = app_users_path(&app)?;
    unlock_at(&root, &users_path, user_id.as_deref(), &method, secret.as_deref())
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::sync::atomic::{AtomicU64, Ordering};

    static TMP_SEQ: AtomicU64 = AtomicU64::new(0);

    fn temp_paths() -> (PathBuf, PathBuf) {
        let n = TMP_SEQ.fetch_add(1, Ordering::SeqCst);
        let dir = std::env::temp_dir().join(format!(
            "easyrf-users-test-{}-{}",
            std::process::id(),
            n
        ));
        let _ = fs::remove_dir_all(&dir);
        fs::create_dir_all(dir.join("project")).unwrap();
        (dir.join("users.json"), dir.join("project"))
    }

    #[test]
    fn hash_and_verify_secret() {
        let h = SecretHash::from_secret_with_iter("1234", 100);
        assert_eq!(h.algo, "pbkdf2-sha256");
        assert!(h.verify("1234"));
        assert!(!h.verify("1235"));
        assert!(!h.verify(""));
        let h2 = SecretHash::from_secret_with_iter("1234", 100);
        assert_ne!(h.salt, h2.salt, "salt must be random per hash");
        assert_ne!(h.hash, h2.hash);
    }

    #[test]
    fn local_user_crud_and_credentials() {
        let (users, _) = temp_paths();
        let u = create_user_at(&users, "  Alice  ").unwrap();
        assert_eq!(u.name, "Alice");
        assert!(u.has_pin == false && u.has_password == false && u.has_passkey == false);
        assert!(create_user_at(&users, "alice").is_err(), "names are unique case-insensitively");
        assert!(create_user_at(&users, "   ").is_err());

        let r = rename_user_at(&users, &u.id, "Alicia").unwrap();
        assert_eq!(r.name, "Alicia");

        let raw = fs::read_to_string(&users).unwrap();
        assert!(!raw.contains("1234"), "plain PIN never stored");
        assert!(!raw.contains("hunter2"), "plain password never stored");

        let pin = set_credential_at(&users, &u.id, "pin", Some("1234")).unwrap();
        assert!(pin.has_pin);
        assert!(set_credential_at(&users, &u.id, "pin", Some("12")).is_err());
        assert!(set_credential_at(&users, &u.id, "pin", Some("abcd")).is_err());
        let pw = set_credential_at(&users, &u.id, "password", Some("hunter2")).unwrap();
        assert!(pw.has_password);
        assert!(set_credential_at(&users, &u.id, "password", Some("123")).is_err());
        let pk = set_credential_at(&users, &u.id, "passkey", None).unwrap();
        assert!(pk.has_passkey);
        assert_eq!(pk.passkey_label.as_deref(), Some("This device"));

        let list = list_users_at(&users).unwrap();
        assert_eq!(list.len(), 1);
        let pub_json = serde_json::to_string(&list[0]).unwrap();
        assert!(!pub_json.contains("salt"));
        assert!(!pub_json.contains("hash"));
        assert!(!pub_json.contains("credential_id"));

        let c = clear_credential_at(&users, &u.id, "pin").unwrap();
        assert!(!c.has_pin && c.has_password && c.has_passkey);
        delete_user_at(&users, &u.id).unwrap();
        assert!(list_users_at(&users).unwrap().is_empty());
        assert!(delete_user_at(&users, &u.id).is_err());
    }

    #[test]
    fn project_lock_modes_and_credentials() {
        let (users, root) = temp_paths();
        // Missing lock = open.
        let l = get_lock_at(&root).unwrap();
        assert_eq!(l.mode, "open");
        assert!(unlock_at(&root, &users, None, "pin", Some("anything")).is_ok());

        // Locked without users or project credentials is rejected.
        assert!(set_lock_at(&root, &users, "locked", vec![], LockMethods::default(), None).is_err());

        let u = create_user_at(&users, "Alice").unwrap();
        // Locked with allowed user lacking credentials is rejected.
        assert!(set_lock_at(&root, &users, "locked", vec![u.id.clone()], LockMethods::default(), None).is_err());

        set_credential_at(&users, &u.id, "pin", Some("4821")).unwrap();
        set_credential_at(&users, &u.id, "password", Some("s3cret!")).unwrap();
        set_credential_at(&users, &u.id, "passkey", None).unwrap();

        let locked = set_lock_at(
            &root,
            &users,
            "locked",
            vec![u.id.clone()],
            LockMethods { pin: true, password: false, passkey: true },
            Some("Alice".into()),
        )
        .unwrap();
        assert_eq!(locked.mode, "locked");
        assert_eq!(locked.allowed_users, vec![u.id.clone()]);
        assert!(locked.updated_by.as_deref() == Some("Alice"));

        // Allowed user pin works, password method disabled, wrong pin fails.
        assert!(unlock_at(&root, &users, Some(&u.id), "pin", Some("4821")).is_ok());
        assert!(unlock_at(&root, &users, Some(&u.id), "pin", Some("0000")).is_err());
        assert!(unlock_at(&root, &users, Some(&u.id), "password", Some("s3cret!")).is_err());
        assert!(unlock_at(&root, &users, Some(&u.id), "passkey", None).is_ok());
        // Unknown / non-allowed users are denied.
        let other = create_user_at(&users, "Bob").unwrap();
        set_credential_at(&users, &other.id, "pin", Some("9999")).unwrap();
        assert!(unlock_at(&root, &users, Some(&other.id), "pin", Some("9999")).is_err());

        // Project-level credentials act as recovery/shared access.
        set_lock_credential_at(&root, "pin", Some("123456"), None).unwrap();
        assert!(unlock_at(&root, &users, None, "pin", Some("123456")).is_ok());
        assert!(unlock_at(&root, &users, None, "pin", Some("000000")).is_err());
        set_lock_credential_at(&root, "password", Some("projectpw"), None).unwrap();
        assert!(unlock_at(&root, &users, None, "password", Some("projectpw")).is_ok());
        set_lock_credential_at(&root, "passkey", None, Some("Alice".into())).unwrap();
        assert!(unlock_at(&root, &users, None, "passkey", None).is_ok());

        // Cannot clear the last unlock path while locked.
        clear_credential_at(&users, &u.id, "pin").unwrap();
        clear_credential_at(&users, &u.id, "passkey").unwrap();
        clear_credential_at(&users, &u.id, "password").unwrap();
        // Project creds remain, so clear one-by-one until the last one.
        clear_lock_credential_at(&root, &users, "pin", None).unwrap();
        clear_lock_credential_at(&root, &users, "password", None).unwrap();
        assert!(clear_lock_credential_at(&root, &users, "passkey", None).is_err());
        // Switching to open is always allowed, and open mode bypasses auth.
        set_lock_at(&root, &users, "open", vec![u.id.clone()], LockMethods::default(), None).unwrap();
        assert!(unlock_at(&root, &users, None, "pin", Some("wrong")).is_ok());
        assert!(lock_path(&root).exists());
    }

    #[test]
    fn corrupted_lock_file_reports_error() {
        let (users, root) = temp_paths();
        fs::create_dir_all(lock_path(&root).parent().unwrap()).unwrap();
        fs::write(lock_path(&root), b"{not json").unwrap();
        assert!(get_lock_at(&root).is_err());
        assert!(unlock_at(&root, &users, None, "pin", None).is_err());
    }
}

import base64
import hashlib
import random
import secrets
import uuid
from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class SecurityDataGenerator:
    """
    Robot Framework library for security/auth test data:
    OAuth/PKCE values, CSRF tokens, idempotency keys, webhook secrets and
    common malicious-input payloads for authorized negative testing.

    Examples:
    | ${verifier}= | Generate PKCE Code Verifier |
    | ${challenge}= | Generate PKCE Code Challenge | ${verifier} |
    | ${payload}= | Generate Malicious Input | attack_type=sql |
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    XSS_PAYLOADS = [
        "<script>alert('xss')</script>",
        "\"><script>alert(1)</script>",
        "' onmouseover='alert(1)'",
        "<img src=x onerror=alert(1)>",
        "javascript:alert(document.cookie)",
        "<svg onload=alert(1)>",
    ]
    SQL_INJECTION_PAYLOADS = [
        "' OR '1'='1",
        "'; DROP TABLE users; --",
        "1' UNION SELECT null,null,null --",
        "admin'--",
        "\" OR \"\"=\"",
        "1; WAITFOR DELAY '0:0:5'",
    ]
    PATH_TRAVERSAL_PAYLOADS = [
        "../../etc/passwd",
        "..\\..\\windows\\win.ini",
        "....//....//etc/passwd",
        "%2e%2e%2f%2e%2e%2fetc%2fpasswd",
        "/var/www/html/../../../etc/hosts",
    ]
    NOSQL_PAYLOADS = [
        '{"$ne": null}',
        '{"$gt": ""}',
        '{"$or": []}',
        '{"username": {"$regex": ".*"}}',
    ]
    WEAK_PASSWORDS = ["123456", "password", "admin", "qwerty", "111111", "letmein", "welcome"]

    def _b64url(self, raw_bytes):
        return base64.urlsafe_b64encode(raw_bytes).decode("ascii").rstrip("=")

    @keyword("Generate OAuth State")
    def generate_oauth_state(self, length=32):
        """Generates a URL-safe OAuth state value with at least the requested length.

        Arguments:
        - ``length`` (default ``32``): Optional length value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate OAuth State |
        """
        length = max(8, int(length))
        return secrets.token_urlsafe(length)[:length]

    @keyword("Generate PKCE Code Verifier")
    def generate_pkce_code_verifier(self, length=64):
        """Generates an RFC 7636 PKCE code verifier (43-128 characters).

        Arguments:
        - ``length`` (default ``64``): Optional length value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate PKCE Code Verifier |
        """
        length = max(43, min(128, int(length)))
        return self._b64url(secrets.token_bytes(length))[:length]

    @keyword("Generate PKCE Code Challenge")
    def generate_pkce_code_challenge(self, code_verifier, method="S256"):
        """Generates a PKCE code challenge from a verifier (S256 or plain).

        Arguments:
        - ``code_verifier`` (required): Code verifier value.
        - ``method`` (default ``'S256'``): Optional method value; the default or a generated value is used when omitted.

        Returns:
        Generated string value.

        Example:
        | ${result}= | Generate PKCE Code Challenge | ${CODE_VERIFIER} |
        """
        if str(method).upper() == "PLAIN":
            return str(code_verifier)
        digest = hashlib.sha256(str(code_verifier).encode("utf-8")).digest()
        return self._b64url(digest)

    @keyword("Generate CSRF Token")
    def generate_csrf_token(self, length=32):
        """Generates a random CSRF token.

        Arguments:
        - ``length`` (default ``32``): Optional length value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate CSRF Token |
        """
        length = max(8, int(length))
        return secrets.token_urlsafe(length)[:length]

    @keyword("Generate Nonce")
    def generate_nonce(self, length=16):
        """Generates a random hex nonce.

        Arguments:
        - ``length`` (default ``16``): Optional length value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Nonce |
        """
        return secrets.token_hex(max(8, int(length)) // 2)

    @keyword("Generate Idempotency Key")
    def generate_idempotency_key(self, prefix="idem"):
        """Generates an idempotency key suitable for API retry tests.

        Arguments:
        - ``prefix`` (default ``'idem'``): Optional prefix for the generated value.

        Returns:
        Generated string value.

        Example:
        | ${result}= | Generate Idempotency Key |
        """
        return f"{prefix}_{uuid.uuid4().hex}"

    @keyword("Generate Webhook Secret")
    def generate_webhook_secret(self, prefix="whsec"):
        """Generates a webhook signing secret.

        Arguments:
        - ``prefix`` (default ``'whsec'``): Optional prefix for the generated value.

        Returns:
        Generated string value.

        Example:
        | ${result}= | Generate Webhook Secret |
        """
        return f"{prefix}_{secrets.token_urlsafe(24)}"

    @keyword("Generate Signing Secret")
    def generate_signing_secret(self, length=32):
        """Generates a random secret for HMAC/JWT signing tests.

        Arguments:
        - ``length`` (default ``32``): Optional length value; the default or a generated value is used when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Signing Secret |
        """
        length = max(16, int(length))
        return secrets.token_urlsafe(length)[:length]

    @keyword("Generate Weak Password")
    def generate_weak_password(self):
        """Returns a weak password from a negative-testing corpus.

        Arguments:
        No arguments.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Weak Password |
        """
        return random.choice(self.WEAK_PASSWORDS)

    @keyword("Get XSS Payloads")
    def get_xss_payloads(self):
        """Returns the built-in XSS payload corpus.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get XSS Payloads |
        """
        return list(self.XSS_PAYLOADS)

    @keyword("Get SQL Injection Payloads")
    def get_sql_injection_payloads(self):
        """Returns the built-in SQL-injection payload corpus.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get SQL Injection Payloads |
        """
        return list(self.SQL_INJECTION_PAYLOADS)

    @keyword("Get Path Traversal Payloads")
    def get_path_traversal_payloads(self):
        """Returns the built-in path-traversal payload corpus.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get Path Traversal Payloads |
        """
        return list(self.PATH_TRAVERSAL_PAYLOADS)

    @keyword("Get NoSQL Injection Payloads")
    def get_nosql_injection_payloads(self):
        """Returns the built-in NoSQL-injection payload corpus.

        Arguments:
        No arguments.

        Returns:
        List of supported values.

        Example:
        | ${values}= | Get NoSQL Injection Payloads |
        """
        return list(self.NOSQL_PAYLOADS)

    @keyword("Generate Malicious Input")
    def generate_malicious_input(self, attack_type="xss"):
        """Returns a random malicious-input string by attack type.

        Supported types: xss, sql, path_traversal, nosql.

        Arguments:
        - ``attack_type`` (default ``'xss'``): Optional attack type override; a realistic value is chosen when omitted.

        Returns:
        Generated result value.

        Example:
        | ${result}= | Generate Malicious Input |
        """
        kind = str(attack_type).strip().lower()
        corpora = {
            "xss": self.XSS_PAYLOADS,
            "sql": self.SQL_INJECTION_PAYLOADS,
            "sql_injection": self.SQL_INJECTION_PAYLOADS,
            "path_traversal": self.PATH_TRAVERSAL_PAYLOADS,
            "nosql": self.NOSQL_PAYLOADS,
            "nosql_injection": self.NOSQL_PAYLOADS,
        }
        if kind not in corpora:
            raise ValueError(f"Unsupported attack_type '{attack_type}'. Use: {', '.join(sorted(corpora))}")
        return random.choice(corpora[kind])

    @keyword("Generate Security Headers")
    def generate_security_headers(self, nonce=None):
        """Generates a dictionary of common HTTP security headers for header-check tests.

        Arguments:
        - ``nonce`` (default ``None``): Optional nonce value; the default or a generated value is used when omitted.

        Returns:
        Dictionary with keys: ``Content-Security-Policy``, ``X-Content-Type-Options``, ``X-Frame-Options``, ``Referrer-Policy``, ``Strict-Transport-Security``, ``Permissions-Policy``.

        Example:
        | ${result}= | Generate Security Headers |
        """
        nonce = nonce or self.generate_nonce()
        return {
            "Content-Security-Policy": f"default-src 'self'; script-src 'self' 'nonce-{nonce}'",
            "X-Content-Type-Options": "nosniff",
            "X-Frame-Options": "DENY",
            "Referrer-Policy": "no-referrer",
            "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
            "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
        }

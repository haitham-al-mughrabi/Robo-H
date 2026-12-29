import base64
import hashlib
import hmac
import html
import json

from robot.api.deco import keyword


class EncodingUtils:
    """Encoding helpers."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_AUTO_KEYWORDS = False

    @keyword("Encode Base64")
    def encode_base64(self, data):
        return base64.b64encode(str(data).encode("utf-8")).decode("utf-8")

    @keyword("Decode Base64")
    def decode_base64(self, data, urlsafe=False):
        """Decodes a Base64 string into UTF-8 text.

        Arguments:
        - ``data`` (required): Base64 text to decode.
        - ``urlsafe`` (default ``False``): Use URL-safe Base64 decoding when ``True``.

        Returns:
        Decoded UTF-8 string.

        Example:
        | ${text}= | Decode Base64 | SGVsbG8= |
        """
        raw = str(data).strip()
        raw += "=" * (-len(raw) % 4)
        decoder = base64.urlsafe_b64decode if self._to_bool(urlsafe) else base64.b64decode
        return decoder(raw.encode("utf-8")).decode("utf-8")

    @keyword("Encode Hex")
    def encode_hex(self, data):
        """Encodes UTF-8 text as a lowercase hexadecimal string.

        Arguments:
        - ``data`` (required): Text to encode.

        Returns:
        Lowercase hexadecimal string.

        Example:
        | ${hex}= | Encode Hex | Hello |
        """
        return str(data).encode("utf-8").hex()

    @keyword("Decode Hex")
    def decode_hex(self, hex_string):
        """Decodes a hexadecimal string into UTF-8 text.

        Arguments:
        - ``hex_string`` (required): Hexadecimal text to decode.

        Returns:
        Decoded UTF-8 string.

        Example:
        | ${text}= | Decode Hex | 48656c6c6f |
        """
        cleaned = str(hex_string).strip().replace(" ", "").removeprefix("0x").removeprefix("0X")
        return bytes.fromhex(cleaned).decode("utf-8")

    @keyword("Escape HTML")
    def escape_html(self, text):
        """Escapes HTML special characters in text.

        Arguments:
        - ``text`` (required): Text to escape.

        Returns:
        HTML-escaped string.

        Example:
        | ${escaped}= | Escape HTML | <b>Hi</b> |
        """
        return html.escape(str(text))

    @keyword("Unescape HTML")
    def unescape_html(self, text):
        """Unescapes HTML entities in text.

        Arguments:
        - ``text`` (required): Text containing HTML entities.

        Returns:
        Unescaped string.

        Example:
        | ${text}= | Unescape HTML | &lt;b&gt;Hi&lt;/b&gt; |
        """
        return html.unescape(str(text))

    @keyword("Hash Text")
    def hash_text(self, text, algorithm="sha256"):
        """Hashes UTF-8 text with a hashlib algorithm.

        Arguments:
        - ``text`` (required): Text to hash.
        - ``algorithm`` (default ``'sha256'``): Hash algorithm name such as ``md5``, ``sha1``, ``sha256`` or ``sha512``.

        Returns:
        Lowercase hexadecimal digest string.

        Example:
        | ${digest}= | Hash Text | Hello | sha256 |
        """
        return hashlib.new(str(algorithm), str(text).encode("utf-8")).hexdigest()

    @keyword("Create HMAC Signature")
    def create_hmac_signature(self, text, secret, algorithm="sha256"):
        """Creates an HMAC hexadecimal signature for text using a secret.

        Arguments:
        - ``text`` (required): Message text to sign.
        - ``secret`` (required): Shared secret key.
        - ``algorithm`` (default ``'sha256'``): HMAC digest algorithm such as ``sha256`` or ``sha512``.

        Returns:
        Lowercase hexadecimal HMAC signature.

        Example:
        | ${sig}= | Create HMAC Signature | Hello | secret | sha256 |
        """
        digestmod = getattr(hashlib, str(algorithm).lower().replace("-", ""))
        return hmac.new(str(secret).encode("utf-8"), str(text).encode("utf-8"), digestmod).hexdigest()

    @keyword("Verify HMAC Signature")
    def verify_hmac_signature(self, text, secret, signature, algorithm="sha256"):
        """Verifies an HMAC signature against text and secret.

        Arguments:
        - ``text`` (required): Original message text.
        - ``secret`` (required): Shared secret key.
        - ``signature`` (required): Expected HMAC signature text.
        - ``algorithm`` (default ``'sha256'``): HMAC digest algorithm.

        Returns:
        Boolean ``True`` when the signature matches.

        Example:
        | ${ok}= | Verify HMAC Signature | Hello | secret | ${SIG} | sha256 |
        """
        expected = self.create_hmac_signature(text, secret, algorithm)
        return hmac.compare_digest(expected.lower(), str(signature).strip().lower())

    @keyword("Decode JWT Payload")
    def decode_jwt_payload(self, token):
        """Decodes the payload section of a JWT without verifying its signature.

        Arguments:
        - ``token`` (required): JWT string in ``header.payload.signature`` format.

        Returns:
        Dictionary containing the decoded JWT payload.

        Example:
        | ${payload}= | Decode JWT Payload | ${TOKEN} |
        """
        parts = str(token).split(".")
        if len(parts) < 2:
            raise ValueError("Token is not a valid JWT")
        payload = parts[1] + "=" * (-len(parts[1]) % 4)
        return json.loads(base64.urlsafe_b64decode(payload.encode("utf-8")).decode("utf-8"))

    @keyword("Verify JWT Signature")
    def verify_jwt_signature(self, token, secret, algorithm="HS256"):
        """Verifies an HMAC-signed JWT signature.

        Arguments:
        - ``token`` (required): JWT string in ``header.payload.signature`` format.
        - ``secret`` (required): Shared HMAC secret key.
        - ``algorithm`` (default ``'HS256'``): One of ``HS256``, ``HS384`` or ``HS512``.

        Returns:
        Boolean ``True`` when the JWT signature matches.

        Example:
        | ${ok}= | Verify JWT Signature | ${TOKEN} | secret | HS256 |
        """
        alg = str(algorithm).upper()
        mapping = {"HS256": hashlib.sha256, "HS384": hashlib.sha384, "HS512": hashlib.sha512}
        if alg not in mapping:
            raise ValueError(f"Unsupported JWT algorithm: {algorithm}")
        parts = str(token).split(".")
        if len(parts) != 3:
            return False
        signing_input = f"{parts[0]}.{parts[1]}".encode("utf-8")
        expected = base64.urlsafe_b64encode(
            hmac.new(str(secret).encode("utf-8"), signing_input, mapping[alg]).digest()
        ).decode("utf-8").rstrip("=")
        return hmac.compare_digest(expected, parts[2])

    @staticmethod
    def _to_bool(value):
        return str(value).strip().lower() in ("1", "true", "yes", "on")

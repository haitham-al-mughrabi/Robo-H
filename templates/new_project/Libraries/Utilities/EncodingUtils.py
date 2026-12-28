import base64

from robot.api.deco import keyword


class EncodingUtils:
    """Encoding helpers."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_AUTO_KEYWORDS = False

    @keyword("Encode Base64")
    def encode_base64(self, data):
        return base64.b64encode(str(data).encode("utf-8")).decode("utf-8")

from robot.api.deco import keyword
from robot.libraries.BuiltIn import BuiltIn

from Libraries.Utilities.WebLibraryAdapter import WebLibraryAdapter


class Cookies:
    """Cookie helper keywords using Browser or SeleniumLibrary."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_AUTO_KEYWORDS = False

    def __init__(self):
        self.web = WebLibraryAdapter()
        self.builtin = BuiltIn()

    @keyword("Globalize Cookies")
    def globalize_cookies(self):
        captured = self.web.get_cookies()
        if captured:
            try:
                self.builtin.set_global_variable("${COOKIES}", captured[0])
            except Exception:
                pass
        return captured

    @keyword("Get Certain Cookie From Cookie Jar")
    def get_certain_cookie_from_cookie_jar(self, cookie_name):
        return self.web.get_cookie(cookie_name)

    @keyword("Get Cookie Value From Cookie Body")
    def get_cookie_value_from_cookie_body(self, cookie):
        if cookie is None:
            raise AssertionError(self._message("COOKIE_JAR_EMPTY", "Given Cookie Is Empty!"))
        try:
            return cookie.get("value")
        except Exception:
            return None

    def _message(self, name, default):
        try:
            return self.builtin.get_variable_value("${" + name + "}", default)
        except Exception:
            return default

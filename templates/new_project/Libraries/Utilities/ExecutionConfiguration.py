from robot.api.deco import keyword
from robot.libraries.BuiltIn import BuiltIn

from Libraries.Utilities.Loggers import Loggers


class ExecutionConfiguration:
    """Logs the active project execution variables as a table."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_AUTO_KEYWORDS = False

    def __init__(self):
        self.builtin = BuiltIn()
        self.loggers = Loggers()

    def _var(self, name, default="None"):
        try:
            value = self.builtin.get_variable_value("${" + name + "}", default)
        except Exception:
            value = default
        return default if value is None else value

    @keyword("Execution Variables Table")
    def execution_variables_table(self):
        variables = {}
        for key, var_name in [
            ("Execution Environment", "EXECUTION_ENV"),
            ("Development Environment", "DEVELOPMENT_ENVIRONMENT"),
            ("Browser", "BROWSER"),
            ("Browser Family", "BROWSER_FAMILY"),
            ("Browser Channel", "BROWSER_CHANNEL"),
            ("Headless Mode", "HEADLESS"),
            ("Browser Arguments", "BROWSER_ARGS"),
            ("Context Type", "CONTEXT_TYPE"),
            ("Viewport Size", "BROWSER_VIEW_PORT"),
            ("Offline Mode", "RUN_OFFLINE"),
            ("DevTools Enabled", "DEV_TOOLS"),
            ("Security Sandbox", "CHROME_SECURITY_SANDBOX"),
            ("Playwright Tracing", "PLAYWRIGHT_TRACING"),
            ("Video Recording", "RECORD_VIDEO"),
            ("CAPTCHA Solver", "CAPTCHA_SOLVER"),
            ("HAR Omit Content", "OMITCONTENT"),
            ("HAR Enabled", "ENABLE_HAR"),
            ("Platform Language", "PLATFORM_LANGUAGE"),
            ("Window Width", "WINDOW_WIDTH"),
            ("Window Height", "WINDOW_HEIGHT"),
            ("Fullscreen Mode", "WINDOW_FULL"),
            ("Maximized Window", "WINDOW_MAXIMIZED"),
            ("Browser Timeout", "BROWSER_TIMEOUT"),
            ("Selenium Timeout", "SELENIUM_TIMEOUT"),
            ("Selenium Implicit Wait", "SELENIUM_IMPLICIT_WAIT"),
            ("Selenium Speed", "SELENIUM_SPEED"),
            ("Video Height", "VIDEO_HEIGHT"),
            ("Video Width", "VIDEO_WIDTH"),
        ]:
            value = self._var(var_name, None)
            if value is not None:
                variables[key] = value
        self.loggers.table_logger(
            table_title="Execution Configuration", table_contents=variables
        )

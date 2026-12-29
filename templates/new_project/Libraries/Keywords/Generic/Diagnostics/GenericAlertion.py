import time

from robot.api.deco import keyword
from robot.utils import timestr_to_secs

from Libraries.Utilities.AlertSystem import AlertSystem
from Libraries.Utilities.WebLibraryAdapter import WebLibraryAdapter


class GenericAlertion:
    """Generic custom in-page alert keyword (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_AUTO_KEYWORDS = False

    def __init__(self):
        self._alert_system = AlertSystem()
        self.web = WebLibraryAdapter()

    @keyword("Generic Custom Automation Alertion")
    def generic_custom_automation_alertion(
        self,
        alert_title,
        alert_context,
        timeout=5000,
        status_index=0,
        context_direction="rtl",
        alert_position=5,
        add_sleep=False,
        sleep_duration="1s",
    ):
        """Performs the custom automation alertion keyword.

        Arguments:
        - ``alert_title`` (required): Title/heading displayed for the alert message.
        - ``alert_context`` (required): Additional context or detail included in the alert message.
        - ``timeout`` (default ``5000``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``status_index`` (default ``0``): Optional status index value; the default or a generated value is used when omitted.
        - ``context_direction`` (default ``'rtl'``): Optional context direction value; the default or a generated value is used when omitted.
        - ``alert_position`` (default ``5``): Optional alert position value; the default or a generated value is used when omitted.
        - ``add_sleep`` (default ``False``): Optional add sleep value; the default or a generated value is used when omitted.
        - ``sleep_duration`` (default ``'1s'``): Optional sleep duration value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Custom Automation Alertion | Notice | Something happened |
        """
        self._alert_system.load_alert_system_resources()
        self._alert_system.add_custom_automation_alert(
            alert_title=alert_title,
            alert_context=alert_context,
            timeout=timeout,
            status_index=int(status_index),
            context_direction=context_direction,
            alert_position=int(alert_position),
        )
        if str(add_sleep).strip().lower() in ("true", "1", "yes", "on"):
            time.sleep(timestr_to_secs(str(sleep_duration)))

    @keyword("Generic Accept Browser Alert")
    def generic_accept_browser_alert(self, timeout=None):
        """Accepts browser alert.

        Arguments:
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean or alert text result.

        Example:
        | ${result}= | Generic Accept Browser Alert |
        """
        return self.web.wait_for_alert("accept", timeout=timeout)

    @keyword("Generic Dismiss Browser Alert")
    def generic_dismiss_browser_alert(self, timeout=None):
        """Dismisses browser alert.

        Arguments:
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean or alert text result.

        Example:
        | ${result}= | Generic Dismiss Browser Alert |
        """
        return self.web.wait_for_alert("dismiss", timeout=timeout)

    @keyword("Generic Enter Text In Browser Prompt")
    def generic_enter_text_in_browser_prompt(self, text, action="accept", timeout=None):
        """Enters text in browser prompt.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``action`` (default ``'accept'``): Optional action value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Enter Text In Browser Prompt | Welcome |
        """
        return self.web.wait_for_alert(
            action=action, prompt_input=str(text), timeout=timeout
        )

    @keyword("Generic Handle Browser Alert")
    def generic_handle_browser_alert(self, action="accept", prompt_input="", timeout=None):
        """Handles a browser alert/confirm/prompt with accept or dismiss.

        Arguments:
        - ``action`` (default ``'accept'``): Optional action value; the default or a generated value is used when omitted.
        - ``prompt_input`` (default ``''``): Optional prompt input value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Handle Browser Alert |
        """
        return self.web.wait_for_alert(
            action=action,
            prompt_input=str(prompt_input or ""),
            timeout=timeout,
        )

    @keyword("Generic Accept Alert If Present")
    def generic_accept_alert_if_present(self, timeout=None):
        """Accepts a browser alert when one appears, otherwise returns False.

        Arguments:
        - ``timeout`` (default ``None``): Optional maximum wait for an alert; defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when an alert was accepted, otherwise ``False``.

        Example:
        | ${result}= | Generic Accept Alert If Present | 2s |
        """
        try:
            self.web.wait_for_alert("accept", timeout=timeout)
            return True
        except Exception:
            return False

    @keyword("Generic Dismiss Alert If Present")
    def generic_dismiss_alert_if_present(self, timeout=None):
        """Dismisses a browser alert when one appears, otherwise returns False.

        Arguments:
        - ``timeout`` (default ``None``): Optional maximum wait for an alert; defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when an alert was dismissed, otherwise ``False``.

        Example:
        | ${result}= | Generic Dismiss Alert If Present | 2s |
        """
        try:
            self.web.wait_for_alert("dismiss", timeout=timeout)
            return True
        except Exception:
            return False

    @keyword("Generic Accept Alert And Capture Text")
    def generic_accept_alert_and_capture_text(self, timeout=None):
        """Accepts a browser alert and returns its message text.

        Arguments:
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        String text shown in the accepted alert.

        Example:
        | ${result}= | Generic Accept Alert And Capture Text |
        """
        return self.web.wait_for_alert("accept", timeout=timeout)

    @keyword("Generic Dismiss Alert And Capture Text")
    def generic_dismiss_alert_and_capture_text(self, timeout=None):
        """Dismisses a browser alert and returns its message text.

        Arguments:
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        String text shown in the dismissed alert.

        Example:
        | ${result}= | Generic Dismiss Alert And Capture Text |
        """
        return self.web.wait_for_alert("dismiss", timeout=timeout)

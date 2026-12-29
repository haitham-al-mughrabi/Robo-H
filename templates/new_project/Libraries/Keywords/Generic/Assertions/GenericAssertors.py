import re

from robot.api import logger
from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericAssertors(GenericSupport):
    """Generic assertion keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    @keyword("Assert Text")
    def assert_text(
        self,
        provided_text,
        expected_text=None,
        strip_spaces=True,
        fail_on_error=True,
        use_regex=False,
        regex_pattern=None,
    ):
        """Asserts text.

        Arguments:
        - ``provided_text`` (required): Text supplied by the caller.
        - ``expected_text`` (default ``None``): Text expected to be contained in the iframe or element.
        - ``strip_spaces`` (default ``True``): Optional strip spaces value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.
        - ``use_regex`` (default ``False``): Optional use regex value; the default or a generated value is used when omitted.
        - ``regex_pattern`` (default ``None``): Regular expression pattern to match.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Assert Text | Hello |
        """
        return self._assert_text_impl(
            provided_text,
            expected_text=expected_text,
            strip_spaces=strip_spaces,
            fail_on_error=fail_on_error,
            use_regex=use_regex,
            regex_pattern=regex_pattern,
        )

    @keyword("Capture & Assert Text")
    def capture_and_assert_text(
        self,
        element_locator,
        expected_text,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screenshot=True,
        strip_spaces=True,
        fail_on_error=True,
    ):
        """Captures and asserts text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_text`` (required): Text expected to be contained in the iframe or element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screenshot`` (default ``True``): Optional take screenshot value; the default or a generated value is used when omitted.
        - ``strip_spaces`` (default ``True``): Optional strip spaces value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Result of the operation.

        Example:
        | ${result}= | Capture & Assert Text | //div | Welcome |
        """
        captured_text = self._capture_text_impl(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
        )
        result = self._assert_text_impl(
            captured_text,
            expected_text=expected_text,
            strip_spaces=strip_spaces,
            fail_on_error=fail_on_error,
        )
        if self._bool(take_screenshot):
            locator = self._strip_locator(element_locator)
            self.web.take_screenshot(selector=locator)
            self.web.take_screenshot()
        if not result:
            self._fail(
                self._message(
                    "CAPTURED_TEXT_ASSERTION_NOT_MATCHING_ERROR_MESSAGE",
                    "Captured text assertion failed",
                )
            )
        return result

    @keyword("Capture & Assert Text By Regex")
    def capture_and_assert_text_by_regex(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screenshot=True,
        regex_pattern=None,
        fail_on_error=True,
    ):
        """Captures and asserts text by regex.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screenshot`` (default ``True``): Optional take screenshot value; the default or a generated value is used when omitted.
        - ``regex_pattern`` (default ``None``): Regular expression pattern to match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Result of the operation.

        Example:
        | ${result}= | Capture & Assert Text By Regex | //div |
        """
        captured_text = self._capture_text_impl(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
        )
        result = self._assert_text_impl(
            captured_text,
            fail_on_error=fail_on_error,
            use_regex=True,
            regex_pattern=regex_pattern,
        )
        if self._bool(take_screenshot):
            self.web.take_screenshot(selector=self._strip_locator(element_locator))
        return result

    @keyword("Verify Expected Element State")
    def verify_expected_element_state(
        self,
        element_locator,
        expected_element_status,
        take_screenshot=True,
        timeout="3s",
        error_message=None,
        fail_on_error=True,
    ):
        """Verifies expected element state.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_element_status`` (required): Expected element status/state value.
        - ``take_screenshot`` (default ``True``): Optional take screenshot value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``'3s'``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``error_message`` (default ``None``): Optional error message value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the verification or assertion.

        Example:
        | ${result}= | Verify Expected Element State | //div | value |
        """
        locator = self._strip_locator(element_locator)
        status = True
        failure = None
        try:
            self._wait(locator, expected_element_status, timeout, error_message)
        except Exception as exc:
            status = False
            failure = exc
        if self._bool(take_screenshot):
            self.web.take_screenshot()
        if status and self._bool(take_screenshot):
            self.web.take_screenshot(selector=locator)
        elif not status and self._bool(fail_on_error):
            message = error_message if error_message is not None else "Verification Failed"
            self._fail(message if error_message is not None else f"Verification Failed: {failure}")
        return status

    @keyword("Capture & Assert Attribute")
    def capture_and_assert_attribute(
        self,
        element_locator,
        attribute_name,
        expected_value,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screenshot=True,
        strip_spaces=True,
        fail_on_error=True,
    ):
        """Captures and asserts attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screenshot`` (default ``True``): Optional take screenshot value; the default or a generated value is used when omitted.
        - ``strip_spaces`` (default ``True``): Optional strip spaces value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Result of the operation.

        Example:
        | ${result}= | Capture & Assert Attribute | //div | data-testid | annual |
        """
        captured = self._capture_attribute_impl(
            element_locator,
            attribute_name,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
        )
        result = self._assert_text_impl(
            captured,
            expected_text=expected_value,
            strip_spaces=strip_spaces,
            fail_on_error=fail_on_error,
        )
        if self._bool(take_screenshot):
            self.web.take_screenshot(selector=self._strip_locator(element_locator))
        if not result:
            self._fail(
                self._message(
                    "CAPTURED_ATTRIBUTE_ASSERTION_NOT_MATCHING_ERROR_MESSAGE",
                    "Captured attribute assertion failed",
                )
            )
        return result

    @keyword("Capture & Assert Attributes")
    def capture_and_assert_attributes(
        self,
        element_locator,
        expected_attributes,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screenshot=True,
        strip_spaces=True,
        fail_on_error=True,
    ):
        """Captures and asserts attributes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_attributes`` (required): Dictionary of attribute names and expected values.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screenshot`` (default ``True``): Optional take screenshot value; the default or a generated value is used when omitted.
        - ``strip_spaces`` (default ``True``): Optional strip spaces value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Capture & Assert Attributes | //div | value |
        """
        overall = True
        items = expected_attributes.items() if hasattr(expected_attributes, "items") else []
        for name, expected in items:
            captured = self._capture_attribute_impl(
                element_locator,
                name,
                scroll_to_element=scroll_to_element,
                wait_for_element_state=wait_for_element_state,
            )
            if not self._assert_text_impl(
                captured,
                expected_text=expected,
                strip_spaces=strip_spaces,
                fail_on_error=fail_on_error,
            ):
                overall = False
        if self._bool(take_screenshot):
            self.web.take_screenshot(selector=self._strip_locator(element_locator))
        if not overall:
            self._fail(
                self._message(
                    "CAPTURED_ATTRIBUTES_ASSERTION_NOT_MATCHING_ERROR_MESSAGE",
                    "Captured attributes assertion failed",
                )
            )
        return overall

    @keyword("Capture & Assert CSS Style Attribute")
    def capture_and_assert_css_style_attribute(
        self,
        element_locator,
        css_property,
        expected_value,
        scroll_to_element=True,
        wait_for_element_state=True,
        strip_value=True,
        take_screenshot=True,
        fail_on_error=True,
    ):
        """Captures and asserts CSS style attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``css_property`` (required): CSS property name to read or assert.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``strip_value`` (default ``True``): Optional strip value override; generated when omitted.
        - ``take_screenshot`` (default ``True``): Optional take screenshot value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Result of the operation.

        Example:
        | ${result}= | Capture & Assert CSS Style Attribute | //div | color | annual |
        """
        style_attr = self._capture_attribute_impl(
            element_locator,
            "style",
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            strip_value=strip_value,
            take_screen_shot=take_screenshot,
        )
        actual_value = None
        for part in str(style_attr or "").split(";"):
            part = part.strip()
            if part.startswith(f"{css_property}:"):
                actual_value = part.split(":", 1)[1].strip()
                break
        if actual_value is None:
            self._fail(f"CSS property '{css_property}' not found in element style: {style_attr}")
        result = self._assert_text_impl(
            actual_value,
            expected_text=expected_value,
            strip_spaces=strip_value,
            fail_on_error=fail_on_error,
        )
        if not result:
            self._fail(
                f"CSS style value for '{css_property}' did not match expected value. "
                f"Found: '{actual_value}', Expected: '{expected_value}'"
            )
        return result

    @keyword("Assert Element State")
    def assert_element_state(self, element_locator, expected_status):
        """Asserts element state.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_status`` (required): Expected HTTP or element status value.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Assert Element State | //div | active |
        """
        locator = self._strip_locator(element_locator)
        states = self.web.get_element_states(locator)
        expected = str(expected_status).strip().lower()
        if expected in states:
            logger.info(self._message("POSITIVE_ELEMENT_STATE_RESULT", "Element state matched"))
            return True
        message = self._message(
            "NEGATIVE_ELEMENT_STATE_RESULT",
            "Assertion Failed. Expected %s. Got %s" % (expected_status, ", ".join(states)),
        )
        if callable(message):
            message = message(expected_status, states)
        elif message == "Assertion Failed. Expected {expected_status} Status. Got {element_statuses}":
            message = f"Assertion Failed. Expected {expected_status} Status. Got {', '.join(states)}"
        self._fail(message)

    def _finish_assert(self, ok, message, fail_on_error=True):
        if not ok:
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return bool(ok)

    def _assert_state(self, element_locator, state, timeout, fail_on_error):
        locator = self._strip_locator(element_locator)
        try:
            self.web.wait_for_state(
                locator, state, self._timeout(timeout), self._message(
                    "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                    "Element did not reach the expected state",
                )
            )
            return True
        except Exception as exc:
            return self._finish_assert(
                False,
                f"Element '{locator}' is not {state}: {exc}",
                fail_on_error,
            )

    @keyword("Generic Assert Element Visible")
    def generic_assert_element_visible(self, element_locator, timeout=None, fail_on_error=True):
        """Asserts element visible.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Visible | //div |
        """
        return self._assert_state(element_locator, "visible", timeout, fail_on_error)

    @keyword("Generic Assert Element Hidden")
    def generic_assert_element_hidden(self, element_locator, timeout=None, fail_on_error=True):
        """Asserts element hidden.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Hidden | //div |
        """
        return self._assert_state(element_locator, "hidden", timeout, fail_on_error)

    @keyword("Generic Assert Element Enabled")
    def generic_assert_element_enabled(self, element_locator, timeout=None, fail_on_error=True):
        """Asserts element enabled.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Enabled | //div |
        """
        return self._assert_state(element_locator, "enabled", timeout, fail_on_error)

    @keyword("Generic Assert Element Disabled")
    def generic_assert_element_disabled(self, element_locator, timeout=None, fail_on_error=True):
        """Asserts element disabled.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Disabled | //div |
        """
        return self._assert_state(element_locator, "disabled", timeout, fail_on_error)

    @keyword("Generic Assert Element Contains Text")
    def generic_assert_element_contains_text(
        self,
        element_locator,
        expected_text,
        ignore_case=False,
        scroll_to_element=True,
        wait_for_element_state=True,
        fail_on_error=True,
    ):
        """Asserts element contains text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_text`` (required): Text expected to be contained in the iframe or element.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Contains Text | //div | Welcome |
        """
        captured = self._capture_text_impl(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
        )
        ok = self._match_text(captured, expected_text, "contains", ignore_case)
        return self._finish_assert(
            ok,
            f"Text '{expected_text}' was not found in '{captured}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Count")
    def generic_assert_element_count(
        self,
        element_locator,
        expected_count,
        operator="==",
        fail_on_error=True,
    ):
        """Asserts element count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_count`` (required): Expected number of matching elements.
        - ``operator`` (default ``'=='``): Optional operator value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Count | //div | 2 |
        """
        locator = self._strip_locator(element_locator)
        actual = int(self.web.get_element_count(locator))
        ok = self._compare_values(actual, int(expected_count), operator)
        return self._finish_assert(
            ok,
            f"Element count for '{locator}' was {actual}, expected {operator} {expected_count}",
            fail_on_error,
        )

    @keyword("Generic Assert Input Value")
    def generic_assert_input_value(
        self,
        element_locator,
        expected_value,
        match_mode="exact",
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts input value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``match_mode`` (default ``'exact'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Input Value | //div | annual |
        """
        locator = self._strip_locator(element_locator)
        actual = self._field_value_js(locator)
        ok = self._match_text(actual, expected_value, match_mode, ignore_case)
        return self._finish_assert(
            ok,
            f"Input value for '{locator}' was '{actual}', expected '{expected_value}' ({match_mode})",
            fail_on_error,
        )

    @keyword("Generic Assert Checkbox State")
    def generic_assert_checkbox_state(
        self,
        element_locator,
        expected_checked=True,
        fail_on_error=True,
    ):
        """Asserts checkbox state.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_checked`` (default ``True``): Expected checked used for comparison.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Checkbox State | //div |
        """
        locator = self._strip_locator(element_locator)
        actual = self._checked_js(locator)
        expected = self._bool(expected_checked)
        return self._finish_assert(
            actual == expected,
            f"Checkbox '{locator}' checked state was {actual}, expected {expected}",
            fail_on_error,
        )

    @keyword("Generic Assert Page Title")
    def generic_assert_page_title(
        self,
        expected_title,
        match_mode="exact",
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts page title.

        Arguments:
        - ``expected_title`` (required): Expected page or element title.
        - ``match_mode`` (default ``'exact'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Title | Home |
        """
        actual = self.web.get_title()
        ok = self._match_text(actual, expected_title, match_mode, ignore_case)
        return self._finish_assert(
            ok,
            f"Page title was '{actual}', expected '{expected_title}' ({match_mode})",
            fail_on_error,
        )

    @keyword("Generic Assert Page URL")
    def generic_assert_page_url(
        self,
        expected_url,
        match_mode="contains",
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts page URL.

        Arguments:
        - ``expected_url`` (required): Expected URL value.
        - ``match_mode`` (default ``'contains'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page URL | https://example.com/home |
        """
        actual = self.web.get_location()
        ok = self._match_text(actual, expected_url, match_mode, ignore_case)
        return self._finish_assert(
            ok,
            f"Page URL was '{actual}', expected '{expected_url}' ({match_mode})",
            fail_on_error,
        )

    @keyword("Generic Assert Computed CSS Property")
    def generic_assert_computed_css_property(
        self,
        element_locator,
        css_property,
        expected_value,
        match_mode="exact",
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts computed CSS property.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``css_property`` (required): CSS property name to read or assert.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``match_mode`` (default ``'exact'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Computed CSS Property | //div | color | annual |
        """
        locator = self._strip_locator(element_locator)
        actual = self._computed_style_js(locator, css_property)
        actual = "" if actual is None else str(actual).strip()
        ok = self._match_text(actual, expected_value, match_mode, ignore_case)
        return self._finish_assert(
            ok,
            f"Computed CSS '{css_property}' for '{locator}' was '{actual}', expected '{expected_value}'",
            fail_on_error,
        )

    @keyword("Generic Assert Attribute Contains")
    def generic_assert_attribute_contains(
        self,
        element_locator,
        attribute_name,
        expected_fragment,
        ignore_case=False,
        scroll_to_element=True,
        wait_for_element_state=True,
        fail_on_error=True,
    ):
        """Asserts attribute contains.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``expected_fragment`` (required): Substring expected in the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Attribute Contains | //div | data-testid | active |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        actual = self.web.get_attribute(locator, attribute_name)
        ok = self._match_text(actual, expected_fragment, "contains", ignore_case)
        return self._finish_assert(
            ok,
            f"Attribute '{attribute_name}' for '{locator}' was '{actual}', expected to contain '{expected_fragment}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Not Contains Text")
    def generic_assert_element_not_contains_text(
        self,
        element_locator,
        unexpected_text,
        ignore_case=False,
        scroll_to_element=True,
        wait_for_element_state=True,
        fail_on_error=True,
    ):
        """Asserts element not contains text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``unexpected_text`` (required): Text that must not appear.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Not Contains Text | //div | Error |
        """
        captured = self._capture_text_impl(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
        )
        ok = not self._match_text(captured, unexpected_text, "contains", ignore_case)
        return self._finish_assert(
            ok,
            f"Unexpected text '{unexpected_text}' was found in '{captured}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Focused")
    def generic_assert_element_focused(self, element_locator, fail_on_error=True):
        """Asserts element focused.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Focused | //div |
        """
        locator = self._strip_locator(element_locator)
        focused = bool(
            self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ return Boolean(elements && document.activeElement === elements); }",
                all_elements=False,
            )
        )
        return self._finish_assert(
            focused,
            f"Element '{locator}' is not focused",
            fail_on_error,
        )

    @keyword("Generic Assert Element Has Attribute")
    def generic_assert_element_has_attribute(
        self,
        element_locator,
        attribute_name,
        expected_value=True,
        fail_on_error=True,
    ):
        """Asserts element has attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``expected_value`` (default ``True``): Expected selected radio button value or substring depending on the keyword.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Has Attribute | //div | data-testid |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } "
            "if (!elements.hasAttribute(arg[0])) { return null; } "
            "return elements.getAttribute(arg[0]); }",
            arg=[attribute_name],
            all_elements=False,
        )
        if actual is None:
            return self._finish_assert(
                False,
                f"Element '{locator}' has no attribute '{attribute_name}'",
                fail_on_error,
            )
        if isinstance(expected_value, bool) or str(expected_value).lower() in ("true", "false"):
            ok = True
        else:
            ok = self._match_text(actual, expected_value, "exact", False)
        return self._finish_assert(
            ok,
            f"Attribute '{attribute_name}' on '{locator}' was '{actual}', expected '{expected_value}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element In Viewport")
    def generic_assert_element_in_viewport(self, element_locator, fail_on_error=True):
        """Asserts element in viewport.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element In Viewport | //div |
        """
        locator = self._strip_locator(element_locator)
        in_view = bool(
            self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return false; } "
                "const r = elements.getBoundingClientRect(); "
                "return r.top >= 0 && r.left >= 0 && r.bottom <= window.innerHeight "
                "&& r.right <= window.innerWidth && r.width > 0 && r.height > 0; }",
                all_elements=False,
            )
        )
        return self._finish_assert(
            in_view,
            f"Element '{locator}' is not fully visible in the viewport",
            fail_on_error,
        )

    @keyword("Generic Assert Element Has Class")
    def generic_assert_element_has_class(self, element_locator, class_name, fail_on_error=True):
        """Asserts element has class.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``class_name`` (required): CSS class name to match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Has Class | //div | active |
        """
        locator = self._strip_locator(element_locator)
        has_class = bool(
            self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ return Boolean(elements && elements.classList && elements.classList.contains(arg[0])); }",
                arg=[class_name],
                all_elements=False,
            )
        )
        return self._finish_assert(
            has_class,
            f"Element '{locator}' does not have class '{class_name}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Has No Class")
    def generic_assert_element_has_no_class(self, element_locator, class_name, fail_on_error=True):
        """Asserts element has no class.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``class_name`` (required): CSS class name to match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Has No Class | //div | active |
        """
        locator = self._strip_locator(element_locator)
        has_class = bool(
            self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ return Boolean(elements && elements.classList && elements.classList.contains(arg[0])); }",
                arg=[class_name],
                all_elements=False,
            )
        )
        return self._finish_assert(
            not has_class,
            f"Element '{locator}' unexpectedly has class '{class_name}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Not Have Attribute")
    def generic_assert_element_not_have_attribute(
        self,
        element_locator,
        attribute_name,
        fail_on_error=True,
    ):
        """Asserts element not have attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Not Have Attribute | //div | data-testid |
        """
        locator = self._strip_locator(element_locator)
        has_attr = bool(
            self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ return Boolean(elements && elements.hasAttribute && elements.hasAttribute(arg[0])); }",
                arg=[attribute_name],
                all_elements=False,
            )
        )
        return self._finish_assert(
            not has_attr,
            f"Element '{locator}' unexpectedly has attribute '{attribute_name}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Value Empty")
    def generic_assert_element_value_empty(self, element_locator, fail_on_error=True):
        """Asserts element value empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Value Empty | //div |
        """
        locator = self._strip_locator(element_locator)
        value = self._field_value_js(locator)
        empty = value is None or str(value).strip() == ""
        return self._finish_assert(
            empty,
            f"Input value for '{locator}' was '{value}', expected empty",
            fail_on_error,
        )

    @keyword("Generic Assert Page Contains Text")
    def generic_assert_page_contains_text(
        self,
        expected_text,
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts page contains text.

        Arguments:
        - ``expected_text`` (required): Text expected to be contained in the iframe or element.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Contains Text | Welcome |
        """
        body_text = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.body ? String(document.body.innerText || document.body.textContent || '') : ''; }",
            all_elements=False,
        )
        ok = self._match_text(body_text, expected_text, "contains", ignore_case)
        return self._finish_assert(
            ok,
            f"Page does not contain text '{expected_text}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Text Matches Regexp")
    def generic_assert_element_text_matches_regexp(
        self,
        element_locator,
        regex_pattern,
        fail_on_error=True,
        scroll_to_element=True,
        wait_for_element_state=True,
    ):
        """Asserts element text matches regexp.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``regex_pattern`` (required): Regular expression pattern to match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Text Matches Regexp | //div | .* |
        """
        captured = self._capture_text_impl(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
        )
        ok = self._match_text(captured, regex_pattern, "regex", False)
        return self._finish_assert(
            ok,
            f"Text '{captured}' did not match regexp '{regex_pattern}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Empty")
    def generic_assert_element_empty(
        self,
        element_locator,
        fail_on_error=True,
        wait_for_element_state=True,
    ):
        """Asserts element empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Empty | //div |
        """
        captured = self._capture_text_impl(
            element_locator,
            scroll_to_element=False,
            wait_for_element_state=wait_for_element_state,
        )
        ok = str(captured or "").strip() == ""
        return self._finish_assert(
            ok,
            f"Element '{element_locator}' was expected to be empty but contained '{captured}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Not Empty")
    def generic_assert_element_not_empty(
        self,
        element_locator,
        fail_on_error=True,
        wait_for_element_state=True,
    ):
        """Asserts element not empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Not Empty | //div |
        """
        captured = self._capture_text_impl(
            element_locator,
            scroll_to_element=False,
            wait_for_element_state=wait_for_element_state,
        )
        ok = str(captured or "").strip() != ""
        return self._finish_assert(
            ok,
            f"Element '{element_locator}' was expected to contain text but was empty",
            fail_on_error,
        )

    @keyword("Generic Assert Element Scrollable")
    def generic_assert_element_scrollable(self, element_locator, fail_on_error=True):
        """Asserts element scrollable.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Scrollable | //div |
        """
        locator = self._strip_locator(element_locator)
        scrollable = bool(
            self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return false; } "
                "return elements.scrollHeight > elements.clientHeight + 1 || "
                "elements.scrollWidth > elements.clientWidth + 1; }",
                all_elements=False,
            )
        )
        return self._finish_assert(
            scrollable,
            f"Element '{locator}' is not scrollable",
            fail_on_error,
        )

    @keyword("Generic Assert Element Not In Viewport")
    def generic_assert_element_not_in_viewport(self, element_locator, fail_on_error=True):
        """Asserts element not in viewport.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Not In Viewport | //div |
        """
        locator = self._strip_locator(element_locator)
        in_view = bool(
            self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return false; } "
                "const r = elements.getBoundingClientRect(); "
                "return r.top >= 0 && r.left >= 0 && r.bottom <= window.innerHeight "
                "&& r.right <= window.innerWidth && r.width > 0 && r.height > 0; }",
                all_elements=False,
            )
        )
        return self._finish_assert(
            not in_view,
            f"Element '{locator}' is unexpectedly fully visible in the viewport",
            fail_on_error,
        )

    @keyword("Generic Assert No Broken Images")
    def generic_assert_no_broken_images(self, fail_on_error=True):
        """Asserts no broken images.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert No Broken Images |
        """
        broken = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.images || []).filter((img) => "
            "!img.complete || img.naturalWidth === 0).map((img) => img.currentSrc || img.src || ''); }",
            all_elements=False,
        )
        sources = list(broken or [])
        return self._finish_assert(
            len(sources) == 0,
            f"Broken images found: {sources}",
            fail_on_error,
        )

    @keyword("Generic Assert Element Attribute Empty")
    def generic_assert_element_attribute_empty(
        self,
        element_locator,
        attribute_name,
        fail_on_error=True,
    ):
        """Asserts element attribute empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Attribute Empty | //div | data-testid |
        """
        locator = self._strip_locator(element_locator)
        value = self.web.get_attribute(locator, attribute_name)
        empty = value is None or str(value).strip() == ""
        return self._finish_assert(
            empty,
            f"Attribute '{attribute_name}' on '{locator}' was '{value}', expected empty",
            fail_on_error,
        )

    @keyword("Generic Assert Element Value Not Empty")
    def generic_assert_element_value_not_empty(self, element_locator, fail_on_error=True):
        """Asserts element value not empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Value Not Empty | //div |
        """
        locator = self._strip_locator(element_locator)
        value = self._field_value_js(locator)
        not_empty = value is not None and str(value).strip() != ""
        return self._finish_assert(
            not_empty,
            f"Input value for '{locator}' was empty",
            fail_on_error,
        )

    @keyword("Generic Assert Element Attribute Equals")
    def generic_assert_element_attribute_equals(
        self,
        element_locator,
        attribute_name,
        expected_value,
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts element attribute equals.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Attribute Equals | //div | data-testid | annual |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.get_attribute(locator, attribute_name)
        ok = self._match_text(actual, expected_value, "exact", ignore_case)
        return self._finish_assert(
            ok,
            f"Attribute '{attribute_name}' on '{locator}' was '{actual}', expected '{expected_value}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Text Equals")
    def generic_assert_element_text_equals(
        self,
        element_locator,
        expected_text,
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts element text equals.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_text`` (required): Text expected to be contained in the iframe or element.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Text Equals | //div | Welcome |
        """
        captured = self._capture_text_impl(element_locator, scroll_to_element=False)
        ok = self._match_text(captured, expected_text, "exact", ignore_case)
        return self._finish_assert(
            ok,
            f"Text of '{element_locator}' was '{captured}', expected '{expected_text}'",
            fail_on_error,
        )

    @keyword("Generic Assert Page Has No Horizontal Overflow")
    def generic_assert_page_has_no_horizontal_overflow(self, fail_on_error=True):
        """Asserts page has no horizontal overflow.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Has No Horizontal Overflow |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const doc = document.scrollingElement || document.documentElement; "
            "return {scroll_width: doc.scrollWidth, client_width: doc.clientWidth, "
            "overflow_pixels: Math.max(0, doc.scrollWidth - doc.clientWidth)}; }",
            all_elements=False,
        )
        result = dict(result or {})
        overflow = int(result.get("overflow_pixels", 0))
        return self._finish_assert(
            overflow <= 1,
            f"Page has horizontal overflow of {overflow}px "
            f"(scrollWidth={result.get('scroll_width')}, clientWidth={result.get('client_width')})",
            fail_on_error,
        )

    @keyword("Generic Assert Visible Element Count")
    def generic_assert_visible_element_count(
        self,
        element_locator,
        expected_count,
        fail_on_error=True,
    ):
        """Asserts visible element count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_count`` (required): Expected number of matching elements.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Visible Element Count | //div | 2 |
        """
        actual = self.web.evaluate_javascript(
            self._strip_locator(element_locator),
            "(elements,arg)=>{ if (!Array.isArray(elements)) { elements = [elements]; } "
            "return elements.filter((el) => { if (!el) { return false; } "
            "const s = window.getComputedStyle(el); const r = el.getBoundingClientRect(); "
            "return s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0; }).length; }",
            all_elements=True,
        )
        actual = int(actual or 0)
        return self._finish_assert(
            actual == int(expected_count),
            f"Visible element count for '{element_locator}' was {actual}, expected {expected_count}",
            fail_on_error,
        )

    @keyword("Generic Assert Element Attribute Present")
    def generic_assert_element_attribute_present(
        self,
        element_locator,
        attribute_name,
        fail_on_error=True,
    ):
        """Asserts element attribute present.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Attribute Present | //div | data-testid |
        """
        locator = self._strip_locator(element_locator)
        present = bool(
            self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ return Boolean(elements && elements.hasAttribute && elements.hasAttribute(arg[0])); }",
                arg=[attribute_name],
                all_elements=False,
            )
        )
        return self._finish_assert(
            present,
            f"Element '{locator}' does not have attribute '{attribute_name}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Has Role")
    def generic_assert_element_has_role(self, element_locator, expected_role, fail_on_error=True):
        """Asserts element has role.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_role`` (required): Expected ARIA role.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Has Role | //div | button |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.get_attribute(locator, "role")
        ok = self._match_text(actual, expected_role, "exact", True)
        return self._finish_assert(
            ok,
            f"Element '{locator}' role was '{actual}', expected '{expected_role}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Aria Label")
    def generic_assert_element_aria_label(
        self,
        element_locator,
        expected_label,
        match_mode="exact",
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts element ARIA label.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_label`` (required): Expected label text.
        - ``match_mode`` (default ``'exact'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Aria Label | //div | Email |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.get_attribute(locator, "aria-label")
        ok = self._match_text(actual, expected_label, match_mode, ignore_case)
        return self._finish_assert(
            ok,
            f"Element '{locator}' aria-label was '{actual}', expected '{expected_label}' ({match_mode})",
            fail_on_error,
        )

    @keyword("Generic Assert Element Has No Horizontal Overflow")
    def generic_assert_element_has_no_horizontal_overflow(
        self,
        element_locator,
        fail_on_error=True,
    ):
        """Asserts element has no horizontal overflow.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Has No Horizontal Overflow | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } "
            "return {scroll_width: elements.scrollWidth, client_width: elements.clientWidth, "
            "overflow_pixels: Math.max(0, elements.scrollWidth - elements.clientWidth)}; }",
            all_elements=False,
        )
        if result is None:
            return self._finish_assert(False, f"Element '{locator}' was not found", fail_on_error)
        overflow = int(dict(result).get("overflow_pixels", 0))
        return self._finish_assert(
            overflow <= 1,
            f"Element '{locator}' has horizontal overflow of {overflow}px",
            fail_on_error,
        )

    @keyword("Generic Assert Page Not Contains Text")
    def generic_assert_page_not_contains_text(
        self,
        unexpected_text,
        ignore_case=True,
        fail_on_error=True,
    ):
        """Asserts page not contains text.

        Arguments:
        - ``unexpected_text`` (required): Text that must not appear.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Not Contains Text | Error |
        """
        body_text = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.body ? String(document.body.innerText || document.body.textContent || '') : ''; }",
            all_elements=False,
        )
        ok = not self._match_text(body_text, unexpected_text, "contains", ignore_case)
        return self._finish_assert(
            ok,
            f"Page unexpectedly contains text '{unexpected_text}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Not Aria Hidden")
    def generic_assert_element_not_aria_hidden(self, element_locator, fail_on_error=True):
        """Asserts element not ARIA hidden.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Not Aria Hidden | //div |
        """
        locator = self._strip_locator(element_locator)
        hidden = self.web.get_attribute(locator, "aria-hidden")
        ok = hidden is None or str(hidden).strip().lower() != "true"
        return self._finish_assert(
            ok,
            f"Element '{locator}' has aria-hidden='{hidden}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Tag Name")
    def generic_assert_element_tag_name(self, element_locator, expected_tag, fail_on_error=True):
        """Asserts element tag name.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_tag`` (required): Expected HTML tag name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Tag Name | //div | div |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ return elements ? String(elements.tagName || '').toLowerCase() : ''; }",
            all_elements=False,
        )
        ok = str(actual or "").lower() == str(expected_tag).lower()
        return self._finish_assert(
            ok,
            f"Element '{locator}' tag was '{actual}', expected '{expected_tag}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Interactive")
    def generic_assert_element_interactive(
        self,
        element_locator,
        timeout=None,
        fail_on_error=True,
    ):
        """Asserts the element is visible and enabled within the timeout.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Interactive | //div |
        """
        locator = self._strip_locator(element_locator)
        try:
            self._wait(locator, "visible", timeout, None)
            self._wait(locator, "enabled", timeout, None)
            return True
        except Exception as exc:
            return self._finish_assert(
                False,
                f"Element '{locator}' is not interactive: {exc}",
                fail_on_error,
            )

    @keyword("Generic Assert Element Attribute Starts With")
    def generic_assert_element_attribute_starts_with(
        self,
        element_locator,
        attribute_name,
        expected_prefix,
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts element attribute starts with.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``expected_prefix`` (required): Expected value prefix.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Attribute Starts With | //div | data-testid | btn- |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.get_attribute(locator, attribute_name)
        actual_cmp = "" if actual is None else str(actual)
        expected_cmp = str(expected_prefix)
        if self._bool(ignore_case):
            actual_cmp = actual_cmp.lower()
            expected_cmp = expected_cmp.lower()
        ok = actual_cmp.startswith(expected_cmp)
        return self._finish_assert(
            ok,
            f"Attribute '{attribute_name}' on '{locator}' was '{actual}', expected prefix '{expected_prefix}'",
            fail_on_error,
        )

    @keyword("Generic Assert Visible Element Count At Least")
    def generic_assert_visible_element_count_at_least(
        self,
        element_locator,
        minimum_count,
        fail_on_error=True,
    ):
        """Asserts visible element count at least.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``minimum_count`` (required): Minimum number of focusable elements required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Visible Element Count At Least | //div | 1 |
        """
        actual = self.web.evaluate_javascript(
            self._strip_locator(element_locator),
            "(elements,arg)=>{ if (!Array.isArray(elements)) { elements = [elements]; } "
            "return elements.filter((el) => { if (!el) { return false; } "
            "const s = window.getComputedStyle(el); const r = el.getBoundingClientRect(); "
            "return s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0; }).length; }",
            all_elements=True,
        )
        actual = int(actual or 0)
        return self._finish_assert(
            actual >= int(minimum_count),
            f"Visible element count for '{element_locator}' was {actual}, expected at least {minimum_count}",
            fail_on_error,
        )

    @keyword("Generic Assert Element Attribute Not Empty")
    def generic_assert_element_attribute_not_empty(
        self,
        element_locator,
        attribute_name,
        fail_on_error=True,
    ):
        """Asserts element attribute not empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Attribute Not Empty | //div | data-testid |
        """
        locator = self._strip_locator(element_locator)
        value = self.web.get_attribute(locator, attribute_name)
        return self._finish_assert(
            value is not None and str(value).strip() != "",
            f"Attribute '{attribute_name}' on '{locator}' is empty or missing",
            fail_on_error,
        )


    @keyword("Generic Assert Element Text Matches Regex")
    def generic_assert_element_text_matches_regex(
        self,
        element_locator,
        pattern,
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts element text matches a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``pattern`` (required): Regular expression pattern.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Text Matches Regex | //div | .* |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } "
            "return String(elements.innerText || elements.textContent || '').trim(); }",
            all_elements=False,
        )
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), str(actual or ""), flags) is not None
        return self._finish_assert(
            ok,
            f"Text of '{locator}' was '{actual}', did not match regex '{pattern}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Value Matches Regex")
    def generic_assert_element_value_matches_regex(
        self,
        element_locator,
        pattern,
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts an input/select/textarea value matches a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``pattern`` (required): Regular expression pattern.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Value Matches Regex | //div | .* |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(elements.value !== undefined ? elements.value : ''); }",
            all_elements=False,
        )
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), str(actual or ""), flags) is not None
        return self._finish_assert(
            ok,
            f"Value of '{locator}' was '{actual}', did not match regex '{pattern}'",
            fail_on_error,
        )

    @keyword("Generic Assert Page Text Matches Regex")
    def generic_assert_page_text_matches_regex(self, pattern, ignore_case=False, fail_on_error=True):
        """Asserts the visible page text matches a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression pattern.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Text Matches Regex | .* |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.body ? String(document.body.innerText || document.body.textContent || '') : ''; }",
            all_elements=False,
        )
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), str(actual or ""), flags) is not None
        return self._finish_assert(
            ok,
            f"Page text did not match regex '{pattern}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Attribute Matches Regex")
    def generic_assert_element_attribute_matches_regex(
        self,
        element_locator,
        attribute_name,
        pattern,
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts an element attribute value matches a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``pattern`` (required): Regular expression pattern.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Attribute Matches Regex | //div | data-testid | .* |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.get_attribute(locator, attribute_name)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        actual_text = "" if actual is None else str(actual)
        ok = re.search(str(pattern), actual_text, flags) is not None
        return self._finish_assert(
            ok,
            f"Attribute '{attribute_name}' on '{locator}' was '{actual}', did not match regex '{pattern}'",
            fail_on_error,
        )

    @keyword("Generic Assert Table Row Count At Least")
    def generic_assert_table_row_count_at_least(
        self,
        table_locator,
        minimum_count,
        include_header=False,
        fail_on_error=True,
    ):
        """Asserts a table has at least the given number of body rows.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``minimum_count`` (required): Minimum number of focusable elements required.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Row Count At Least | //table | 1 |
        """
        locator = self._strip_locator(table_locator)
        actual = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const root = elements; if (!root) { return 0; } "
            "let rows = Array.from(root.querySelectorAll('tbody tr')); "
            "if (!rows.length) { rows = Array.from(root.querySelectorAll('tr')); "
            "if (!arg[0] && rows.length && rows[0].querySelector('th')) { rows = rows.slice(1); } } return rows.length; }",
            arg=[self._bool(include_header)],
            all_elements=False,
        )
        actual = int(actual or 0)
        return self._finish_assert(
            actual >= int(minimum_count),
            f"Table '{locator}' has {actual} rows, expected at least {minimum_count}",
            fail_on_error,
        )


    @keyword("Generic Assert Element Value Equals")
    def generic_assert_element_value_equals(
        self,
        element_locator,
        expected_value,
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts an input/select/textarea value equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Value Equals | //div | annual |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
            all_elements=False,
        )
        if actual is None:
            ok = False
            actual_text = None
        else:
            actual_text = str(actual)
            expected = str(expected_value)
            ok = actual_text.lower() == expected.lower() if self._bool(ignore_case) else actual_text == expected
        return self._finish_assert(
            ok,
            f"Value of '{locator}' was '{actual_text}', expected '{expected_value}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Value Contains")
    def generic_assert_element_value_contains(
        self,
        element_locator,
        expected_substring,
        ignore_case=True,
        fail_on_error=True,
    ):
        """Asserts an input/select/textarea value contains the expected substring.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_substring`` (required): Substring expected in the value.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Value Contains | //div | Welcome |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
            all_elements=False,
        )
        if actual is None:
            ok = False
            actual_text = None
        else:
            actual_text = str(actual)
            expected = str(expected_substring)
            ok = expected.lower() in actual_text.lower() if self._bool(ignore_case) else expected in actual_text
        return self._finish_assert(
            ok,
            f"Value of '{locator}' was '{actual_text}', expected to contain '{expected_substring}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Aria Expanded")
    def generic_assert_element_aria_expanded(self, element_locator, expected="true", fail_on_error=True):
        """Asserts an element's aria-expanded state matches expected (true/false).

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected`` (default ``'true'``): Expected boolean checked state.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Aria Expanded | //div |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.get_attribute(locator, "aria-expanded")
        expected_text = str(expected).strip().lower()
        if expected_text in ("yes", "1"):
            expected_text = "true"
        elif expected_text in ("no", "0"):
            expected_text = "false"
        actual_text = None if actual is None else str(actual).strip().lower()
        return self._finish_assert(
            actual_text == expected_text,
            f"aria-expanded on '{locator}' was '{actual}', expected '{expected_text}'",
            fail_on_error,
        )


    @keyword("Generic Assert Element Text Not Matches Regex")
    def generic_assert_element_text_not_matches_regex(
        self,
        element_locator,
        pattern,
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts element text does not match a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``pattern`` (required): Regular expression pattern.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Text Not Matches Regex | //div | .* |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(elements.innerText || elements.textContent || '').trim(); }",
            all_elements=False,
        )
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), str(actual or ""), flags) is None
        return self._finish_assert(
            ok,
            f"Text of '{locator}' was '{actual}', unexpectedly matched regex '{pattern}'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Attribute Not Matches Regex")
    def generic_assert_element_attribute_not_matches_regex(
        self,
        element_locator,
        attribute_name,
        pattern,
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts an element attribute does not match a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``pattern`` (required): Regular expression pattern.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Attribute Not Matches Regex | //div | data-testid | .* |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.get_attribute(locator, attribute_name)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        actual_text = "" if actual is None else str(actual)
        ok = re.search(str(pattern), actual_text, flags) is None
        return self._finish_assert(
            ok,
            f"Attribute '{attribute_name}' on '{locator}' was '{actual}', unexpectedly matched regex '{pattern}'",
            fail_on_error,
        )

    @keyword("Generic Assert Page Text Not Matches Regex")
    def generic_assert_page_text_not_matches_regex(self, pattern, ignore_case=False, fail_on_error=True):
        """Asserts the visible page text does not match a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression pattern.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Text Not Matches Regex | .* |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.body ? String(document.body.innerText || document.body.textContent || '') : ''; }",
            all_elements=False,
        )
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), str(actual or ""), flags) is None
        return self._finish_assert(
            ok,
            f"Page text unexpectedly matched regex '{pattern}'",
            fail_on_error,
        )


    @keyword("Generic Assert Element Readonly")
    def generic_assert_element_readonly(self, element_locator, fail_on_error=True):
        """Asserts an element is read-only (readonly property or aria-readonly=true).

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Readonly | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } return Boolean(elements.readOnly) || elements.getAttribute('readonly') !== null || elements.getAttribute('aria-readonly') === 'true'; }",
            all_elements=False,
        )
        return self._finish_assert(
            self._bool(result),
            f"Element '{locator}' is not read-only",
            fail_on_error,
        )

    @keyword("Generic Assert Element Has No Vertical Overflow")
    def generic_assert_element_has_no_vertical_overflow(self, element_locator, tolerance_px=1, fail_on_error=True):
        """Asserts an element's content does not overflow vertically.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``tolerance_px`` (default ``1``): Optional tolerance px value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Has No Vertical Overflow | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } return elements.scrollHeight <= (elements.clientHeight + Number(arg[0])); }",
            arg=[float(tolerance_px)],
            all_elements=False,
        )
        return self._finish_assert(
            self._bool(result),
            f"Element '{locator}' has vertical overflow beyond {tolerance_px}px tolerance",
            fail_on_error,
        )


    @keyword("Generic Assert Element Editable")
    def generic_assert_element_editable(self, element_locator, fail_on_error=True):
        """Asserts an element is editable (not disabled, read-only or aria-readonly).

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Editable | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } return !elements.disabled && !elements.readOnly && "
            "elements.getAttribute('disabled') === null && elements.getAttribute('readonly') === null && "
            "elements.getAttribute('aria-disabled') !== 'true' && elements.getAttribute('aria-readonly') !== 'true'; }",
            all_elements=False,
        )
        return self._finish_assert(
            self._bool(result),
            f"Element '{locator}' is not editable",
            fail_on_error,
        )

    @keyword("Generic Assert Element Has Placeholder")
    def generic_assert_element_has_placeholder(self, element_locator, fail_on_error=True):
        """Asserts an element has a non-empty placeholder attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Has Placeholder | //div |
        """
        locator = self._strip_locator(element_locator)
        value = self.web.get_attribute(locator, "placeholder")
        ok = value is not None and str(value).strip() != ""
        return self._finish_assert(
            ok,
            f"Element '{locator}' has no placeholder attribute",
            fail_on_error,
        )


    @keyword("Generic Assert Element Not Readonly")
    def generic_assert_element_not_readonly(self, element_locator, fail_on_error=True):
        """Asserts an element is not read-only.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Not Readonly | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } return !elements.readOnly && elements.getAttribute('readonly') === null && elements.getAttribute('aria-readonly') !== 'true'; }",
            all_elements=False,
        )
        return self._finish_assert(
            self._bool(result),
            f"Element '{locator}' is read-only but was expected to be editable",
            fail_on_error,
        )

    @keyword("Generic Assert Element Has Accessible Description")
    def generic_assert_element_has_accessible_description(self, element_locator, fail_on_error=True):
        """Asserts an element has aria-describedby text, aria-description or title.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Has Accessible Description | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const el = elements; if (!el) { return false; } const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "let text = clean(el.getAttribute('aria-description')); "
            "if (!text && el.getAttribute('aria-describedby')) { text = clean(String(el.getAttribute('aria-describedby')).split(/\\s+/).map((id) => { const node = document.getElementById(id); return node ? (node.innerText || node.textContent || '') : ''; }).join(' ')); } "
            "if (!text) { text = clean(el.getAttribute('title')); } return text.length > 0; }",
            all_elements=False,
        )
        return self._finish_assert(
            self._bool(result),
            f"Element '{locator}' has no accessible description",
            fail_on_error,
        )


    @keyword("Generic Assert Element Has Tabindex")
    def generic_assert_element_has_tabindex(self, element_locator, fail_on_error=True):
        """Asserts an element explicitly defines a tabindex attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Has Tabindex | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } return elements.hasAttribute('tabindex'); }",
            all_elements=False,
        )
        return self._finish_assert(
            self._bool(result),
            f"Element '{locator}' has no tabindex attribute",
            fail_on_error,
        )

    @keyword("Generic Assert Element Not Editable")
    def generic_assert_element_not_editable(self, element_locator, fail_on_error=True):
        """Asserts an element is disabled, read-only or otherwise not editable.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Not Editable | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } return Boolean(elements.disabled) || Boolean(elements.readOnly) || "
            "elements.getAttribute('disabled') !== null || elements.getAttribute('readonly') !== null || "
            "elements.getAttribute('aria-disabled') === 'true' || elements.getAttribute('aria-readonly') === 'true'; }",
            all_elements=False,
        )
        return self._finish_assert(
            self._bool(result),
            f"Element '{locator}' is editable but was expected to be non-editable",
            fail_on_error,
        )


    @keyword("Generic Assert Element Text Length At Least")
    def generic_assert_element_text_length_at_least(self, element_locator, minimum_length, fail_on_error=True):
        """Asserts an element's trimmed text length is at least minimum_length.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``minimum_length`` (required): Minimum required text/value length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Text Length At Least | //div | 3 |
        """
        locator = self._strip_locator(element_locator)
        length = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return 0; } return String(elements.innerText || elements.textContent || '').trim().length; }",
            all_elements=False,
        )
        actual = int(length or 0)
        return self._finish_assert(
            actual >= int(minimum_length),
            f"Text length of '{locator}' was {actual}, expected at least {minimum_length}",
            fail_on_error,
        )

    @keyword("Generic Assert Element Text Length At Most")
    def generic_assert_element_text_length_at_most(self, element_locator, maximum_length, fail_on_error=True):
        """Asserts an element's trimmed text length is at most maximum_length.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``maximum_length`` (required): Maximum allowed text/value length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Text Length At Most | //div | 20 |
        """
        locator = self._strip_locator(element_locator)
        length = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return 0; } return String(elements.innerText || elements.textContent || '').trim().length; }",
            all_elements=False,
        )
        actual = int(length or 0)
        return self._finish_assert(
            actual <= int(maximum_length),
            f"Text length of '{locator}' was {actual}, expected at most {maximum_length}",
            fail_on_error,
        )


    @keyword("Generic Assert Element Has Cursor Pointer")
    def generic_assert_element_has_cursor_pointer(self, element_locator, fail_on_error=True):
        """Asserts an element's computed cursor is 'pointer'.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed cursor is ``pointer``.

        Example:
        | ${result}= | Generic Assert Element Has Cursor Pointer | //div |
        """
        locator = self._strip_locator(element_locator)
        cursor = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).cursor || ''); }",
            all_elements=False,
        )
        ok = str(cursor or "").strip().lower() == "pointer"
        return self._finish_assert(
            ok,
            f"Element '{locator}' cursor was '{cursor}', expected 'pointer'",
            fail_on_error,
        )

    @keyword("Generic Assert Element Placeholder Equals")
    def generic_assert_element_placeholder_equals(self, element_locator, expected_placeholder, fail_on_error=True):
        """Asserts an element's placeholder attribute equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_placeholder`` (required): Expected placeholder attribute text.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the placeholder attribute equals the expected value.

        Example:
        | ${result}= | Generic Assert Element Placeholder Equals | //div | Search |
        """
        locator = self._strip_locator(element_locator)
        actual = self.web.get_attribute(locator, "placeholder")
        actual_text = "" if actual is None else str(actual)
        ok = actual_text == str(expected_placeholder)
        return self._finish_assert(
            ok,
            f"Placeholder of '{locator}' was '{actual}', expected '{expected_placeholder}'",
            fail_on_error,
        )


    @keyword("Generic Assert Element Text Overflows")
    def generic_assert_element_text_overflows(self, element_locator, fail_on_error=True):
        """Asserts an element's content overflows its box horizontally or vertically.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when scroll size exceeds client size horizontally or vertically.

        Example:
        | ${result}= | Generic Assert Element Text Overflows | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } return (elements.scrollWidth > elements.clientWidth + 1) || (elements.scrollHeight > elements.clientHeight + 1); }",
            all_elements=False,
        )
        return self._finish_assert(
            self._bool(result),
            f"Element '{locator}' content does not overflow its box",
            fail_on_error,
        )

    @keyword("Generic Assert Element Has Outline")
    def generic_assert_element_has_outline(self, element_locator, fail_on_error=True):
        """Asserts an element has a visible CSS outline.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element has a non-none outline with width greater than zero.

        Example:
        | ${result}= | Generic Assert Element Has Outline | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } const s = window.getComputedStyle(elements); "
            "const width = parseFloat(s.outlineWidth || '0'); return s.outlineStyle !== 'none' && width > 0; }",
            all_elements=False,
        )
        return self._finish_assert(
            self._bool(result),
            f"Element '{locator}' has no visible outline",
            fail_on_error,
        )



    @keyword("Generic Assert Element Has Text Align")
    def generic_assert_element_has_text_align(self, element_locator, expected_align, fail_on_error=True):
        """Asserts an element's computed text-align equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_align`` (required): Expected CSS text-align value (``left``, ``center``, ``right``, ``justify`` or ``start``/``end``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed text-align matches.

        Example:
        | ${result}= | Generic Assert Element Has Text Align | //h1 | center |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).textAlign || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = str(result or "") == str(expected_align).strip().lower()
        return self._finish_assert(ok, f"Element '{locator}' text-align was '{result}', expected '{expected_align}'", fail_on_error)

    @keyword("Generic Assert Element Opacity At Least")
    def generic_assert_element_opacity_at_least(self, element_locator, minimum_opacity, fail_on_error=True):
        """Asserts an element's computed opacity is at least the minimum value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``minimum_opacity`` (required): Minimum opacity between 0.0 and 1.0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed opacity is at least the minimum.

        Example:
        | ${result}= | Generic Assert Element Opacity At Least | //div | 0.5 |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } return parseFloat(window.getComputedStyle(elements).opacity || '1'); }",
            all_elements=False,
        )
        actual = float(result) if result is not None else 0.0
        ok = actual >= float(minimum_opacity)
        return self._finish_assert(ok, f"Element '{locator}' opacity was {actual}, expected at least {minimum_opacity}", fail_on_error)

    @keyword("Generic Assert Element Has Box Shadow")
    def generic_assert_element_has_box_shadow(self, element_locator, fail_on_error=True):
        """Asserts an element has a visible CSS box-shadow.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed box-shadow is not none/empty.

        Example:
        | ${result}= | Generic Assert Element Has Box Shadow | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } const shadow = String(window.getComputedStyle(elements).boxShadow || '').trim().toLowerCase(); "
            "return Boolean(shadow) && shadow !== 'none'; }",
            all_elements=False,
        )
        return self._finish_assert(self._bool(result), f"Element '{locator}' has no visible box-shadow", fail_on_error)



    @keyword("Generic Assert Element Width At Least")
    def generic_assert_element_width_at_least(self, element_locator, minimum_width, fail_on_error=True):
        """Asserts an element's rendered width is at least the minimum number of pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``minimum_width`` (required): Minimum required width in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the rendered width is at least the minimum.

        Example:
        | ${result}= | Generic Assert Element Width At Least | //button | 120 |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return -1; } return elements.getBoundingClientRect().width; }",
            all_elements=False,
        )
        actual = float(result) if result is not None else -1.0
        ok = actual >= float(minimum_width)
        return self._finish_assert(ok, f"Element '{locator}' width was {round(actual, 2)}, expected at least {minimum_width}", fail_on_error)

    @keyword("Generic Assert Element Height At Most")
    def generic_assert_element_height_at_most(self, element_locator, maximum_height, fail_on_error=True):
        """Asserts an element's rendered height is at most the maximum number of pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``maximum_height`` (required): Maximum allowed height in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the rendered height is at most the maximum.

        Example:
        | ${result}= | Generic Assert Element Height At Most | //header | 200 |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return -1; } return elements.getBoundingClientRect().height; }",
            all_elements=False,
        )
        actual = float(result) if result is not None and float(result) >= 0 else None
        ok = actual is not None and actual <= float(maximum_height)
        return self._finish_assert(ok, f"Element '{locator}' height was {actual}, expected at most {maximum_height}", fail_on_error)

    @keyword("Generic Assert Element Has Text Transform")
    def generic_assert_element_has_text_transform(self, element_locator, expected_transform, fail_on_error=True):
        """Asserts an element's computed text-transform equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_transform`` (required): Expected CSS text-transform value (``none``, ``uppercase``, ``lowercase`` or ``capitalize``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed text-transform matches.

        Example:
        | ${result}= | Generic Assert Element Has Text Transform | //button | uppercase |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).textTransform || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = str(result or "") == str(expected_transform).strip().lower()
        return self._finish_assert(ok, f"Element '{locator}' text-transform was '{result}', expected '{expected_transform}'", fail_on_error)



    @keyword("Generic Assert Element Has Display")
    def generic_assert_element_has_display(self, element_locator, expected_display, fail_on_error=True):
        """Asserts an element's computed `display` value equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_display`` (required): Expected CSS display value (for example ``block``, ``flex`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed display matches.

        Example:
        | ${result}= | Generic Assert Element Has Display | //header | flex |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).display || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = str(result or "") == str(expected_display).strip().lower()
        return self._finish_assert(ok, f"Element '{locator}' display was '{result}', expected '{expected_display}'", fail_on_error)

    @keyword("Generic Assert Element Has Position")
    def generic_assert_element_has_position(self, element_locator, expected_position, fail_on_error=True):
        """Asserts an element's computed CSS position equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_position`` (required): Expected CSS position value (``static``, ``relative``, ``absolute``, ``fixed`` or ``sticky``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed position matches.

        Example:
        | ${result}= | Generic Assert Element Has Position | //header | sticky |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).position || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = str(result or "") == str(expected_position).strip().lower()
        return self._finish_assert(ok, f"Element '{locator}' position was '{result}', expected '{expected_position}'", fail_on_error)



    @keyword("Generic Assert Element Has Flex Direction")
    def generic_assert_element_has_flex_direction(self, element_locator, expected_direction, fail_on_error=True):
        """Asserts an element's computed flex-direction equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_direction`` (required): Expected CSS flex-direction value (``row``, ``row-reverse``, ``column`` or ``column-reverse``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed flex-direction matches.

        Example:
        | ${result}= | Generic Assert Element Has Flex Direction | //div | column |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).flexDirection || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = str(result or "") == str(expected_direction).strip().lower()
        return self._finish_assert(ok, f"Element '{locator}' flex-direction was '{result}', expected '{expected_direction}'", fail_on_error)

    @keyword("Generic Assert Element Has Justify Content")
    def generic_assert_element_has_justify_content(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed justify-content equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS justify-content value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed justify-content matches.

        Example:
        | ${result}= | Generic Assert Element Has Justify Content | //div | center |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).justifyContent || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = str(result or "") == str(expected_value).strip().lower()
        return self._finish_assert(ok, f"Element '{locator}' justify-content was '{result}', expected '{expected_value}'", fail_on_error)



    @keyword("Generic Assert Element Has Align Items")
    def generic_assert_element_has_align_items(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed align-items equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS align-items value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed align-items matches.

        Example:
        | ${result}= | Generic Assert Element Has Align Items | //div | center |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).alignItems || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = str(result or "") == str(expected_value).strip().lower()
        return self._finish_assert(ok, f"Element '{locator}' align-items was '{result}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Flex Wrap")
    def generic_assert_element_has_flex_wrap(self, element_locator, expected_wrap, fail_on_error=True):
        """Asserts an element's computed flex-wrap equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_wrap`` (required): Expected CSS flex-wrap value (``nowrap``, ``wrap`` or ``wrap-reverse``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed flex-wrap matches.

        Example:
        | ${result}= | Generic Assert Element Has Flex Wrap | //div | wrap |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).flexWrap || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = str(result or "") == str(expected_wrap).strip().lower()
        return self._finish_assert(ok, f"Element '{locator}' flex-wrap was '{result}', expected '{expected_wrap}'", fail_on_error)



    @keyword("Generic Assert Element Has Row Gap")
    def generic_assert_element_has_row_gap(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed row-gap equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS row-gap value (for example ``12px`` or ``normal``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed row-gap matches.

        Example:
        | ${result}= | Generic Assert Element Has Row Gap | //div | 12px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const s = window.getComputedStyle(elements); return String(s.rowGap || s.gap || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = str(result or "") == str(expected_value).strip().lower()
        return self._finish_assert(ok, f"Element '{locator}' row-gap was '{result}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Column Gap")
    def generic_assert_element_has_column_gap(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed column-gap equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS column-gap value (for example ``12px`` or ``normal``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed column-gap matches.

        Example:
        | ${result}= | Generic Assert Element Has Column Gap | //div | 12px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const s = window.getComputedStyle(elements); return String(s.columnGap || s.gap || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = str(result or "") == str(expected_value).strip().lower()
        return self._finish_assert(ok, f"Element '{locator}' column-gap was '{result}', expected '{expected_value}'", fail_on_error)



    @keyword("Generic Assert Element Has Border Radius")
    def generic_assert_element_has_border_radius(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed border-radius equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS border-radius value (for example ``8px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-radius matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Radius | //button | 4px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).borderRadius || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = str(result or "").strip() == str(expected_value).strip().lower()
        return self._finish_assert(ok, f"Element '{locator}' border-radius was '{result}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Transform")
    def generic_assert_element_has_transform(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed transform equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS transform value (for example ``none`` or a matrix).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed transform matches.

        Example:
        | ${result}= | Generic Assert Element Has Transform | //div | none |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).transform || '').toLowerCase(); }",
            all_elements=False,
        )
        ok = " ".join(str(result or "").split()) == " ".join(str(expected_value).strip().lower().split())
        return self._finish_assert(ok, f"Element '{locator}' transform was '{result}', expected '{expected_value}'", fail_on_error)



    @keyword("Generic Assert Element Has Padding")
    def generic_assert_element_has_padding(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS padding shorthand equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS padding value (for example ``8px`` or ``8px 16px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed padding matches.

        Example:
        | ${result}= | Generic Assert Element Has Padding | //div | 8px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).padding || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' padding was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Margin")
    def generic_assert_element_has_margin(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS margin shorthand equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS margin value (for example ``0px`` or ``8px 16px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed margin matches.

        Example:
        | ${result}= | Generic Assert Element Has Margin | //div | 0px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).margin || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' margin was '{actual}', expected '{expected_value}'", fail_on_error)



    @keyword("Generic Assert Element Has Border Width")
    def generic_assert_element_has_border_width(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS border-width shorthand equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS border-width value (for example ``1px`` or ``1px 1px 1px 1px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-width matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Width | //button | 1px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).borderWidth || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-width was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Font Weight")
    def generic_assert_element_has_font_weight(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS font-weight equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS font-weight value (for example ``400`` or ``700``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed font-weight matches.

        Example:
        | ${result}= | Generic Assert Element Has Font Weight | //h1 | 700 |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).fontWeight || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' font-weight was '{actual}', expected '{expected_value}'", fail_on_error)



    @keyword("Generic Assert Element Has Padding Left")
    def generic_assert_element_has_padding_left(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS padding-left equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS padding-left value (for example ``16px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed padding-left matches.

        Example:
        | ${result}= | Generic Assert Element Has Padding Left | //div | 16px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).paddingLeft || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' padding-left was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Padding Top")
    def generic_assert_element_has_padding_top(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS padding-top equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS padding-top value (for example ``8px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed padding-top matches.

        Example:
        | ${result}= | Generic Assert Element Has Padding Top | //div | 8px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).paddingTop || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' padding-top was '{actual}', expected '{expected_value}'", fail_on_error)



    @keyword("Generic Assert Element Has Padding Right")
    def generic_assert_element_has_padding_right(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS padding-right equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS padding-right value (for example ``16px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed padding-right matches.

        Example:
        | ${result}= | Generic Assert Element Has Padding Right | //div | 16px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).paddingRight || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' padding-right was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Padding Bottom")
    def generic_assert_element_has_padding_bottom(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS padding-bottom equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS padding-bottom value (for example ``8px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed padding-bottom matches.

        Example:
        | ${result}= | Generic Assert Element Has Padding Bottom | //div | 8px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).paddingBottom || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' padding-bottom was '{actual}', expected '{expected_value}'", fail_on_error)



    @keyword("Generic Assert Element Has Margin Left")
    def generic_assert_element_has_margin_left(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS margin-left equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS margin-left value (for example ``8px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed margin-left matches.

        Example:
        | ${result}= | Generic Assert Element Has Margin Left | //div | 8px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).marginLeft || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' margin-left was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Margin Top")
    def generic_assert_element_has_margin_top(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS margin-top equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS margin-top value (for example ``8px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed margin-top matches.

        Example:
        | ${result}= | Generic Assert Element Has Margin Top | //div | 8px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).marginTop || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' margin-top was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Margin Bottom")
    def generic_assert_element_has_margin_bottom(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS margin-bottom equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS margin-bottom value (for example ``8px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed margin-bottom matches.

        Example:
        | ${result}= | Generic Assert Element Has Margin Bottom | //div | 8px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).marginBottom || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' margin-bottom was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Margin Right")
    def generic_assert_element_has_margin_right(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS margin-right equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS margin-right value (for example ``8px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed margin-right matches.

        Example:
        | ${result}= | Generic Assert Element Has Margin Right | //div | 8px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).marginRight || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' margin-right was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Min Height")
    def generic_assert_element_has_min_height(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS min-height equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS min-height value (for example ``120px`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed min-height matches.

        Example:
        | ${result}= | Generic Assert Element Has Min Height | //div | 120px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).minHeight || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' min-height was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Max Width")
    def generic_assert_element_has_max_width(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS max-width equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS max-width value (for example ``600px`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed max-width matches.

        Example:
        | ${result}= | Generic Assert Element Has Max Width | //div | 600px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).maxWidth || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' max-width was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Padding Inline Start")
    def generic_assert_element_has_padding_inline_start(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS padding-inline-start equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS padding-inline-start value (for example ``16px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed padding-inline-start matches.

        Example:
        | ${result}= | Generic Assert Element Has Padding Inline Start | //div | 16px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.paddingInlineStart || style.paddingLeft || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' padding-inline-start was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Margin Inline End")
    def generic_assert_element_has_margin_inline_end(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS margin-inline-end equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS margin-inline-end value (for example ``8px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed margin-inline-end matches.

        Example:
        | ${result}= | Generic Assert Element Has Margin Inline End | //div | 8px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.marginInlineEnd || style.marginRight || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' margin-inline-end was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Padding Inline End")
    def generic_assert_element_has_padding_inline_end(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS padding-inline-end equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS padding-inline-end value (for example ``16px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed padding-inline-end matches.

        Example:
        | ${result}= | Generic Assert Element Has Padding Inline End | //div | 16px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.paddingInlineEnd || style.paddingRight || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' padding-inline-end was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Margin Inline Start")
    def generic_assert_element_has_margin_inline_start(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS margin-inline-start equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS margin-inline-start value (for example ``8px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed margin-inline-start matches.

        Example:
        | ${result}= | Generic Assert Element Has Margin Inline Start | //div | 8px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.marginInlineStart || style.marginLeft || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' margin-inline-start was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Top Width")
    def generic_assert_element_has_border_top_width(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS border-top-width equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS border-top-width value (for example ``1px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-top-width matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Top Width | //div | 1px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderTopWidth || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-top-width was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Left Width")
    def generic_assert_element_has_border_left_width(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS border-left-width equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS border-left-width value (for example ``2px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-left-width matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Left Width | //div | 2px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderLeftWidth || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-left-width was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Bottom Width")
    def generic_assert_element_has_border_bottom_width(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS border-bottom-width equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS border-bottom-width value (for example ``1px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-bottom-width matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Bottom Width | //div | 1px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBottomWidth || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-bottom-width was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Right Width")
    def generic_assert_element_has_border_right_width(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS border-right-width equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS border-right-width value (for example ``2px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-right-width matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Right Width | //div | 2px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderRightWidth || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-right-width was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Top Color")
    def generic_assert_element_has_border_top_color(self, element_locator, expected_color, fail_on_error=True):
        """Asserts an element's computed CSS border-top-color equals the expected color.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_color`` (required): Expected CSS color value (for example ``rgb(0, 0, 0)``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-top-color matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Top Color | //div | rgb(0, 0, 0) |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderTopColor || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_color).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-top-color was '{actual}', expected '{expected_color}'", fail_on_error)

    @keyword("Generic Assert Element Has Background Color")
    def generic_assert_element_has_background_color(self, element_locator, expected_color, fail_on_error=True):
        """Asserts an element's computed CSS background-color equals the expected color.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_color`` (required): Expected CSS color value (for example ``rgb(255, 255, 255)``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed background-color matches.

        Example:
        | ${result}= | Generic Assert Element Has Background Color | //div | rgb(255, 255, 255) |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.backgroundColor || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_color).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' background-color was '{actual}', expected '{expected_color}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Bottom Color")
    def generic_assert_element_has_border_bottom_color(self, element_locator, expected_color, fail_on_error=True):
        """Asserts an element's computed CSS border-bottom-color equals the expected color.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_color`` (required): Expected CSS color value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-bottom-color matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Bottom Color | //div | rgb(0, 0, 0) |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBottomColor || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_color).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-bottom-color was '{actual}', expected '{expected_color}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Left Color")
    def generic_assert_element_has_border_left_color(self, element_locator, expected_color, fail_on_error=True):
        """Asserts an element's computed CSS border-left-color equals the expected color.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_color`` (required): Expected CSS color value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-left-color matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Left Color | //div | rgb(0, 0, 0) |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderLeftColor || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_color).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-left-color was '{actual}', expected '{expected_color}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Right Color")
    def generic_assert_element_has_border_right_color(self, element_locator, expected_color, fail_on_error=True):
        """Asserts an element's computed CSS border-right-color equals the expected color.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_color`` (required): Expected CSS color value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-right-color matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Right Color | //div | rgb(0, 0, 0) |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderRightColor || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_color).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-right-color was '{actual}', expected '{expected_color}'", fail_on_error)

    @keyword("Generic Assert Element Has Outline Color")
    def generic_assert_element_has_outline_color(self, element_locator, expected_color, fail_on_error=True):
        """Asserts an element's computed CSS outline-color equals the expected color.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_color`` (required): Expected CSS color value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed outline-color matches.

        Example:
        | ${result}= | Generic Assert Element Has Outline Color | //div | rgb(0, 0, 0) |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.outlineColor || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_color).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' outline-color was '{actual}', expected '{expected_color}'", fail_on_error)

    @keyword("Generic Assert Element Has Outline Style")
    def generic_assert_element_has_outline_style(self, element_locator, expected_style, fail_on_error=True):
        """Asserts an element's computed CSS outline-style equals the expected style.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_style`` (required): Expected outline-style value (for example ``solid`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed outline-style matches.

        Example:
        | ${result}= | Generic Assert Element Has Outline Style | //div | solid |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.outlineStyle || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_style).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' outline-style was '{actual}', expected '{expected_style}'", fail_on_error)

    @keyword("Generic Assert Element Has Outline Width")
    def generic_assert_element_has_outline_width(self, element_locator, expected_width, fail_on_error=True):
        """Asserts an element's computed CSS outline-width equals the expected width.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_width`` (required): Expected outline-width value (for example ``2px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed outline-width matches.

        Example:
        | ${result}= | Generic Assert Element Has Outline Width | //div | 2px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.outlineWidth || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_width).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' outline-width was '{actual}', expected '{expected_width}'", fail_on_error)

    @keyword("Generic Assert Element Has Outline Offset")
    def generic_assert_element_has_outline_offset(self, element_locator, expected_offset, fail_on_error=True):
        """Asserts an element's computed CSS outline-offset equals the expected offset.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_offset`` (required): Expected outline-offset value (for example ``2px`` or ``0px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed outline-offset matches.

        Example:
        | ${result}= | Generic Assert Element Has Outline Offset | //div | 2px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.outlineOffset || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_offset).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' outline-offset was '{actual}', expected '{expected_offset}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Bottom Style")
    def generic_assert_element_has_border_bottom_style(self, element_locator, expected_style, fail_on_error=True):
        """Asserts an element's computed CSS border-bottom-style equals the expected style.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_style`` (required): Expected border-bottom-style value (for example ``solid`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-bottom-style matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Bottom Style | //div | solid |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBottomStyle || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_style).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-bottom-style was '{actual}', expected '{expected_style}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Top Style")
    def generic_assert_element_has_border_top_style(self, element_locator, expected_style, fail_on_error=True):
        """Asserts an element's computed CSS border-top-style equals the expected style.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_style`` (required): Expected border-top-style value (for example ``solid`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-top-style matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Top Style | //div | solid |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderTopStyle || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_style).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-top-style was '{actual}', expected '{expected_style}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Left Style")
    def generic_assert_element_has_border_left_style(self, element_locator, expected_style, fail_on_error=True):
        """Asserts an element's computed CSS border-left-style equals the expected style.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_style`` (required): Expected border-left-style value (for example ``solid`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-left-style matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Left Style | //div | solid |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderLeftStyle || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_style).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-left-style was '{actual}', expected '{expected_style}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Right Style")
    def generic_assert_element_has_border_right_style(self, element_locator, expected_style, fail_on_error=True):
        """Asserts an element's computed CSS border-right-style equals the expected style.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_style`` (required): Expected border-right-style value (for example ``solid`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-right-style matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Right Style | //div | solid |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderRightStyle || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_style).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-right-style was '{actual}', expected '{expected_style}'", fail_on_error)

    @keyword("Generic Assert Element Has Box Sizing")
    def generic_assert_element_has_box_sizing(self, element_locator, expected_sizing, fail_on_error=True):
        """Asserts an element's computed CSS box-sizing equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_sizing`` (required): Expected box-sizing value (for example ``border-box`` or ``content-box``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed box-sizing matches.

        Example:
        | ${result}= | Generic Assert Element Has Box Sizing | //div | border-box |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.boxSizing || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_sizing).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' box-sizing was '{actual}', expected '{expected_sizing}'", fail_on_error)

    @keyword("Generic Assert Element Has Padding Block Start")
    def generic_assert_element_has_padding_block_start(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS padding-block-start equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected padding-block-start value (for example ``8px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed padding-block-start matches.

        Example:
        | ${result}= | Generic Assert Element Has Padding Block Start | //div | 8px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.paddingBlockStart || style.paddingTop || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' padding-block-start was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Padding Block End")
    def generic_assert_element_has_padding_block_end(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS padding-block-end equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected padding-block-end value (for example ``8px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed padding-block-end matches.

        Example:
        | ${result}= | Generic Assert Element Has Padding Block End | //div | 8px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.paddingBlockEnd || style.paddingBottom || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' padding-block-end was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Margin Block Start")
    def generic_assert_element_has_margin_block_start(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS margin-block-start equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected margin-block-start value (for example ``16px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed margin-block-start matches.

        Example:
        | ${result}= | Generic Assert Element Has Margin Block Start | //div | 16px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.marginBlockStart || style.marginTop || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' margin-block-start was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Margin Block End")
    def generic_assert_element_has_margin_block_end(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS margin-block-end equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected margin-block-end value (for example ``16px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed margin-block-end matches.

        Example:
        | ${result}= | Generic Assert Element Has Margin Block End | //div | 16px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.marginBlockEnd || style.marginBottom || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' margin-block-end was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Inline Start Style")
    def generic_assert_element_has_border_inline_start_style(self, element_locator, expected_style, fail_on_error=True):
        """Asserts an element's computed CSS border-inline-start-style equals the expected style.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_style`` (required): Expected border-inline-start-style value (for example ``solid`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-inline-start-style matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Inline Start Style | //div | solid |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineStartStyle || style.borderLeftStyle || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_style).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-inline-start-style was '{actual}', expected '{expected_style}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Inline End Style")
    def generic_assert_element_has_border_inline_end_style(self, element_locator, expected_style, fail_on_error=True):
        """Asserts an element's computed CSS border-inline-end-style equals the expected style.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_style`` (required): Expected border-inline-end-style value (for example ``solid`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-inline-end-style matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Inline End Style | //div | solid |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineEndStyle || style.borderRightStyle || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_style).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-inline-end-style was '{actual}', expected '{expected_style}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Inline Start Width")
    def generic_assert_element_has_border_inline_start_width(self, element_locator, expected_width, fail_on_error=True):
        """Asserts an element's computed CSS border-inline-start-width equals the expected width.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_width`` (required): Expected border-inline-start-width value (for example ``1px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-inline-start-width matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Inline Start Width | //div | 1px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineStartWidth || style.borderLeftWidth || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_width).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-inline-start-width was '{actual}', expected '{expected_width}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Inline End Width")
    def generic_assert_element_has_border_inline_end_width(self, element_locator, expected_width, fail_on_error=True):
        """Asserts an element's computed CSS border-inline-end-width equals the expected width.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_width`` (required): Expected border-inline-end-width value (for example ``1px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-inline-end-width matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Inline End Width | //div | 1px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineEndWidth || style.borderRightWidth || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_width).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-inline-end-width was '{actual}', expected '{expected_width}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Inline Start Color")
    def generic_assert_element_has_border_inline_start_color(self, element_locator, expected_color, fail_on_error=True):
        """Asserts an element's computed CSS border-inline-start-color equals the expected color.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_color`` (required): Expected border-inline-start-color value (for example ``rgb(0, 0, 0)``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-inline-start-color matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Inline Start Color | //div | rgb(0, 0, 0) |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineStartColor || style.borderLeftColor || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_color).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-inline-start-color was '{actual}', expected '{expected_color}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Inline End Color")
    def generic_assert_element_has_border_inline_end_color(self, element_locator, expected_color, fail_on_error=True):
        """Asserts an element's computed CSS border-inline-end-color equals the expected color.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_color`` (required): Expected border-inline-end-color value (for example ``rgb(0, 0, 0)``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-inline-end-color matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Inline End Color | //div | rgb(0, 0, 0) |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineEndColor || style.borderRightColor || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_color).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-inline-end-color was '{actual}', expected '{expected_color}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Block Start Width")
    def generic_assert_element_has_border_block_start_width(self, element_locator, expected_width, fail_on_error=True):
        """Asserts an element's computed CSS border-block-start-width equals the expected width.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_width`` (required): Expected border-block-start-width value (for example ``1px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-block-start-width matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Block Start Width | //div | 1px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBlockStartWidth || style.borderTopWidth || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_width).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-block-start-width was '{actual}', expected '{expected_width}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Block End Width")
    def generic_assert_element_has_border_block_end_width(self, element_locator, expected_width, fail_on_error=True):
        """Asserts an element's computed CSS border-block-end-width equals the expected width.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_width`` (required): Expected border-block-end-width value (for example ``1px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-block-end-width matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Block End Width | //div | 1px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBlockEndWidth || style.borderBottomWidth || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_width).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-block-end-width was '{actual}', expected '{expected_width}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Block Start Color")
    def generic_assert_element_has_border_block_start_color(self, element_locator, expected_color, fail_on_error=True):
        """Asserts an element's computed CSS border-block-start-color equals the expected color.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_color`` (required): Expected border-block-start-color value (for example ``rgb(0, 0, 0)``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-block-start-color matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Block Start Color | //div | rgb(0, 0, 0) |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBlockStartColor || style.borderTopColor || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_color).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-block-start-color was '{actual}', expected '{expected_color}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Block End Color")
    def generic_assert_element_has_border_block_end_color(self, element_locator, expected_color, fail_on_error=True):
        """Asserts an element's computed CSS border-block-end-color equals the expected color.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_color`` (required): Expected border-block-end-color value (for example ``rgb(0, 0, 0)``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-block-end-color matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Block End Color | //div | rgb(0, 0, 0) |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBlockEndColor || style.borderBottomColor || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_color).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-block-end-color was '{actual}', expected '{expected_color}'", fail_on_error)

    @keyword("Generic Assert Element Has Font Style")
    def generic_assert_element_has_font_style(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS font-style equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected font-style value (for example ``normal`` or ``italic``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed font-style matches.

        Example:
        | ${result}= | Generic Assert Element Has Font Style | //p | italic |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).fontStyle || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' font-style was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has White Space")
    def generic_assert_element_has_white_space(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS white-space property equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected white-space value (for example ``normal`` or ``nowrap``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed white-space matches.

        Example:
        | ${result}= | Generic Assert Element Has White Space | //div | nowrap |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).whiteSpace || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' white-space was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Text Indent")
    def generic_assert_element_has_text_indent(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS text-indent equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected text-indent value (for example ``16px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed text-indent matches.

        Example:
        | ${result}= | Generic Assert Element Has Text Indent | //p | 16px |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).textIndent || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' text-indent was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Word Break")
    def generic_assert_element_has_word_break(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS word-break property equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected word-break value (for example ``break-word``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed word-break matches.

        Example:
        | ${result}= | Generic Assert Element Has Word Break | //div | break-word |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).wordBreak || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' word-break was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Overflow X")
    def generic_assert_element_has_overflow_x(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS overflow-x equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected overflow-x value (for example ``hidden`` or ``auto``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed overflow-x matches.

        Example:
        | ${result}= | Generic Assert Element Has Overflow X | //div | hidden |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).overflowX || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' overflow-x was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Overflow Y")
    def generic_assert_element_has_overflow_y(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS overflow-y equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected overflow-y value (for example ``hidden`` or ``auto``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed overflow-y matches.

        Example:
        | ${result}= | Generic Assert Element Has Overflow Y | //div | auto |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).overflowY || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' overflow-y was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Float")
    def generic_assert_element_has_float(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS float property equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected float value (for example ``none`` or ``left``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed float matches.

        Example:
        | ${result}= | Generic Assert Element Has Float | //div | left |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.float || style.cssFloat || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' float was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Clear")
    def generic_assert_element_has_clear(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS clear property equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected clear value (for example ``none`` or ``both``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed clear value matches.

        Example:
        | ${result}= | Generic Assert Element Has Clear | //div | both |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).clear || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' clear was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Background Image")
    def generic_assert_element_has_background_image(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS background-image equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected background-image value (for example ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed background-image matches.

        Example:
        | ${result}= | Generic Assert Element Has Background Image | //div | none |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).backgroundImage || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' background-image was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Text Decoration")
    def generic_assert_element_has_text_decoration(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS text-decoration equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected text-decoration value (for example ``none`` or ``underline``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed text-decoration matches.

        Example:
        | ${result}= | Generic Assert Element Has Text Decoration | //a | underline |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.textDecorationLine || style.textDecoration || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = str(result or "").strip()
        expected = str(expected_value).strip().lower()
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' text-decoration was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Style")
    def generic_assert_element_has_border_style(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS border-style shorthand equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS border-style value (for example ``solid`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-style matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Style | //button | solid |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).borderStyle || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-style was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Border Color")
    def generic_assert_element_has_border_color(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS border-color shorthand equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS border-color value (for example ``rgb(0, 0, 0)``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed border-color matches.

        Example:
        | ${result}= | Generic Assert Element Has Border Color | //button | rgb(0, 0, 0) |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).borderColor || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' border-color was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Background Size")
    def generic_assert_element_has_background_size(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS background-size equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS background-size value (for example ``cover`` or ``auto``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed background-size matches.

        Example:
        | ${result}= | Generic Assert Element Has Background Size | //div | cover |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).backgroundSize || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' background-size was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has User Select")
    def generic_assert_element_has_user_select(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS user-select value equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected user-select value (for example ``none`` or ``auto``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed user-select matches.

        Example:
        | ${result}= | Generic Assert Element Has User Select | //div | none |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.userSelect || style.webkitUserSelect || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' user-select was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Object Fit")
    def generic_assert_element_has_object_fit(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS object-fit equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS object-fit value (for example ``cover`` or ``contain``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed object-fit matches.

        Example:
        | ${result}= | Generic Assert Element Has Object Fit | //img | cover |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).objectFit || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' object-fit was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Filter")
    def generic_assert_element_has_filter(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS filter equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS filter value (for example ``none`` or ``blur(2px)``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed filter matches.

        Example:
        | ${result}= | Generic Assert Element Has Filter | //div | none |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).filter || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' filter was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Mix Blend Mode")
    def generic_assert_element_has_mix_blend_mode(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS mix-blend-mode equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS mix-blend-mode value (for example ``normal`` or ``multiply``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed mix-blend-mode matches.

        Example:
        | ${result}= | Generic Assert Element Has Mix Blend Mode | //div | normal |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).mixBlendMode || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' mix-blend-mode was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has List Style Type")
    def generic_assert_element_has_list_style_type(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS list-style-type equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected CSS list-style-type value (for example ``disc`` or ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed list-style-type matches.

        Example:
        | ${result}= | Generic Assert Element Has List Style Type | //ul | disc |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).listStyleType || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' list-style-type was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Background Repeat")
    def generic_assert_element_has_background_repeat(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS background-repeat equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected ``background-repeat`` value (for example ``no-repeat``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed background-repeat matches.

        Example:
        | ${result}= | Generic Assert Element Has Background Repeat | //div | no-repeat |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).backgroundRepeat || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' background-repeat was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Word Spacing")
    def generic_assert_element_has_word_spacing(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS word-spacing equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected ``word-spacing`` value (for example ``normal`` or ``2px``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed word-spacing matches.

        Example:
        | ${result}= | Generic Assert Element Has Word Spacing | //p | normal |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).wordSpacing || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' word-spacing was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Background Position")
    def generic_assert_element_has_background_position(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS background-position equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected ``background-position`` value (for example ``50% 50%``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed background-position matches.

        Example:
        | ${result}= | Generic Assert Element Has Background Position | //div | 50% 50% |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).backgroundPosition || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' background-position was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Element Has Text Shadow")
    def generic_assert_element_has_text_shadow(self, element_locator, expected_value, fail_on_error=True):
        """Asserts an element's computed CSS text-shadow equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected ``text-shadow`` value (for example ``none``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the computed text-shadow matches.

        Example:
        | ${result}= | Generic Assert Element Has Text Shadow | //h1 | none |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).textShadow || '').toLowerCase(); }",
            all_elements=False,
        )
        actual = " ".join(str(result or "").split())
        expected = " ".join(str(expected_value).strip().lower().split())
        ok = actual == expected
        return self._finish_assert(ok, f"Element '{locator}' text-shadow was '{actual}', expected '{expected_value}'", fail_on_error)

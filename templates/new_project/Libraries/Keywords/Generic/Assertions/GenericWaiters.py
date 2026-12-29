import re

from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericWaiters(GenericSupport):
    """Useful generic wait keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    def _wait_for_state(self, element_locator, state, timeout):
        locator = self._strip_locator(element_locator)
        self.web.wait_for_state(
            locator,
            state,
            self._timeout(timeout),
            self._message(
                "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                f"Element did not become {state}",
            ),
        )
        return True

    @keyword("Generic Wait For Element Visible")
    def generic_wait_for_element_visible(self, element_locator, timeout=None):
        """Waits for element visible.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Visible | //div |
        """
        return self._wait_for_state(element_locator, "visible", timeout)

    @keyword("Generic Wait For Element Hidden")
    def generic_wait_for_element_hidden(self, element_locator, timeout=None):
        """Waits for element hidden.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Hidden | //div |
        """
        return self._wait_for_state(element_locator, "hidden", timeout)

    @keyword("Generic Wait For Element Detached")
    def generic_wait_for_element_detached(self, element_locator, timeout=None):
        """Waits for element detached.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Detached | //div |
        """
        return self._wait_for_state(element_locator, "detached", timeout)

    @keyword("Generic Wait For Element Enabled")
    def generic_wait_for_element_enabled(self, element_locator, timeout=None):
        """Waits for element enabled.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Enabled | //div |
        """
        return self._wait_for_state(element_locator, "enabled", timeout)

    @keyword("Generic Wait For Element Disabled")
    def generic_wait_for_element_disabled(self, element_locator, timeout=None):
        """Waits for element disabled.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Disabled | //div |
        """
        return self._wait_for_state(element_locator, "disabled", timeout)

    @keyword("Generic Wait For Text")
    def generic_wait_for_text(
        self,
        element_locator,
        expected_text,
        match_mode="contains",
        ignore_case=False,
        timeout=None,
    ):
        """Waits for text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_text`` (required): Text expected to be contained in the iframe or element.
        - ``match_mode`` (default ``'contains'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Text | //div | Welcome |
        """
        locator = self._strip_locator(element_locator)
        script = (
            "(elements,arg)=>{ if (!elements) { return ''; } "
            "return String(elements.innerText || elements.textContent || elements.value || ''); }"
        )

        def predicate():
            actual = self.web.evaluate_javascript(
                locator, script, all_elements=False
            )
            return actual if self._match_text(actual, expected_text, match_mode, ignore_case) else False

        return self._wait_until(
            predicate,
            timeout,
            f"Text '{expected_text}' did not appear in '{locator}' ({match_mode})",
        )

    @keyword("Generic Wait For Attribute Value")
    def generic_wait_for_attribute_value(
        self,
        element_locator,
        attribute_name,
        expected_value,
        match_mode="exact",
        ignore_case=False,
        timeout=None,
    ):
        """Waits for attribute value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``match_mode`` (default ``'exact'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Attribute Value | //div | data-testid | annual |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.get_attribute(locator, attribute_name)
            return actual if self._match_text(actual, expected_value, match_mode, ignore_case) else False

        return self._wait_until(
            predicate,
            timeout,
            f"Attribute '{attribute_name}' on '{locator}' did not become '{expected_value}'",
        )

    @keyword("Generic Wait For URL")
    def generic_wait_for_url(
        self,
        expected_url,
        match_mode="contains",
        ignore_case=False,
        timeout=None,
    ):
        """Waits for URL.

        Arguments:
        - ``expected_url`` (required): Expected URL value.
        - ``match_mode`` (default ``'contains'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For URL | https://example.com/home |
        """
        def predicate():
            actual = self.web.get_location()
            return actual if self._match_text(actual, expected_url, match_mode, ignore_case) else False

        return self._wait_until(
            predicate,
            timeout,
            f"URL did not match '{expected_url}' ({match_mode})",
        )

    @keyword("Generic Wait For Title")
    def generic_wait_for_title(
        self,
        expected_title,
        match_mode="exact",
        ignore_case=False,
        timeout=None,
    ):
        """Waits for title.

        Arguments:
        - ``expected_title`` (required): Expected page or element title.
        - ``match_mode`` (default ``'exact'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Title | Home |
        """
        def predicate():
            actual = self.web.get_title()
            return actual if self._match_text(actual, expected_title, match_mode, ignore_case) else False

        return self._wait_until(
            predicate,
            timeout,
            f"Page title did not match '{expected_title}' ({match_mode})",
        )

    @keyword("Generic Wait For Element Count")
    def generic_wait_for_element_count(
        self,
        element_locator,
        expected_count,
        operator="==",
        timeout=None,
    ):
        """Waits for element count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_count`` (required): Expected number of matching elements.
        - ``operator`` (default ``'=='``): Optional operator value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Count | //div | 2 |
        """
        locator = self._strip_locator(element_locator)
        expected = int(expected_count)

        def predicate():
            actual = int(self.web.get_element_count(locator))
            return actual if self._compare_values(actual, expected, operator) else False

        return self._wait_until(
            predicate,
            timeout,
            f"Element count for '{locator}' did not become {operator} {expected}",
        )

    @keyword("Generic Wait For Load State")
    def generic_wait_for_load_state(self, state="load", timeout=None):
        """Waits for load state.

        Arguments:
        - ``state`` (default ``'load'``): Optional state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Load State |
        """
        self.web.wait_for_load_state(state, self._timeout(timeout))
        return True

    @keyword("Generic Wait For Javascript Condition")
    def generic_wait_for_javascript_condition(self, javascript_expression, timeout=None):
        """Waits for javascript condition.

        Arguments:
        - ``javascript_expression`` (required): JavaScript expression evaluated in the browser context.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Javascript Condition | document.title |
        """
        script = (
            "(elements,arg)=>{ try { "
            "return Boolean((new Function('return (' + arg[0] + ')'))()); "
            "} catch (e) { return false; } }"
        )

        def predicate():
            return bool(
                self.web.evaluate_javascript(
                    "body", script, arg=[javascript_expression], all_elements=False
                )
            )

        self._wait_until(
            predicate,
            timeout,
            f"JavaScript condition did not become truthy: {javascript_expression}",
        )
        return True

    @keyword("Generic Wait For Element Clickable")
    def generic_wait_for_element_clickable(self, element_locator, timeout=None):
        """Waits for element clickable.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Clickable | //div |
        """
        self._wait_for_state(element_locator, "visible", timeout)
        self._wait_for_state(element_locator, "enabled", timeout)
        return True

    @keyword("Generic Wait For Element In Viewport")
    def generic_wait_for_element_in_viewport(self, element_locator, timeout=None):
        """Waits for element in viewport.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element In Viewport | //div |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            return bool(
                self.web.evaluate_javascript(
                    locator,
                    "(elements,arg)=>{ if (!elements) { return false; } "
                    "const r = elements.getBoundingClientRect(); "
                    "return r.top >= 0 && r.left >= 0 && r.bottom <= window.innerHeight "
                    "&& r.right <= window.innerWidth && r.width > 0 && r.height > 0; }",
                    all_elements=False,
                )
            )

        self._wait_until(
            predicate,
            timeout,
            f"Element '{locator}' did not enter the viewport",
        )
        return True

    @keyword("Generic Wait For Element Stable")
    def generic_wait_for_element_stable(
        self,
        element_locator,
        timeout=None,
        interval="0.2s",
        stable_rounds=2,
    ):
        """Waits for element stable.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``interval`` (default ``'0.2s'``): Optional interval value; the default or a generated value is used when omitted.
        - ``stable_rounds`` (default ``2``): Optional stable rounds value; the default or a generated value is used when omitted.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Stable | //div |
        """
        locator = self._strip_locator(element_locator)
        try:
            interval_seconds = float(str(interval).replace("s", ""))
        except ValueError:
            interval_seconds = 0.2
        required = max(1, int(stable_rounds))
        script = (
            "(elements,arg)=>{ if (!elements) { return ''; } "
            "const r = elements.getBoundingClientRect(); "
            "return [r.x, r.y, r.width, r.height].map((v) => Math.round(v * 100) / 100).join(','); }"
        )

        def predicate():
            previous = self.web.evaluate_javascript(locator, script, all_elements=False)
            if not previous:
                return False
            unchanged = 0
            for _ in range(required):
                import time as _time
                _time.sleep(interval_seconds)
                current = self.web.evaluate_javascript(locator, script, all_elements=False)
                if current == previous:
                    unchanged += 1
                else:
                    return False
            return unchanged >= required

        self._wait_until(
            predicate,
            timeout,
            f"Element '{locator}' did not become stable",
        )
        return True

    @keyword("Generic Wait For Element Value")
    def generic_wait_for_element_value(
        self,
        element_locator,
        expected_value,
        match_mode="exact",
        ignore_case=False,
        timeout=None,
    ):
        """Waits for element value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``match_mode`` (default ``'exact'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Value | //div | annual |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self._field_value_js(locator)
            return actual if self._match_text(actual, expected_value, match_mode, ignore_case) else False

        return self._wait_until(
            predicate,
            timeout,
            f"Input value for '{locator}' did not match '{expected_value}' ({match_mode})",
        )

    @keyword("Generic Wait For Element To Have Class")
    def generic_wait_for_element_to_have_class(self, element_locator, class_name, timeout=None):
        """Waits for element to have class.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``class_name`` (required): CSS class name to match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element To Have Class | //div | active |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            return bool(
                self.web.evaluate_javascript(
                    locator,
                    "(elements,arg)=>{ return Boolean(elements && elements.classList && elements.classList.contains(arg[0])); }",
                    arg=[class_name],
                    all_elements=False,
                )
            )

        self._wait_until(
            predicate,
            timeout,
            f"Element '{locator}' did not get class '{class_name}'",
        )
        return True

    @keyword("Generic Wait For Attribute Present")
    def generic_wait_for_attribute_present(self, element_locator, attribute_name, timeout=None):
        """Waits for attribute present.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Attribute Present | //div | data-testid |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            return bool(
                self.web.evaluate_javascript(
                    locator,
                    "(elements,arg)=>{ return Boolean(elements && elements.hasAttribute && elements.hasAttribute(arg[0])); }",
                    arg=[attribute_name],
                    all_elements=False,
                )
            )

        self._wait_until(
            predicate,
            timeout,
            f"Attribute '{attribute_name}' did not appear on '{locator}'",
        )
        return True

    @keyword("Generic Wait For Attribute Missing")
    def generic_wait_for_attribute_missing(self, element_locator, attribute_name, timeout=None):
        """Waits for attribute missing.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Attribute Missing | //div | data-testid |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            return bool(
                self.web.evaluate_javascript(
                    locator,
                    "(elements,arg)=>{ return Boolean(!elements || !elements.hasAttribute || !elements.hasAttribute(arg[0])); }",
                    arg=[attribute_name],
                    all_elements=False,
                )
            )

        self._wait_until(
            predicate,
            timeout,
            f"Attribute '{attribute_name}' did not disappear from '{locator}'",
        )
        return True

    @keyword("Generic Wait For Text To Be Empty")
    def generic_wait_for_text_to_be_empty(self, element_locator, timeout=None):
        """Waits for text to be empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Text To Be Empty | //div |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return ''; } "
                "return String(elements.innerText || elements.textContent || elements.value || '').trim(); }",
                all_elements=False,
            )
            return actual == ""

        self._wait_until(
            predicate,
            timeout,
            f"Element '{locator}' text did not become empty",
        )
        return True

    @keyword("Generic Wait For Text To Change")
    def generic_wait_for_text_to_change(self, element_locator, previous_text, timeout=None):
        """Waits for text to change.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``previous_text`` (required): Previously observed text used to detect change.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Text To Change | //div | Loading |
        """
        locator = self._strip_locator(element_locator)
        script = (
            "(elements,arg)=>{ if (!elements) { return ''; } "
            "return String(elements.innerText || elements.textContent || elements.value || '').trim(); }"
        )

        def predicate():
            actual = self.web.evaluate_javascript(locator, script, all_elements=False)
            return actual if actual != str(previous_text) else False

        return self._wait_until(
            predicate,
            timeout,
            f"Text of '{locator}' did not change from '{previous_text}'",
        )

    @keyword("Generic Wait For Element Count At Least")
    def generic_wait_for_element_count_at_least(self, element_locator, minimum_count, timeout=None):
        """Waits for element count at least.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``minimum_count`` (required): Minimum number of focusable elements required.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Count At Least | //div | 1 |
        """
        locator = self._strip_locator(element_locator)
        minimum = int(minimum_count)

        def predicate():
            return int(self.web.get_element_count(locator)) >= minimum

        self._wait_until(
            predicate,
            timeout,
            f"Element count for '{locator}' did not reach at least {minimum}",
        )
        return True

    @keyword("Generic Wait For Any Element Visible")
    def generic_wait_for_any_element_visible(self, element_locators, timeout=None):
        """Waits for any element visible.

        Arguments:
        - ``element_locators`` (required): List of element locators.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Any Element Visible | ${ELEMENT_LOCATORS} |
        """
        if isinstance(element_locators, str):
            locators = [item.strip() for item in element_locators.splitlines() if item.strip()]
        else:
            locators = [str(item) for item in element_locators]
        if not locators:
            self._fail("No locators provided")

        def predicate():
            for locator in locators:
                try:
                    if self._element_visible_js(locator):
                        return locator
                except Exception:
                    continue
            return False

        return self._wait_until(
            predicate,
            timeout,
            f"None of the elements became visible: {locators}",
        )

    @keyword("Generic Wait For Element Focused")
    def generic_wait_for_element_focused(self, element_locator, timeout=None):
        """Waits for element focused.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Focused | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_until(
            lambda: bool(self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ return Boolean(elements && document.activeElement === elements); }",
                all_elements=False,
            )),
            timeout,
            f"Element '{locator}' did not become focused",
        )
        return True

    @keyword("Generic Wait For Element Blurred")
    def generic_wait_for_element_blurred(self, element_locator, timeout=None):
        """Waits for element blurred.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Blurred | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_until(
            lambda: bool(self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ return Boolean(!elements || document.activeElement !== elements); }",
                all_elements=False,
            )),
            timeout,
            f"Element '{locator}' did not become blurred",
        )
        return True

    @keyword("Generic Wait For Element Editable")
    def generic_wait_for_element_editable(self, element_locator, timeout=None):
        """Waits for element editable.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Editable | //div |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            return bool(self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return false; } "
                "if (elements.disabled || elements.readOnly) { return false; } "
                "return elements.getAttribute('aria-disabled') !== 'true'; }",
                all_elements=False,
            ))

        self._wait_until(
            predicate,
            timeout,
            f"Element '{locator}' did not become editable",
        )
        return True

    @keyword("Generic Wait For Element Scrollable")
    def generic_wait_for_element_scrollable(self, element_locator, timeout=None):
        """Waits for element scrollable.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Scrollable | //div |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            return bool(self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return false; } "
                "return elements.scrollHeight > elements.clientHeight + 1 || "
                "elements.scrollWidth > elements.clientWidth + 1; }",
                all_elements=False,
            ))

        self._wait_until(
            predicate,
            timeout,
            f"Element '{locator}' did not become scrollable",
        )
        return True

    @keyword("Generic Wait For Page Text")
    def generic_wait_for_page_text(
        self,
        expected_text,
        match_mode="contains",
        ignore_case=False,
        timeout=None,
    ):
        """Waits for page text.

        Arguments:
        - ``expected_text`` (required): Text expected to be contained in the iframe or element.
        - ``match_mode`` (default ``'contains'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Page Text | Welcome |
        """
        def predicate():
            actual = self.web.evaluate_javascript(
                "html",
                "(elements,arg)=>{ return document.body ? String(document.body.innerText || document.body.textContent || '') : ''; }",
                all_elements=False,
            )
            return actual if self._match_text(actual, expected_text, match_mode, ignore_case) else False

        return self._wait_until(
            predicate,
            timeout,
            f"Page text did not match '{expected_text}' ({match_mode})",
        )

    @keyword("Generic Wait For Network Idle")
    def generic_wait_for_network_idle(self, timeout=None):
        """Waits for network idle.

        Arguments:
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Network Idle |
        """
        self.web.wait_for_load_state("networkidle", self._timeout(timeout))
        return True

    @keyword("Generic Wait For Element Count To Be Zero")
    def generic_wait_for_element_count_to_be_zero(self, element_locator, timeout=None):
        """Waits for element count to be zero.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Count To Be Zero | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_until(
            lambda: int(self.web.get_element_count(locator)) == 0,
            timeout,
            f"Element count for '{locator}' did not reach zero",
        )
        return True

    @keyword("Generic Wait For Select Option")
    def generic_wait_for_select_option(
        self,
        element_locator,
        option,
        by="label",
        match_mode="exact",
        ignore_case=False,
        timeout=None,
    ):
        """Waits for select option.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``option`` (required): Option label/value to select.
        - ``by`` (default ``'label'``): Optional by value; the default or a generated value is used when omitted.
        - ``match_mode`` (default ``'exact'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Select Option | //div | Option 1 |
        """
        locator = self._strip_locator(element_locator)
        script = (
            "(elements,arg)=>{ if (!elements || elements.tagName !== 'SELECT') { return []; } "
            "const by = String(arg[0] || 'label').toLowerCase(); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(elements.options).map((item) => by === 'value' ? item.value : normalize(item.textContent)); }"
        )

        def predicate():
            options = self.web.evaluate_javascript(locator, script, arg=[by], all_elements=False)
            return any(self._match_text(item, option, match_mode, ignore_case) for item in (options or []))

        self._wait_until(
            predicate,
            timeout,
            f"Select option '{option}' did not appear in '{locator}' (by {by})",
        )
        return True

    @keyword("Generic Wait For URL To Change")
    def generic_wait_for_url_to_change(self, previous_url, timeout=None):
        """Waits for URL to change.

        Arguments:
        - ``previous_url`` (required): Previously observed URL used to detect change.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For URL To Change | https://example.com/login |
        """
        def predicate():
            current = self.web.get_location()
            return current if current != str(previous_url) else False

        return self._wait_until(
            predicate,
            timeout,
            f"URL did not change from '{previous_url}'",
        )

    @keyword("Generic Wait For Cookie")
    def generic_wait_for_cookie(self, cookie_name, timeout=None):
        """Waits for cookie.

        Arguments:
        - ``cookie_name`` (required): Name of the cookie.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Cookie | session_id |
        """
        def predicate():
            cookie = self.web.get_cookie(cookie_name)
            return cookie if cookie is not None else False

        return self._wait_until(
            predicate,
            timeout,
            f"Cookie '{cookie_name}' did not appear",
        )

    @keyword("Generic Wait For Visible Element Count At Least")
    def generic_wait_for_visible_element_count_at_least(
        self,
        element_locator,
        minimum_count,
        timeout=None,
    ):
        """Waits for visible element count at least.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``minimum_count`` (required): Minimum number of focusable elements required.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Visible Element Count At Least | //div | 1 |
        """
        locator = self._strip_locator(element_locator)
        minimum = int(minimum_count)
        script = (
            "(elements,arg)=>{ if (!Array.isArray(elements)) { elements = [elements]; } "
            "return elements.filter((el) => { if (!el) { return false; } "
            "const s = window.getComputedStyle(el); const r = el.getBoundingClientRect(); "
            "return s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0; }).length; }"
        )

        def predicate():
            count = int(self.web.evaluate_javascript(
                locator, script, all_elements=True
            ) or 0)
            return count >= minimum

        self._wait_until(
            predicate,
            timeout,
            f"Visible element count for '{locator}' did not reach {minimum}",
        )
        return True

    @keyword("Generic Wait For Text Not Empty")
    def generic_wait_for_text_not_empty(self, element_locator, timeout=None):
        """Waits for text not empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Text Not Empty | //div |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return ''; } "
                "return String(elements.innerText || elements.textContent || elements.value || '').trim(); }",
                all_elements=False,
            )
            return bool(actual)

        self._wait_until(
            predicate,
            timeout,
            f"Element '{locator}' text remained empty",
        )
        return True

    @keyword("Generic Wait For Cookie Removed")
    def generic_wait_for_cookie_removed(self, cookie_name, timeout=None):
        """Waits for cookie removed.

        Arguments:
        - ``cookie_name`` (required): Name of the cookie.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Cookie Removed | session_id |
        """
        self._wait_until(
            lambda: self.web.get_cookie(cookie_name) is None,
            timeout,
            f"Cookie '{cookie_name}' was not removed",
        )
        return True

    @keyword("Generic Wait For Element Attached")
    def generic_wait_for_element_attached(self, element_locator, timeout=None):
        """Waits for element attached.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Attached | //div |
        """
        return self._wait_for_state(element_locator, "attached", timeout)

    @keyword("Generic Wait For Class Removed")
    def generic_wait_for_class_removed(self, element_locator, class_name, timeout=None):
        """Waits for class removed.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``class_name`` (required): CSS class name to match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Class Removed | //div | active |
        """
        locator = self._strip_locator(element_locator)
        self._wait_until(
            lambda: not bool(self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ return Boolean(elements && elements.classList && elements.classList.contains(arg[0])); }",
                arg=[class_name],
                all_elements=False,
            )),
            timeout,
            f"Class '{class_name}' was not removed from '{locator}'",
        )
        return True

    @keyword("Generic Wait For Title To Change")
    def generic_wait_for_title_to_change(self, previous_title, timeout=None):
        """Waits for title to change.

        Arguments:
        - ``previous_title`` (required): Previously observed title used to detect change.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Title To Change | Loading |
        """
        def predicate():
            current = self.web.get_title()
            return current if current != str(previous_title) else False

        return self._wait_until(
            predicate,
            timeout,
            f"Page title did not change from '{previous_title}'",
        )

    @keyword("Generic Wait For Class Added")
    def generic_wait_for_class_added(self, element_locator, class_name, timeout=None):
        """Waits for class added.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``class_name`` (required): CSS class name to match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Class Added | //div | active |
        """
        return self.generic_wait_for_element_to_have_class(element_locator, class_name, timeout)

    @keyword("Generic Wait For Attribute Value To Change")
    def generic_wait_for_attribute_value_to_change(
        self,
        element_locator,
        attribute_name,
        previous_value,
        timeout=None,
    ):
        """Waits for attribute value to change.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``previous_value`` (required): Previously observed value used to detect change.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Attribute Value To Change | //div | data-testid | 1 |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.get_attribute(locator, attribute_name)
            return actual if actual != str(previous_value) else False

        return self._wait_until(
            predicate,
            timeout,
            f"Attribute '{attribute_name}' on '{locator}' did not change from '{previous_value}'",
        )

    @keyword("Generic Wait For Any Text")
    def generic_wait_for_any_text(
        self,
        expected_texts,
        match_mode="contains",
        ignore_case=False,
        timeout=None,
    ):
        """Waits until the page contains any text from a list.

        Arguments:
        - ``expected_texts`` (required): List of texts expected to be present.
        - ``match_mode`` (default ``'contains'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Any Text | value |
        """
        if isinstance(expected_texts, str):
            texts = [item.strip() for item in expected_texts.splitlines() if item.strip()]
        else:
            texts = [str(item) for item in expected_texts]
        if not texts:
            self._fail("No expected texts provided")

        def predicate():
            actual = self.web.evaluate_javascript(
                "html",
                "(elements,arg)=>{ return document.body ? String(document.body.innerText || document.body.textContent || '') : ''; }",
                all_elements=False,
            )
            for candidate in texts:
                if self._match_text(actual, candidate, match_mode, ignore_case):
                    return candidate
            return False

        return self._wait_until(
            predicate,
            timeout,
            f"None of the expected texts appeared: {texts}",
        )

    @keyword("Generic Wait For Element Text One Of")
    def generic_wait_for_element_text_one_of(
        self,
        element_locator,
        expected_texts,
        match_mode="exact",
        ignore_case=False,
        timeout=None,
    ):
        """Waits until the element text matches any value in a list.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_texts`` (required): List of texts expected to be present.
        - ``match_mode`` (default ``'exact'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Text One Of | //div | value |
        """
        if isinstance(expected_texts, str):
            texts = [item.strip() for item in expected_texts.splitlines() if item.strip()]
        else:
            texts = [str(item) for item in expected_texts]
        if not texts:
            self._fail("No expected texts provided")
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return ''; } "
                "return String(elements.innerText || elements.textContent || elements.value || '').trim(); }",
                all_elements=False,
            )
            for candidate in texts:
                if self._match_text(actual, candidate, match_mode, ignore_case):
                    return actual
            return False

        return self._wait_until(
            predicate,
            timeout,
            f"Text of '{locator}' did not match any of: {texts}",
        )

    @keyword("Generic Wait For Element Count To Change")
    def generic_wait_for_element_count_to_change(self, element_locator, previous_count, timeout=None):
        """Waits for element count to change.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``previous_count`` (required): Previously observed count used to detect change.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Count To Change | //div | 0 |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            current = int(self.web.get_element_count(locator))
            return current if current != int(previous_count) else False

        return self._wait_until(
            predicate,
            timeout,
            f"Element count for '{locator}' did not change from {previous_count}",
        )

    def _visible_count(self, locator):
        script = (
            "(elements,arg)=>{ if (!Array.isArray(elements)) { elements = [elements]; } "
            "return elements.filter((el) => { if (!el) { return false; } "
            "const s = window.getComputedStyle(el); const r = el.getBoundingClientRect(); "
            "return s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0; }).length; }"
        )
        return int(self.web.evaluate_javascript(locator, script, all_elements=True) or 0)

    @keyword("Generic Wait For All Elements Visible")
    def generic_wait_for_all_elements_visible(self, element_locator, timeout=None):
        """Waits for all elements visible.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For All Elements Visible | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_until(
            lambda: int(self.web.get_element_count(locator)) > 0 and self._visible_count(locator) == int(self.web.get_element_count(locator)),
            timeout,
            f"Not all elements for '{locator}' became visible",
        )
        return True

    @keyword("Generic Wait For All Elements Hidden")
    def generic_wait_for_all_elements_hidden(self, element_locator, timeout=None):
        """Waits for all elements hidden.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For All Elements Hidden | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_until(
            lambda: self._visible_count(locator) == 0,
            timeout,
            f"Elements for '{locator}' did not all become hidden",
        )
        return True

    @keyword("Generic Wait For Element Count At Most")
    def generic_wait_for_element_count_at_most(self, element_locator, maximum_count, timeout=None):
        """Waits for element count at most.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``maximum_count`` (required): Maximum allowed count.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Count At Most | //div | 1 |
        """
        locator = self._strip_locator(element_locator)
        self._wait_until(
            lambda: int(self.web.get_element_count(locator)) <= int(maximum_count),
            timeout,
            f"Element count for '{locator}' did not drop to at most {maximum_count}",
        )
        return True

    @keyword("Generic Wait For URL To Contain")
    def generic_wait_for_url_to_contain(self, expected_fragment, ignore_case=False, timeout=None):
        """Waits until the current URL contains the expected fragment.

        Arguments:
        - ``expected_fragment`` (required): Substring expected in the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For URL To Contain | active |
        """
        fragment = str(expected_fragment)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = str(self.web.get_location() or "")
            return True if (fragment.lower() in actual.lower() if ignore else fragment in actual) else False

        self._wait_until(
            predicate,
            timeout,
            f"URL did not contain '{fragment}'",
        )
        return self.web.get_location()

    @keyword("Generic Wait For Text To Disappear")
    def generic_wait_for_text_to_disappear(self, text, ignore_case=True, timeout=None):
        """Waits until the page text no longer contains the given text.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Text To Disappear | Welcome |
        """
        expected = str(text)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.web.evaluate_javascript(
                "html",
                "(elements,arg)=>{ return document.body ? String(document.body.innerText || document.body.textContent || '') : ''; }",
                all_elements=False,
            )
            return True if not self._match_text(str(actual or ""), expected, "contains", ignore) else False

        self._wait_until(
            predicate,
            timeout,
            f"Text '{expected}' was still visible on the page",
        )
        return True


    @keyword("Generic Wait For Attribute Empty")
    def generic_wait_for_attribute_empty(self, element_locator, attribute_name, timeout=None):
        """Waits until an element attribute is missing or empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Attribute Empty | //div | data-testid |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            return bool(self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return false; } const value = elements.getAttribute(String(arg[0])); "
                "return value === null || String(value).trim() === ''; }",
                arg=[str(attribute_name)],
                all_elements=False,
            ))

        self._wait_until(
            predicate,
            timeout,
            f"Attribute '{attribute_name}' on '{locator}' did not become empty",
        )
        return True

    @keyword("Generic Wait For Element Count Equal")
    def generic_wait_for_element_count_equal(self, element_locator, expected_count, timeout=None):
        """Waits until the number of matching elements equals expected_count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_count`` (required): Expected number of matching elements.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Count Equal | //div | 2 |
        """
        locator = self._strip_locator(element_locator)
        expected = int(expected_count)

        def predicate():
            actual = int(self.web.get_element_count(locator))
            return True if actual == expected else False

        self._wait_until(
            predicate,
            timeout,
            f"Element count for '{locator}' did not become {expected}",
        )
        return True


    @keyword("Generic Wait For URL To Equal")
    def generic_wait_for_url_to_equal(self, expected_url, timeout=None, ignore_case=False):
        """Waits until the current URL equals expected_url.

        Arguments:
        - ``expected_url`` (required): Expected URL value.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For URL To Equal | https://example.com/home |
        """
        expected = str(expected_url)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = str(self.web.get_location() or "")
            matched = actual.lower() == expected.lower() if ignore else actual == expected
            return actual if matched else False

        self._wait_until(predicate, timeout, f"URL did not become '{expected}'")
        return self.web.get_location()

    @keyword("Generic Wait For Cookie Value")
    def generic_wait_for_cookie_value(self, cookie_name, expected_value, timeout=None):
        """Waits until a cookie exists and has the expected value.

        Arguments:
        - ``cookie_name`` (required): Name of the cookie.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Cookie Value | session_id | annual |
        """
        expected = str(expected_value)

        def predicate():
            cookie = self.web.get_cookie(cookie_name)
            if cookie is None:
                return False
            actual = str(cookie.get("value") or "")
            return actual if actual == expected else False

        self._wait_until(
            predicate,
            timeout,
            f"Cookie '{cookie_name}' did not become '{expected}'",
        )
        return expected

    @keyword("Generic Wait For Local Storage Item Value")
    def generic_wait_for_local_storage_item_value(self, key, expected_value, timeout=None):
        """Waits until localStorage[key] equals the expected value.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Local Storage Item Value | session_key | annual |
        """
        expected = str(expected_value)

        def predicate():
            actual = self.web.evaluate_javascript(
                "html",
                "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])); }",
                arg=[key],
                all_elements=False,
            )
            return True if actual is not None and str(actual) == expected else False

        self._wait_until(
            predicate,
            timeout,
            f"localStorage['{key}'] did not become '{expected}'",
        )
        return expected


    @keyword("Generic Wait For Title To Contain")
    def generic_wait_for_title_to_contain(self, expected_fragment, ignore_case=False, timeout=None):
        """Waits until the page title contains the expected text.

        Arguments:
        - ``expected_fragment`` (required): Substring expected in the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Title To Contain | active |
        """
        expected = str(expected_fragment)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = str(self.web.get_title() or "")
            matched = expected.lower() in actual.lower() if ignore else expected in actual
            return actual if matched else False

        self._wait_until(predicate, timeout, f"Page title did not contain '{expected}'")
        return self.web.get_title()

    @keyword("Generic Wait For Session Storage Item Value")
    def generic_wait_for_session_storage_item_value(self, key, expected_value, timeout=None):
        """Waits until sessionStorage[key] equals the expected value.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Session Storage Item Value | session_key | annual |
        """
        expected = str(expected_value)

        def predicate():
            actual = self.web.evaluate_javascript(
                "html",
                "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])); }",
                arg=[key],
                all_elements=False,
            )
            return True if actual is not None and str(actual) == expected else False

        self._wait_until(
            predicate,
            timeout,
            f"sessionStorage['{key}'] did not become '{expected}'",
        )
        return expected

    @keyword("Generic Wait For Element Text Length At Least")
    def generic_wait_for_element_text_length_at_least(self, element_locator, minimum_length, timeout=None):
        """Waits until an element's trimmed text length reaches minimum_length.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``minimum_length`` (required): Minimum required text/value length.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Text Length At Least | //div | 3 |
        """
        locator = self._strip_locator(element_locator)
        minimum = int(minimum_length)

        def predicate():
            length = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return 0; } return String(elements.innerText || elements.textContent || '').trim().length; }",
                all_elements=False,
            )
            return True if int(length or 0) >= minimum else False

        self._wait_until(
            predicate,
            timeout,
            f"Text length of '{locator}' did not reach at least {minimum}",
        )
        return True


    @keyword("Generic Wait For Element Aria Expanded")
    def generic_wait_for_element_aria_expanded(self, element_locator, expected="true", timeout=None):
        """Waits until an element's aria-expanded attribute matches expected.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected`` (default ``'true'``): Expected boolean checked state.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Aria Expanded | //div |
        """
        locator = self._strip_locator(element_locator)
        expected_text = str(expected).strip().lower()
        if expected_text in ("yes", "1"):
            expected_text = "true"
        elif expected_text in ("no", "0"):
            expected_text = "false"

        def predicate():
            actual = self.web.get_attribute(locator, "aria-expanded")
            return True if actual is not None and str(actual).strip().lower() == expected_text else False

        self._wait_until(
            predicate,
            timeout,
            f"aria-expanded on '{locator}' did not become '{expected_text}'",
        )
        return True

    @keyword("Generic Wait For Selected Dropdown Option")
    def generic_wait_for_selected_dropdown_option(
        self,
        element_locator,
        expected_text,
        match_mode="exact",
        ignore_case=False,
        timeout=None,
    ):
        """Waits until a dropdown has a selected option matching expected_text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_text`` (required): Text expected to be contained in the iframe or element.
        - ``match_mode`` (default ``'exact'``): Optional match mode value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Selected Dropdown Option | //div | Welcome |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            selected = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements || !elements.options) { return []; } return Array.from(elements.selectedOptions || []).map((option) => String(option.textContent || '').trim()); }",
                all_elements=False,
            )
            for text in list(selected or []):
                if self._match_text(text, expected_text, match_mode, ignore_case):
                    return text
            return False

        self._wait_until(
            predicate,
            timeout,
            f"Dropdown '{locator}' did not select an option matching '{expected_text}'",
        )
        return True

    @keyword("Generic Wait For Form Valid")
    def generic_wait_for_form_valid(self, form_locator=None, timeout=None):
        """Waits until a form passes HTML5 validity checks.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Form Valid |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            "(elements,arg)=>{ let form = elements; if (form && form.tagName !== 'FORM') { form = (form.querySelector ? form.querySelector('form') : null) || (form.closest ? form.closest('form') : null); } "
            "if (!form) { form = document.querySelector('form'); } if (!form) { return false; } return Boolean(form.checkValidity && form.checkValidity()); }"
        )
        self._wait_until(
            lambda: bool(self.web.evaluate_javascript(locator, script, all_elements=False)),
            timeout,
            "Form did not become valid",
        )
        return True


    @keyword("Generic Wait For URL To Match Regex")
    def generic_wait_for_url_to_match_regex(self, pattern, ignore_case=False, timeout=None):
        """Waits until the current URL matches a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression pattern.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For URL To Match Regex | .* |
        """
        flags = re.IGNORECASE if self._bool(ignore_case) else 0

        def predicate():
            actual = str(self.web.get_location() or "")
            return actual if re.search(str(pattern), actual, flags) else False

        self._wait_until(predicate, timeout, f"URL did not match regex '{pattern}'")
        return self.web.get_location()


    @keyword("Generic Wait For Element Readonly")
    def generic_wait_for_element_readonly(self, element_locator, timeout=None):
        """Waits until an element becomes read-only.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Readonly | //div |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            return bool(self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return false; } return Boolean(elements.readOnly) || elements.getAttribute('readonly') !== null || elements.getAttribute('aria-readonly') === 'true'; }",
                all_elements=False,
            ))

        self._wait_until(predicate, timeout, f"Element '{locator}' did not become read-only")
        return True

    @keyword("Generic Wait For Form Invalid")
    def generic_wait_for_form_invalid(self, form_locator=None, timeout=None):
        """Waits until a form fails HTML5 validity checks.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Form Invalid |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            "(elements,arg)=>{ let form = elements; if (form && form.tagName !== 'FORM') { form = (form.querySelector ? form.querySelector('form') : null) || (form.closest ? form.closest('form') : null); } "
            "if (!form) { form = document.querySelector('form'); } if (!form) { return false; } return Boolean(form.checkValidity && !form.checkValidity()); }"
        )
        self._wait_until(
            lambda: bool(self.web.evaluate_javascript(locator, script, all_elements=False)),
            timeout,
            "Form did not become invalid",
        )
        return True


    @keyword("Generic Wait For Element Not Readonly")
    def generic_wait_for_element_not_readonly(self, element_locator, timeout=None):
        """Waits until an element becomes editable (no longer read-only).

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Element Not Readonly | //div |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            return bool(self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return false; } return !elements.readOnly && elements.getAttribute('readonly') === null && elements.getAttribute('aria-readonly') !== 'true'; }",
                all_elements=False,
            ))

        self._wait_until(predicate, timeout, f"Element '{locator}' did not become editable")
        return True

    @keyword("Generic Wait For Selected Dropdown Value")
    def generic_wait_for_selected_dropdown_value(self, element_locator, expected_value, timeout=None):
        """Waits until a dropdown has an option with the expected value selected.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Selected Dropdown Value | //div | annual |
        """
        locator = self._strip_locator(element_locator)
        expected = str(expected_value)

        def predicate():
            values = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements || !elements.options) { return []; } return Array.from(elements.selectedOptions || []).map((option) => String(option.value)); }",
                all_elements=False,
            )
            return True if expected in [str(v) for v in (values or [])] else False

        self._wait_until(
            predicate,
            timeout,
            f"Dropdown '{locator}' did not select value '{expected}'",
        )
        return True


    @keyword("Generic Wait For Attribute Not Empty")
    def generic_wait_for_attribute_not_empty(self, element_locator, attribute_name, timeout=None):
        """Waits until an element attribute exists and has a non-empty value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Attribute Not Empty | //div | data-testid |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            return bool(self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return false; } const value = elements.getAttribute(String(arg[0])); return value !== null && String(value).trim() !== ''; }",
                arg=[str(attribute_name)],
                all_elements=False,
            ))

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' did not become non-empty")
        return True

    @keyword("Generic Wait For Checkbox Checked")
    def generic_wait_for_checkbox_checked(self, element_locator, expected=True, timeout=None):
        """Waits until a checkbox's checked state matches expected (true/false).

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected`` (default ``True``): Expected boolean checked state.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Checkbox Checked | //div |
        """
        locator = self._strip_locator(element_locator)
        expected_state = self._bool(expected)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return Boolean(elements.checked); }",
                all_elements=False,
            )
            return True if actual is not None and bool(actual) == expected_state else False

        self._wait_until(
            predicate,
            timeout,
            f"Checkbox '{locator}' checked state did not become {expected_state}",
        )
        return True


    @keyword("Generic Wait For Local Storage Item Absent")
    def generic_wait_for_local_storage_item_absent(self, key, timeout=None):
        """Waits until a localStorage key is absent.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the localStorage key becomes absent before timeout.

        Example:
        | ${result}= | Generic Wait For Local Storage Item Absent | session_key |
        """
        def predicate():
            present = self.web.evaluate_javascript(
                "html",
                "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])) !== null; }",
                arg=[key],
                all_elements=False,
            )
            return True if not self._bool(present) else False

        self._wait_until(predicate, timeout, f"localStorage key '{key}' was still present")
        return True

    @keyword("Generic Wait For Session Storage Item Absent")
    def generic_wait_for_session_storage_item_absent(self, key, timeout=None):
        """Waits until a sessionStorage key is absent.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the sessionStorage key becomes absent before timeout.

        Example:
        | ${result}= | Generic Wait For Session Storage Item Absent | session_key |
        """
        def predicate():
            present = self.web.evaluate_javascript(
                "html",
                "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])) !== null; }",
                arg=[key],
                all_elements=False,
            )
            return True if not self._bool(present) else False

        self._wait_until(predicate, timeout, f"sessionStorage key '{key}' was still present")
        return True


    @keyword("Generic Wait For Selected Radio Button")
    def generic_wait_for_selected_radio_button(self, group_name, expected_value, timeout=None):
        """Waits until a radio group has the expected value selected.

        Arguments:
        - ``group_name`` (required): Radio button group name attribute.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the radio group selects the expected value.

        Example:
        | ${result}= | Generic Wait For Selected Radio Button | plan | annual |
        """
        group = str(group_name)
        expected = str(expected_value)

        def predicate():
            actual = self.web.evaluate_javascript(
                "html",
                "(elements,arg)=>{ const group = String(arg[0]); const radio = Array.from(document.querySelectorAll('input[type=radio]')).find((item) => item.getAttribute('name') === group && item.checked); return radio ? String(radio.value) : null; }",
                arg=[group],
                all_elements=False,
            )
            return True if actual is not None and str(actual) == expected else False

        self._wait_until(predicate, timeout, f"Radio group '{group}' did not select value '{expected}'")
        return True

    @keyword("Generic Wait For Element Style Contains")
    def generic_wait_for_element_style_contains(self, element_locator, property_name, expected_value, ignore_case=False, timeout=None):
        """Waits until a computed CSS property contains the expected substring.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``property_name`` (required): Computed CSS property name, for example ``display`` or ``color``.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the computed CSS property contains the expected substring.

        Example:
        | ${result}= | Generic Wait For Element Style Contains | //div | display | annual |
        """
        locator = self._strip_locator(element_locator)
        expected = str(expected_value)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).getPropertyValue(String(arg[0])) || ''); }",
                arg=[str(property_name)],
                all_elements=False,
            )
            left = str(actual or "")
            return True if (expected.lower() in left.lower() if ignore else expected in left) else False

        self._wait_until(predicate, timeout, f"Style '{property_name}' on '{locator}' did not contain '{expected}'")
        return True



    @keyword("Generic Wait For URL Not Contains")
    def generic_wait_for_url_not_contains(self, fragment, ignore_case=False, timeout=None):
        """Waits until the current URL no longer contains the given fragment.

        Arguments:
        - ``fragment`` (required): Substring that must be absent from the URL.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the URL no longer contains the fragment.

        Example:
        | ${result}= | Generic Wait For URL Not Contains | /loading |
        """
        needle = str(fragment)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = str(self.web.get_location() or "")
            return False if (needle.lower() in actual.lower() if ignore else needle in actual) else True

        self._wait_until(predicate, timeout, f"URL still contains '{needle}'")
        return True

    @keyword("Generic Wait For Checkbox Unchecked")
    def generic_wait_for_checkbox_unchecked(self, element_locator, timeout=None):
        """Waits until a checkbox becomes unchecked.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target checkbox.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the checkbox is unchecked.

        Example:
        | ${result}= | Generic Wait For Checkbox Unchecked | //input[@type='checkbox'] |
        """
        return self.generic_wait_for_checkbox_checked(element_locator, expected=False, timeout=timeout)



    @keyword("Generic Wait For Element Attribute Not Contains")
    def generic_wait_for_element_attribute_not_contains(self, element_locator, attribute_name, unexpected_substring, ignore_case=False, timeout=None):
        """Waits until an element's attribute no longer contains the given text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_substring`` (required): Substring that must be absent from the attribute value.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute no longer contains the text.

        Example:
        | ${result}= | Generic Wait For Element Attribute Not Contains | //div | class | loading |
        """
        locator = self._strip_locator(element_locator)
        needle = str(unexpected_substring)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            if actual is None:
                return False
            text = str(actual)
            present = needle.lower() in text.lower() if ignore else needle in text
            return not present

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' still contains '{needle}'")
        return True

    @keyword("Generic Wait For Element Text Not Contains")
    def generic_wait_for_element_text_not_contains(self, element_locator, unexpected_text, ignore_case=False, timeout=None):
        """Waits until an element's visible text no longer contains the given text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``unexpected_text`` (required): Substring that must be absent from the element text.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element text no longer contains the text.

        Example:
        | ${result}= | Generic Wait For Element Text Not Contains | //div | Loading |
        """
        locator = self._strip_locator(element_locator)
        needle = str(unexpected_text)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || ''); }",
                all_elements=False,
            )
            if actual is None:
                return False
            text = str(actual)
            present = needle.lower() in text.lower() if ignore else needle in text
            return not present

        self._wait_until(predicate, timeout, f"Element '{locator}' text still contains '{needle}'")
        return True



    @keyword("Generic Wait For Element Attribute Equals")
    def generic_wait_for_element_attribute_equals(self, element_locator, attribute_name, expected_value, timeout=None):
        """Waits until an element's HTML attribute equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_value`` (required): Expected attribute value.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute equals the expected value.

        Example:
        | ${result}= | Generic Wait For Element Attribute Equals | //div | data-state | ready |
        """
        locator = self._strip_locator(element_locator)
        expected = str(expected_value)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and str(actual) == expected

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' did not become '{expected}'")
        return True

    @keyword("Generic Wait For Page Not Contains Text")
    def generic_wait_for_page_not_contains_text(self, unexpected_text, ignore_case=False, timeout=None):
        """Waits until the page body text no longer contains the given text.

        Arguments:
        - ``unexpected_text`` (required): Text that must be absent from the page body.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the page body no longer contains the text.

        Example:
        | ${result}= | Generic Wait For Page Not Contains Text | Loading |
        """
        needle = str(unexpected_text)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = str(self.web.evaluate_javascript(
                "html",
                "(elements,arg)=>{ const body = document.body; return String(body ? (body.innerText || body.textContent || '') : ''); }",
                all_elements=False,
            ) or "")
            present = needle.lower() in actual.lower() if ignore else needle in actual
            return not present

        self._wait_until(predicate, timeout, f"Page text still contains '{needle}'")
        return True



    @keyword("Generic Wait For Element Text Length At Most")
    def generic_wait_for_element_text_length_at_most(self, element_locator, maximum_length, timeout=None):
        """Waits until an element's visible text length is at most the maximum.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``maximum_length`` (required): Maximum allowed text length.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element text length is at most the maximum.

        Example:
        | ${result}= | Generic Wait For Element Text Length At Most | //div | 20 |
        """
        locator = self._strip_locator(element_locator)
        limit = int(maximum_length)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || '').replace(/\\s+/g, ' ').trim(); }",
                all_elements=False,
            )
            return actual is not None and len(str(actual)) <= limit

        self._wait_until(predicate, timeout, f"Element '{locator}' text length did not become at most {limit}")
        return True

    @keyword("Generic Wait For URL Starts With")
    def generic_wait_for_url_starts_with(self, expected_prefix, ignore_case=False, timeout=None):
        """Waits until the current URL starts with the expected prefix.

        Arguments:
        - ``expected_prefix`` (required): Required URL prefix.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the URL starts with the prefix.

        Example:
        | ${result}= | Generic Wait For URL Starts With | https://example.com/app |
        """
        prefix = str(expected_prefix)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = str(self.web.get_location() or "")
            return actual.lower().startswith(prefix.lower()) if ignore else actual.startswith(prefix)

        self._wait_until(predicate, timeout, f"URL did not start with '{prefix}'")
        return True



    @keyword("Generic Wait For Element Attribute Starts With")
    def generic_wait_for_element_attribute_starts_with(self, element_locator, attribute_name, expected_prefix, timeout=None):
        """Waits until an element's HTML attribute starts with the expected prefix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_prefix`` (required): Required attribute value prefix.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute starts with the prefix.

        Example:
        | ${result}= | Generic Wait For Element Attribute Starts With | //div | class | state- |
        """
        locator = self._strip_locator(element_locator)
        prefix = str(expected_prefix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and str(actual).startswith(prefix)

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' did not start with '{prefix}'")
        return True

    @keyword("Generic Wait For URL Ends With")
    def generic_wait_for_url_ends_with(self, expected_suffix, ignore_case=False, timeout=None):
        """Waits until the current URL ends with the expected suffix.

        Arguments:
        - ``expected_suffix`` (required): Required URL suffix.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the URL ends with the suffix.

        Example:
        | ${result}= | Generic Wait For URL Ends With | /complete |
        """
        suffix = str(expected_suffix)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = str(self.web.get_location() or "")
            return actual.lower().endswith(suffix.lower()) if ignore else actual.endswith(suffix)

        self._wait_until(predicate, timeout, f"URL did not end with '{suffix}'")
        return True



    @keyword("Generic Wait For Element Attribute Not Equals")
    def generic_wait_for_element_attribute_not_equals(self, element_locator, attribute_name, unexpected_value, timeout=None):
        """Waits until an element's attribute is present and does not equal the unexpected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_value`` (required): Attribute value that must no longer match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute differs from the unexpected value.

        Example:
        | ${result}= | Generic Wait For Element Attribute Not Equals | //div | data-state | loading |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and str(actual) != str(unexpected_value)

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' did not change from '{unexpected_value}'")
        return True

    @keyword("Generic Wait For Element Text Starts With")
    def generic_wait_for_element_text_starts_with(self, element_locator, expected_prefix, ignore_case=False, timeout=None):
        """Waits until an element's trimmed visible text starts with the expected prefix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_prefix`` (required): Required text prefix.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element text starts with the prefix.

        Example:
        | ${result}= | Generic Wait For Element Text Starts With | //div | Order |
        """
        locator = self._strip_locator(element_locator)
        prefix = str(expected_prefix)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || '').replace(/\\s+/g, ' ').trim(); }",
                all_elements=False,
            )
            if actual is None:
                return False
            text = str(actual)
            return text.lower().startswith(prefix.lower()) if ignore else text.startswith(prefix)

        self._wait_until(predicate, timeout, f"Element '{locator}' text did not start with '{prefix}'")
        return True



    @keyword("Generic Wait For Element Attribute Ends With")
    def generic_wait_for_element_attribute_ends_with(self, element_locator, attribute_name, expected_suffix, timeout=None):
        """Waits until an element's attribute value ends with the expected suffix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_suffix`` (required): Required suffix of the attribute value.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute ends with the suffix.

        Example:
        | ${result}= | Generic Wait For Element Attribute Ends With | //div | class | active |
        """
        locator = self._strip_locator(element_locator)
        suffix = str(expected_suffix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and str(actual).endswith(suffix)

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' did not end with '{suffix}'")
        return True

    @keyword("Generic Wait For Element Text Ends With")
    def generic_wait_for_element_text_ends_with(self, element_locator, expected_suffix, ignore_case=False, timeout=None):
        """Waits until an element's trimmed visible text ends with the expected suffix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_suffix`` (required): Required text suffix.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element text ends with the suffix.

        Example:
        | ${result}= | Generic Wait For Element Text Ends With | //div | complete |
        """
        locator = self._strip_locator(element_locator)
        suffix = str(expected_suffix)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || '').replace(/\\s+/g, ' ').trim(); }",
                all_elements=False,
            )
            if actual is None:
                return False
            text = str(actual)
            return text.lower().endswith(suffix.lower()) if ignore else text.endswith(suffix)

        self._wait_until(predicate, timeout, f"Element '{locator}' text did not end with '{suffix}'")
        return True



    @keyword("Generic Wait For Element Attribute Contains")
    def generic_wait_for_element_attribute_contains(self, element_locator, attribute_name, expected_substring, timeout=None):
        """Waits until an element's attribute contains the expected substring.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_substring`` (required): Substring expected inside the attribute value.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute contains the substring.

        Example:
        | ${result}= | Generic Wait For Element Attribute Contains | //div | class | active |
        """
        locator = self._strip_locator(element_locator)
        expected = str(expected_substring)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and expected in str(actual)

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' did not contain '{expected}'")
        return True

    @keyword("Generic Wait For Title To Equal")
    def generic_wait_for_title_to_equal(self, expected_title, ignore_case=False, timeout=None):
        """Waits until the page title equals the expected title.

        Arguments:
        - ``expected_title`` (required): Exact expected page title.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        String page title once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Title To Equal | Dashboard |
        """
        expected = str(expected_title)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = str(self.web.get_title() or "")
            matched = actual.lower() == expected.lower() if ignore else actual == expected
            return actual if matched else False

        self._wait_until(predicate, timeout, f"Page title did not equal '{expected}'")
        return self.web.get_title()



    @keyword("Generic Wait For Element Value Equals")
    def generic_wait_for_element_value_equals(self, element_locator, expected_value, timeout=None):
        """Waits until an element's value property equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_value`` (required): Exact expected element value.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value equals the expected value.

        Example:
        | ${result}= | Generic Wait For Element Value Equals | //input | Saudi Arabia |
        """
        locator = self._strip_locator(element_locator)
        expected = str(expected_value)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.value !== undefined ? String(elements.value) : ''; }",
                all_elements=False,
            )
            return actual is not None and str(actual) == expected

        self._wait_until(predicate, timeout, f"Element '{locator}' value did not equal '{expected}'")
        return True

    @keyword("Generic Wait For Element Value Contains")
    def generic_wait_for_element_value_contains(self, element_locator, expected_substring, timeout=None):
        """Waits until an element's value property contains the expected substring.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_substring`` (required): Substring expected inside the element value.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value contains the substring.

        Example:
        | ${result}= | Generic Wait For Element Value Contains | //input | Riyadh |
        """
        locator = self._strip_locator(element_locator)
        expected = str(expected_substring)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.value !== undefined ? String(elements.value) : ''; }",
                all_elements=False,
            )
            return actual is not None and expected in str(actual)

        self._wait_until(predicate, timeout, f"Element '{locator}' value did not contain '{expected}'")
        return True



    @keyword("Generic Wait For Element Value Empty")
    def generic_wait_for_element_value_empty(self, element_locator, timeout=None):
        """Waits until an element's value property is empty or whitespace-only.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value is empty.

        Example:
        | ${result}= | Generic Wait For Element Value Empty | //input |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.value !== undefined ? String(elements.value) : ''; }",
                all_elements=False,
            )
            return actual is not None and str(actual).strip() == ""

        self._wait_until(predicate, timeout, f"Element '{locator}' value did not become empty")
        return True

    @keyword("Generic Wait For Element Value Not Empty")
    def generic_wait_for_element_value_not_empty(self, element_locator, timeout=None):
        """Waits until an element's value property contains non-whitespace text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value is non-empty.

        Example:
        | ${result}= | Generic Wait For Element Value Not Empty | //input |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.value !== undefined ? String(elements.value) : ''; }",
                all_elements=False,
            )
            return actual is not None and str(actual).strip() != ""

        self._wait_until(predicate, timeout, f"Element '{locator}' value did not become non-empty")
        return True



    @keyword("Generic Wait For Element Attribute Not Starts With")
    def generic_wait_for_element_attribute_not_starts_with(self, element_locator, attribute_name, unexpected_prefix, timeout=None):
        """Waits until an element's attribute no longer starts with the unexpected prefix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_prefix`` (required): Prefix that the attribute must no longer start with.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute differs from or lacks the unexpected prefix.

        Example:
        | ${result}= | Generic Wait For Element Attribute Not Starts With | //div | class | loading- |
        """
        locator = self._strip_locator(element_locator)
        prefix = str(unexpected_prefix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and not str(actual).startswith(prefix)

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' still started with '{prefix}'")
        return True

    @keyword("Generic Wait For Element Text Not Starts With")
    def generic_wait_for_element_text_not_starts_with(self, element_locator, unexpected_prefix, ignore_case=False, timeout=None):
        """Waits until an element's trimmed text no longer starts with the unexpected prefix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``unexpected_prefix`` (required): Prefix that the element text must no longer start with.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element text no longer starts with the prefix.

        Example:
        | ${result}= | Generic Wait For Element Text Not Starts With | //div | Loading |
        """
        locator = self._strip_locator(element_locator)
        prefix = str(unexpected_prefix)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || '').replace(/\\s+/g, ' ').trim(); }",
                all_elements=False,
            )
            if actual is None:
                return False
            text = str(actual)
            starts = text.lower().startswith(prefix.lower()) if ignore else text.startswith(prefix)
            return not starts

        self._wait_until(predicate, timeout, f"Element '{locator}' text still started with '{prefix}'")
        return True



    @keyword("Generic Wait For Element Attribute Not Ends With")
    def generic_wait_for_element_attribute_not_ends_with(self, element_locator, attribute_name, unexpected_suffix, timeout=None):
        """Waits until an element's attribute no longer ends with the unexpected suffix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_suffix`` (required): Suffix that the attribute must no longer end with.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute differs from or lacks the unexpected suffix.

        Example:
        | ${result}= | Generic Wait For Element Attribute Not Ends With | //div | class | -loading |
        """
        locator = self._strip_locator(element_locator)
        suffix = str(unexpected_suffix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and not str(actual).endswith(suffix)

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' still ended with '{suffix}'")
        return True

    @keyword("Generic Wait For Element Text Not Ends With")
    def generic_wait_for_element_text_not_ends_with(self, element_locator, unexpected_suffix, ignore_case=False, timeout=None):
        """Waits until an element's trimmed text no longer ends with the unexpected suffix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``unexpected_suffix`` (required): Suffix that the element text must no longer end with.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element text no longer ends with the suffix.

        Example:
        | ${result}= | Generic Wait For Element Text Not Ends With | //div | Loading... |
        """
        locator = self._strip_locator(element_locator)
        suffix = str(unexpected_suffix)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || '').replace(/\\s+/g, ' ').trim(); }",
                all_elements=False,
            )
            if actual is None:
                return False
            text = str(actual)
            ends = text.lower().endswith(suffix.lower()) if ignore else text.endswith(suffix)
            return not ends

        self._wait_until(predicate, timeout, f"Element '{locator}' text still ended with '{suffix}'")
        return True

    @keyword("Generic Wait For Element Attribute Matches Regex")
    def generic_wait_for_element_attribute_matches_regex(self, element_locator, attribute_name, pattern, timeout=None):
        """Waits until an element's attribute value matches a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``pattern`` (required): Regular expression pattern that the attribute value must match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute matches the pattern.

        Example:
        | ${result}= | Generic Wait For Element Attribute Matches Regex | //div | class | ^btn-\\d+$ |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and re.search(str(pattern), str(actual)) is not None

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' did not match '{pattern}'")
        return True

    @keyword("Generic Wait For Element Text Matches Regex")
    def generic_wait_for_element_text_matches_regex(self, element_locator, pattern, ignore_case=False, timeout=None):
        """Waits until an element's trimmed text matches a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``pattern`` (required): Regular expression pattern that the element text must match.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element text matches the pattern.

        Example:
        | ${result}= | Generic Wait For Element Text Matches Regex | //div | ^Saved \\d+ items?$ |
        """
        locator = self._strip_locator(element_locator)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || '').replace(/\\s+/g, ' ').trim(); }",
                all_elements=False,
            )
            return actual is not None and re.search(str(pattern), str(actual), flags) is not None

        self._wait_until(predicate, timeout, f"Element '{locator}' text did not match '{pattern}'")
        return True

    @keyword("Generic Wait For Element Value Matches Regex")
    def generic_wait_for_element_value_matches_regex(self, element_locator, pattern, ignore_case=False, timeout=None):
        """Waits until an element's value matches a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``pattern`` (required): Regular expression pattern that the value must match.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value matches the pattern.

        Example:
        | ${result}= | Generic Wait For Element Value Matches Regex | //input | ^[0-9]{4}$ |
        """
        locator = self._strip_locator(element_locator)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            return actual is not None and re.search(str(pattern), str(actual), flags) is not None

        self._wait_until(predicate, timeout, f"Element '{locator}' value did not match '{pattern}'")
        return True

    @keyword("Generic Wait For Element Value Not Empty")
    def generic_wait_for_element_value_not_empty(self, element_locator, timeout=None):
        """Waits until an input/textarea/select element has a non-empty value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the field element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value is non-empty.

        Example:
        | ${result}= | Generic Wait For Element Value Not Empty | //input |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            return actual is not None and str(actual).strip() != ""

        self._wait_until(predicate, timeout, f"Element '{locator}' value remained empty")
        return True

    @keyword("Generic Wait For Element Value Not Equals")
    def generic_wait_for_element_value_not_equals(self, element_locator, unexpected_value, timeout=None):
        """Waits until an element's value differs from the unexpected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``unexpected_value`` (required): Value that the element must no longer equal.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value differs from the unexpected value.

        Example:
        | ${result}= | Generic Wait For Element Value Not Equals | //input | Loading |
        """
        locator = self._strip_locator(element_locator)
        unexpected = str(unexpected_value)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            return actual is not None and str(actual) != unexpected

        self._wait_until(predicate, timeout, f"Element '{locator}' value remained '{unexpected}'")
        return True

    @keyword("Generic Wait For Element Text Not Empty")
    def generic_wait_for_element_text_not_empty(self, element_locator, timeout=None):
        """Waits until an element's trimmed visible text is non-empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element text is non-empty.

        Example:
        | ${result}= | Generic Wait For Element Text Not Empty | //div |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || ''); }",
                all_elements=False,
            )
            return actual is not None and str(actual).strip() != ""

        self._wait_until(predicate, timeout, f"Element '{locator}' text remained empty")
        return True

    @keyword("Generic Wait For Element Value Length At Least")
    def generic_wait_for_element_value_length_at_least(self, element_locator, minimum_length, timeout=None):
        """Waits until an element's value length is at least the minimum number of characters.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``minimum_length`` (required): Minimum required character length.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value length reaches the minimum.

        Example:
        | ${result}= | Generic Wait For Element Value Length At Least | //input | 3 |
        """
        locator = self._strip_locator(element_locator)
        wanted = int(minimum_length)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            return actual is not None and len(str(actual)) >= wanted

        self._wait_until(predicate, timeout, f"Element '{locator}' value length remained below {wanted}")
        return True

    @keyword("Generic Wait For Element Value Length At Most")
    def generic_wait_for_element_value_length_at_most(self, element_locator, maximum_length, timeout=None):
        """Waits until an element's value length is at most the maximum number of characters.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``maximum_length`` (required): Maximum allowed character length.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value length is at most the maximum.

        Example:
        | ${result}= | Generic Wait For Element Value Length At Most | //input | 10 |
        """
        locator = self._strip_locator(element_locator)
        limit = int(maximum_length)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            return actual is not None and len(str(actual)) <= limit

        self._wait_until(predicate, timeout, f"Element '{locator}' value length remained above {limit}")
        return True

    @keyword("Generic Wait For Element Attribute Length At Least")
    def generic_wait_for_element_attribute_length_at_least(self, element_locator, attribute_name, minimum_length, timeout=None):
        """Waits until an element's attribute value length is at least the minimum.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``minimum_length`` (required): Minimum required attribute value length.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute length reaches the minimum.

        Example:
        | ${result}= | Generic Wait For Element Attribute Length At Least | //input | value | 3 |
        """
        locator = self._strip_locator(element_locator)
        wanted = int(minimum_length)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } const value = elements.getAttribute(String(arg[0])); return value === null ? null : String(value); }",
                arg=[attribute_name],
                all_elements=False,
            )
            return actual is not None and len(str(actual)) >= wanted

        self._wait_until(predicate, timeout, f"Element '{locator}' attribute '{attribute_name}' length remained below {wanted}")
        return True

    @keyword("Generic Wait For Element Attribute Length At Most")
    def generic_wait_for_element_attribute_length_at_most(self, element_locator, attribute_name, maximum_length, timeout=None):
        """Waits until an element's attribute value length is at most the maximum.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``maximum_length`` (required): Maximum allowed attribute value length.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute length is at most the maximum.

        Example:
        | ${result}= | Generic Wait For Element Attribute Length At Most | //input | value | 20 |
        """
        locator = self._strip_locator(element_locator)
        limit = int(maximum_length)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } const value = elements.getAttribute(String(arg[0])); return value === null ? '' : String(value); }",
                arg=[attribute_name],
                all_elements=False,
            )
            return actual is not None and len(str(actual)) <= limit

        self._wait_until(predicate, timeout, f"Element '{locator}' attribute '{attribute_name}' length remained above {limit}")
        return True

    @keyword("Generic Wait For Element Value Length Equals")
    def generic_wait_for_element_value_length_equals(self, element_locator, expected_length, timeout=None):
        """Waits until an element's value length equals the expected number of characters.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``expected_length`` (required): Exact expected character length.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the value length matches the expected length.

        Example:
        | ${result}= | Generic Wait For Element Value Length Equals | //input | 6 |
        """
        locator = self._strip_locator(element_locator)
        wanted = int(expected_length)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            return actual is not None and len(str(actual)) == wanted

        self._wait_until(predicate, timeout, f"Element '{locator}' value length did not equal {wanted}")
        return True

    @keyword("Generic Wait For Element Attribute Length Equals")
    def generic_wait_for_element_attribute_length_equals(self, element_locator, attribute_name, expected_length, timeout=None):
        """Waits until an element's attribute value length equals the expected number of characters.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_length`` (required): Exact expected attribute value length.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute length matches the expected length.

        Example:
        | ${result}= | Generic Wait For Element Attribute Length Equals | //input | value | 6 |
        """
        locator = self._strip_locator(element_locator)
        wanted = int(expected_length)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } const value = elements.getAttribute(String(arg[0])); return value === null ? null : String(value); }",
                arg=[attribute_name],
                all_elements=False,
            )
            return actual is not None and len(str(actual)) == wanted

        self._wait_until(predicate, timeout, f"Element '{locator}' attribute '{attribute_name}' length did not equal {wanted}")
        return True

    @keyword("Generic Wait For Element Text Length Equals")
    def generic_wait_for_element_text_length_equals(self, element_locator, expected_length, timeout=None):
        """Waits until an element's trimmed visible text length equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_length`` (required): Exact expected character length.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element text length matches the expected length.

        Example:
        | ${result}= | Generic Wait For Element Text Length Equals | //div | 5 |
        """
        locator = self._strip_locator(element_locator)
        wanted = int(expected_length)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || ''); }",
                all_elements=False,
            )
            return actual is not None and len(str(actual).strip()) == wanted

        self._wait_until(predicate, timeout, f"Element '{locator}' text length did not equal {wanted}")
        return True

    @keyword("Generic Wait For Element Attribute Length Not Equals")
    def generic_wait_for_element_attribute_length_not_equals(self, element_locator, attribute_name, unexpected_length, timeout=None):
        """Waits until an element's attribute value length differs from the unexpected length.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_length`` (required): Attribute length that must no longer match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the attribute length differs from the unexpected length.

        Example:
        | ${result}= | Generic Wait For Element Attribute Length Not Equals | //input | value | 0 |
        """
        locator = self._strip_locator(element_locator)
        unexpected = int(unexpected_length)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } const value = elements.getAttribute(String(arg[0])); return value === null ? '' : String(value); }",
                arg=[attribute_name],
                all_elements=False,
            )
            return actual is not None and len(str(actual)) != unexpected

        self._wait_until(predicate, timeout, f"Element '{locator}' attribute '{attribute_name}' length remained {unexpected}")
        return True

    @keyword("Generic Wait For Element Text Length Not Equals")
    def generic_wait_for_element_text_length_not_equals(self, element_locator, unexpected_length, timeout=None):
        """Waits until an element's trimmed visible text length differs from the unexpected length.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``unexpected_length`` (required): Text length that must no longer match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element text length differs from the unexpected length.

        Example:
        | ${result}= | Generic Wait For Element Text Length Not Equals | //div | 0 |
        """
        locator = self._strip_locator(element_locator)
        unexpected = int(unexpected_length)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || ''); }",
                all_elements=False,
            )
            return actual is not None and len(str(actual).strip()) != unexpected

        self._wait_until(predicate, timeout, f"Element '{locator}' text length remained {unexpected}")
        return True

    @keyword("Generic Wait For Element Value Length Not Equals")
    def generic_wait_for_element_value_length_not_equals(self, element_locator, unexpected_length, timeout=None):
        """Waits until an element's value length differs from the unexpected length.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``unexpected_length`` (required): Value length that must no longer match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value length differs from the unexpected length.

        Example:
        | ${result}= | Generic Wait For Element Value Length Not Equals | //input | 0 |
        """
        locator = self._strip_locator(element_locator)
        unexpected = int(unexpected_length)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            return actual is not None and len(str(actual)) != unexpected

        self._wait_until(predicate, timeout, f"Element '{locator}' value length remained {unexpected}")
        return True

    @keyword("Generic Wait For Element Class Count At Least")
    def generic_wait_for_element_class_count_at_least(self, element_locator, minimum_count, timeout=None):
        """Waits until an element has at least the minimum number of CSS classes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``minimum_count`` (required): Minimum required number of classes.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element class count reaches the minimum.

        Example:
        | ${result}= | Generic Wait For Element Class Count At Least | //div | 2 |
        """
        locator = self._strip_locator(element_locator)
        wanted = int(minimum_count)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return Array.from(elements.classList || []).length; }",
                all_elements=False,
            )
            return actual is not None and int(actual) >= wanted

        self._wait_until(predicate, timeout, f"Element '{locator}' class count remained below {wanted}")
        return True

    @keyword("Generic Wait For Element Class Count At Most")
    def generic_wait_for_element_class_count_at_most(self, element_locator, maximum_count, timeout=None):
        """Waits until an element has at most the maximum number of CSS classes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``maximum_count`` (required): Maximum allowed number of classes.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element class count is at most the maximum.

        Example:
        | ${result}= | Generic Wait For Element Class Count At Most | //div | 3 |
        """
        locator = self._strip_locator(element_locator)
        limit = int(maximum_count)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return Array.from(elements.classList || []).length; }",
                all_elements=False,
            )
            return actual is not None and int(actual) <= limit

        self._wait_until(predicate, timeout, f"Element '{locator}' class count remained above {limit}")
        return True

    @keyword("Generic Wait For Element Class Name Contains")
    def generic_wait_for_element_class_name_contains(self, element_locator, class_fragment, timeout=None):
        """Waits until the element's full class name string contains the given fragment.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``class_fragment`` (required): Substring expected inside the element's class attribute.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the class name contains the fragment.

        Example:
        | ${result}= | Generic Wait For Element Class Name Contains | //div | btn-primary |
        """
        locator = self._strip_locator(element_locator)
        needle = str(class_fragment)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || ''); }",
                all_elements=False,
            )
            return actual is not None and needle in str(actual)

        self._wait_until(predicate, timeout, f"Element '{locator}' class name did not contain '{class_fragment}'")
        return True

    @keyword("Generic Wait For Element Count Not Equals")
    def generic_wait_for_element_count_not_equals(self, element_locator, unexpected_count, timeout=None):
        """Waits until the matching element count differs from the unexpected count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target elements.
        - ``unexpected_count`` (required): Count that must no longer match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element count differs from the unexpected count.

        Example:
        | ${result}= | Generic Wait For Element Count Not Equals | //div | 0 |
        """
        self.generic_wait_for_element_count(element_locator, unexpected_count, operator="!=", timeout=timeout)
        return True

    @keyword("Generic Wait For Element Value Not Matches Regex")
    def generic_wait_for_element_value_not_matches_regex(self, element_locator, pattern, ignore_case=False, timeout=None):
        """Waits until an element's value does not match a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``pattern`` (required): Regular expression pattern that the value must not match.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value does not match the pattern.

        Example:
        | ${result}= | Generic Wait For Element Value Not Matches Regex | //input | ^error |
        """
        locator = self._strip_locator(element_locator)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            return actual is not None and re.search(str(pattern), str(actual), flags) is None

        self._wait_until(predicate, timeout, f"Element '{locator}' value stayed matching '{pattern}'")
        return True

    @keyword("Generic Wait For Element Class Name Not Contains")
    def generic_wait_for_element_class_name_not_contains(self, element_locator, class_fragment, timeout=None):
        """Waits until the element's full class name string does not contain the given fragment.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``class_fragment`` (required): Substring expected to be absent from the element's class attribute.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the class name no longer contains the fragment.

        Example:
        | ${result}= | Generic Wait For Element Class Name Not Contains | //div | loading |
        """
        locator = self._strip_locator(element_locator)
        needle = str(class_fragment)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || ''); }",
                all_elements=False,
            )
            return actual is not None and needle not in str(actual)

        self._wait_until(predicate, timeout, f"Element '{locator}' class name still contained '{class_fragment}'")
        return True

    @keyword("Generic Wait For Element Class Name Matches Regex")
    def generic_wait_for_element_class_name_matches_regex(self, element_locator, pattern, ignore_case=False, timeout=None):
        """Waits until the element's full class name string matches a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``pattern`` (required): Regular expression expected to match the element's class name.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the class name matches the pattern.

        Example:
        | ${result}= | Generic Wait For Element Class Name Matches Regex | //div | active$ |
        """
        locator = self._strip_locator(element_locator)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || ''); }",
                all_elements=False,
            )
            return actual is not None and re.search(str(pattern), str(actual), flags) is not None

        self._wait_until(predicate, timeout, f"Element '{locator}' class name did not match '{pattern}'")
        return True

    @keyword("Generic Wait For Element Value Not Contains")
    def generic_wait_for_element_value_not_contains(self, element_locator, unexpected_substring, ignore_case=False, timeout=None):
        """Waits until an element's value does not contain the unexpected substring.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``unexpected_substring`` (required): Substring that must not appear in the element value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the element value does not contain the substring.

        Example:
        | ${result}= | Generic Wait For Element Value Not Contains | //input | error |
        """
        locator = self._strip_locator(element_locator)
        needle = str(unexpected_substring)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            if actual is None:
                return False
            if self._bool(ignore_case):
                return needle.lower() not in str(actual).lower()
            return needle not in str(actual)

        self._wait_until(predicate, timeout, f"Element '{locator}' value still contained '{unexpected_substring}'")
        return True

    @keyword("Generic Wait For Element Class Count Equals")
    def generic_wait_for_element_class_count_equals(self, element_locator, expected_count, timeout=None):
        """Waits until an element has exactly the expected number of CSS classes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_count`` (required): Exact expected number of CSS classes.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element class count equals the expected count.

        Example:
        | ${result}= | Generic Wait For Element Class Count Equals | //div | 3 |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || '').trim().split(/\\s+/).filter(Boolean).length; }",
                all_elements=False,
            )
            return actual is not None and int(actual) == int(expected_count)

        self._wait_until(predicate, timeout, f"Element '{locator}' class count did not equal {expected_count}")
        return True

    @keyword("Generic Wait For Element Text Length Not Empty")
    def generic_wait_for_element_text_length_not_empty(self, element_locator, timeout=None):
        """Waits until an element's stripped visible text is non-empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element text length is greater than zero.

        Example:
        | ${result}= | Generic Wait For Element Text Length Not Empty | //h1 |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || '').trim().length; }",
                all_elements=False,
            )
            return actual is not None and int(actual) > 0

        self._wait_until(predicate, timeout, f"Element '{locator}' text stayed empty")
        return True

    @keyword("Generic Wait For Element Text Equals")
    def generic_wait_for_element_text_equals(self, element_locator, expected_text, ignore_case=False, timeout=None):
        """Waits until an element's normalized visible text equals the expected text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_text`` (required): Exact expected normalized text.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element text equals the expected text.

        Example:
        | ${result}= | Generic Wait For Element Text Equals | //h1 | Welcome |
        """
        locator = self._strip_locator(element_locator)
        expected = " ".join(str(expected_text).split())
        if self._bool(ignore_case):
            expected = expected.lower()

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || '').replace(/\\s+/g, ' ').trim(); }",
                all_elements=False,
            )
            if actual is None:
                return False
            value = str(actual).lower() if self._bool(ignore_case) else str(actual)
            return value == expected

        self._wait_until(predicate, timeout, f"Element '{locator}' text did not equal '{expected_text}'")
        return True

    @keyword("Generic Wait For Element Class Count Not Equals")
    def generic_wait_for_element_class_count_not_equals(self, element_locator, unexpected_count, timeout=None):
        """Waits until an element's CSS class count differs from the unexpected count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``unexpected_count`` (required): Class count that must no longer match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element class count differs from the unexpected count.

        Example:
        | ${result}= | Generic Wait For Element Class Count Not Equals | //div | 1 |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || '').trim().split(/\\s+/).filter(Boolean).length; }",
                all_elements=False,
            )
            return actual is not None and int(actual) != int(unexpected_count)

        self._wait_until(predicate, timeout, f"Element '{locator}' class count stayed {unexpected_count}")
        return True

    @keyword("Generic Wait For Element Class Name Not Matches Regex")
    def generic_wait_for_element_class_name_not_matches_regex(self, element_locator, pattern, ignore_case=False, timeout=None):
        """Waits until the element's full class name string does not match a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``pattern`` (required): Regular expression that must not match the class name.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the class name does not match the pattern.

        Example:
        | ${result}= | Generic Wait For Element Class Name Not Matches Regex | //div | loading |
        """
        locator = self._strip_locator(element_locator)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || ''); }",
                all_elements=False,
            )
            return actual is not None and re.search(str(pattern), str(actual), flags) is None

        self._wait_until(predicate, timeout, f"Element '{locator}' class name stayed matching '{pattern}'")
        return True

    @keyword("Generic Wait For Element Value Contains Ignore Case")
    def generic_wait_for_element_value_contains_ignore_case(self, element_locator, expected_substring, timeout=None):
        """Waits until an element's value contains the expected substring ignoring case.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``expected_substring`` (required): Substring expected in the element value, case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element value contains the substring ignoring case.

        Example:
        | ${result}= | Generic Wait For Element Value Contains Ignore Case | //input | ready |
        """
        locator = self._strip_locator(element_locator)
        needle = str(expected_substring).lower()

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            return actual is not None and needle in str(actual).lower()

        self._wait_until(predicate, timeout, f"Element '{locator}' value did not contain '{expected_substring}' ignoring case")
        return True

    @keyword("Generic Wait For Element Class Name Starts With")
    def generic_wait_for_element_class_name_starts_with(self, element_locator, class_prefix, timeout=None):
        """Waits until the element's full class name string starts with the expected prefix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``class_prefix`` (required): Prefix expected at the start of the element class attribute.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the class name starts with the prefix.

        Example:
        | ${result}= | Generic Wait For Element Class Name Starts With | //div | state- |
        """
        locator = self._strip_locator(element_locator)
        prefix = str(class_prefix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || ''); }",
                all_elements=False,
            )
            return actual is not None and str(actual).startswith(prefix)

        self._wait_until(predicate, timeout, f"Element '{locator}' class name did not start with '{class_prefix}'")
        return True

    @keyword("Generic Wait For Element Text Not Equals")
    def generic_wait_for_element_text_not_equals(self, element_locator, unexpected_text, ignore_case=False, timeout=None):
        """Waits until an element's normalized visible text differs from the unexpected text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``unexpected_text`` (required): Text that must no longer equal the element text.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element text differs from the unexpected text.

        Example:
        | ${result}= | Generic Wait For Element Text Not Equals | //h1 | Loading... |
        """
        locator = self._strip_locator(element_locator)
        unexpected = " ".join(str(unexpected_text).split())
        if self._bool(ignore_case):
            unexpected = unexpected.lower()

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || '').replace(/\\s+/g, ' ').trim(); }",
                all_elements=False,
            )
            if actual is None:
                return False
            value = str(actual).lower() if self._bool(ignore_case) else str(actual)
            return value != unexpected

        self._wait_until(predicate, timeout, f"Element '{locator}' text stayed equal to '{unexpected_text}'")
        return True

    @keyword("Generic Wait For Element Class Name Ends With")
    def generic_wait_for_element_class_name_ends_with(self, element_locator, class_suffix, timeout=None):
        """Waits until the element's full class name string ends with the expected suffix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``class_suffix`` (required): Suffix expected at the end of the element class attribute.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the class name ends with the suffix.

        Example:
        | ${result}= | Generic Wait For Element Class Name Ends With | //div | -active |
        """
        locator = self._strip_locator(element_locator)
        suffix = str(class_suffix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || ''); }",
                all_elements=False,
            )
            return actual is not None and str(actual).endswith(suffix)

        self._wait_until(predicate, timeout, f"Element '{locator}' class name did not end with '{class_suffix}'")
        return True

    @keyword("Generic Wait For Element Value Starts With")
    def generic_wait_for_element_value_starts_with(self, element_locator, expected_prefix, ignore_case=False, timeout=None):
        """Waits until an element's value starts with the expected prefix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``expected_prefix`` (required): Prefix expected at the start of the element value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element value starts with the prefix.

        Example:
        | ${result}= | Generic Wait For Element Value Starts With | //input | +966 |
        """
        locator = self._strip_locator(element_locator)
        prefix = str(expected_prefix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            if actual is None:
                return False
            value = str(actual)
            return value.lower().startswith(prefix.lower()) if self._bool(ignore_case) else value.startswith(prefix)

        self._wait_until(predicate, timeout, f"Element '{locator}' value did not start with '{expected_prefix}'")
        return True

    @keyword("Generic Wait For Element Class Name Not Ends With")
    def generic_wait_for_element_class_name_not_ends_with(self, element_locator, class_suffix, timeout=None):
        """Waits until the element's full class name string does not end with the suffix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``class_suffix`` (required): Suffix that must not end the element class attribute.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the class name does not end with the suffix.

        Example:
        | ${result}= | Generic Wait For Element Class Name Not Ends With | //div | -disabled |
        """
        locator = self._strip_locator(element_locator)
        suffix = str(class_suffix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || ''); }",
                all_elements=False,
            )
            return actual is not None and not str(actual).endswith(suffix)

        self._wait_until(predicate, timeout, f"Element '{locator}' class name did not stop ending with '{class_suffix}'")
        return True

    @keyword("Generic Wait For Element Value Ends With")
    def generic_wait_for_element_value_ends_with(self, element_locator, expected_suffix, ignore_case=False, timeout=None):
        """Waits until an element's value ends with the expected suffix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``expected_suffix`` (required): Suffix expected at the end of the element value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element value ends with the suffix.

        Example:
        | ${result}= | Generic Wait For Element Value Ends With | //input | @example.com |
        """
        locator = self._strip_locator(element_locator)
        suffix = str(expected_suffix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            if actual is None:
                return False
            value = str(actual)
            return value.lower().endswith(suffix.lower()) if self._bool(ignore_case) else value.endswith(suffix)

        self._wait_until(predicate, timeout, f"Element '{locator}' value did not end with '{expected_suffix}'")
        return True

    @keyword("Generic Wait For Element Value Not Starts With")
    def generic_wait_for_element_value_not_starts_with(self, element_locator, unexpected_prefix, ignore_case=False, timeout=None):
        """Waits until an element's value does not start with the unexpected prefix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``unexpected_prefix`` (required): Prefix that must not start the element value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element value does not start with the prefix.

        Example:
        | ${result}= | Generic Wait For Element Value Not Starts With | //input | Error: |
        """
        locator = self._strip_locator(element_locator)
        prefix = str(unexpected_prefix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            if actual is None:
                return False
            value = str(actual)
            return not (value.lower().startswith(prefix.lower()) if self._bool(ignore_case) else value.startswith(prefix))

        self._wait_until(predicate, timeout, f"Element '{locator}' value did not stop starting with '{unexpected_prefix}'")
        return True

    @keyword("Generic Wait For Element Class Name Not Starts With")
    def generic_wait_for_element_class_name_not_starts_with(self, element_locator, class_prefix, timeout=None):
        """Waits until the element's full class name string does not start with the prefix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``class_prefix`` (required): Prefix that must not start the element class attribute.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the class name does not start with the prefix.

        Example:
        | ${result}= | Generic Wait For Element Class Name Not Starts With | //div | disabled- |
        """
        locator = self._strip_locator(element_locator)
        prefix = str(class_prefix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || ''); }",
                all_elements=False,
            )
            return actual is not None and not str(actual).startswith(prefix)

        self._wait_until(predicate, timeout, f"Element '{locator}' class name did not stop starting with '{class_prefix}'")
        return True

    @keyword("Generic Wait For Element Attribute Exists")
    def generic_wait_for_element_attribute_exists(self, element_locator, attribute_name, timeout=None):
        """Waits until an element exists and has the specified HTML attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name that must exist.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the attribute exists on the element.

        Example:
        | ${result}= | Generic Wait For Element Attribute Exists | //div | data-state |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' did not appear on '{locator}'")
        return True

    @keyword("Generic Wait For Element Attribute Empty")
    def generic_wait_for_element_attribute_empty(self, element_locator, attribute_name, timeout=None):
        """Waits until an element's HTML attribute exists and is empty or whitespace-only.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name that must become empty.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the attribute exists and is empty.

        Example:
        | ${result}= | Generic Wait For Element Attribute Empty | //input | value |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and str(actual).strip() == ""

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' did not become empty")
        return True

    @keyword("Generic Wait For Element Attribute Not Empty")
    def generic_wait_for_element_attribute_not_empty(self, element_locator, attribute_name, timeout=None):
        """Waits until an element's HTML attribute exists and is non-empty.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name that must become non-empty.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the attribute exists and is non-empty.

        Example:
        | ${result}= | Generic Wait For Element Attribute Not Empty | //input | value |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and str(actual).strip() != ""

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' did not become non-empty")
        return True

    @keyword("Generic Wait For Element Style Not Contains")
    def generic_wait_for_element_style_not_contains(self, element_locator, property_name, unexpected_value, ignore_case=False, timeout=None):
        """Waits until a computed CSS property no longer contains the unexpected substring.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``property_name`` (required): Computed CSS property name, for example ``display`` or ``color``.
        - ``unexpected_value`` (required): Substring that must no longer appear in the property value.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the computed CSS property no longer contains the substring.

        Example:
        | ${result}= | Generic Wait For Element Style Not Contains | //div | display | none |
        """
        locator = self._strip_locator(element_locator)
        needle = str(unexpected_value)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).getPropertyValue(String(arg[0])) || ''); }",
                arg=[str(property_name)],
                all_elements=False,
            )
            left = str(actual or "")
            present = needle.lower() in left.lower() if ignore else needle in left
            return not present

        self._wait_until(predicate, timeout, f"Style '{property_name}' on '{locator}' still contained '{needle}'")
        return True

    @keyword("Generic Wait For Element Value Not Ends With")
    def generic_wait_for_element_value_not_ends_with(self, element_locator, unexpected_suffix, ignore_case=False, timeout=None):
        """Waits until an element's value does not end with the unexpected suffix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``unexpected_suffix`` (required): Suffix that must not end the element value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element value does not end with the suffix.

        Example:
        | ${result}= | Generic Wait For Element Value Not Ends With | //input | Error |
        """
        locator = self._strip_locator(element_locator)
        suffix = str(unexpected_suffix)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            if actual is None:
                return False
            value = str(actual)
            return not (value.lower().endswith(suffix.lower()) if self._bool(ignore_case) else value.endswith(suffix))

        self._wait_until(predicate, timeout, f"Element '{locator}' value did not stop ending with '{unexpected_suffix}'")
        return True

    @keyword("Generic Wait For Element Style Equals")
    def generic_wait_for_element_style_equals(self, element_locator, property_name, expected_value, ignore_case=False, timeout=None):
        """Waits until a computed CSS property equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``property_name`` (required): Computed CSS property name, for example ``display`` or ``color``.
        - ``expected_value`` (required): Expected computed property value.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` when the computed CSS property equals the expected value.

        Example:
        | ${result}= | Generic Wait For Element Style Equals | //div | display | block |
        """
        locator = self._strip_locator(element_locator)
        expected = str(expected_value)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).getPropertyValue(String(arg[0])) || ''); }",
                arg=[str(property_name)],
                all_elements=False,
            )
            left = str(actual or "")
            return left.lower() == expected.lower() if ignore else left == expected

        self._wait_until(predicate, timeout, f"Style '{property_name}' on '{locator}' did not equal '{expected}'")
        return True

    @keyword("Generic Wait For Element Attribute One Of")
    def generic_wait_for_element_attribute_one_of(self, element_locator, attribute_name, expected_values, ignore_case=False, timeout=None):
        """Waits until an element's HTML attribute equals one of the expected values.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_values`` (required): List or iterable of acceptable attribute values.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the attribute matches one of the expected values.

        Example:
        | ${result}= | Generic Wait For Element Attribute One Of | //div | data-state | ${{ ['ready', 'done'] }} |
        """
        locator = self._strip_locator(element_locator)
        values = list(expected_values) if isinstance(expected_values, (list, tuple, set)) else [expected_values]
        expected_set = {str(value).lower() for value in values} if self._bool(ignore_case) else {str(value) for value in values}

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            if actual is None:
                return False
            candidate = str(actual).lower() if self._bool(ignore_case) else str(actual)
            return candidate in expected_set

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' did not match one of {values}")
        return True

    @keyword("Generic Wait For Element Class Name One Of")
    def generic_wait_for_element_class_name_one_of(self, element_locator, expected_classes, ignore_case=False, timeout=None):
        """Waits until an element's full class name string equals one of the expected values.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_classes`` (required): List or iterable of acceptable class name strings.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element class name matches one of the expected values.

        Example:
        | ${result}= | Generic Wait For Element Class Name One Of | //div | ${{ ['active', 'btn active'] }} |
        """
        locator = self._strip_locator(element_locator)
        values = list(expected_classes) if isinstance(expected_classes, (list, tuple, set)) else [expected_classes]
        expected_set = {str(value).lower() for value in values} if self._bool(ignore_case) else {str(value) for value in values}

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || ''); }",
                all_elements=False,
            )
            if actual is None:
                return False
            candidate = str(actual).lower() if self._bool(ignore_case) else str(actual)
            return candidate in expected_set

        self._wait_until(predicate, timeout, f"Element '{locator}' class name did not match one of {values}")
        return True

    @keyword("Generic Wait For Element Value One Of")
    def generic_wait_for_element_value_one_of(self, element_locator, expected_values, ignore_case=False, timeout=None):
        """Waits until an element's value equals one of the expected values.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``expected_values`` (required): List or iterable of acceptable element values.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element value matches one of the expected values.

        Example:
        | ${result}= | Generic Wait For Element Value One Of | //input | ${{ ['active', 'ready'] }} |
        """
        locator = self._strip_locator(element_locator)
        values = list(expected_values) if isinstance(expected_values, (list, tuple, set)) else [expected_values]
        expected_set = {str(value).lower() for value in values} if self._bool(ignore_case) else {str(value) for value in values}

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            if actual is None:
                return False
            candidate = str(actual).lower() if self._bool(ignore_case) else str(actual)
            return candidate in expected_set

        self._wait_until(predicate, timeout, f"Element '{locator}' value did not match one of {values}")
        return True

    @keyword("Generic Wait For Element Attribute Not One Of")
    def generic_wait_for_element_attribute_not_one_of(self, element_locator, attribute_name, unexpected_values, ignore_case=False, timeout=None):
        """Waits until an element's HTML attribute exists and is not one of the unexpected values.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_values`` (required): List or iterable of attribute values that must no longer match.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the attribute exists and is not one of the unexpected values.

        Example:
        | ${result}= | Generic Wait For Element Attribute Not One Of | //div | data-state | ${{ ['loading', 'pending'] }} |
        """
        locator = self._strip_locator(element_locator)
        values = list(unexpected_values) if isinstance(unexpected_values, (list, tuple, set)) else [unexpected_values]
        blocked = {str(value).lower() for value in values} if self._bool(ignore_case) else {str(value) for value in values}

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            if actual is None:
                return False
            candidate = str(actual).lower() if self._bool(ignore_case) else str(actual)
            return candidate not in blocked

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' is still one of {values}")
        return True

    @keyword("Generic Wait For Element Value Not One Of")
    def generic_wait_for_element_value_not_one_of(self, element_locator, unexpected_values, ignore_case=False, timeout=None):
        """Waits until an element's value is not one of the unexpected values.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the input/textarea/select element.
        - ``unexpected_values`` (required): List or iterable of element values that must no longer match.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element value is not one of the unexpected values.

        Example:
        | ${result}= | Generic Wait For Element Value Not One Of | //input | ${{ ['loading', 'pending'] }} |
        """
        locator = self._strip_locator(element_locator)
        values = list(unexpected_values) if isinstance(unexpected_values, (list, tuple, set)) else [unexpected_values]
        blocked = {str(value).lower() for value in values} if self._bool(ignore_case) else {str(value) for value in values}

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.value !== undefined ? elements.value : ''); }",
                all_elements=False,
            )
            if actual is None:
                return False
            candidate = str(actual).lower() if self._bool(ignore_case) else str(actual)
            return candidate not in blocked

        self._wait_until(predicate, timeout, f"Element '{locator}' value is still one of {values}")
        return True

    @keyword("Generic Wait For Element Class Name Not One Of")
    def generic_wait_for_element_class_name_not_one_of(self, element_locator, unexpected_classes, ignore_case=False, timeout=None):
        """Waits until an element's full class name string is not one of the unexpected values.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``unexpected_classes`` (required): List or iterable of class name strings that must no longer match.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element class name is not one of the unexpected values.

        Example:
        | ${result}= | Generic Wait For Element Class Name Not One Of | //div | ${{ ['loading', 'disabled'] }} |
        """
        locator = self._strip_locator(element_locator)
        values = list(unexpected_classes) if isinstance(unexpected_classes, (list, tuple, set)) else [unexpected_classes]
        blocked = {str(value).lower() for value in values} if self._bool(ignore_case) else {str(value) for value in values}

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.className || ''); }",
                all_elements=False,
            )
            if actual is None:
                return False
            candidate = str(actual).lower() if self._bool(ignore_case) else str(actual)
            return candidate not in blocked

        self._wait_until(predicate, timeout, f"Element '{locator}' class name is still one of {values}")
        return True

    @keyword("Generic Wait For Element Text Not One Of")
    def generic_wait_for_element_text_not_one_of(self, element_locator, unexpected_values, ignore_case=False, timeout=None):
        """Waits until an element's trimmed text is not one of the unexpected values.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``unexpected_values`` (required): List or iterable of text values that must no longer match.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element text is not one of the unexpected values.

        Example:
        | ${result}= | Generic Wait For Element Text Not One Of | //div | ${{ ['Loading', 'Saving'] }} |
        """
        locator = self._strip_locator(element_locator)
        values = list(unexpected_values) if isinstance(unexpected_values, (list, tuple, set)) else [unexpected_values]
        blocked = {str(value).lower() for value in values} if self._bool(ignore_case) else {str(value) for value in values}

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return String(elements.innerText || elements.textContent || '').replace(/\\s+/g, ' ').trim(); }",
                all_elements=False,
            )
            if actual is None:
                return False
            candidate = str(actual).lower() if self._bool(ignore_case) else str(actual)
            return candidate not in blocked

        self._wait_until(predicate, timeout, f"Element '{locator}' text is still one of {values}")
        return True

    @keyword("Generic Wait For Element Attribute Not Matches Regex")
    def generic_wait_for_element_attribute_not_matches_regex(self, element_locator, attribute_name, pattern, timeout=None):
        """Waits until an element's attribute value does not match a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``pattern`` (required): Regular expression pattern that the attribute value must not match.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the attribute exists and does not match the pattern.

        Example:
        | ${result}= | Generic Wait For Element Attribute Not Matches Regex | //div | class | ^loading- |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and re.search(str(pattern), str(actual)) is None

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' still matched '{pattern}'")
        return True

    @keyword("Generic Wait For Element Aria Label Matches Regex")
    def generic_wait_for_element_aria_label_matches_regex(self, element_locator, pattern, ignore_case=False, timeout=None):
        """Waits until an element's aria-label attribute matches a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``pattern`` (required): Regular expression pattern expected to match the aria-label value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the aria-label exists and matches the pattern.

        Example:
        | ${result}= | Generic Wait For Element Aria Label Matches Regex | //button | ^Save |
        """
        locator = self._strip_locator(element_locator)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute('aria-label'); }",
                all_elements=False,
            )
            return actual is not None and re.search(str(pattern), str(actual), flags) is not None

        self._wait_until(predicate, timeout, f"aria-label on '{locator}' did not match '{pattern}'")
        return True

    @keyword("Generic Wait For Element Aria Label Not Matches Regex")
    def generic_wait_for_element_aria_label_not_matches_regex(self, element_locator, pattern, ignore_case=False, timeout=None):
        """Waits until an element's aria-label exists and does not match a regular expression.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``pattern`` (required): Regular expression pattern that must not match the aria-label value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the aria-label exists and no longer matches the pattern.

        Example:
        | ${result}= | Generic Wait For Element Aria Label Not Matches Regex | //button | ^Loading |
        """
        locator = self._strip_locator(element_locator)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute('aria-label'); }",
                all_elements=False,
            )
            return actual is not None and re.search(str(pattern), str(actual), flags) is None

        self._wait_until(predicate, timeout, f"aria-label on '{locator}' still matched '{pattern}'")
        return True

    @keyword("Generic Wait For Element Class Name Count Equals")
    def generic_wait_for_element_class_name_count_equals(self, element_locator, expected_count, timeout=None):
        """Waits until the number of CSS class tokens on an element equals the expected count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_count`` (required): Expected number of class name tokens.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the element class name token count equals the expected count.

        Example:
        | ${result}= | Generic Wait For Element Class Name Count Equals | //div | 3 |
        """
        locator = self._strip_locator(element_locator)
        expected = int(expected_count)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return -1; } const value = String(elements.className || ''); return value.split(/\\s+/).filter(Boolean).length; }",
                all_elements=False,
            )
            return int(actual) == expected

        self._wait_until(predicate, timeout, f"Class name token count on '{locator}' did not become {expected}")
        return True

    @keyword("Generic Wait For Element Attribute Length Not Empty")
    def generic_wait_for_element_attribute_length_not_empty(self, element_locator, attribute_name, timeout=None):
        """Waits until an element's attribute exists and has a non-empty trimmed value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the attribute exists with a non-empty value.

        Example:
        | ${result}= | Generic Wait For Element Attribute Length Not Empty | //img | alt |
        """
        locator = self._strip_locator(element_locator)

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute(String(arg[0])); }",
                arg=[str(attribute_name)],
                all_elements=False,
            )
            return actual is not None and len(str(actual).strip()) > 0

        self._wait_until(predicate, timeout, f"Attribute '{attribute_name}' on '{locator}' did not become non-empty")
        return True

    @keyword("Generic Wait For Element Aria Selected Equals")
    def generic_wait_for_element_aria_selected_equals(self, element_locator, expected="true", timeout=None):
        """Waits until an element's aria-selected attribute equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected`` (default ``'true'``): Expected aria-selected value (for example ``true`` or ``false``).
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once aria-selected equals the expected value.

        Example:
        | ${result}= | Generic Wait For Element Aria Selected Equals | //li | true |
        """
        locator = self._strip_locator(element_locator)
        expected_text = str(expected).strip().lower()
        if expected_text in ("yes", "1"):
            expected_text = "true"
        elif expected_text in ("no", "0"):
            expected_text = "false"

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute('aria-selected'); }",
                all_elements=False,
            )
            return actual is not None and str(actual).strip().lower() == expected_text

        self._wait_until(predicate, timeout, f"aria-selected on '{locator}' did not become '{expected_text}'")
        return True

    @keyword("Generic Wait For Element Aria Checked Equals")
    def generic_wait_for_element_aria_checked_equals(self, element_locator, expected="true", timeout=None):
        """Waits until an element's aria-checked attribute equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected`` (default ``'true'``): Expected aria-checked value (for example ``true``, ``false`` or ``mixed``).
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once aria-checked equals the expected value.

        Example:
        | ${result}= | Generic Wait For Element Aria Checked Equals | //div[@role='checkbox'] | true |
        """
        locator = self._strip_locator(element_locator)
        expected_text = str(expected).strip().lower()
        if expected_text in ("yes", "1"):
            expected_text = "true"
        elif expected_text in ("no", "0"):
            expected_text = "false"

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute('aria-checked'); }",
                all_elements=False,
            )
            return actual is not None and str(actual).strip().lower() == expected_text

        self._wait_until(predicate, timeout, f"aria-checked on '{locator}' did not become '{expected_text}'")
        return True

    @keyword("Generic Wait For Element Aria Hidden Equals")
    def generic_wait_for_element_aria_hidden_equals(self, element_locator, expected="true", timeout=None):
        """Waits until an element's aria-hidden attribute equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected`` (default ``'true'``): Expected aria-hidden value (for example ``true`` or ``false``).
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once aria-hidden equals the expected value.

        Example:
        | ${result}= | Generic Wait For Element Aria Hidden Equals | //div | true |
        """
        locator = self._strip_locator(element_locator)
        expected_text = str(expected).strip().lower()
        if expected_text in ("yes", "1"):
            expected_text = "true"
        elif expected_text in ("no", "0"):
            expected_text = "false"

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute('aria-hidden'); }",
                all_elements=False,
            )
            return actual is not None and str(actual).strip().lower() == expected_text

        self._wait_until(predicate, timeout, f"aria-hidden on '{locator}' did not become '{expected_text}'")
        return True

    @keyword("Generic Wait For Element Aria Disabled Equals")
    def generic_wait_for_element_aria_disabled_equals(self, element_locator, expected="true", timeout=None):
        """Waits until an element's aria-disabled attribute equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected`` (default ``'true'``): Expected aria-disabled value (for example ``true`` or ``false``).
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once aria-disabled equals the expected value.

        Example:
        | ${result}= | Generic Wait For Element Aria Disabled Equals | //button | true |
        """
        locator = self._strip_locator(element_locator)
        expected_text = str(expected).strip().lower()
        if expected_text in ("yes", "1"):
            expected_text = "true"
        elif expected_text in ("no", "0"):
            expected_text = "false"

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute('aria-disabled'); }",
                all_elements=False,
            )
            return actual is not None and str(actual).strip().lower() == expected_text

        self._wait_until(predicate, timeout, f"aria-disabled on '{locator}' did not become '{expected_text}'")
        return True

    @keyword("Generic Wait For Element Aria Pressed Equals")
    def generic_wait_for_element_aria_pressed_equals(self, element_locator, expected="true", timeout=None):
        """Waits until an element's aria-pressed attribute equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected`` (default ``'true'``): Expected aria-pressed value (``true``, ``false`` or ``mixed``).
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once aria-pressed equals the expected value.

        Example:
        | ${result}= | Generic Wait For Element Aria Pressed Equals | //button | true |
        """
        locator = self._strip_locator(element_locator)
        expected_text = str(expected).strip().lower()
        if expected_text in ("yes", "1"):
            expected_text = "true"
        elif expected_text in ("no", "0"):
            expected_text = "false"

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute('aria-pressed'); }",
                all_elements=False,
            )
            return actual is not None and str(actual).strip().lower() == expected_text

        self._wait_until(predicate, timeout, f"aria-pressed on '{locator}' did not become '{expected_text}'")
        return True

    @keyword("Generic Wait For Element Aria Current Equals")
    def generic_wait_for_element_aria_current_equals(self, element_locator, expected="page", timeout=None):
        """Waits until an element's aria-current attribute equals the expected value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected`` (default ``'page'``): Expected aria-current value (for example ``page``, ``step`` or ``true``).
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once aria-current equals the expected value.

        Example:
        | ${result}= | Generic Wait For Element Aria Current Equals | //nav/a | page |
        """
        locator = self._strip_locator(element_locator)
        expected_text = str(expected).strip().lower()

        def predicate():
            actual = self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements) { return null; } return elements.getAttribute('aria-current'); }",
                all_elements=False,
            )
            return actual is not None and str(actual).strip().lower() == expected_text

        self._wait_until(predicate, timeout, f"aria-current on '{locator}' did not become '{expected_text}'")
        return True

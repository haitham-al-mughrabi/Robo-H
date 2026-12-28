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
        return self._wait_for_state(element_locator, "visible", timeout)

    @keyword("Generic Wait For Element Hidden")
    def generic_wait_for_element_hidden(self, element_locator, timeout=None):
        return self._wait_for_state(element_locator, "hidden", timeout)

    @keyword("Generic Wait For Element Detached")
    def generic_wait_for_element_detached(self, element_locator, timeout=None):
        return self._wait_for_state(element_locator, "detached", timeout)

    @keyword("Generic Wait For Element Enabled")
    def generic_wait_for_element_enabled(self, element_locator, timeout=None):
        return self._wait_for_state(element_locator, "enabled", timeout)

    @keyword("Generic Wait For Element Disabled")
    def generic_wait_for_element_disabled(self, element_locator, timeout=None):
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
        self.web.wait_for_load_state(state, self._timeout(timeout))
        return True

    @keyword("Generic Wait For Javascript Condition")
    def generic_wait_for_javascript_condition(self, javascript_expression, timeout=None):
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
        self._wait_for_state(element_locator, "visible", timeout)
        self._wait_for_state(element_locator, "enabled", timeout)
        return True

    @keyword("Generic Wait For Element In Viewport")
    def generic_wait_for_element_in_viewport(self, element_locator, timeout=None):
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
        self.web.wait_for_load_state("networkidle", self._timeout(timeout))
        return True

    @keyword("Generic Wait For Element Count To Be Zero")
    def generic_wait_for_element_count_to_be_zero(self, element_locator, timeout=None):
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
        self._wait_until(
            lambda: self.web.get_cookie(cookie_name) is None,
            timeout,
            f"Cookie '{cookie_name}' was not removed",
        )
        return True

    @keyword("Generic Wait For Element Attached")
    def generic_wait_for_element_attached(self, element_locator, timeout=None):
        return self._wait_for_state(element_locator, "attached", timeout)

    @keyword("Generic Wait For Class Removed")
    def generic_wait_for_class_removed(self, element_locator, class_name, timeout=None):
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
        return self.generic_wait_for_element_to_have_class(element_locator, class_name, timeout)

    @keyword("Generic Wait For Attribute Value To Change")
    def generic_wait_for_attribute_value_to_change(
        self,
        element_locator,
        attribute_name,
        previous_value,
        timeout=None,
    ):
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
        """Waits until the page contains any text from a list."""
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
        """Waits until the element text matches any value in a list."""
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
        locator = self._strip_locator(element_locator)
        self._wait_until(
            lambda: int(self.web.get_element_count(locator)) > 0 and self._visible_count(locator) == int(self.web.get_element_count(locator)),
            timeout,
            f"Not all elements for '{locator}' became visible",
        )
        return True

    @keyword("Generic Wait For All Elements Hidden")
    def generic_wait_for_all_elements_hidden(self, element_locator, timeout=None):
        locator = self._strip_locator(element_locator)
        self._wait_until(
            lambda: self._visible_count(locator) == 0,
            timeout,
            f"Elements for '{locator}' did not all become hidden",
        )
        return True

    @keyword("Generic Wait For Element Count At Most")
    def generic_wait_for_element_count_at_most(self, element_locator, maximum_count, timeout=None):
        locator = self._strip_locator(element_locator)
        self._wait_until(
            lambda: int(self.web.get_element_count(locator)) <= int(maximum_count),
            timeout,
            f"Element count for '{locator}' did not drop to at most {maximum_count}",
        )
        return True

    @keyword("Generic Wait For URL To Contain")
    def generic_wait_for_url_to_contain(self, expected_fragment, ignore_case=False, timeout=None):
        """Waits until the current URL contains the expected fragment."""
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
        """Waits until the page text no longer contains the given text."""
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
        """Waits until an element attribute is missing or empty."""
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
        """Waits until the number of matching elements equals expected_count."""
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
        """Waits until the current URL equals expected_url."""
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
        """Waits until a cookie exists and has the expected value."""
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
        """Waits until localStorage[key] equals the expected value."""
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
        """Waits until the page title contains the expected text."""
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
        """Waits until sessionStorage[key] equals the expected value."""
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
        """Waits until an element's trimmed text length reaches minimum_length."""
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
        """Waits until an element's aria-expanded attribute matches expected."""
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
        """Waits until a dropdown has a selected option matching expected_text."""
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
        """Waits until a form passes HTML5 validity checks."""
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
        """Waits until the current URL matches a regular expression."""
        flags = re.IGNORECASE if self._bool(ignore_case) else 0

        def predicate():
            actual = str(self.web.get_location() or "")
            return actual if re.search(str(pattern), actual, flags) else False

        self._wait_until(predicate, timeout, f"URL did not match regex '{pattern}'")
        return self.web.get_location()


    @keyword("Generic Wait For Element Readonly")
    def generic_wait_for_element_readonly(self, element_locator, timeout=None):
        """Waits until an element becomes read-only."""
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
        """Waits until a form fails HTML5 validity checks."""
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
        """Waits until an element becomes editable (no longer read-only)."""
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
        """Waits until a dropdown has an option with the expected value selected."""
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
        """Waits until an element attribute exists and has a non-empty value."""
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
        """Waits until a checkbox's checked state matches expected (true/false)."""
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
        """Waits until a localStorage key is absent."""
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
        """Waits until a sessionStorage key is absent."""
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
        """Waits until a radio group has the expected value selected."""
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
        """Waits until a computed CSS property contains the expected substring."""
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

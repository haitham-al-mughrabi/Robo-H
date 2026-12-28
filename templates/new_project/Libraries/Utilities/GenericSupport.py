"""Shared implementation helpers for the Generic UI keyword libraries."""

import re
import time

from robot.api import logger
from robot.libraries.BuiltIn import BuiltIn
from robot.utils import timestr_to_secs

from Libraries.Utilities.WebLibraryAdapter import WebLibraryAdapter


class GenericSupport:
    """Backend-agnostic helpers shared by GenericClickables, GenericFillers, ..."""

    ROBOT_AUTO_KEYWORDS = False

    def __init__(self):
        self.builtin = BuiltIn()
        self.web = WebLibraryAdapter()

    # ---- Robot variables / defaults -------------------------------------

    def _var(self, name, default=None):
        try:
            value = self.builtin.get_variable_value("${" + name + "}", default)
        except Exception:
            value = default
        return default if value is None else value

    @staticmethod
    def _bool(value):
        if isinstance(value, bool):
            return value
        if isinstance(value, str):
            text = value.strip().lower()
            if text in ("true", "1", "yes", "on"):
                return True
            if text in ("false", "0", "no", "off", ""):
                return False
        return bool(value)

    def _timeout(self, timeout=None):
        if timeout is not None:
            return timeout
        return self._var("DEFAULT_WAIT_ELEMENT_STATE_TIMEOUT", "5s")

    def _message(self, name, default):
        return self._var(name, default)

    def _strip_locator(self, locator):
        return str(locator).replace("\n", "")

    def _strip_value(self, value):
        if value is None:
            return None
        return str(value).strip(" ").replace("\n", "")

    # ---- Wait / scroll / screenshot ------------------------------------

    def _wait(self, locator, state="visible", timeout=None, message=None):
        self.web.wait_for_state(locator, state, self._timeout(timeout), message)

    def _wait_ready(self, locator, wait=True, timeout=None, state="visible"):
        if not self._bool(wait):
            return
        message = self._message(
            "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
            "Element did not reach the expected state",
        )
        self._wait(locator, state, timeout, message)

    def _scroll_if_needed(self, locator, scroll=True):
        if not self._bool(scroll):
            return
        try:
            if self.web.is_page_scrollable():
                self.web.scroll_to_element(locator)
        except Exception as exc:
            logger.debug(f"Scrolling skipped for '{locator}': {exc}")

    def _screenshot_if_needed(self, take_screen_shot, selector=None, full_page=False):
        if self._bool(take_screen_shot):
            self.web.take_screenshot(selector=selector, full_page=full_page)

    # ---- Reusable actions ----------------------------------------------

    def _click_impl(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
        wait_parent=False,
    ):
        locator = self._strip_locator(element_locator)
        wait_locator = f"{locator}/parent::*" if self._bool(wait_parent) else locator
        if self._bool(wait_for_element_state):
            message = self._message(
                "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                "Element did not reach the expected state",
            )
            self._wait(wait_locator, "visible", timeout, message)
            self._wait(wait_locator, "enabled", timeout, message)
        self._scroll_if_needed(wait_locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, wait_locator)
        self.web.click(
            wait_locator,
            button=self._var("DEFAULT_MOUSE_CLICK_ACTION", "left"),
            click_count=int(self._var("DEFAULT_NUMBER_OF_MOUSE_CLICKS", 1)),
        )

    def _hover_impl(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        self.web.hover(locator)

    def _fill_impl(
        self,
        element_locator,
        text_to_fill,
        scroll_to_element=True,
        wait_for_element_state=True,
        secret_txt=False,
        take_screen_shot=False,
        delay=None,
    ):
        locator = self._strip_locator(element_locator)
        if self._bool(wait_for_element_state):
            self._wait(
                locator,
                "visible",
                None,
                self._message(
                    "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                    "Element did not reach the expected state",
                ),
            )
            self._wait(locator, "enabled", None, None)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        self.web.fill_text(
            locator,
            text_to_fill,
            clear=self._bool(self._var("DEFAULT_CLEAR_INPUT_FIELD_ACTION", True)),
            secret=self._bool(secret_txt),
            delay=delay if delay is not None else self._var("DEFAULT_SINGLE_KEY_STROKES", "0.1s"),
        )

    def _unfilled_impl(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        self.web.clear_text(locator)

    def _capture_text_impl(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        strip_text=False,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        text = self.web.get_text(locator)
        if self._bool(strip_text):
            text = self._strip_value(text)
        return text

    def _capture_attribute_impl(
        self,
        element_locator,
        attribute_name,
        scroll_to_element=True,
        wait_for_element_state=True,
        strip_value=False,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        value = self.web.get_attribute(locator, attribute_name)
        if self._bool(strip_value):
            value = self._strip_value(value)
        return value

    # ---- Assertions ----------------------------------------------------

    def _assert_text_impl(
        self,
        provided_text,
        expected_text=None,
        strip_spaces=True,
        fail_on_error=True,
        use_regex=False,
        regex_pattern=None,
    ):
        provided = "" if provided_text is None else str(provided_text)
        provided = provided.replace("\n", "").strip(" ")
        if self._bool(use_regex):
            try:
                result = re.search(str(regex_pattern or ""), provided) is not None
            except Exception:
                result = False
        else:
            expected = "" if expected_text is None else str(expected_text)
            expected = expected.replace("\n", "").strip(" ")
            if self._bool(strip_spaces):
                norm = lambda value: " ".join(value.split())
                result = norm(provided) == norm(expected)
            else:
                result = provided == expected
        if self._bool(fail_on_error) and not result:
            message = self._message(
                "TEXT_ASSERTION_NOT_MATCHING_ERROR_MESSAGE",
                "Text assertion failed: provided='%s' expected='%s'" % (provided, expected_text),
            )
            logger.error(message)
        return result

    def _fail(self, message):
        raise AssertionError(str(message))

    def _sleep_seconds(self, duration):
        if isinstance(duration, (int, float)):
            return time.sleep(float(duration))
        return time.sleep(timestr_to_secs(str(duration)))

    # ---- New keyword building blocks -----------------------------------

    @staticmethod
    def _xpath_literal(value):
        text = str(value)
        if "'" not in text:
            return f"'{text}'"
        if '"' not in text:
            return f'"{text}"'
        parts = text.split("'")
        chunks = []
        for index, part in enumerate(parts):
            if part:
                chunks.append(f"'{part}'")
            if index < len(parts) - 1:
                chunks.append("\"'\"")
        return "concat(" + ", ".join(chunks) + ")"

    def _wait_until(self, predicate, timeout=None, message=None, poll_interval=0.1):
        raw_timeout = self._timeout(timeout)
        if isinstance(raw_timeout, (int, float)):
            seconds = float(raw_timeout)
        else:
            try:
                seconds = float(str(raw_timeout).strip())
            except ValueError:
                seconds = timestr_to_secs(str(raw_timeout))
        deadline = time.monotonic() + seconds
        last_error = None
        while True:
            try:
                result = predicate()
                if result:
                    return result
                last_error = None
            except Exception as exc:
                last_error = exc
            if time.monotonic() >= deadline:
                base = message or "Condition was not met within timeout"
                if last_error is not None:
                    base = f"{base}: {last_error}"
                self._fail(base)
            time.sleep(poll_interval)

    def _match_text(self, actual, expected, match_mode="exact", ignore_case=False):
        actual_text = "" if actual is None else str(actual)
        expected_text = "" if expected is None else str(expected)
        if self._bool(ignore_case):
            actual_cmp = actual_text.lower()
            expected_cmp = expected_text.lower()
        else:
            actual_cmp = actual_text
            expected_cmp = expected_text
        mode = str(match_mode or "exact").strip().lower()
        if mode in ("regex", "regexp", "pattern"):
            return re.search(expected_cmp, actual_cmp) is not None
        if mode in ("contains", "substring", "partial"):
            return expected_cmp in actual_cmp
        if mode in ("starts", "starts_with", "startswith"):
            return actual_cmp.startswith(expected_cmp)
        if mode in ("ends", "ends_with", "endswith"):
            return actual_cmp.endswith(expected_cmp)
        return actual_cmp.strip() == expected_cmp.strip()

    def _element_visible_js(self, locator):
        return bool(
            self.web.evaluate_javascript(
                self._strip_locator(locator),
                "(elements,arg)=>{ if (!elements) { return false; } "
                "const s = window.getComputedStyle(elements); "
                "const r = elements.getBoundingClientRect(); "
                "return s.display !== 'none' && s.visibility !== 'hidden' "
                "&& r.width > 0 && r.height > 0; }",
                all_elements=False,
            )
        )

    def _field_value_js(self, locator):
        return self.web.evaluate_javascript(
            self._strip_locator(locator),
            "(elements,arg)=>{ return elements ? elements.value : null; }",
            all_elements=False,
        )

    def _checked_js(self, locator):
        return bool(
            self.web.evaluate_javascript(
                self._strip_locator(locator),
                "(elements,arg)=>{ return elements ? Boolean(elements.checked) : false; }",
                all_elements=False,
            )
        )

    def _computed_style_js(self, locator, property_name):
        return self.web.evaluate_javascript(
            self._strip_locator(locator),
            "(elements,arg)=>{ if (!elements) { return null; } "
            "return window.getComputedStyle(elements).getPropertyValue(arg[0]); }",
            arg=[property_name],
            all_elements=False,
        )

    @staticmethod
    def _compare_values(actual, expected, operator="=="):
        op = str(operator).strip()
        if op in ("==", "=", "equals", "equal"):
            return actual == expected
        if op in ("!=", "<>", "not_equals"):
            return actual != expected
        if op == ">":
            return actual > expected
        if op == ">=":
            return actual >= expected
        if op == "<":
            return actual < expected
        if op == "<=":
            return actual <= expected
        raise AssertionError(f"Unsupported comparison operator '{operator}'")

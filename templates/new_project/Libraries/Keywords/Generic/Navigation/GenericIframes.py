import re
from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericIframes(GenericSupport):
    """Same-origin iframe helpers (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    _PREFIX = (
        "(elements,arg)=>{ const frameSelector = String(arg[0]); const innerSelector = arg[1]; "
        "const frame = findFrame(frameSelector); "
    )

    _HELPERS = (
        "const findFrame = (selector) => { try { return document.querySelector(selector); } catch (e) { return null; } }; "
        "const getDoc = (frame) => { try { return frame && frame.contentDocument ? frame.contentDocument : null; } catch (e) { return null; } }; "
        "const findInner = (frame, selector) => { const doc = getDoc(frame); if (!doc) { return null; } try { return doc.querySelector(selector); } catch (e) { return null; } }; "
    )

    def _run(self, frame_selector, inner_selector, body, extra_args=None):
        script = (
            "(elements,arg)=>{ "
            + self._HELPERS
            + "const frame = findFrame(String(arg[0])); const innerSelector = arg[1]; "
            + "const inner = innerSelector !== null && innerSelector !== undefined ? findInner(frame, innerSelector) : null; "
            + body
        )
        args = [frame_selector] + (list(extra_args) if extra_args is not None else [inner_selector])
        return self.web.evaluate_javascript(
            "html", script, arg=args, all_elements=False
        )

    @keyword("Generic Iframe Count")
    def generic_iframe_count(self):
        """Handles iframe action: count.

        Arguments:
        No arguments.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Iframe Count |
        """
        script = (
            "(elements,arg)=>{ return document.querySelectorAll('iframe, frame').length; }"
        )
        return int(self.web.evaluate_javascript("html", script, all_elements=False) or 0)

    @keyword("Generic Iframe Element Exists")
    def generic_iframe_element_exists(self, frame_selector, inner_selector):
        """Handles iframe action: element exists.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Iframe Element Exists | iframe | .inner |
        """
        ok = self._run(frame_selector, inner_selector, "return Boolean(inner); }")
        return bool(ok)

    @keyword("Generic Iframe Click")
    def generic_iframe_click(self, frame_selector, inner_selector, scroll_to_element=True):
        """Handles iframe action: click.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Iframe Click | iframe | .inner |
        """
        ok = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return false; } if (arg[2]) { inner.scrollIntoView({block: 'center'}); } inner.click(); return true; }",
            extra_args=[inner_selector, self._bool(scroll_to_element)],
        )
        if not self._bool(ok):
            self._fail(f"Iframe element '{inner_selector}' in '{frame_selector}' was not found")
        return True

    @keyword("Generic Iframe Click By Text")
    def generic_iframe_click_by_text(self, frame_selector, text, tag="button, a, [role=button]", exact=True):
        """Handles iframe action: click by text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``text`` (required): Visible text to locate and scroll to.
        - ``tag`` (default ``'button, a, [role=button]'``): HTML tag name.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Iframe Click By Text | iframe | Welcome |
        """
        script = (
            "(elements,arg)=>{ "
            + self._HELPERS
            + "const frame = findFrame(String(arg[0])); const doc = getDoc(frame); if (!doc) { return false; } "
            + "const wanted = String(arg[1]).replace(/\\s+/g, ' ').trim().toLowerCase(); const exact = Boolean(arg[2]); "
            + "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            + "const items = Array.from(doc.querySelectorAll(String(arg[3]))); "
            + "const target = items.find((el) => exact ? normalize(el.textContent) === wanted : normalize(el.textContent).includes(wanted)); "
            + "if (!target) { return false; } target.scrollIntoView({block: 'center'}); target.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "html", script, arg=[frame_selector, text, self._bool(exact), tag], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Iframe element with text '{text}' in '{frame_selector}' was not found")
        return True

    @keyword("Generic Iframe Fill")
    def generic_iframe_fill(self, frame_selector, inner_selector, text_to_fill, clear=True):
        """Handles iframe action: fill.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``text_to_fill`` (required): Text to fill value.
        - ``clear`` (default ``True``): Optional clear value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Iframe Fill | iframe | .inner | Hello |
        """
        ok = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return false; } inner.focus(); "
            "inner.value = Boolean(arg[2]) ? String(arg[3]) : (String(inner.value || '') + String(arg[3])); "
            "inner.dispatchEvent(new Event('input', {bubbles: true})); "
            "inner.dispatchEvent(new Event('change', {bubbles: true})); return true; }",
            extra_args=[inner_selector, self._bool(clear), str(text_to_fill)],
        )
        if not self._bool(ok):
            self._fail(f"Iframe element '{inner_selector}' in '{frame_selector}' was not found")
        return True

    @keyword("Generic Iframe Get Text")
    def generic_iframe_get_text(self, frame_selector, inner_selector, strip_text=True):
        """Handles iframe action: get text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Iframe Get Text | iframe | .inner |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return String(inner.innerText || inner.textContent || ''); }",
        )
        if value is None:
            return ""
        return " ".join(str(value).split()) if self._bool(strip_text) else str(value)

    @keyword("Generic Iframe Get Attribute")
    def generic_iframe_get_attribute(self, frame_selector, inner_selector, attribute_name):
        """Handles iframe action: get attribute.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to read or match.

        Returns:
        Value returned by evaluating the page or element state.

        Example:
        | ${result}= | Generic Iframe Get Attribute | iframe | .inner | data-testid |
        """
        return self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return inner.getAttribute(String(arg[2])); }",
            extra_args=[inner_selector, attribute_name],
        )

    @keyword("Generic Iframe Element Count")
    def generic_iframe_element_count(self, frame_selector, inner_selector):
        """Counts elements matching inner_selector inside a same-origin iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Iframe Element Count | iframe | .inner |
        """
        script = (
            "(elements,arg)=>{ "
            + self._HELPERS
            + "const frame = findFrame(String(arg[0])); const doc = getDoc(frame); if (!doc) { return 0; } "
            + "try { return doc.querySelectorAll(String(arg[1])).length; } catch (e) { return 0; } }"
        )
        return int(self.web.evaluate_javascript(
            "html", script, arg=[frame_selector, inner_selector], all_elements=False
        ) or 0)


    @keyword("Generic Capture Iframe Sources")
    def generic_capture_iframe_sources(self):
        """Returns metadata for all iframes/frames on the page.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Iframe Sources |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('iframe, frame')).map((frame, index) => { "
            "let sameOrigin = false; try { sameOrigin = Boolean(frame.contentDocument); } catch (e) { sameOrigin = false; } "
            "return { index: index, id: frame.id || '', name: frame.getAttribute('name') || '', "
            "src: frame.getAttribute('src') || '', title: frame.getAttribute('title') || '', "
            "width: frame.getAttribute('width') || '', height: frame.getAttribute('height') || '', same_origin: sameOrigin }; }); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Iframe Wait For Element")
    def generic_iframe_wait_for_element(self, frame_selector, inner_selector, timeout=None):
        """Waits until an element exists inside a same-origin iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Iframe Wait For Element | iframe | .inner |
        """
        self._wait_until(
            lambda: self.generic_iframe_element_exists(frame_selector, inner_selector),
            timeout,
            f"Iframe element '{inner_selector}' did not appear in '{frame_selector}'",
        )
        return True

    @keyword("Generic Iframe Wait For Text")
    def generic_iframe_wait_for_text(self, frame_selector, text, ignore_case=False, timeout=None):
        """Waits until a same-origin iframe body contains the expected text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``text`` (required): Visible text to locate and scroll to.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Iframe Wait For Text | iframe | Welcome |
        """
        expected = str(text)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.generic_iframe_get_text(frame_selector, "body", strip_text=True)
            return True if self._match_text(actual, expected, "contains", ignore) else False

        self._wait_until(
            predicate,
            timeout,
            f"Iframe '{frame_selector}' did not contain text '{expected}'",
        )
        return True

    @keyword("Generic Iframe Capture Input Value")
    def generic_iframe_capture_input_value(self, frame_selector, inner_selector):
        """Returns the value of an input/select/textarea inside a same-origin iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Iframe Capture Input Value | iframe | .inner |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return String(inner.value !== undefined ? inner.value : ''); }",
        )
        return "" if value is None else str(value)


    @keyword("Generic Iframe Clear Input")
    def generic_iframe_clear_input(self, frame_selector, inner_selector):
        """Clears an input/textarea inside a same-origin iframe and fires events.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Iframe Clear Input | iframe | .inner |
        """
        ok = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return false; } inner.focus(); inner.value = ''; "
            "inner.dispatchEvent(new Event('input', {bubbles: true})); "
            "inner.dispatchEvent(new Event('change', {bubbles: true})); return true; }",
        )
        if not self._bool(ok):
            self._fail(f"Iframe element '{inner_selector}' in '{frame_selector}' was not found")
        return True

    @keyword("Generic Iframe Assert Element Visible")
    def generic_iframe_assert_element_visible(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an element inside a same-origin iframe is visible.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion.

        Example:
        | ${result}= | Generic Iframe Assert Element Visible | iframe | .inner |
        """
        visible = self._bool(self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return false; } const win = (frame && frame.contentWindow) || window; "
            "const style = win.getComputedStyle(inner); const rect = inner.getBoundingClientRect(); "
            "return style.display !== 'none' && style.visibility !== 'hidden' && Number(style.opacity || 1) > 0 && rect.width > 0 && rect.height > 0; }",
        ))
        if not visible and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' in '{frame_selector}' is not visible")
        return visible


    @keyword("Generic Iframe Focus Element")
    def generic_iframe_focus_element(self, frame_selector, inner_selector):
        """Focuses an element inside a same-origin iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Iframe Focus Element | iframe | .inner |
        """
        ok = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return false; } if (inner.scrollIntoView) { inner.scrollIntoView({block: 'center'}); } inner.focus(); return true; }",
        )
        if not self._bool(ok):
            self._fail(f"Iframe element '{inner_selector}' in '{frame_selector}' was not found")
        return True


    @keyword("Generic Iframe Capture Text List")
    def generic_iframe_capture_text_list(self, frame_selector, inner_selector, strip_text=True):
        """Returns text values of all matching elements inside a same-origin iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Iframe Capture Text List | iframe | .inner |
        """
        script = (
            "(elements,arg)=>{ "
            + self._HELPERS
            + "const frame = findFrame(String(arg[0])); const doc = getDoc(frame); if (!doc) { return []; } "
            + "const strip = Boolean(arg[2]); return Array.from(doc.querySelectorAll(String(arg[1]))).map((el) => { "
            + "let text = String(el.innerText || el.textContent || ''); if (strip) { text = text.replace(/\\s+/g, ' ').trim(); } return text; }); }"
        )
        result = self.web.evaluate_javascript(
            "html", script, arg=[frame_selector, inner_selector, self._bool(strip_text)], all_elements=False
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Iframe Select Dropdown Option")
    def generic_iframe_select_dropdown_option(self, frame_selector, inner_selector, option, by="label", exact=False):
        """Selects an option in a select element inside a same-origin iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``option`` (required): Option label/value to select.
        - ``by`` (default ``'label'``): Optional by value; the default or a generated value is used when omitted.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Iframe Select Dropdown Option | iframe | .inner | Option 1 |
        """
        script = (
            "(elements,arg)=>{ "
            + self._HELPERS
            + "const frame = findFrame(String(arg[0])); const inner = findInner(frame, String(arg[1])); if (!inner || inner.tagName !== 'SELECT') { return false; } "
            + "const wanted = String(arg[2]); const by = String(arg[3] || 'label').toLowerCase(); const exact = Boolean(arg[4]); "
            + "const normalize = (value) => String(value || '').replace(/\\s+/g, ' ').trim().toLowerCase(); const target = normalize(wanted); "
            + "const options = Array.from(inner.options); const match = options.find((item) => { const text = normalize(item.textContent); const value = normalize(item.value); "
            + "const source = by === 'value' ? value : by === 'index' ? String(options.indexOf(item)) : text; return exact ? source === target : source.includes(target); }); "
            + "if (!match) { return false; } options.forEach((item) => { item.selected = false; }); match.selected = true; "
            + "inner.dispatchEvent(new Event('input', {bubbles: true})); inner.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "html", script, arg=[frame_selector, inner_selector, option, by, self._bool(exact)], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Option '{option}' was not found in iframe dropdown '{inner_selector}'")
        return True


    @keyword("Generic Iframe Capture HTML")
    def generic_iframe_capture_html(self, frame_selector, inner_selector, outer=True):
        """Returns outerHTML (default) or innerHTML of an element inside an iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``outer`` (default ``True``): Optional outer value; the default or a generated value is used when omitted.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Iframe Capture HTML | iframe | .inner |
        """
        script = (
            "(elements,arg)=>{ "
            + self._HELPERS
            + "const frame = findFrame(String(arg[0])); const doc = getDoc(frame); if (!doc) { return ''; } "
            + "let inner = null; try { inner = doc.querySelector(String(arg[1])); } catch (e) { inner = null; } if (!inner) { return ''; } "
            + "return Boolean(arg[2]) ? String(inner.outerHTML || '') : String(inner.innerHTML || ''); }"
        )
        result = self.web.evaluate_javascript(
            "html", script, arg=[frame_selector, inner_selector, self._bool(outer)], all_elements=False
        )
        return str(result or "")


    @keyword("Generic Iframe Scroll Into View")
    def generic_iframe_scroll_into_view(self, frame_selector, inner_selector):
        """Scrolls an element inside a same-origin iframe into the center of its view.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Iframe Scroll Into View | iframe | .inner |
        """
        ok = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return false; } inner.scrollIntoView({block: 'center', inline: 'center'}); return true; }",
        )
        if not self._bool(ok):
            self._fail(f"Iframe element '{inner_selector}' in '{frame_selector}' was not found")
        return True


    @keyword("Generic Iframe Capture Element Box")
    def generic_iframe_capture_element_box(self, frame_selector, inner_selector):
        """Returns the bounding box of an element inside a same-origin iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Iframe Capture Element Box | iframe | .inner |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return {}; } const r = inner.getBoundingClientRect(); "
            "return { x: r.x, y: r.y, top: r.top, right: r.right, bottom: r.bottom, left: r.left, width: r.width, height: r.height }; }",
        )
        return dict(value or {})


    @keyword("Generic Iframe Assert Element Count At Least")
    def generic_iframe_assert_element_count_at_least(self, frame_selector, inner_selector, minimum_count, fail_on_error=True):
        """Asserts an iframe contains at least minimum_count matching elements.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``minimum_count`` (required): Minimum number of focusable elements required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Result of the operation.

        Example:
        | ${result}= | Generic Iframe Assert Element Count At Least | iframe | .inner | 1 |
        """
        actual = self.generic_iframe_element_count(frame_selector, inner_selector)
        ok = int(actual) >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe '{frame_selector}' has {actual} elements matching '{inner_selector}', expected at least {minimum_count}")
        return ok


    @keyword("Generic Iframe Assert Text Contains")
    def generic_iframe_assert_text_contains(self, frame_selector, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts the body text of a same-origin iframe contains expected_text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``expected_text`` (required): Text expected to be contained in the iframe or element.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe body text contains the expected text.

        Example:
        | ${result}= | Generic Iframe Assert Text Contains | iframe | Welcome |
        """
        actual = self.generic_iframe_get_text(frame_selector, "body", strip_text=True)
        ok = self._match_text(actual, expected_text, "contains", ignore_case)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe '{frame_selector}' text did not contain '{expected_text}'")
        return ok

    @keyword("Generic Iframe Assert Element Hidden")
    def generic_iframe_assert_element_hidden(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an element inside a same-origin iframe is missing or hidden.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element inside the iframe is missing or hidden.

        Example:
        | ${result}= | Generic Iframe Assert Element Hidden | iframe | .inner |
        """
        hidden = self._bool(self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return true; } const win = (frame && frame.contentWindow) || window; const style = win.getComputedStyle(inner); "
            "const rect = inner.getBoundingClientRect(); return style.display === 'none' || style.visibility === 'hidden' || "
            "Number(style.opacity || 1) === 0 || rect.width === 0 || rect.height === 0; }",
        ))
        if not hidden and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' in '{frame_selector}' is visible but expected hidden")
        return hidden


    @keyword("Generic Iframe Assert Element Text Contains")
    def generic_iframe_assert_element_text_contains(self, frame_selector, inner_selector, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's text contains the expected value.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_text`` (required): Text expected to be contained in the iframe or element.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element text contains the expected value.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Contains | iframe | .inner | Welcome |
        """
        actual = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        ok = self._match_text(actual, expected_text, "contains", ignore_case)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text was '{actual}', expected to contain '{expected_text}'")
        return ok

    @keyword("Generic Iframe Click If Exists")
    def generic_iframe_click_if_exists(self, frame_selector, inner_selector, scroll_to_element=True):
        """Clicks an iframe element if it exists and returns True, otherwise returns False.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.

        Returns:
        Boolean ``True`` when the element existed and was clicked, otherwise ``False``.

        Example:
        | ${result}= | Generic Iframe Click If Exists | iframe | .inner |
        """
        if not self.generic_iframe_element_exists(frame_selector, inner_selector):
            return False
        self.generic_iframe_click(frame_selector, inner_selector, scroll_to_element=scroll_to_element)
        return True



    @keyword("Generic Iframe Assert Text Not Contains")
    def generic_iframe_assert_text_not_contains(self, frame_selector, unexpected_text, ignore_case=False, fail_on_error=True):
        """Asserts the body text of a same-origin iframe does not contain the given text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``unexpected_text`` (required): Text that must not appear in the iframe body.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe body does not contain the text.

        Example:
        | ${result}= | Generic Iframe Assert Text Not Contains | iframe | Error |
        """
        actual = self.generic_iframe_get_text(frame_selector, "body", strip_text=True)
        matched = self._match_text(actual, unexpected_text, "contains", ignore_case)
        ok = not matched
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe '{frame_selector}' text unexpectedly contained '{unexpected_text}'")
        return ok

    @keyword("Generic Iframe Assert Element Enabled")
    def generic_iframe_assert_element_enabled(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an element inside a same-origin iframe exists and is enabled.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and is not disabled.

        Example:
        | ${result}= | Generic Iframe Assert Element Enabled | iframe | button.submit |
        """
        enabled = self._bool(self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return false; } return !inner.disabled && inner.getAttribute('aria-disabled') !== 'true'; }",
        ))
        if not enabled and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' in '{frame_selector}' is missing or disabled")
        return enabled



    @keyword("Generic Iframe Assert Element Disabled")
    def generic_iframe_assert_element_disabled(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an element inside a same-origin iframe exists and is disabled.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and is disabled.

        Example:
        | ${result}= | Generic Iframe Assert Element Disabled | iframe | button.submit |
        """
        disabled = self._bool(self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return false; } return Boolean(inner.disabled || inner.getAttribute('aria-disabled') === 'true'); }",
        ))
        if not disabled and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' in '{frame_selector}' is missing or not disabled")
        return disabled



    @keyword("Generic Iframe Assert Element Text Not Contains")
    def generic_iframe_assert_element_text_not_contains(self, frame_selector, inner_selector, unexpected_text, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's text does not contain the given text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_text`` (required): Text that must not appear in the element.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text does not contain the text.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Not Contains | iframe | .status | Error |
        """
        actual = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        matched = self._match_text(actual, unexpected_text, "contains", ignore_case)
        ok = not matched
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text unexpectedly contained '{unexpected_text}'")
        return ok

    @keyword("Generic Iframe Assert Element Readonly")
    def generic_iframe_assert_element_readonly(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an element inside a same-origin iframe exists and is read-only.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and is read-only.

        Example:
        | ${result}= | Generic Iframe Assert Element Readonly | iframe | .reference |
        """
        readonly = self._bool(self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return false; } return Boolean(inner.readOnly || inner.hasAttribute('readonly') || inner.getAttribute('aria-readonly') === 'true'); }",
        ))
        if not readonly and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' in '{frame_selector}' is missing or not readonly")
        return readonly



    @keyword("Generic Iframe Assert Text Equals")
    def generic_iframe_assert_text_equals(self, frame_selector, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts the body text of a same-origin iframe equals the expected text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``expected_text`` (required): Exact expected iframe body text.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe body text equals the expected text.

        Example:
        | ${result}= | Generic Iframe Assert Text Equals | iframe | Hello |
        """
        actual = self.generic_iframe_get_text(frame_selector, "body", strip_text=True)
        ok = self._match_text(actual, expected_text, "exact", ignore_case)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe '{frame_selector}' text was '{actual}', expected '{expected_text}'")
        return ok

    @keyword("Generic Iframe Assert Element Text Equals")
    def generic_iframe_assert_element_text_equals(self, frame_selector, inner_selector, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's text equals the expected text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_text`` (required): Exact expected element text.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text equals the expected text.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Equals | iframe | .status | Ready |
        """
        actual = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        ok = self._match_text(actual, expected_text, "exact", ignore_case)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text was '{actual}', expected '{expected_text}'")
        return ok



    @keyword("Generic Iframe Capture Element Text Length")
    def generic_iframe_capture_element_text_length(self, frame_selector, inner_selector):
        """Returns the character length of an iframe element's stripped visible text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Integer length of the element text.

        Example:
        | ${result}= | Generic Iframe Capture Element Text Length | iframe | .inner |
        """
        text = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        return len(str(text))

    @keyword("Generic Iframe Assert Element Text Empty")
    def generic_iframe_assert_element_text_empty(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an iframe element exists and has empty visible text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text is empty.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Empty | iframe | .inner |
        """
        text = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        ok = str(text).strip() == ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text was '{text}', expected empty")
        return ok



    @keyword("Generic Iframe Assert Element Text Starts With")
    def generic_iframe_assert_element_text_starts_with(self, frame_selector, inner_selector, expected_prefix, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's text starts with the expected prefix.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_prefix`` (required): Required text prefix.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text starts with the prefix.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Starts With | iframe | .status | Order |
        """
        actual = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        prefix = str(expected_prefix)
        ok = str(actual).lower().startswith(prefix.lower()) if self._bool(ignore_case) else str(actual).startswith(prefix)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text was '{actual}', expected prefix '{expected_prefix}'")
        return ok

    @keyword("Generic Iframe Assert Element Value Equals")
    def generic_iframe_assert_element_value_equals(self, frame_selector, inner_selector, expected_value, fail_on_error=True):
        """Asserts an iframe input/textarea/select element's value equals the expected value.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_value`` (required): Expected element value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element value equals the expected value.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Equals | iframe | .email-field | user@example.com |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return String(inner.value !== undefined ? inner.value : ''); }",
        )
        ok = value is not None and str(value) == str(expected_value)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' value was '{value}', expected '{expected_value}'")
        return ok



    @keyword("Generic Iframe Capture Element Value")
    def generic_iframe_capture_element_value(self, frame_selector, inner_selector):
        """Returns the current value of an input/textarea/select inside an iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Element value string, or an empty string when unavailable.

        Example:
        | ${result}= | Generic Iframe Capture Element Value | iframe | .email-field |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return ''; } return String(inner.value !== undefined ? inner.value : ''); }",
        )
        return str(value or "")

    @keyword("Generic Iframe Assert Element Text Ends With")
    def generic_iframe_assert_element_text_ends_with(self, frame_selector, inner_selector, expected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's text ends with the expected suffix.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_suffix`` (required): Required text suffix.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text ends with the suffix.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Ends With | iframe | .status | complete |
        """
        actual = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        suffix = str(expected_suffix)
        ok = str(actual).lower().endswith(suffix.lower()) if self._bool(ignore_case) else str(actual).endswith(suffix)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text was '{actual}', expected suffix '{expected_suffix}'")
        return ok



    @keyword("Generic Iframe Assert Element Text Not Equals")
    def generic_iframe_assert_element_text_not_equals(self, frame_selector, inner_selector, unexpected_text, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's text does not equal the unexpected text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_text`` (required): Text that must not match the element text.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text differs from the unexpected text.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Not Equals | iframe | .status | Error |
        """
        actual = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        unexpected = str(unexpected_text)
        ok = str(actual).lower() != unexpected.lower() if self._bool(ignore_case) else str(actual) != unexpected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text was '{actual}', expected something other than '{unexpected_text}'")
        return ok

    @keyword("Generic Iframe Assert Element Value Not Equals")
    def generic_iframe_assert_element_value_not_equals(self, frame_selector, inner_selector, unexpected_value, fail_on_error=True):
        """Asserts an iframe input/textarea/select element's value differs from the unexpected value.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_value`` (required): Value that must not match the element value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and its value differs.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Not Equals | iframe | .email-field | guest@example.com |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return String(inner.value !== undefined ? inner.value : ''); }",
        )
        ok = value is not None and str(value) != str(unexpected_value)
        if not ok and self._bool(fail_on_error):
            if value is None:
                self._fail(f"Iframe element '{inner_selector}' was not found")
            self._fail(f"Iframe element '{inner_selector}' value was '{value}', expected something other than '{unexpected_value}'")
        return ok



    @keyword("Generic Iframe Assert Element Attribute Equals")
    def generic_iframe_assert_element_attribute_equals(self, frame_selector, inner_selector, attribute_name, expected_value, fail_on_error=True):
        """Asserts an iframe element's attribute equals the expected value.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_value`` (required): Expected attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element attribute exists and equals the expected value.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Equals | iframe | .submit | type | submit |
        """
        actual = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = actual is not None and str(actual) == str(expected_value)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was '{actual}', expected '{expected_value}'")
        return ok

    @keyword("Generic Iframe Assert Element Has Attribute")
    def generic_iframe_assert_element_has_attribute(self, frame_selector, inner_selector, attribute_name, fail_on_error=True):
        """Asserts an iframe element exists and has the given attribute.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name expected to exist.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element has the attribute.

        Example:
        | ${result}= | Generic Iframe Assert Element Has Attribute | iframe | .submit | disabled |
        """
        actual = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = actual is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' has no attribute '{attribute_name}'")
        return ok



    @keyword("Generic Iframe Assert Element Attribute Not Equals")
    def generic_iframe_assert_element_attribute_not_equals(self, frame_selector, inner_selector, attribute_name, unexpected_value, fail_on_error=True):
        """Asserts an iframe element's attribute is absent or differs from the unexpected value.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_value`` (required): Attribute value that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute is absent or differs from the unexpected value.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Not Equals | iframe | .submit | type | button |
        """
        actual = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = actual is None or str(actual) != str(unexpected_value)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was '{actual}', expected something other than '{unexpected_value}'")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Contains")
    def generic_iframe_assert_element_attribute_contains(self, frame_selector, inner_selector, attribute_name, expected_substring, fail_on_error=True):
        """Asserts an iframe element's attribute contains the expected substring.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_substring`` (required): Substring expected inside the attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute contains the expected substring.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Contains | iframe | .btn | class | primary |
        """
        actual = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = actual is not None and str(expected_substring) in str(actual)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was '{actual}', expected to contain '{expected_substring}'")
        return ok



    @keyword("Generic Iframe Assert Element Attribute Starts With")
    def generic_iframe_assert_element_attribute_starts_with(self, frame_selector, inner_selector, attribute_name, expected_prefix, fail_on_error=True):
        """Asserts an iframe element's attribute starts with the expected prefix.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_prefix`` (required): Required attribute value prefix.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and starts with the prefix.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Starts With | iframe | .btn | class | btn- |
        """
        actual = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = actual is not None and str(actual).startswith(str(expected_prefix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was '{actual}', expected prefix '{expected_prefix}'")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Ends With")
    def generic_iframe_assert_element_attribute_ends_with(self, frame_selector, inner_selector, attribute_name, expected_suffix, fail_on_error=True):
        """Asserts an iframe element's attribute ends with the expected suffix.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_suffix`` (required): Required attribute value suffix.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and ends with the suffix.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Ends With | iframe | .btn | class | -primary |
        """
        actual = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = actual is not None and str(actual).endswith(str(expected_suffix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was '{actual}', expected suffix '{expected_suffix}'")
        return ok



    @keyword("Generic Iframe Assert Element Attribute Matches Regex")
    def generic_iframe_assert_element_attribute_matches_regex(self, frame_selector, inner_selector, attribute_name, pattern, fail_on_error=True):
        """Asserts an iframe element's attribute matches the given regular expression.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``pattern`` (required): Regular expression pattern that must match the attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and matches the regex.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Matches Regex | iframe | .btn | class | ^btn-\\\\d+$ |
        """
        actual = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = actual is not None and re.search(str(pattern), str(actual)) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was '{actual}', expected to match '{pattern}'")
        return ok

    @keyword("Generic Iframe Assert Element Text Matches Regex")
    def generic_iframe_assert_element_text_matches_regex(self, frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's text matches the given regular expression.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``pattern`` (required): Regular expression pattern that must match the element text.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text matches the regex.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Matches Regex | iframe | .status | ^Order #\\\\d+$ |
        """
        actual = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), str(actual), flags) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text was '{actual}', expected to match '{pattern}'")
        return ok

    @keyword("Generic Iframe Capture Element Value Length")
    def generic_iframe_capture_element_value_length(self, frame_selector, inner_selector):
        """Returns the character length of an input/textarea/select value inside an iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Integer character length of the element value (0 when missing or empty).

        Example:
        | ${result}= | Generic Iframe Capture Element Value Length | iframe | .email-field |
        """
        value = self.generic_iframe_capture_element_value(frame_selector, inner_selector)
        return len(str(value or ""))

    @keyword("Generic Iframe Assert Element Value Matches Regex")
    def generic_iframe_assert_element_value_matches_regex(self, frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's value matches the given regular expression.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``pattern`` (required): Regular expression pattern that the value must match.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element value matches the regex.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Matches Regex | iframe | .email-field | ^.+@.+$ |
        """
        actual = self.generic_iframe_capture_element_value(frame_selector, inner_selector)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), str(actual), flags) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' value was '{actual}', expected to match '{pattern}'")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Not Matches Regex")
    def generic_iframe_assert_element_attribute_not_matches_regex(self, frame_selector, inner_selector, attribute_name, pattern, fail_on_error=True):
        """Asserts an iframe element's attribute value does not match a regular expression.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``pattern`` (required): Regular expression pattern that the attribute value must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute is missing or does not match the regex.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Not Matches Regex | iframe | .inner | class | ^disabled- |
        """
        actual = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = actual is None or re.search(str(pattern), str(actual)) is None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was '{actual}', expected not to match '{pattern}'")
        return ok

    @keyword("Generic Iframe Assert Element Text Length At Least")
    def generic_iframe_assert_element_text_length_at_least(self, frame_selector, inner_selector, minimum_length, fail_on_error=True):
        """Asserts an iframe element's stripped visible text length is at least the minimum.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``minimum_length`` (required): Minimum required number of characters.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text length is at least the minimum.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Length At Least | iframe | .inner | 3 |
        """
        text = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        actual = len(str(text))
        ok = actual >= int(minimum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text length was {actual}, expected at least {minimum_length}")
        return ok

    @keyword("Generic Iframe Assert Element Value Empty")
    def generic_iframe_assert_element_value_empty(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an iframe input/textarea/select element exists and its value is empty.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and its value is empty.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Empty | iframe | .email-field |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return String(inner.value !== undefined ? inner.value : ''); }",
        )
        ok = value is not None and str(value) == ""
        if not ok and self._bool(fail_on_error):
            if value is None:
                self._fail(f"Iframe element '{inner_selector}' was not found")
            self._fail(f"Iframe element '{inner_selector}' value was '{value}', expected empty")
        return ok

    @keyword("Generic Iframe Assert Element Value Not Empty")
    def generic_iframe_assert_element_value_not_empty(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an iframe input/textarea/select element exists and its value is not empty.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and its value is non-empty.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Not Empty | iframe | .email-field |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return String(inner.value !== undefined ? inner.value : ''); }",
        )
        ok = value is not None and str(value) != ""
        if not ok and self._bool(fail_on_error):
            if value is None:
                self._fail(f"Iframe element '{inner_selector}' was not found")
            self._fail(f"Iframe element '{inner_selector}' value was empty")
        return ok

    @keyword("Generic Iframe Assert Element Text Length At Most")
    def generic_iframe_assert_element_text_length_at_most(self, frame_selector, inner_selector, maximum_length, fail_on_error=True):
        """Asserts an iframe element's stripped visible text length is at most the maximum.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``maximum_length`` (required): Maximum allowed number of characters.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text length is at most the maximum.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Length At Most | iframe | .inner | 50 |
        """
        text = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        actual = len(str(text))
        ok = actual <= int(maximum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text length was {actual}, expected at most {maximum_length}")
        return ok

    @keyword("Generic Iframe Assert Element Value Length At Most")
    def generic_iframe_assert_element_value_length_at_most(self, frame_selector, inner_selector, maximum_length, fail_on_error=True):
        """Asserts an iframe input/textarea/select value length is at most the maximum.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``maximum_length`` (required): Maximum allowed number of characters.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element value length is at most the maximum.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Length At Most | iframe | .field | 50 |
        """
        actual = int(self.generic_iframe_capture_element_value_length(frame_selector, inner_selector))
        ok = actual <= int(maximum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' value length was {actual}, expected at most {maximum_length}")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Not Empty")
    def generic_iframe_assert_element_attribute_not_empty(self, frame_selector, inner_selector, attribute_name, fail_on_error=True):
        """Asserts an iframe element exists and its attribute value is not empty.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name expected to be non-empty.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and the attribute has a non-empty trimmed value.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Not Empty | iframe | .field | placeholder |
        """
        value = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = value is not None and str(value).strip() != ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was empty or missing")
        return ok

    @keyword("Generic Iframe Assert Element Value Length At Least")
    def generic_iframe_assert_element_value_length_at_least(self, frame_selector, inner_selector, minimum_length, fail_on_error=True):
        """Asserts an iframe input/textarea/select value length is at least the minimum.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``minimum_length`` (required): Minimum required number of characters.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element value length is at least the minimum.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Length At Least | iframe | .field | 3 |
        """
        actual = int(self.generic_iframe_capture_element_value_length(frame_selector, inner_selector))
        ok = actual >= int(minimum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' value length was {actual}, expected at least {minimum_length}")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Length At Least")
    def generic_iframe_assert_element_attribute_length_at_least(self, frame_selector, inner_selector, attribute_name, minimum_length, fail_on_error=True):
        """Asserts an iframe element attribute exists and its value length is at least the minimum.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``minimum_length`` (required): Minimum required character length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and its value length is at least the minimum.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Length At Least | iframe | .field | placeholder | 3 |
        """
        value = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        actual = 0 if value is None else len(str(value))
        ok = value is not None and actual >= int(minimum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' length was {actual}, expected at least {minimum_length}")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Length At Most")
    def generic_iframe_assert_element_attribute_length_at_most(self, frame_selector, inner_selector, attribute_name, maximum_length, fail_on_error=True):
        """Asserts an iframe element attribute exists and its value length is at most the maximum.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``maximum_length`` (required): Maximum allowed character length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and its value length is at most the maximum.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Length At Most | iframe | .field | placeholder | 50 |
        """
        value = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        actual = 0 if value is None else len(str(value))
        ok = value is not None and actual <= int(maximum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' length was {actual}, expected at most {maximum_length}")
        return ok

    @keyword("Generic Iframe Assert Element Text Length Equals")
    def generic_iframe_assert_element_text_length_equals(self, frame_selector, inner_selector, expected_length, fail_on_error=True):
        """Asserts an iframe element's stripped visible text length equals the expected value.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_length`` (required): Exact expected text length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text length matches the expected length.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Length Equals | iframe | .inner | 5 |
        """
        text = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        actual = len(str(text))
        ok = actual == int(expected_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text length was {actual}, expected {expected_length}")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Length Equals")
    def generic_iframe_assert_element_attribute_length_equals(self, frame_selector, inner_selector, attribute_name, expected_length, fail_on_error=True):
        """Asserts an iframe element attribute length equals the expected value.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_length`` (required): Exact expected attribute value length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and its value length matches.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Length Equals | iframe | .field | placeholder | 10 |
        """
        value = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        actual = 0 if value is None else len(str(value))
        ok = value is not None and actual == int(expected_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' length was {actual}, expected {expected_length}")
        return ok

    @keyword("Generic Iframe Assert Element Text Length Not Equals")
    def generic_iframe_assert_element_text_length_not_equals(self, frame_selector, inner_selector, unexpected_length, fail_on_error=True):
        """Asserts an iframe element's stripped visible text length differs from the unexpected length.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_length`` (required): Text length that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text length differs from the unexpected length.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Length Not Equals | iframe | .inner | 0 |
        """
        text = self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True)
        actual = len(str(text))
        ok = actual != int(unexpected_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text length was {actual}, expected something other than {unexpected_length}")
        return ok

    @keyword("Generic Iframe Assert Element Value Length Equals")
    def generic_iframe_assert_element_value_length_equals(self, frame_selector, inner_selector, expected_length, fail_on_error=True):
        """Asserts an iframe input/textarea/select value length equals the expected value.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_length`` (required): Exact expected value length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element value length matches the expected length.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Length Equals | iframe | .field | 6 |
        """
        actual = int(self.generic_iframe_capture_element_value_length(frame_selector, inner_selector))
        ok = actual == int(expected_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' value length was {actual}, expected {expected_length}")
        return ok

    @keyword("Generic Iframe Assert Element Value Length Not Equals")
    def generic_iframe_assert_element_value_length_not_equals(self, frame_selector, inner_selector, unexpected_length, fail_on_error=True):
        """Asserts an iframe element's value length differs from the unexpected length.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_length`` (required): Value length that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element value length differs from the unexpected length.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Length Not Equals | iframe | .field | 0 |
        """
        actual = int(self.generic_iframe_capture_element_value_length(frame_selector, inner_selector))
        ok = actual != int(unexpected_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' value length was {actual}, expected something other than {unexpected_length}")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Length Not Equals")
    def generic_iframe_assert_element_attribute_length_not_equals(self, frame_selector, inner_selector, attribute_name, unexpected_length, fail_on_error=True):
        """Asserts an iframe element attribute length differs from the unexpected length.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_length`` (required): Attribute length that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and its length differs.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Length Not Equals | iframe | .field | placeholder | 0 |
        """
        value = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        actual = 0 if value is None else len(str(value))
        ok = value is not None and actual != int(unexpected_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' length was {actual}, expected something other than {unexpected_length}")
        return ok

    @keyword("Generic Iframe Capture Element Attribute Length")
    def generic_iframe_capture_element_attribute_length(self, frame_selector, inner_selector, attribute_name):
        """Returns the character length of an element attribute inside an iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.

        Returns:
        Integer character length of the attribute value (0 when missing or empty).

        Example:
        | ${result}= | Generic Iframe Capture Element Attribute Length | iframe | .field | placeholder |
        """
        value = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        return 0 if value is None else len(str(value))

    @keyword("Generic Iframe Assert Element Attribute Length Not Empty")
    def generic_iframe_assert_element_attribute_length_not_empty(self, frame_selector, inner_selector, attribute_name, fail_on_error=True):
        """Asserts an iframe element attribute exists and has a non-empty value.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists with a non-empty value.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Length Not Empty | iframe | .field | placeholder |
        """
        actual = int(self.generic_iframe_capture_element_attribute_length(frame_selector, inner_selector, attribute_name))
        ok = actual > 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was missing or empty")
        return ok

    @keyword("Generic Iframe Assert Element Text Length Not Empty")
    def generic_iframe_assert_element_text_length_not_empty(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an iframe element's stripped visible text is non-empty.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element text length is greater than zero.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Length Not Empty | iframe | .message |
        """
        actual = int(self.generic_iframe_capture_element_text_length(frame_selector, inner_selector) or 0)
        ok = actual > 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text was empty")
        return ok

    @keyword("Generic Iframe Assert Element Value Length Not Empty")
    def generic_iframe_assert_element_value_length_not_empty(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an iframe input/textarea/select value is non-empty.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element value length is greater than zero.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Length Not Empty | iframe | .email-field |
        """
        actual = int(self.generic_iframe_capture_element_value_length(frame_selector, inner_selector) or 0)
        ok = actual > 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' value was empty")
        return ok

    @keyword("Generic Iframe Capture Element Attribute")
    def generic_iframe_capture_element_attribute(self, frame_selector, inner_selector, attribute_name):
        """Returns an element attribute value inside an iframe as a string.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to read.

        Returns:
        String attribute value, or an empty string when the attribute is missing.

        Example:
        | ${result}= | Generic Iframe Capture Element Attribute | iframe | .field | placeholder |
        """
        value = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        return "" if value is None else str(value)

    @keyword("Generic Iframe Assert Element Text Not Matches Regex")
    def generic_iframe_assert_element_text_not_matches_regex(self, frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's stripped visible text does not match a regular expression.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``pattern`` (required): Regular expression that must not match the element text.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element text does not match the pattern.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Not Matches Regex | iframe | .message | ^Error |
        """
        actual = str(self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True) or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text was '{actual}', expected not to match '{pattern}'")
        return ok

    @keyword("Generic Iframe Capture Element HTML")
    def generic_iframe_capture_element_html(self, frame_selector, inner_selector):
        """Returns the HTML markup of an element inside an iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        String HTML markup of the element, or an empty string when missing.

        Example:
        | ${result}= | Generic Iframe Capture Element HTML | iframe | .card |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return String(inner.outerHTML || inner.innerHTML || ''); }",
            extra_args=[inner_selector],
        )
        return "" if value is None else str(value)

    @keyword("Generic Iframe Assert Element Text Contains Ignore Case")
    def generic_iframe_assert_element_text_contains_ignore_case(self, frame_selector, inner_selector, expected_text, fail_on_error=True):
        """Asserts an iframe element's visible text contains the expected text, ignoring case.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_text`` (required): Substring expected in the element text, case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element text contains the expected text.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Contains Ignore Case | iframe | .message | welcome |
        """
        actual = str(self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True) or "")
        ok = str(expected_text).lower() in actual.lower()
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text was '{actual}', expected to contain '{expected_text}' ignoring case")
        return ok

    @keyword("Generic Iframe Assert Element HTML Not Empty")
    def generic_iframe_assert_element_html_not_empty(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an iframe element exists and has non-empty HTML markup.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element HTML is non-empty.

        Example:
        | ${result}= | Generic Iframe Assert Element HTML Not Empty | iframe | .card |
        """
        html = str(self.generic_iframe_capture_element_html(frame_selector, inner_selector) or "").strip()
        ok = html != ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' HTML was empty")
        return ok

    @keyword("Generic Iframe Assert Element HTML Contains")
    def generic_iframe_assert_element_html_contains(self, frame_selector, inner_selector, expected_html, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's HTML markup contains the expected text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_html`` (required): HTML text expected inside the element markup.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element HTML contains the expected text.

        Example:
        | ${result}= | Generic Iframe Assert Element HTML Contains | iframe | .card | Hello |
        """
        html = str(self.generic_iframe_capture_element_html(frame_selector, inner_selector) or "")
        needle = str(expected_html)
        ok = needle.lower() in html.lower() if self._bool(ignore_case) else needle in html
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' HTML did not contain '{expected_html}'")
        return ok

    @keyword("Generic Iframe Assert Element HTML Not Contains")
    def generic_iframe_assert_element_html_not_contains(self, frame_selector, inner_selector, unexpected_html, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's HTML markup does not contain the unexpected text.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_html`` (required): HTML text that must not appear in the element markup.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element HTML does not contain the text.

        Example:
        | ${result}= | Generic Iframe Assert Element HTML Not Contains | iframe | .card | secret |
        """
        html = str(self.generic_iframe_capture_element_html(frame_selector, inner_selector) or "")
        needle = str(unexpected_html)
        ok = needle.lower() not in html.lower() if self._bool(ignore_case) else needle not in html
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' HTML unexpectedly contained '{unexpected_html}'")
        return ok

    @keyword("Generic Iframe Assert Element HTML Matches Regex")
    def generic_iframe_assert_element_html_matches_regex(self, frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's HTML markup matches a regular expression.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``pattern`` (required): Regular expression expected to match the element markup.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element HTML matches the pattern.

        Example:
        | ${result}= | Generic Iframe Assert Element HTML Matches Regex | iframe | .card | <div[^>]*>Hello |
        """
        html = str(self.generic_iframe_capture_element_html(frame_selector, inner_selector) or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), html, flags) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' HTML did not match '{pattern}'")
        return ok

    @keyword("Generic Iframe Capture Element Tag Name")
    def generic_iframe_capture_element_tag_name(self, frame_selector, inner_selector):
        """Returns the lowercase tag name of an element inside an iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Lowercase tag name string, or an empty string when the element is missing.

        Example:
        | ${result}= | Generic Iframe Capture Element Tag Name | iframe | .field |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return String(inner.tagName || '').toLowerCase(); }",
            extra_args=[inner_selector],
        )
        return "" if value is None else str(value).lower()

    @keyword("Generic Iframe Assert Element Text Not Starts With")
    def generic_iframe_assert_element_text_not_starts_with(self, frame_selector, inner_selector, unexpected_prefix, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's stripped visible text does not start with the prefix.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_prefix`` (required): Prefix that must not start the element text.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element text does not start with the prefix.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Not Starts With | iframe | .message | Error |
        """
        actual = str(self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=True) or "")
        prefix = str(unexpected_prefix)
        ok = not (actual.lower().startswith(prefix.lower()) if self._bool(ignore_case) else actual.startswith(prefix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text '{actual}' unexpectedly started with '{unexpected_prefix}'")
        return ok

    @keyword("Generic Iframe Assert Element Tag Name Equals")
    def generic_iframe_assert_element_tag_name_equals(self, frame_selector, inner_selector, expected_tag_name, fail_on_error=True):
        """Asserts an iframe element's lowercase tag name equals the expected tag.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_tag_name`` (required): Expected lowercase tag name (for example ``div``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name matches.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Equals | iframe | ${SELECTOR} | div |
        """
        actual = str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or "")
        expected = str(expected_tag_name).strip().lower()
        ok = actual.lower() == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' tag name was '{actual}', expected '{expected_tag_name}'")
        return ok

    @keyword("Generic Iframe Assert Element Tag Name Not Equals")
    def generic_iframe_assert_element_tag_name_not_equals(self, frame_selector, inner_selector, unexpected_tag_name, fail_on_error=True):
        """Asserts an iframe element's lowercase tag name differs from the unexpected tag.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_tag_name`` (required): Tag name that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name differs from the unexpected tag.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Not Equals | iframe | ${SELECTOR} | span |
        """
        actual = str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or "")
        ok = actual.lower() != str(unexpected_tag_name).strip().lower()
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' tag name was '{actual}', expected something other than '{unexpected_tag_name}'")
        return ok

    @keyword("Generic Iframe Assert Element Tag Name Not Empty")
    def generic_iframe_assert_element_tag_name_not_empty(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an iframe element has a non-empty lowercase tag name.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name is non-empty.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Not Empty | iframe | ${SELECTOR} |
        """
        actual = str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or "")
        ok = actual.strip() != ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' has an empty tag name")
        return ok

    @keyword("Generic Iframe Assert Element Tag Name Not Matches Regex")
    def generic_iframe_assert_element_tag_name_not_matches_regex(self, frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's lowercase tag name does not match a regular expression.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``pattern`` (required): Regular expression pattern that must not match the tag name.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name does not match the pattern.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Not Matches Regex | iframe | ${SELECTOR} | ^span$ |
        """
        actual = str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' tag name '{actual}' unexpectedly matched '{pattern}'")
        return ok

    @keyword("Generic Iframe Capture Element Tag Name Length")
    def generic_iframe_capture_element_tag_name_length(self, frame_selector, inner_selector):
        """Returns the character length of an iframe element's lowercase tag name.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Integer length of the tag name, or ``0`` when the element is missing.

        Example:
        | ${result}= | Generic Iframe Capture Element Tag Name Length | iframe | .field |
        """
        return len(str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or ""))

    @keyword("Generic Iframe Assert Element Tag Name Length At Least")
    def generic_iframe_assert_element_tag_name_length_at_least(self, frame_selector, inner_selector, minimum_length, fail_on_error=True):
        """Asserts an iframe element's tag name length is at least the minimum length.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``minimum_length`` (required): Minimum required tag name length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name length is at least the minimum.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Length At Least | iframe | ${SELECTOR} | 2 |
        """
        actual = len(str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or ""))
        ok = actual >= int(minimum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' tag name length was {actual}, expected at least {minimum_length}")
        return ok

    @keyword("Generic Iframe Assert Element Tag Name Length At Most")
    def generic_iframe_assert_element_tag_name_length_at_most(self, frame_selector, inner_selector, maximum_length, fail_on_error=True):
        """Asserts an iframe element's tag name length is at most the maximum length.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``maximum_length`` (required): Maximum allowed tag name length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name length is at most the maximum.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Length At Most | iframe | ${SELECTOR} | 10 |
        """
        actual = len(str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or ""))
        ok = actual <= int(maximum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' tag name length was {actual}, expected at most {maximum_length}")
        return ok

    @keyword("Generic Iframe Assert Element Tag Name Length Not Equals")
    def generic_iframe_assert_element_tag_name_length_not_equals(self, frame_selector, inner_selector, unexpected_length, fail_on_error=True):
        """Asserts an iframe element's tag name length differs from the unexpected length.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_length`` (required): Tag name length that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name length differs from the unexpected length.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Length Not Equals | iframe | ${SELECTOR} | 0 |
        """
        actual = len(str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or ""))
        ok = actual != int(unexpected_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' tag name length was {actual}, expected something other than {unexpected_length}")
        return ok

    @keyword("Generic Iframe Assert Element Tag Name Length Equals")
    def generic_iframe_assert_element_tag_name_length_equals(self, frame_selector, inner_selector, expected_length, fail_on_error=True):
        """Asserts an iframe element's tag name length equals the expected length.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_length`` (required): Expected tag name length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name length matches.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Length Equals | iframe | ${SELECTOR} | 3 |
        """
        actual = len(str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or ""))
        ok = actual == int(expected_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' tag name length was {actual}, expected {expected_length}")
        return ok

    @keyword("Generic Iframe Assert Element Tag Name Matches Regex")
    def generic_iframe_assert_element_tag_name_matches_regex(self, frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's lowercase tag name matches a regular expression.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``pattern`` (required): Regular expression pattern expected to match the tag name.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name matches the pattern.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Matches Regex | iframe | ${SELECTOR} | ^div$ |
        """
        actual = str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' tag name '{actual}' did not match '{pattern}'")
        return ok

    @keyword("Generic Iframe Assert Element Tag Name Not Starts With")
    def generic_iframe_assert_element_tag_name_not_starts_with(self, frame_selector, inner_selector, unexpected_prefix, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's lowercase tag name does not start with the prefix.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_prefix`` (required): Prefix that must not start the tag name.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name does not start with the prefix.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Not Starts With | iframe | ${SELECTOR} | span |
        """
        actual = str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or "")
        prefix = str(unexpected_prefix)
        ok = not (actual.lower().startswith(prefix.lower()) if self._bool(ignore_case) else actual.startswith(prefix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' tag name '{actual}' unexpectedly started with '{unexpected_prefix}'")
        return ok

    @keyword("Generic Iframe Assert Element Tag Name Not Ends With")
    def generic_iframe_assert_element_tag_name_not_ends_with(self, frame_selector, inner_selector, unexpected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's lowercase tag name does not end with the suffix.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_suffix`` (required): Suffix that must not end the tag name.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name does not end with the suffix.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Not Ends With | iframe | ${SELECTOR} | span |
        """
        actual = str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or "")
        suffix = str(unexpected_suffix)
        ok = not (actual.lower().endswith(suffix.lower()) if self._bool(ignore_case) else actual.endswith(suffix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' tag name '{actual}' unexpectedly ended with '{unexpected_suffix}'")
        return ok

    @keyword("Generic Iframe Assert Element Tag Name Length Not Empty")
    def generic_iframe_assert_element_tag_name_length_not_empty(self, frame_selector, inner_selector, fail_on_error=True):
        """Asserts an iframe element's tag name length is greater than zero.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element tag name length is non-zero.

        Example:
        | ${result}= | Generic Iframe Assert Element Tag Name Length Not Empty | iframe | ${SELECTOR} |
        """
        actual = len(str(self.generic_iframe_capture_element_tag_name(frame_selector, inner_selector) or ""))
        ok = actual > 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' has an empty tag name")
        return ok

    @keyword("Generic Iframe Assert Element Value Not Matches Regex")
    def generic_iframe_assert_element_value_not_matches_regex(self, frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's value does not match a regular expression.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``pattern`` (required): Regular expression pattern that must not match the element value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element value does not match the pattern.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Not Matches Regex | iframe | ${SELECTOR} | ^error |
        """
        actual = str(self.generic_iframe_capture_element_value(frame_selector, inner_selector) or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' value '{actual}' unexpectedly matched '{pattern}'")
        return ok

    @keyword("Generic Iframe Assert Element HTML Not Matches Regex")
    def generic_iframe_assert_element_html_not_matches_regex(self, frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True):
        """Asserts an iframe element's HTML does not match a regular expression.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``pattern`` (required): Regular expression pattern that must not match the element HTML.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element HTML does not match the pattern.

        Example:
        | ${result}= | Generic Iframe Assert Element HTML Not Matches Regex | iframe | ${SELECTOR} | <script |
        """
        actual = str(self.generic_iframe_capture_element_html(frame_selector, inner_selector) or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' HTML unexpectedly matched '{pattern}'")
        return ok

    @keyword("Generic Iframe Capture Element Text")
    def generic_iframe_capture_element_text(self, frame_selector, inner_selector, strip_text=True):
        """Returns the visible text of an element inside an iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``strip_text`` (default ``True``): When ``True``, collapse and trim whitespace; when ``False``, return raw text.

        Returns:
        String visible text of the iframe element, or an empty string when missing.

        Example:
        | ${result}= | Generic Iframe Capture Element Text | iframe | .message |
        """
        return str(self.generic_iframe_get_text(frame_selector, inner_selector, strip_text=strip_text) or "")

    @keyword("Generic Iframe Capture Element Count")
    def generic_iframe_capture_element_count(self, frame_selector, inner_selector):
        """Returns the number of elements matching inner_selector inside an iframe.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.

        Returns:
        Integer count of matching elements inside the iframe.

        Example:
        | ${result}= | Generic Iframe Capture Element Count | iframe | .inner |
        """
        return int(self.generic_iframe_element_count(frame_selector, inner_selector) or 0)

    @keyword("Generic Iframe Assert Element Count At Most")
    def generic_iframe_assert_element_count_at_most(self, frame_selector, inner_selector, maximum_count, fail_on_error=True):
        """Asserts an iframe contains at most maximum_count matching elements.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``maximum_count`` (required): Maximum allowed number of matching elements.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the matching element count is at most the maximum.

        Example:
        | ${result}= | Generic Iframe Assert Element Count At Most | iframe | .inner | 5 |
        """
        actual = self.generic_iframe_element_count(frame_selector, inner_selector)
        ok = int(actual) <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe '{frame_selector}' has {actual} elements matching '{inner_selector}', expected at most {maximum_count}")
        return ok

    @keyword("Generic Iframe Assert Element Count Equals")
    def generic_iframe_assert_element_count_equals(self, frame_selector, inner_selector, expected_count, fail_on_error=True):
        """Asserts an iframe contains exactly expected_count matching elements.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_count`` (required): Expected number of matching elements.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the matching element count equals the expected count.

        Example:
        | ${result}= | Generic Iframe Assert Element Count Equals | iframe | .inner | 3 |
        """
        actual = self.generic_iframe_element_count(frame_selector, inner_selector)
        ok = int(actual) == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe '{frame_selector}' has {actual} elements matching '{inner_selector}', expected {expected_count}")
        return ok

    @keyword("Generic Iframe Assert Element Count Not Equals")
    def generic_iframe_assert_element_count_not_equals(self, frame_selector, inner_selector, unexpected_count, fail_on_error=True):
        """Asserts an iframe does not contain exactly unexpected_count matching elements.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``unexpected_count`` (required): Element count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the matching element count differs from the unexpected count.

        Example:
        | ${result}= | Generic Iframe Assert Element Count Not Equals | iframe | .inner | 0 |
        """
        actual = self.generic_iframe_element_count(frame_selector, inner_selector)
        ok = int(actual) != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe '{frame_selector}' has {actual} elements matching '{inner_selector}', expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Not Contains")
    def generic_iframe_assert_element_attribute_not_contains(self, frame_selector, inner_selector, attribute_name, unexpected_substring, fail_on_error=True):
        """Asserts an iframe element's attribute does not contain the unexpected substring.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_substring`` (required): Substring that must not appear in the attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and does not contain the substring.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Not Contains | iframe | .btn | class | disabled |
        """
        actual = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = actual is not None and str(unexpected_substring) not in str(actual)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was '{actual}', expected not to contain '{unexpected_substring}'")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Not Starts With")
    def generic_iframe_assert_element_attribute_not_starts_with(self, frame_selector, inner_selector, attribute_name, unexpected_prefix, fail_on_error=True):
        """Asserts an iframe element's attribute does not start with the unexpected prefix.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_prefix`` (required): Prefix that must not start the attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and does not start with the prefix.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Not Starts With | iframe | .btn | class | legacy- |
        """
        actual = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = actual is not None and not str(actual).startswith(str(unexpected_prefix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was '{actual}', expected not to start with '{unexpected_prefix}'")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Not Ends With")
    def generic_iframe_assert_element_attribute_not_ends_with(self, frame_selector, inner_selector, attribute_name, unexpected_suffix, fail_on_error=True):
        """Asserts an iframe element's attribute does not end with the unexpected suffix.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_suffix`` (required): Suffix that must not end the attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and does not end with the suffix.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Not Ends With | iframe | .btn | class | -legacy |
        """
        actual = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = actual is not None and not str(actual).endswith(str(unexpected_suffix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was '{actual}', expected not to end with '{unexpected_suffix}'")
        return ok

    @keyword("Generic Iframe Assert Element Text Not Empty")
    def generic_iframe_assert_element_text_not_empty(self, frame_selector, inner_selector, strip_text=True, fail_on_error=True):
        """Asserts an iframe element's visible text is not empty.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``strip_text`` (default ``True``): When ``True``, collapse and trim whitespace before checking.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the iframe element text is non-empty.

        Example:
        | ${result}= | Generic Iframe Assert Element Text Not Empty | iframe | .message |
        """
        actual = str(self.generic_iframe_capture_element_text(frame_selector, inner_selector, strip_text=strip_text) or "")
        ok = actual.strip() != ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' text was empty")
        return ok

    @keyword("Generic Iframe Assert Element Attribute Empty")
    def generic_iframe_assert_element_attribute_empty(self, frame_selector, inner_selector, attribute_name, fail_on_error=True):
        """Asserts an iframe element's attribute is missing or has an empty trimmed value.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute is missing or empty.

        Example:
        | ${result}= | Generic Iframe Assert Element Attribute Empty | iframe | .field | placeholder |
        """
        value = self.generic_iframe_get_attribute(frame_selector, inner_selector, attribute_name)
        ok = value is None or str(value).strip() == ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframe element '{inner_selector}' attribute '{attribute_name}' was '{value}', expected empty or missing")
        return ok

    @keyword("Generic Iframe Assert Element Value Contains")
    def generic_iframe_assert_element_value_contains(self, frame_selector, inner_selector, expected_substring, ignore_case=False, fail_on_error=True):
        """Asserts an iframe input/textarea/select element's value contains the expected substring.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_substring`` (required): Substring expected in the element value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and its value contains the substring.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Contains | iframe | .email-field | @example.com |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return String(inner.value !== undefined ? inner.value : ''); }",
        )
        expected = str(expected_substring)
        ok = value is not None and ((expected.lower() in str(value).lower()) if self._bool(ignore_case) else (expected in str(value)))
        if not ok and self._bool(fail_on_error):
            if value is None:
                self._fail(f"Iframe element '{inner_selector}' was not found")
            self._fail(f"Iframe element '{inner_selector}' value was '{value}', expected to contain '{expected_substring}'")
        return ok

    @keyword("Generic Iframe Assert Element Value Starts With")
    def generic_iframe_assert_element_value_starts_with(self, frame_selector, inner_selector, expected_prefix, ignore_case=False, fail_on_error=True):
        """Asserts an iframe input/textarea/select element's value starts with the expected prefix.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_prefix`` (required): Prefix expected at the start of the element value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and its value starts with the prefix.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Starts With | iframe | .email-field | user@ |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return String(inner.value !== undefined ? inner.value : ''); }",
        )
        prefix = str(expected_prefix)
        ok = value is not None and ((str(value).lower().startswith(prefix.lower())) if self._bool(ignore_case) else str(value).startswith(prefix))
        if not ok and self._bool(fail_on_error):
            if value is None:
                self._fail(f"Iframe element '{inner_selector}' was not found")
            self._fail(f"Iframe element '{inner_selector}' value was '{value}', expected to start with '{expected_prefix}'")
        return ok

    @keyword("Generic Iframe Assert Element Value Ends With")
    def generic_iframe_assert_element_value_ends_with(self, frame_selector, inner_selector, expected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts an iframe input/textarea/select element's value ends with the expected suffix.

        Arguments:
        - ``frame_selector`` (required): Selector for the same-origin iframe.
        - ``inner_selector`` (required): Selector for the element inside the iframe.
        - ``expected_suffix`` (required): Suffix expected at the end of the element value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and its value ends with the suffix.

        Example:
        | ${result}= | Generic Iframe Assert Element Value Ends With | iframe | .email-field | @example.com |
        """
        value = self._run(
            frame_selector,
            inner_selector,
            "if (!inner) { return null; } return String(inner.value !== undefined ? inner.value : ''); }",
        )
        suffix = str(expected_suffix)
        ok = value is not None and ((str(value).lower().endswith(suffix.lower())) if self._bool(ignore_case) else str(value).endswith(suffix))
        if not ok and self._bool(fail_on_error):
            if value is None:
                self._fail(f"Iframe element '{inner_selector}' was not found")
            self._fail(f"Iframe element '{inner_selector}' value was '{value}', expected to end with '{expected_suffix}'")
        return ok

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

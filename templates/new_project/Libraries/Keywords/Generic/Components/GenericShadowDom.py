import re
from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericShadowDom(GenericSupport):
    """Generic keywords for elements inside open Shadow DOM roots (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    _PREFIX = (
        "(elements,arg)=>{ const roots=[document]; "
        "const walk=(node)=>{ if (!node || !node.querySelectorAll) { return; } "
        "node.querySelectorAll('*').forEach((el)=>{ if (el.shadowRoot) { roots.push(el.shadowRoot); walk(el.shadowRoot); } }); }; "
        "walk(document); "
        "const findAll=(sel)=>{ const out=[]; roots.forEach((root)=>{ out.push(...root.querySelectorAll(sel)); }); return out; }; "
        "const findOne=(sel)=>{ for (const root of roots) { const el=root.querySelector(sel); if (el) { return el; } } return null; }; "
        "const sel=String(arg[0]); const el=findOne(sel); "
    )

    def _run(self, css_selector, body, arg=None):
        script = self._PREFIX + body
        return self.web.evaluate_javascript(
            "html", script, arg=[css_selector] + list(arg or []), all_elements=False
        )

    @keyword("Generic Shadow Element Exists")
    def generic_shadow_element_exists(self, css_selector):
        """Handles Shadow DOM action: element exists.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Element Exists | .toast |
        """
        return bool(self._run(css_selector, "return Boolean(el); }"))

    @keyword("Generic Shadow Count")
    def generic_shadow_count(self, css_selector):
        """Handles Shadow DOM action: count.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Shadow Count | .toast |
        """
        return int(self._run(css_selector, "return findAll(sel).length; }") or 0)

    @keyword("Generic Shadow Click")
    def generic_shadow_click(self, css_selector, scroll_to_element=True):
        """Handles Shadow DOM action: click.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Click | .toast |
        """
        ok = self._run(
            css_selector,
            "if (!el) { return false; } if (arg[1]) { el.scrollIntoView({block: 'center', inline: 'center'}); } "
            "el.click(); return true; }",
            arg=[self._bool(scroll_to_element)],
        )
        if not self._bool(ok):
            self._fail(f"Shadow DOM element '{css_selector}' was not found")
        return True

    @keyword("Generic Shadow Fill")
    def generic_shadow_fill(self, css_selector, text_to_fill, clear=True):
        """Handles Shadow DOM action: fill.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``text_to_fill`` (required): Text to fill value.
        - ``clear`` (default ``True``): Optional clear value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Fill | .toast | Hello |
        """
        ok = self._run(
            css_selector,
            "if (!el) { return false; } el.focus(); "
            "const value = arg[1] ? String(arg[2]) : (String(el.value || '') + String(arg[2])); "
            "el.value = value; el.dispatchEvent(new Event('input', {bubbles: true})); "
            "el.dispatchEvent(new Event('change', {bubbles: true})); return true; }",
            arg=[self._bool(clear), str(text_to_fill)],
        )
        if not self._bool(ok):
            self._fail(f"Shadow DOM element '{css_selector}' was not found")
        return True

    @keyword("Generic Shadow Get Text")
    def generic_shadow_get_text(self, css_selector, strip_text=True):
        """Handles Shadow DOM action: get text.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Shadow Get Text | .toast |
        """
        value = self._run(
            css_selector,
            "if (!el) { return null; } "
            "return String(el.innerText || el.textContent || ''); }",
        )
        if value is None:
            return ""
        return " ".join(str(value).split()) if self._bool(strip_text) else str(value)

    @keyword("Generic Shadow Get Attribute")
    def generic_shadow_get_attribute(self, css_selector, attribute_name):
        """Handles Shadow DOM action: get attribute.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name to read or match.

        Returns:
        Value returned by evaluating the page or element state.

        Example:
        | ${result}= | Generic Shadow Get Attribute | .toast | data-testid |
        """
        return self._run(
            css_selector,
            "if (!el) { return null; } return el.getAttribute(String(arg[1])); }",
            arg=[attribute_name],
        )

    @keyword("Generic Shadow Wait For Visible")
    def generic_shadow_wait_for_visible(self, css_selector, timeout=None):
        """Handles Shadow DOM action: wait for visible.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Wait For Visible | .toast |
        """
        script = (
            self._PREFIX
            + "if (!el) { return false; } const s = window.getComputedStyle(el); "
            "const r = el.getBoundingClientRect(); "
            "return s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0; }"
        )

        def predicate():
            return bool(
                self.web.evaluate_javascript(
                    "html", script, arg=[css_selector], all_elements=False
                )
            )

        self._wait_until(
            predicate,
            timeout,
            f"Shadow DOM element '{css_selector}' did not become visible",
        )
        return True

    @keyword("Generic Shadow Select Dropdown Option")
    def generic_shadow_select_dropdown_option(self, css_selector, option, by="label"):
        """Selects a native <select> option inside a Shadow DOM root.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``option`` (required): Option label/value to select.
        - ``by`` (default ``'label'``): Optional by value; the default or a generated value is used when omitted.

        Returns:
        Result of the operation.

        Example:
        | ${result}= | Generic Shadow Select Dropdown Option | .toast | Option 1 |
        """
        script = (
            self._PREFIX.replace("const sel=String(arg[0]); const el=findOne(sel); ", "const sel=String(arg[0]); const el=findOne(sel); ")
            + "if (!el || el.tagName !== 'SELECT') { return null; } "
            "const wanted = arg[1]; const by = String(arg[2] || 'label').toLowerCase(); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "const options = Array.from(el.options); "
            "let index = options.findIndex((item) => by === 'value' ? item.value === String(wanted) : normalize(item.textContent) === normalize(wanted)); "
            "if (index < 0) { index = options.findIndex((item) => by === 'value' ? item.value === String(wanted) : normalize(item.textContent).toLowerCase().includes(normalize(wanted).toLowerCase())); } "
            "if (index < 0) { return null; } el.selectedIndex = index; "
            "el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true})); "
            "return {label: normalize(options[index].textContent), value: options[index].value, index: index}; }"
        )
        result = self.web.evaluate_javascript(
            "html",
            script,
            arg=[css_selector, option, by],
            all_elements=False,
        )
        if result is None:
            self._fail(f"Shadow DOM select option '{option}' was not found in '{css_selector}'")
        return result

    @keyword("Generic Shadow Toggle Checkbox")
    def generic_shadow_toggle_checkbox(self, css_selector, checked=True):
        """Checks or unchecks a checkbox inside a Shadow DOM root.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``checked`` (default ``True``): Desired checked state (``True`` or ``False``).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Toggle Checkbox | .toast |
        """
        target = self._bool(checked)
        script = (
            self._PREFIX
            + "if (!el || String(el.type).toLowerCase() !== 'checkbox') { return false; } "
            "if (Boolean(el.checked) !== Boolean(arg[1])) { el.click(); } "
            "if (Boolean(el.checked) !== Boolean(arg[1])) { el.checked = Boolean(arg[1]); "
            "el.dispatchEvent(new Event('change', {bubbles: true})); } return true; }"
        )
        ok = self.web.evaluate_javascript(
            "html", script, arg=[css_selector, target], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Shadow DOM checkbox '{css_selector}' was not found")
        return True

    @keyword("Generic Shadow Capture Text List")
    def generic_shadow_capture_text_list(self, css_selector, strip_text=True):
        """Returns text of all elements matching the CSS selector across Shadow DOM roots.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Shadow Capture Text List | .toast |
        """
        script = (
            self._PREFIX
            + "return findAll(sel).map((item) => { const text = String(item.innerText || item.textContent || ''); "
            "return Boolean(arg[1]) ? text.replace(/\\s+/g, ' ').trim() : text; }); }"
        )
        result = self.web.evaluate_javascript(
            "html", script, arg=[css_selector, self._bool(strip_text)], all_elements=False
        )
        return list(result or [])

    @keyword("Generic Shadow Click By Text")
    def generic_shadow_click_by_text(self, text, tag="button, a, [role=button]", exact=True):
        """Clicks the first shadow-DOM element matching tag whose text matches.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``tag`` (default ``'button, a, [role=button]'``): HTML tag name.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Click By Text | Welcome |
        """
        script = (
            self._PREFIX
            + "const wanted = String(arg[1]).replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const exact = Boolean(arg[2]); const candidates = findAll(String(arg[3])); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const target = candidates.find((item) => exact ? normalize(item.textContent || item.innerText) === wanted : normalize(item.textContent || item.innerText).includes(wanted)); "
            "if (!target) { return false; } target.scrollIntoView({block: 'center', inline: 'center'}); target.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "html",
            script,
            arg=["html", text, self._bool(exact), tag],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Shadow DOM element with text '{text}' was not found")
        return True

    @keyword("Generic Shadow Scroll Into View")
    def generic_shadow_scroll_into_view(self, css_selector):
        """Scrolls a shadow-DOM element into the center of the viewport.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Scroll Into View | .toast |
        """
        ok = self._run(
            css_selector,
            "if (!el) { return false; } el.scrollIntoView({block: 'center', inline: 'center'}); return true; }",
        )
        if not self._bool(ok):
            self._fail(f"Shadow DOM element '{css_selector}' was not found")
        return True

    @keyword("Generic Shadow Get Input Value")
    def generic_shadow_get_input_value(self, css_selector):
        """Returns the value of an input/textarea/select inside a Shadow DOM root.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Get Input Value | .toast |
        """
        value = self._run(
            css_selector,
            "if (!el) { return null; } if (el.value !== undefined) { return String(el.value); } return ''; }",
        )
        return "" if value is None else str(value)

    @keyword("Generic Shadow Hover")
    def generic_shadow_hover(self, css_selector):
        """Dispatches mouseover/mouseenter events on a shadow-DOM element.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Hover | .toast |
        """
        ok = self._run(
            css_selector,
            "if (!el) { return false; } el.scrollIntoView({block: 'center'}); "
            "el.dispatchEvent(new MouseEvent('mouseover', {bubbles: true, cancelable: true})); "
            "el.dispatchEvent(new MouseEvent('mouseenter', {bubbles: false, cancelable: true})); return true; }",
        )
        if not self._bool(ok):
            self._fail(f"Shadow DOM element '{css_selector}' was not found")
        return True

    @keyword("Generic Shadow Capture Attributes")
    def generic_shadow_capture_attributes(self, css_selector):
        """Returns an attribute map of a Shadow DOM element.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Shadow Capture Attributes | .toast |
        """
        result = self._run(
            css_selector,
            "if (!el) { return null; } const out = {}; "
            "Array.from(el.attributes || []).forEach((attr) => { out[attr.name] = attr.value; }); return out; }",
        )
        return dict(result or {})

    @keyword("Generic Shadow Clear Input")
    def generic_shadow_clear_input(self, css_selector):
        """Clears an input/textarea inside a Shadow DOM root.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Clear Input | .toast |
        """
        ok = self._run(
            css_selector,
            "if (!el) { return false; } el.focus(); el.value = ''; "
            "el.dispatchEvent(new Event('input', {bubbles: true})); "
            "el.dispatchEvent(new Event('change', {bubbles: true})); return true; }",
        )
        if not self._bool(ok):
            self._fail(f"Shadow DOM input '{css_selector}' was not found")
        return True


    @keyword("Generic Shadow Wait For Text")
    def generic_shadow_wait_for_text(self, css_selector, expected_text, ignore_case=False, timeout=None):
        """Waits until a Shadow DOM element's text contains the expected value.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``expected_text`` (required): Text expected to be contained in the iframe or element.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Wait For Text | .toast | Welcome |
        """
        expected = str(expected_text)
        ignore = self._bool(ignore_case)

        def predicate():
            actual = self.generic_shadow_get_text(css_selector, strip_text=True)
            return True if self._match_text(actual, expected, "contains", ignore) else False

        self._wait_until(
            predicate,
            timeout,
            f"Shadow DOM element '{css_selector}' did not contain text '{expected}'",
        )
        return True

    @keyword("Generic Shadow Wait For Hidden")
    def generic_shadow_wait_for_hidden(self, css_selector, timeout=None):
        """Waits until a Shadow DOM element is hidden or removed.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Wait For Hidden | .toast |
        """
        def predicate():
            return bool(self._run(
                css_selector,
                "if (!el) { return true; } const style = window.getComputedStyle(el); const rect = el.getBoundingClientRect(); "
                "return style.display === 'none' || style.visibility === 'hidden' || Number(style.opacity || 1) === 0 || rect.width === 0 || rect.height === 0; }",
            ))

        self._wait_until(
            predicate,
            timeout,
            f"Shadow DOM element '{css_selector}' did not become hidden",
        )
        return True

    @keyword("Generic Shadow Dispatch Event")
    def generic_shadow_dispatch_event(self, css_selector, event_name, bubbles=True, cancelable=True):
        """Dispatches a DOM event on a Shadow DOM element.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``event_name`` (required): JavaScript event name to dispatch (for example ``click``).
        - ``bubbles`` (default ``True``): Optional bubbles value; the default or a generated value is used when omitted.
        - ``cancelable`` (default ``True``): Optional cancelable value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Dispatch Event | .toast | click |
        """
        ok = self._run(
            css_selector,
            "if (!el) { return false; } const event = new Event(String(arg[1]), {bubbles: Boolean(arg[2]), cancelable: Boolean(arg[3])}); "
            "return el.dispatchEvent(event); }",
            arg=[str(event_name), self._bool(bubbles), self._bool(cancelable)],
        )
        return bool(ok)

    @keyword("Generic Shadow Click By Index")
    def generic_shadow_click_by_index(self, css_selector, index=0, scroll_to_element=True):
        """Clicks the element at the given zero-based index across Shadow DOM roots.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``index`` (default ``0``): Zero-based tab or chip index; negative values count from the end where supported.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Click By Index | .toast |
        """
        script = (
            self._PREFIX
            + "const items = findAll(sel); let idx = Number(arg[1]); if (idx < 0) { idx += items.length; } "
            "const target = items[idx]; if (!target) { return false; } "
            "if (arg[2]) { target.scrollIntoView({block: 'center', inline: 'center'}); } target.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "html", script, arg=[css_selector, int(index), self._bool(scroll_to_element)], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Shadow DOM element '{css_selector}' at index {index} was not found")
        return True


    @keyword("Generic Shadow Capture HTML")
    def generic_shadow_capture_html(self, css_selector, outer=True):
        """Returns outerHTML (default) or innerHTML of a Shadow DOM element.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``outer`` (default ``True``): Optional outer value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Capture HTML | .toast |
        """
        value = self._run(
            css_selector,
            "if (!el) { return null; } return Boolean(arg[1]) ? String(el.outerHTML || '') : String(el.innerHTML || ''); }",
            arg=[self._bool(outer)],
        )
        return "" if value is None else str(value)

    @keyword("Generic Shadow Assert Element Visible")
    def generic_shadow_assert_element_visible(self, css_selector, fail_on_error=True):
        """Asserts a Shadow DOM element exists and is visible.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion.

        Example:
        | ${result}= | Generic Shadow Assert Element Visible | .toast |
        """
        visible = self._bool(self._run(
            css_selector,
            "if (!el) { return false; } const style = window.getComputedStyle(el); const rect = el.getBoundingClientRect(); "
            "return style.display !== 'none' && style.visibility !== 'hidden' && Number(style.opacity || 1) > 0 && rect.width > 0 && rect.height > 0; }",
        ))
        if not visible and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' is not visible")
        return visible


    @keyword("Generic Shadow Focus Element")
    def generic_shadow_focus_element(self, css_selector):
        """Focuses a Shadow DOM element.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Focus Element | .toast |
        """
        ok = self._run(
            css_selector,
            "if (!el) { return false; } if (el.scrollIntoView) { el.scrollIntoView({block: 'center'}); } el.focus(); return true; }",
        )
        if not self._bool(ok):
            self._fail(f"Shadow DOM element '{css_selector}' was not found")
        return True

    @keyword("Generic Shadow Capture Tag Name")
    def generic_shadow_capture_tag_name(self, css_selector):
        """Returns the lower-case tag name of a Shadow DOM element.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Shadow Capture Tag Name | .toast |
        """
        value = self._run(
            css_selector,
            "if (!el) { return null; } return String(el.tagName || '').toLowerCase(); }",
        )
        if value is None:
            self._fail(f"Shadow DOM element '{css_selector}' was not found")
        return str(value)


    @keyword("Generic Shadow Assert Text Contains")
    def generic_shadow_assert_text_contains(self, css_selector, expected_text, ignore_case=True, fail_on_error=True):
        """Asserts a Shadow DOM element's text contains the expected value.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``expected_text`` (required): Text expected to be contained in the iframe or element.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Result of the operation.

        Example:
        | ${result}= | Generic Shadow Assert Text Contains | .toast | Welcome |
        """
        actual = self.generic_shadow_get_text(css_selector, strip_text=True)
        ok = self._match_text(actual, expected_text, "contains", ignore_case)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' text was '{actual}', expected to contain '{expected_text}'")
        return ok

    @keyword("Generic Shadow Capture Visible Count")
    def generic_shadow_capture_visible_count(self, css_selector):
        """Returns the number of visible elements matching a selector across Shadow DOM roots.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Shadow Capture Visible Count | .toast |
        """
        result = self._run(
            css_selector,
            "const items = findAll(sel); return items.filter((item) => { const style = window.getComputedStyle(item); const rect = item.getBoundingClientRect(); "
            "return style.display !== 'none' && style.visibility !== 'hidden' && Number(style.opacity || 1) > 0 && rect.width > 0 && rect.height > 0; }).length; }",
        )
        return int(result or 0)


    @keyword("Generic Shadow Capture Computed Property")
    def generic_shadow_capture_computed_property(self, css_selector, property_name):
        """Returns a computed CSS property value for a Shadow DOM element.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``property_name`` (required): Computed CSS property name, for example ``display`` or ``color``.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Capture Computed Property | .toast | display |
        """
        value = self._run(
            css_selector,
            "if (!el) { return null; } return String(window.getComputedStyle(el).getPropertyValue(String(arg[1])) || '').trim(); }",
            arg=[str(property_name)],
        )
        return "" if value is None else str(value)

    @keyword("Generic Shadow Assert Element Hidden")
    def generic_shadow_assert_element_hidden(self, css_selector, fail_on_error=True):
        """Asserts a Shadow DOM element is missing or hidden.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion.

        Example:
        | ${result}= | Generic Shadow Assert Element Hidden | .toast |
        """
        hidden = self._bool(self._run(
            css_selector,
            "if (!el) { return true; } const style = window.getComputedStyle(el); const rect = el.getBoundingClientRect(); "
            "return style.display === 'none' || style.visibility === 'hidden' || Number(style.opacity || 1) === 0 || rect.width === 0 || rect.height === 0; }",
        ))
        if not hidden and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' is visible but was expected to be hidden")
        return hidden


    @keyword("Generic Shadow Capture Element Box")
    def generic_shadow_capture_element_box(self, css_selector):
        """Returns the bounding box of a Shadow DOM element.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Shadow Capture Element Box | .toast |
        """
        result = self._run(
            css_selector,
            "if (!el) { return {}; } const r = el.getBoundingClientRect(); "
            "return { x: r.x, y: r.y, top: r.top, right: r.right, bottom: r.bottom, left: r.left, width: r.width, height: r.height }; }",
        )
        return dict(result or {})


    @keyword("Generic Shadow Scroll To Bottom")
    def generic_shadow_scroll_to_bottom(self, css_selector):
        """Scrolls a Shadow DOM element to its maximum vertical scroll position.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Shadow Scroll To Bottom | .toast |
        """
        ok = self._run(
            css_selector,
            "if (!el) { return false; } el.scrollTop = el.scrollHeight; return true; }",
        )
        if not self._bool(ok):
            self._fail(f"Shadow DOM element '{css_selector}' was not found")
        return True


    @keyword("Generic Shadow Assert Element Not Exists")
    def generic_shadow_assert_element_not_exists(self, css_selector, fail_on_error=True):
        """Asserts a Shadow DOM element does not exist.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the Shadow DOM element does not exist.

        Example:
        | ${result}= | Generic Shadow Assert Element Not Exists | .toast |
        """
        exists = self.generic_shadow_element_exists(css_selector)
        if exists and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' exists but was expected to be absent")
        return not exists


    @keyword("Generic Shadow Scroll To Top")
    def generic_shadow_scroll_to_top(self, css_selector):
        """Scrolls a Shadow DOM element to its top scroll position.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Boolean ``True`` when the Shadow DOM element was scrolled.

        Example:
        | ${result}= | Generic Shadow Scroll To Top | .toast |
        """
        ok = self._run(
            css_selector,
            "if (!el) { return false; } el.scrollTop = 0; return true; }",
        )
        if not self._bool(ok):
            self._fail(f"Shadow DOM element '{css_selector}' was not found")
        return True



    @keyword("Generic Shadow Assert Element Enabled")
    def generic_shadow_assert_element_enabled(self, css_selector, fail_on_error=True):
        """Asserts a Shadow DOM element exists and is enabled.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and is not disabled.

        Example:
        | ${result}= | Generic Shadow Assert Element Enabled | button.submit |
        """
        enabled = self._bool(self._run(
            css_selector,
            "if (!el) { return false; } return !el.disabled && el.getAttribute('aria-disabled') !== 'true'; }",
        ))
        if not enabled and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' is missing or disabled")
        return enabled

    @keyword("Generic Shadow Assert Text Not Contains")
    def generic_shadow_assert_text_not_contains(self, css_selector, unexpected_text, ignore_case=True, fail_on_error=True):
        """Asserts a Shadow DOM element's text does not contain the given text.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``unexpected_text`` (required): Text that must not appear in the element.
        - ``ignore_case`` (default ``True``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and its text does not contain the text.

        Example:
        | ${result}= | Generic Shadow Assert Text Not Contains | .toast | Error |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self.generic_shadow_get_text(css_selector, strip_text=True)
        matched = self._match_text(actual, unexpected_text, "contains", ignore_case)
        ok = not matched
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' text unexpectedly contained '{unexpected_text}'")
        return ok



    @keyword("Generic Shadow Assert Element Disabled")
    def generic_shadow_assert_element_disabled(self, css_selector, fail_on_error=True):
        """Asserts a Shadow DOM element exists and is disabled.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and is disabled.

        Example:
        | ${result}= | Generic Shadow Assert Element Disabled | button.submit |
        """
        disabled = self._bool(self._run(
            css_selector,
            "if (!el) { return false; } return Boolean(el.disabled || el.getAttribute('aria-disabled') === 'true'); }",
        ))
        if not disabled and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' is missing or not disabled")
        return disabled

    @keyword("Generic Shadow Capture Checkbox State")
    def generic_shadow_capture_checkbox_state(self, css_selector):
        """Returns the checked state of a checkbox inside a Shadow DOM root, or None.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        Boolean checked state, or ``None`` when the element is missing or not a checkbox.

        Example:
        | ${result}= | Generic Shadow Capture Checkbox State | input[type='checkbox'] |
        """
        state = self._run(
            css_selector,
            "if (!el) { return null; } if (String(el.type || '').toLowerCase() !== 'checkbox') { return null; } return Boolean(el.checked); }",
        )
        return None if state is None else bool(state)



    @keyword("Generic Shadow Assert Element Readonly")
    def generic_shadow_assert_element_readonly(self, css_selector, fail_on_error=True):
        """Asserts a Shadow DOM element exists and is read-only.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and is read-only.

        Example:
        | ${result}= | Generic Shadow Assert Element Readonly | input#code |
        """
        readonly = self._bool(self._run(
            css_selector,
            "if (!el) { return false; } return Boolean(el.readOnly || el.hasAttribute('readonly') || el.getAttribute('aria-readonly') === 'true'); }",
        ))
        if not readonly and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' is missing or not readonly")
        return readonly

    @keyword("Generic Shadow Assert Element Not Readonly")
    def generic_shadow_assert_element_not_readonly(self, css_selector, fail_on_error=True):
        """Asserts a Shadow DOM element exists and is not read-only.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and is editable (not read-only).

        Example:
        | ${result}= | Generic Shadow Assert Element Not Readonly | input#email |
        """
        editable = self._bool(self._run(
            css_selector,
            "if (!el) { return false; } return !(el.readOnly || el.hasAttribute('readonly') || el.getAttribute('aria-readonly') === 'true'); }",
        ))
        if not editable and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' is missing or readonly")
        return editable



    @keyword("Generic Shadow Capture Element Text Content")
    def generic_shadow_capture_element_text_content(self, css_selector):
        """Returns the raw textContent of a Shadow DOM element.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.

        Returns:
        String raw ``textContent``, or an empty string when the element does not exist.

        Example:
        | ${result}= | Generic Shadow Capture Element Text Content | .toast |
        """
        value = self._run(
            css_selector,
            "if (!el) { return null; } return String(el.textContent || ''); }",
        )
        return "" if value is None else str(value)

    @keyword("Generic Shadow Assert Attribute Equals")
    def generic_shadow_assert_attribute_equals(self, css_selector, attribute_name, expected_value, fail_on_error=True):
        """Asserts a Shadow DOM element exists and its HTML attribute equals the expected value.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_value`` (required): Expected attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element attribute equals the expected value.

        Example:
        | ${result}= | Generic Shadow Assert Attribute Equals | button.save | aria-expanded | true |
        """
        value = self._run(
            css_selector,
            "if (!el) { return null; } return el.getAttribute(String(arg[1])); }",
            arg=[attribute_name],
        )
        actual = None if value is None else str(value)
        ok = actual is not None and actual == str(expected_value)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' attribute '{attribute_name}' was '{actual}', expected '{expected_value}'")
        return ok



    @keyword("Generic Shadow Assert Attribute Not Equals")
    def generic_shadow_assert_attribute_not_equals(self, css_selector, attribute_name, unexpected_value, fail_on_error=True):
        """Asserts a Shadow DOM element exists and its attribute does not equal the unexpected value.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``unexpected_value`` (required): Attribute value that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and its attribute differs from the unexpected value.

        Example:
        | ${result}= | Generic Shadow Assert Attribute Not Equals | .toast | aria-hidden | true |
        """
        result = self._run(
            css_selector,
            "if (!el) { return null; } const name = String(arg[1]); "
            "return { exists: el.hasAttribute(name), value: el.getAttribute(name) }; }",
            arg=[attribute_name],
        )
        info = dict(result) if isinstance(result, dict) else {}
        actual = info.get("value") if info.get("exists") else None
        ok = bool(info) and bool(info.get("exists")) and str(actual) != str(unexpected_value)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' attribute '{attribute_name}' was '{actual}', expected not '{unexpected_value}'")
        return ok

    @keyword("Generic Shadow Assert Text Equals")
    def generic_shadow_assert_text_equals(self, css_selector, expected_text, ignore_case=True, fail_on_error=True):
        """Asserts a Shadow DOM element exists and its normalized text equals the expected text.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``expected_text`` (required): Exact expected element text.
        - ``ignore_case`` (default ``True``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text equals the expected text.

        Example:
        | ${result}= | Generic Shadow Assert Text Equals | .toast | Saved |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self.generic_shadow_get_text(css_selector, strip_text=True)
        ok = self._match_text(actual, expected_text, "exact", ignore_case)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' text was '{actual}', expected '{expected_text}'")
        return ok



    @keyword("Generic Shadow Assert Text Starts With")
    def generic_shadow_assert_text_starts_with(self, css_selector, expected_prefix, ignore_case=True, fail_on_error=True):
        """Asserts a Shadow DOM element exists and its text starts with the expected prefix.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``expected_prefix`` (required): Required text prefix.
        - ``ignore_case`` (default ``True``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text starts with the prefix.

        Example:
        | ${result}= | Generic Shadow Assert Text Starts With | .toast | Saved |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self.generic_shadow_get_text(css_selector, strip_text=True)
        prefix = str(expected_prefix)
        ok = str(actual).lower().startswith(prefix.lower()) if self._bool(ignore_case) else str(actual).startswith(prefix)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' text was '{actual}', expected prefix '{expected_prefix}'")
        return ok

    @keyword("Generic Shadow Assert Attribute Present")
    def generic_shadow_assert_attribute_present(self, css_selector, attribute_name, fail_on_error=True):
        """Asserts a Shadow DOM element exists and has the given attribute.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name expected to exist.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and has the attribute.

        Example:
        | ${result}= | Generic Shadow Assert Attribute Present | button.save | aria-expanded |
        """
        present = self._bool(self._run(
            css_selector,
            "if (!el) { return false; } return el.hasAttribute(String(arg[1])); }",
            arg=[attribute_name],
        ))
        if not present and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' has no attribute '{attribute_name}'")
        return present



    @keyword("Generic Shadow Capture Text Length")
    def generic_shadow_capture_text_length(self, css_selector, strip_text=True):
        """Returns the character length of a Shadow DOM element's text.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``strip_text`` (default ``True``): When ``True``, normalize whitespace before measuring.

        Returns:
        Integer character length of the element text.

        Example:
        | ${result}= | Generic Shadow Capture Text Length | .toast |
        """
        text = self.generic_shadow_get_text(css_selector, strip_text=strip_text)
        return len(str(text or ""))

    @keyword("Generic Shadow Assert Text Ends With")
    def generic_shadow_assert_text_ends_with(self, css_selector, expected_suffix, ignore_case=True, fail_on_error=True):
        """Asserts a Shadow DOM element exists and its text ends with the expected suffix.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``expected_suffix`` (required): Required text suffix.
        - ``ignore_case`` (default ``True``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text ends with the suffix.

        Example:
        | ${result}= | Generic Shadow Assert Text Ends With | .toast | saved |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self.generic_shadow_get_text(css_selector, strip_text=True)
        suffix = str(expected_suffix)
        ok = str(actual).lower().endswith(suffix.lower()) if self._bool(ignore_case) else str(actual).endswith(suffix)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' text was '{actual}', expected suffix '{expected_suffix}'")
        return ok



    @keyword("Generic Shadow Assert Text Not Equals")
    def generic_shadow_assert_text_not_equals(self, css_selector, unexpected_text, ignore_case=True, fail_on_error=True):
        """Asserts a Shadow DOM element exists and its text differs from the unexpected text.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``unexpected_text`` (required): Text that must not match the element text.
        - ``ignore_case`` (default ``True``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text differs from the unexpected text.

        Example:
        | ${result}= | Generic Shadow Assert Text Not Equals | .toast | Error |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self.generic_shadow_get_text(css_selector, strip_text=True)
        unexpected = str(unexpected_text)
        ok = str(actual).lower() != unexpected.lower() if self._bool(ignore_case) else str(actual) != unexpected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' text was '{actual}', expected something other than '{unexpected_text}'")
        return ok

    @keyword("Generic Shadow Assert Input Value Equals")
    def generic_shadow_assert_input_value_equals(self, css_selector, expected_value, fail_on_error=True):
        """Asserts an input/textarea/select inside a Shadow DOM equals the expected value.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``expected_value`` (required): Expected input value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the input exists and its value matches.

        Example:
        | ${result}= | Generic Shadow Assert Input Value Equals | .search-input | Annual report |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self.generic_shadow_get_input_value(css_selector)
        ok = str(actual) == str(expected_value)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM input '{css_selector}' value was '{actual}', expected '{expected_value}'")
        return ok



    @keyword("Generic Shadow Assert Attribute Not Present")
    def generic_shadow_assert_attribute_not_present(self, css_selector, attribute_name, fail_on_error=True):
        """Asserts a Shadow DOM element exists and does not have the given attribute.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name expected to be absent.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and lacks the attribute.

        Example:
        | ${result}= | Generic Shadow Assert Attribute Not Present | button.save | disabled |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        present = self._bool(self._run(
            css_selector,
            "if (!el) { return false; } return el.hasAttribute(String(arg[1])); }",
            arg=[attribute_name],
        ))
        ok = not present
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' unexpectedly has attribute '{attribute_name}'")
        return ok

    @keyword("Generic Shadow Assert Text Empty")
    def generic_shadow_assert_text_empty(self, css_selector, fail_on_error=True):
        """Asserts a Shadow DOM element exists and its stripped text is empty.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and has empty text.

        Example:
        | ${result}= | Generic Shadow Assert Text Empty | .validation-message |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self.generic_shadow_get_text(css_selector, strip_text=True)
        ok = str(actual or "").strip() == ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' text was '{actual}', expected empty")
        return ok



    @keyword("Generic Shadow Capture Attribute")
    def generic_shadow_capture_attribute(self, css_selector, attribute_name):
        """Returns the value of an attribute on a Shadow DOM element, or None when absent.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name to read.

        Returns:
        Attribute value string, or ``None`` when the element or attribute is missing.

        Example:
        | ${result}= | Generic Shadow Capture Attribute | button.save | aria-label |
        """
        value = self._run(
            css_selector,
            "if (!el) { return null; } return el.getAttribute(String(arg[1])); }",
            arg=[attribute_name],
        )
        return None if value is None else str(value)

    @keyword("Generic Shadow Assert Attribute Contains")
    def generic_shadow_assert_attribute_contains(self, css_selector, attribute_name, expected_substring, fail_on_error=True):
        """Asserts a Shadow DOM element's attribute contains the expected substring.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_substring`` (required): Substring expected inside the attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element attribute exists and contains the substring.

        Example:
        | ${result}= | Generic Shadow Assert Attribute Contains | button.save | class | primary |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self._run(
            css_selector,
            "if (!el) { return null; } return el.getAttribute(String(arg[1])); }",
            arg=[attribute_name],
        )
        ok = actual is not None and str(expected_substring) in str(actual)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' attribute '{attribute_name}' was '{actual}', expected to contain '{expected_substring}'")
        return ok



    @keyword("Generic Shadow Assert Attribute Starts With")
    def generic_shadow_assert_attribute_starts_with(self, css_selector, attribute_name, expected_prefix, fail_on_error=True):
        """Asserts a Shadow DOM element's attribute starts with the expected prefix.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_prefix`` (required): Required attribute value prefix.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and starts with the prefix.

        Example:
        | ${result}= | Generic Shadow Assert Attribute Starts With | button.save | class | btn- |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self._run(css_selector, "if (!el) { return null; } return el.getAttribute(String(arg[1])); }", arg=[attribute_name])
        ok = actual is not None and str(actual).startswith(str(expected_prefix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' attribute '{attribute_name}' was '{actual}', expected prefix '{expected_prefix}'")
        return ok

    @keyword("Generic Shadow Assert Attribute Ends With")
    def generic_shadow_assert_attribute_ends_with(self, css_selector, attribute_name, expected_suffix, fail_on_error=True):
        """Asserts a Shadow DOM element's attribute ends with the expected suffix.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``expected_suffix`` (required): Required attribute value suffix.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and ends with the suffix.

        Example:
        | ${result}= | Generic Shadow Assert Attribute Ends With | button.save | class | -primary |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self._run(css_selector, "if (!el) { return null; } return el.getAttribute(String(arg[1])); }", arg=[attribute_name])
        ok = actual is not None and str(actual).endswith(str(expected_suffix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' attribute '{attribute_name}' was '{actual}', expected suffix '{expected_suffix}'")
        return ok



    @keyword("Generic Shadow Assert Attribute Matches Regex")
    def generic_shadow_assert_attribute_matches_regex(self, css_selector, attribute_name, pattern, fail_on_error=True):
        """Asserts a Shadow DOM element's attribute matches the given regular expression.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``pattern`` (required): Regular expression pattern that must match the attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute exists and matches the regex.

        Example:
        | ${result}= | Generic Shadow Assert Attribute Matches Regex | button.save | class | ^btn-\\\\d+$ |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self._run(css_selector, "if (!el) { return null; } return el.getAttribute(String(arg[1])); }", arg=[attribute_name])
        ok = actual is not None and re.search(str(pattern), str(actual)) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' attribute '{attribute_name}' was '{actual}', expected to match '{pattern}'")
        return ok

    @keyword("Generic Shadow Assert Text Matches Regex")
    def generic_shadow_assert_text_matches_regex(self, css_selector, pattern, ignore_case=True, fail_on_error=True):
        """Asserts a Shadow DOM element's text matches the given regular expression.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``pattern`` (required): Regular expression pattern that must match the element text.
        - ``ignore_case`` (default ``True``): When ``True``, match case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text matches the regex.

        Example:
        | ${result}= | Generic Shadow Assert Text Matches Regex | .toast | ^Saved \\\\d+ item$ |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self.generic_shadow_get_text(css_selector, strip_text=True)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), str(actual), flags) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' text was '{actual}', expected to match '{pattern}'")
        return ok

    @keyword("Generic Shadow Assert Attribute Not Matches Regex")
    def generic_shadow_assert_attribute_not_matches_regex(self, css_selector, attribute_name, pattern, fail_on_error=True):
        """Asserts a Shadow DOM element's attribute does not match the given regular expression.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name to inspect.
        - ``pattern`` (required): Regular expression pattern that must not match the attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the attribute is missing or does not match the regex.

        Example:
        | ${result}= | Generic Shadow Assert Attribute Not Matches Regex | button.save | class | ^disabled- |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self._run(css_selector, "if (!el) { return null; } return el.getAttribute(String(arg[1])); }", arg=[attribute_name])
        ok = actual is None or re.search(str(pattern), str(actual)) is None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' attribute '{attribute_name}' was '{actual}', expected not to match '{pattern}'")
        return ok

    @keyword("Generic Shadow Assert Text Not Matches Regex")
    def generic_shadow_assert_text_not_matches_regex(self, css_selector, pattern, ignore_case=True, fail_on_error=True):
        """Asserts a Shadow DOM element's text does not match the given regular expression.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``pattern`` (required): Regular expression pattern that must not match the element text.
        - ``ignore_case`` (default ``True``): When ``True``, match case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element text does not match the regex.

        Example:
        | ${result}= | Generic Shadow Assert Text Not Matches Regex | .toast | error |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self.generic_shadow_get_text(css_selector, strip_text=True)
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), str(actual), flags) is None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' text was '{actual}', expected not to match '{pattern}'")
        return ok

    @keyword("Generic Shadow Assert Element Text Length At Least")
    def generic_shadow_assert_element_text_length_at_least(self, css_selector, minimum_length, strip_text=True, fail_on_error=True):
        """Asserts a Shadow DOM element exists and its text length is at least the minimum.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``minimum_length`` (required): Minimum required character length.
        - ``strip_text`` (default ``True``): When ``True``, collapse whitespace before measuring.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and its text length is at least the minimum.

        Example:
        | ${result}= | Generic Shadow Assert Element Text Length At Least | .status | 3 |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        actual = self.generic_shadow_capture_text_length(css_selector, strip_text=strip_text)
        ok = int(actual) >= int(minimum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' text length was {actual}, expected at least {minimum_length}")
        return ok

    @keyword("Generic Shadow Assert Attribute Not Empty")
    def generic_shadow_assert_attribute_not_empty(self, css_selector, attribute_name, fail_on_error=True):
        """Asserts a Shadow DOM element exists and its attribute value is not empty.

        Arguments:
        - ``css_selector`` (required): CSS selector resolved across open Shadow DOM roots.
        - ``attribute_name`` (required): HTML attribute name expected to be non-empty.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element exists and the attribute has a non-empty trimmed value.

        Example:
        | ${result}= | Generic Shadow Assert Attribute Not Empty | button.save | aria-label |
        """
        if not self.generic_shadow_element_exists(css_selector):
            if self._bool(fail_on_error):
                self._fail(f"Shadow DOM element '{css_selector}' was not found")
            return False
        value = self.generic_shadow_capture_attribute(css_selector, attribute_name)
        ok = value is not None and str(value).strip() != ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"Shadow DOM element '{css_selector}' attribute '{attribute_name}' was empty or missing")
        return ok

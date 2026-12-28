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

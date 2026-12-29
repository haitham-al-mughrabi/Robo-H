from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericTogglers(GenericSupport):
    """Generic checkbox/radio toggle keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    @keyword("Toggle An Toggler")
    def toggle_an_toggler(
        self,
        element_locator,
        checked,
        take_screen_shot=False,
        scroll_to_element=True,
    ):
        """Toggles an toggler.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``checked`` (required): Desired checked state (``True`` or ``False``).
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Toggle An Toggler | //div | ${CHECKED} |
        """
        locator = self._strip_locator(element_locator)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const target = Boolean(arg[0]); "
            "if (elements.checked !== target) { elements.checked = target; "
            "elements.dispatchEvent(new Event('change')); "
            "} }",
            arg=[self._bool(checked)],
            all_elements=False,
        )

    @keyword("Generic Check Element")
    def generic_check_element(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        """Checks element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Check Element | //div |
        """
        locator = self._strip_locator(element_locator)
        parent = f"{locator}/parent::*"
        if self._bool(wait_for_element_state):
            message = self._message(
                "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                "Element did not reach the expected state",
            )
            self._wait(parent, "visible", timeout, message)
            self._wait(parent, "enabled", timeout, message)
        self._scroll_if_needed(parent, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        self.web.check(locator)

    @keyword("Generic Check Element Using Javascript")
    def generic_check_element_using_javascript(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        check_action="change",
        take_screen_shot=False,
    ):
        """Checks element using javascript.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``check_action`` (default ``'change'``): Optional check action value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Check Element Using Javascript | //div |
        """
        locator = self._strip_locator(element_locator)
        parent = f"{locator}/parent::*"
        if self._bool(wait_for_element_state):
            message = self._message(
                "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                "Element did not reach the expected state",
            )
            self._wait(parent, "visible", timeout, message)
            self._wait(parent, "enabled", timeout, message)
        self._scroll_if_needed(parent, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, parent)
        self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ elements.checked = true; "
            "elements.dispatchEvent(new Event(arg[0], {bubbles: true})); }",
            arg=[check_action],
            all_elements=False,
        )

    @keyword("Generic Uncheck Element")
    def generic_uncheck_element(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        """Unchecks element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Uncheck Element | //div |
        """
        locator = self._strip_locator(element_locator)
        parent = f"{locator}/parent::*"
        if self._bool(wait_for_element_state):
            message = self._message(
                "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                "Element did not reach the expected state",
            )
            self._wait(parent, "visible", timeout, message)
            self._wait(parent, "enabled", timeout, message)
        self._scroll_if_needed(parent, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, parent)
        self.web.uncheck(locator)

    @keyword("Generic Uncheck Element Using Javascript")
    def generic_uncheck_element_using_javascript(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        uncheck_action="change",
        take_screen_shot=False,
    ):
        """Unchecks element using javascript.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``uncheck_action`` (default ``'change'``): Optional uncheck action value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Uncheck Element Using Javascript | //div |
        """
        locator = self._strip_locator(element_locator)
        parent = f"{locator}/parent::*"
        if self._bool(wait_for_element_state):
            message = self._message(
                "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                "Element did not reach the expected state",
            )
            self._wait(parent, "visible", timeout, message)
            self._wait(parent, "enabled", timeout, message)
        self._scroll_if_needed(parent, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, parent)
        self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ elements.checked = false; "
            "elements.dispatchEvent(new Event(arg[0], {bubbles: true})); }",
            arg=[uncheck_action],
            all_elements=False,
        )

    @keyword("Generic Verify Checkbox Checked State")
    def generic_verify_checkbox_checked_state(
        self,
        element_locator,
        expected_state=True,
        timeout=None,
        fail_on_error=True,
    ):
        """Verifies checkbox checked state.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_state`` (default ``True``): Expected state used for comparison.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Verify Checkbox Checked State | //div |
        """
        locator = self._strip_locator(element_locator)
        state = "checked" if self._bool(expected_state) else "unchecked"
        try:
            self.web.wait_for_state(locator, state, self._timeout(timeout), None)
            return True
        except Exception as exc:
            if self._bool(fail_on_error):
                self._fail(
                    f"Checkbox '{locator}' was expected to be {state}, but verification failed: {exc}"
                )
            return False

    def _click_control_by_label(self, label_text, control_type="input", exact=True):
        script = (
            "(elements,arg)=>{ const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim(); "
            "const exact = arg[1]; const type = arg[2]; "
            "const norm = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "const labels = Array.from(document.querySelectorAll('label')); "
            "let label = labels.find((item) => exact ? norm(item.textContent) === wanted : norm(item.textContent).includes(wanted)); "
            "if (!label) { return false; } "
            "let control = null; "
            "if (label.htmlFor) { control = document.getElementById(label.htmlFor); } "
            "if (!control) { control = label.querySelector(type); } "
            "if (!control) { let sibling = label.nextElementSibling; while (sibling && !control) { "
            "if (sibling.matches && sibling.matches(type)) { control = sibling; } "
            "else if (sibling.querySelector) { control = sibling.querySelector(type); } "
            "sibling = sibling.nextElementSibling; } } "
            "if (!control) { return false; } "
            "control.click(); return true; }"
        )
        return self._bool(
            self.web.evaluate_javascript(
                "body", script, arg=[label_text, self._bool(exact), control_type], all_elements=False
            )
        )

    @keyword("Generic Select Radio Button By Label")
    def generic_select_radio_button_by_label(self, label_text, exact=True):
        """Selects radio button by label.

        Arguments:
        - ``label_text`` (required): Visible label text.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Select Radio Button By Label | Email |
        """
        clicked = self._click_control_by_label(label_text, "input[type='radio']", exact)
        if not clicked:
            clicked = self._click_control_by_label(label_text, "input", exact)
        if not clicked:
            self._fail(f"Radio button with label '{label_text}' was not found")

    @keyword("Generic Toggle Checkbox By Label")
    def generic_toggle_checkbox_by_label(self, label_text, checked=True, exact=True):
        """Toggles checkbox by label.

        Arguments:
        - ``label_text`` (required): Visible label text.
        - ``checked`` (default ``True``): Desired checked state (``True`` or ``False``).
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Toggle Checkbox By Label | Email |
        """
        script = (
            "(elements,arg)=>{ const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim(); "
            "const exact = arg[1]; const target = Boolean(arg[2]); "
            "const norm = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "const labels = Array.from(document.querySelectorAll('label')); "
            "let label = labels.find((item) => exact ? norm(item.textContent) === wanted : norm(item.textContent).includes(wanted)); "
            "if (!label) { return false; } "
            "let control = null; "
            "if (label.htmlFor) { control = document.getElementById(label.htmlFor); } "
            "if (!control) { control = label.querySelector('input[type=checkbox]'); } "
            "if (!control) { let sibling = label.nextElementSibling; while (sibling && !control) { "
            "if (sibling.matches && sibling.matches('input[type=checkbox]')) { control = sibling; } "
            "else if (sibling.querySelector) { control = sibling.querySelector('input[type=checkbox]'); } "
            "sibling = sibling.nextElementSibling; } } "
            "if (!control) { return false; } "
            "if (Boolean(control.checked) !== target) { control.click(); } "
            "return true; }"
        )
        ok = self._bool(
            self.web.evaluate_javascript(
                "body",
                script,
                arg=[label_text, self._bool(exact), self._bool(checked)],
                all_elements=False,
            )
        )
        if not ok:
            self._fail(f"Checkbox with label '{label_text}' was not found")

    def _set_all_checkboxes(self, container_locator, checked):
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; const target = Boolean(arg[0]); let count = 0; "
            "const boxes = root.querySelectorAll ? root.querySelectorAll('input[type=checkbox]') : []; "
            "Array.from(boxes).forEach((box) => { if (box.checked !== target) { box.click(); } "
            "if (box.checked === target) { count += 1; } }); return count; }"
        )
        return int(self.web.evaluate_javascript(
            locator, script, arg=[self._bool(checked)], all_elements=False
        ) or 0)

    @keyword("Generic Check All Checkboxes")
    def generic_check_all_checkboxes(self, container_locator=None):
        """Checks every checkbox inside the container (or on the page when omitted).

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Check All Checkboxes |
        """
        return self._set_all_checkboxes(container_locator, True)

    @keyword("Generic Uncheck All Checkboxes")
    def generic_uncheck_all_checkboxes(self, container_locator=None):
        """Unchecks every checkbox inside the container (or on the page when omitted).

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Uncheck All Checkboxes |
        """
        return self._set_all_checkboxes(container_locator, False)

    @keyword("Generic Capture Checked Checkbox Values")
    def generic_capture_checked_checkbox_values(self, container_locator=None):
        """Captures checked checkbox values.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Checked Checkbox Values |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const root = elements || document; "
            "const boxes = root.querySelectorAll ? root.querySelectorAll('input[type=checkbox]:checked') : []; "
            "return Array.from(boxes).map((box) => box.value || box.name || box.id || ''); }",
            all_elements=False,
        )
        return list(result or [])

    @keyword("Generic Capture Checkbox Count")
    def generic_capture_checkbox_count(self, container_locator=None):
        """Captures checkbox count.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Capture Checkbox Count |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        count = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const root = elements || document; "
            "return root.querySelectorAll ? root.querySelectorAll('input[type=checkbox]').length : 0; }",
            all_elements=False,
        )
        return int(count or 0)

    @keyword("Generic Capture Checkbox States")
    def generic_capture_checkbox_states(self, container_locator=None):
        """Captures checkbox states.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Checkbox States |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const root = elements || document; "
            "return Array.from(root.querySelectorAll ? root.querySelectorAll('input[type=checkbox]') : []).map((box) => ({ "
            "name: box.name || '', value: box.value || '', id: box.id || '', checked: Boolean(box.checked), disabled: Boolean(box.disabled) })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Checkbox Labels")
    def generic_capture_checkbox_labels(self):
        """Returns checkboxes with resolved labels, checked and indeterminate states.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Checkbox Labels |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('input[type=checkbox]')).map((box) => { "
            "let label = ''; if (box.labels && box.labels.length) { label = clean(Array.from(box.labels).map((l) => l.innerText || l.textContent || '').join(' ')); } "
            "if (!label && box.closest) { const wrap = box.closest('label'); if (wrap) { label = clean(wrap.innerText || wrap.textContent || ''); } } "
            "if (!label) { label = clean(box.getAttribute('aria-label') || box.getAttribute('title') || box.getAttribute('data-label') || box.name || box.id || box.value); } "
            "return { name: box.name || '', id: box.id || '', value: box.value || '', label: label, checked: Boolean(box.checked), "
            "disabled: Boolean(box.disabled), indeterminate: Boolean(box.indeterminate) }; }); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert Checkbox Count At Least")
    def generic_assert_checkbox_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts the page contains at least the given number of checkboxes.

        Arguments:
        - ``minimum_count`` (required): Minimum number of focusable elements required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Checkbox Count At Least | 1 |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.querySelectorAll('input[type=checkbox]').length; }",
            all_elements=False,
        )
        actual = int(actual or 0)
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} checkboxes, expected at least {minimum_count}")
        return ok


    @keyword("Generic Capture Selected Radio Buttons")
    def generic_capture_selected_radio_buttons(self):
        """Returns checked radio buttons with name, value, id and resolved label.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Selected Radio Buttons |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('input[type=radio]:checked')).map((radio) => { "
            "let label = ''; if (radio.labels && radio.labels.length) { label = clean(Array.from(radio.labels).map((l) => l.innerText || l.textContent || '').join(' ')); } "
            "if (!label && radio.closest) { const wrap = radio.closest('label'); if (wrap) { label = clean(wrap.innerText || wrap.textContent || ''); } } "
            "if (!label) { label = clean(radio.getAttribute('aria-label') || radio.getAttribute('title') || radio.value); } "
            "return { name: radio.getAttribute('name') || '', value: radio.value || '', id: radio.id || '', label: label }; }); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Indeterminate Checkboxes")
    def generic_capture_indeterminate_checkboxes(self):
        """Returns checkboxes currently in the indeterminate state.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Indeterminate Checkboxes |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('input[type=checkbox]')).filter((box) => box.indeterminate)"
            ".map((box) => ({ name: box.name || '', value: box.value || '', id: box.id || '', checked: Boolean(box.checked), "
            "disabled: Boolean(box.disabled), label: String(box.getAttribute('aria-label') || box.getAttribute('title') || '').trim() })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]


    @keyword("Generic Assert Checkbox By Label Checked")
    def generic_assert_checkbox_by_label_checked(self, label_text, expected=True, fail_on_error=True):
        """Asserts a checkbox matched by its label/aria-label has the expected checked state.

        Arguments:
        - ``label_text`` (required): Visible label text.
        - ``expected`` (default ``True``): Expected boolean checked state.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Checkbox By Label Checked | Email |
        """
        wanted = str(label_text).strip().lower()
        expected_state = self._bool(expected)
        script = (
            "(elements,arg)=>{ const wanted = String(arg[0]).trim().toLowerCase(); "
            "const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const boxes = Array.from(document.querySelectorAll('input[type=checkbox]')); "
            "for (const box of boxes) { let label = ''; if (box.labels && box.labels.length) { label = clean(Array.from(box.labels).map((l) => l.innerText || l.textContent || '').join(' ')); } "
            "if (!label && box.closest) { const wrap = box.closest('label'); if (wrap) { label = clean(wrap.innerText || wrap.textContent || ''); } } "
            "if (!label) { label = clean(box.getAttribute('aria-label') || box.getAttribute('title') || box.value || ''); } "
            "if (label === wanted || label.includes(wanted)) { return { found: true, checked: Boolean(box.checked), label: label }; } } return { found: false }; }"
        )
        result = self.web.evaluate_javascript(
            "html", script, arg=[wanted], all_elements=False
        )
        result = dict(result or {})
        found = bool(result.get("found"))
        checked = bool(result.get("checked"))
        ok = found and checked == expected_state
        if not ok and self._bool(fail_on_error):
            if not found:
                self._fail(f"Checkbox with label '{label_text}' was not found")
            self._fail(f"Checkbox '{label_text}' checked state was {checked}, expected {expected_state}")
        return ok


    @keyword("Generic Assert Any Checkbox Checked")
    def generic_assert_any_checkbox_checked(self, container_locator=None, fail_on_error=True):
        """Asserts at least one checkbox is checked, optionally within a container.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Any Checkbox Checked |
        """
        locator = self._strip_locator(container_locator) if container_locator else "html"
        checked = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const root = elements || document; return Array.from(root.querySelectorAll('input[type=checkbox]')).some((box) => box.checked); }",
            all_elements=False,
        )
        ok = self._bool(checked)
        if not ok and self._bool(fail_on_error):
            self._fail("No checkbox is checked in the page/container")
        return ok

    @keyword("Generic Capture Checkbox Count By Name")
    def generic_capture_checkbox_count_by_name(self, group_name=None):
        """Returns checkbox counts (checked, unchecked, disabled, indeterminate) for a name group.

        Arguments:
        - ``group_name`` (default ``None``): Radio button group name attribute.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Checkbox Count By Name |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const group = arg[0] === null || arg[0] === undefined || arg[0] === '' ? null : String(arg[0]); "
            "let boxes = Array.from(document.querySelectorAll('input[type=checkbox]')); "
            "if (group !== null) { boxes = boxes.filter((box) => box.getAttribute('name') === group); } "
            "return { group: group, total: boxes.length, checked: boxes.filter((box) => box.checked).length, "
            "unchecked: boxes.filter((box) => !box.checked).length, disabled: boxes.filter((box) => box.disabled).length, "
            "indeterminate: boxes.filter((box) => box.indeterminate).length }; }",
            arg=[group_name],
            all_elements=False,
        )
        return dict(result or {})


    @keyword("Generic Assert Checkbox By Name Checked")
    def generic_assert_checkbox_by_name_checked(self, field_name, expected=True, fail_on_error=True):
        """Asserts a checkbox matched by its name attribute has the expected checked state.

        Arguments:
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).
        - ``expected`` (default ``True``): Expected boolean checked state.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checkbox matches the expected state (always ``True`` when assertions fail immediately).

        Example:
        | ${result}= | Generic Assert Checkbox By Name Checked | email |
        """
        script = (
            "(elements,arg)=>{ const name = String(arg[0]); const box = document.querySelector('input[type=checkbox][name=\"' + CSS.escape(name) + '\"]'); "
            "if (!box) { return {found: false, checked: false}; } return {found: true, checked: Boolean(box.checked)}; }"
        )
        result = dict(self.web.evaluate_javascript(
            "html", script, arg=[field_name], all_elements=False
        ) or {})
        found = bool(result.get("found"))
        checked = bool(result.get("checked"))
        expected_state = self._bool(expected)
        ok = found and checked == expected_state
        if not ok and self._bool(fail_on_error):
            if not found:
                self._fail(f"Checkbox with name '{field_name}' was not found")
            self._fail(f"Checkbox '{field_name}' checked state was {checked}, expected {expected_state}")
        return ok

    @keyword("Generic Capture Unchecked Checkboxes")
    def generic_capture_unchecked_checkboxes(self):
        """Returns checkboxes that are not checked with name, id, value and label.

        Arguments:
        No arguments.

        Returns:
        List of dictionaries with ``name``, ``id``, ``value`` and ``label`` for checkboxes that are not checked.

        Example:
        | ${result}= | Generic Capture Unchecked Checkboxes |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('input[type=checkbox]')).filter((box) => !box.checked).map((box) => { "
            "let label = ''; if (box.labels && box.labels.length) { label = clean(Array.from(box.labels).map((l) => l.innerText || l.textContent || '').join(' ')); } "
            "if (!label && box.closest) { const wrap = box.closest('label'); if (wrap) { label = clean(wrap.innerText || wrap.textContent || ''); } } "
            "if (!label) { label = clean(box.getAttribute('aria-label') || box.getAttribute('title') || box.value || ''); } "
            "return { name: box.name || '', id: box.id || '', value: box.value || '', label: label, disabled: Boolean(box.disabled) }; }); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Disabled Checkboxes")
    def generic_capture_disabled_checkboxes(self):
        """Returns disabled checkboxes with name, id, value and label.

        Arguments:
        No arguments.

        Returns:
        List of dictionaries with ``name``, ``id``, ``value``, ``checked`` and ``label`` for disabled checkboxes.

        Example:
        | ${result}= | Generic Capture Disabled Checkboxes |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('input[type=checkbox]:disabled')).map((box) => { "
            "let label = ''; if (box.labels && box.labels.length) { label = clean(Array.from(box.labels).map((l) => l.innerText || l.textContent || '').join(' ')); } "
            "if (!label && box.closest) { const wrap = box.closest('label'); if (wrap) { label = clean(wrap.innerText || wrap.textContent || ''); } } "
            "return { name: box.name || '', id: box.id || '', value: box.value || '', checked: Boolean(box.checked), label: label }; }); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Set Checkbox By Name Checked")
    def generic_set_checkbox_by_name_checked(self, field_name, checked=True):
        """Sets a page-level checkbox matched by name to the requested checked state.

        Arguments:
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).
        - ``checked`` (default ``True``): Optional checked value used to override the generated default; a realistic value is chosen when omitted.

        Returns:
        Boolean ``True`` when the checkbox was found and updated.

        Example:
        | ${result}= | Generic Set Checkbox By Name Checked | email |
        """
        script = (
            "(elements,arg)=>{ const name = String(arg[0]); const box = document.querySelector('input[type=checkbox][name=\"' + CSS.escape(name) + '\"]'); "
            "if (!box) { return false; } box.checked = Boolean(arg[1]); box.dispatchEvent(new Event('input', {bubbles: true})); "
            "box.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript("html", script, arg=[field_name, self._bool(checked)], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Checkbox with name '{field_name}' was not found")
        return True



    @keyword("Generic Assert Radio Button Group Selected")
    def generic_assert_radio_button_group_selected(self, group_name, expected_value, fail_on_error=True):
        """Asserts a radio button group has the expected value selected.

        Arguments:
        - ``group_name`` (required): Radio button group name attribute.
        - ``expected_value`` (required): Expected selected radio button value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected radio value matches the expected value.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected | plan | annual |
        """
        script = (
            "(elements,arg)=>{ const group = String(arg[0]); "
            "const radio = Array.from(document.querySelectorAll('input[type=radio]')).find((item) => item.getAttribute('name') === group && item.checked); "
            "return radio ? String(radio.value) : null; }"
        )
        actual = self.web.evaluate_javascript("html", script, arg=[str(group_name)], all_elements=False)
        expected = str(expected_value)
        ok = actual is not None and str(actual) == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected '{actual}', expected '{expected}'")
        return ok

    @keyword("Generic Toggle Checkbox By Name")
    def generic_toggle_checkbox_by_name(self, field_name):
        """Toggles a page-level checkbox matched by name and returns its new checked state.

        Arguments:
        - ``field_name`` (required): Checkbox ``name`` attribute.

        Returns:
        Boolean new checked state after toggling.

        Example:
        | ${result}= | Generic Toggle Checkbox By Name | agree_terms |
        """
        script = (
            "(elements,arg)=>{ const name = String(arg[0]); "
            "const box = document.querySelector('input[type=checkbox][name=\"' + CSS.escape(name) + '\"]'); "
            "if (!box) { return null; } box.checked = !box.checked; "
            "box.dispatchEvent(new Event('input', {bubbles: true})); box.dispatchEvent(new Event('change', {bubbles: true})); "
            "return Boolean(box.checked); }"
        )
        state = self.web.evaluate_javascript("html", script, arg=[str(field_name)], all_elements=False)
        if state is None:
            self._fail(f"Checkbox with name '{field_name}' was not found")
        return bool(state)



    @keyword("Generic Set Radio Button Group Value")
    def generic_set_radio_button_group_value(self, group_name, value):
        """Selects the radio button in a named group matching the given value.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``value`` (required): Radio option value to select.

        Returns:
        Boolean ``True`` when a matching radio button was selected.

        Example:
        | ${result}= | Generic Set Radio Button Group Value | plan | annual |
        """
        script = (
            "(elements,arg)=>{ const group = String(arg[0]); const wanted = String(arg[1]); "
            "const radios = Array.from(document.querySelectorAll('input[type=radio]')).filter((item) => item.getAttribute('name') === group); "
            "const target = radios.find((item) => String(item.value) === wanted); if (!target) { return false; } "
            "radios.forEach((item) => { item.checked = false; }); target.checked = true; "
            "target.dispatchEvent(new Event('input', {bubbles: true})); target.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self._bool(self.web.evaluate_javascript("html", script, arg=[str(group_name), str(value)], all_elements=False))
        if not ok:
            self._fail(f"Radio button value '{value}' was not found in group '{group_name}'")
        return True

    @keyword("Generic Capture Radio Button Group Value")
    def generic_capture_radio_button_group_value(self, group_name):
        """Returns the selected value of a named radio button group, or None.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.

        Returns:
        String value of the checked radio button, or ``None`` when none is selected.

        Example:
        | ${result}= | Generic Capture Radio Button Group Value | plan |
        """
        script = (
            "(elements,arg)=>{ const group = String(arg[0]); "
            "const selected = Array.from(document.querySelectorAll('input[type=radio]')).find((item) => item.getAttribute('name') === group && item.checked); "
            "return selected ? String(selected.value) : null; }"
        )
        result = self.web.evaluate_javascript("html", script, arg=[str(group_name)], all_elements=False)
        return None if result is None else str(result)



    @keyword("Generic Uncheck Checkbox By Name")
    def generic_uncheck_checkbox_by_name(self, field_name):
        """Unchecks a page-level checkbox matched by its name attribute.

        Arguments:
        - ``field_name`` (required): Checkbox ``name`` attribute.

        Returns:
        Boolean ``True`` when the checkbox was found and unchecked.

        Example:
        | ${result}= | Generic Uncheck Checkbox By Name | agree_terms |
        """
        return self.generic_set_checkbox_by_name_checked(field_name, checked=False)

    @keyword("Generic Assert Any Radio Button Selected")
    def generic_assert_any_radio_button_selected(self, group_name, fail_on_error=True):
        """Asserts at least one radio button in a named group is selected.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when any radio button in the group is checked.

        Example:
        | ${result}= | Generic Assert Any Radio Button Selected | plan |
        """
        script = (
            "(elements,arg)=>{ const group = String(arg[0]); return Array.from(document.querySelectorAll('input[type=radio]'))"
            ".some((item) => item.getAttribute('name') === group && item.checked); }"
        )
        ok = self._bool(self.web.evaluate_javascript("html", script, arg=[str(group_name)], all_elements=False))
        if not ok and self._bool(fail_on_error):
            self._fail(f"No radio button is selected in group '{group_name}'")
        return ok



    @keyword("Generic Check Checkbox By Name")
    def generic_check_checkbox_by_name(self, field_name):
        """Checks a page-level checkbox matched by its name attribute.

        Arguments:
        - ``field_name`` (required): Checkbox ``name`` attribute.

        Returns:
        Boolean ``True`` when the checkbox was found and checked.

        Example:
        | ${result}= | Generic Check Checkbox By Name | agree_terms |
        """
        return self.generic_set_checkbox_by_name_checked(field_name, checked=True)

    @keyword("Generic Capture Radio Button Group Count")
    def generic_capture_radio_button_group_count(self, group_name):
        """Returns the number of radio buttons in a named group.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.

        Returns:
        Integer count of radio buttons in the group.

        Example:
        | ${result}= | Generic Capture Radio Button Group Count | plan |
        """
        script = (
            "(elements,arg)=>{ const group = String(arg[0]); return Array.from(document.querySelectorAll('input[type=radio]'))"
            ".filter((item) => item.getAttribute('name') === group).length; }"
        )
        result = self.web.evaluate_javascript("html", script, arg=[str(group_name)], all_elements=False)
        return int(result or 0)



    @keyword("Generic Capture Checkbox State By Name")
    def generic_capture_checkbox_state_by_name(self, field_name):
        """Returns the checked state of a page-level checkbox matched by name.

        Arguments:
        - ``field_name`` (required): Checkbox ``name`` attribute.

        Returns:
        Boolean checked state; fails when the checkbox is not found.

        Example:
        | ${result}= | Generic Capture Checkbox State By Name | agree_terms |
        """
        script = (
            "(elements,arg)=>{ const name = String(arg[0]); "
            "const box = document.querySelector('input[type=checkbox][name=\"' + CSS.escape(name) + '\"]'); "
            "return box ? Boolean(box.checked) : null; }"
        )
        state = self.web.evaluate_javascript("html", script, arg=[str(field_name)], all_elements=False)
        if state is None:
            self._fail(f"Checkbox with name '{field_name}' was not found")
        return bool(state)

    @keyword("Generic Capture Radio Button Group Labels")
    def generic_capture_radio_button_group_labels(self, group_name):
        """Returns visible labels (or values when no label) for radio buttons in a named group.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.

        Returns:
        List of label strings in DOM order.

        Example:
        | ${result}= | Generic Capture Radio Button Group Labels | plan |
        """
        script = (
            "(elements,arg)=>{ const group = String(arg[0]); const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('input[type=radio]')).filter((item) => item.getAttribute('name') === group).map((item) => { "
            "let label = ''; if (item.labels && item.labels.length) { label = clean(Array.from(item.labels).map((l) => l.innerText || l.textContent || '').join(' ')); } "
            "if (!label) { label = clean(item.getAttribute('aria-label') || item.value || ''); } return label; }); }"
        )
        result = self.web.evaluate_javascript("html", script, arg=[str(group_name)], all_elements=False)
        return [str(item) for item in (result or [])]



    @keyword("Generic Assert Checkbox By Name Unchecked")
    def generic_assert_checkbox_by_name_unchecked(self, field_name, fail_on_error=True):
        """Asserts a page-level checkbox matched by name exists and is unchecked.

        Arguments:
        - ``field_name`` (required): Checkbox ``name`` attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checkbox exists and is unchecked.

        Example:
        | ${result}= | Generic Assert Checkbox By Name Unchecked | agree_terms |
        """
        return self.generic_assert_checkbox_by_name_checked(field_name, expected=False, fail_on_error=fail_on_error)

    @keyword("Generic Capture Radio Button Group Selected Label")
    def generic_capture_radio_button_group_selected_label(self, group_name):
        """Returns the visible label (or value) of the selected radio in a named group.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.

        Returns:
        Label/value string of the selected radio, or an empty string when none is selected.

        Example:
        | ${result}= | Generic Capture Radio Button Group Selected Label | plan |
        """
        script = (
            "(elements,arg)=>{ const group = String(arg[0]); const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "const radio = Array.from(document.querySelectorAll('input[type=radio]')).find((item) => item.getAttribute('name') === group && item.checked); "
            "if (!radio) { return ''; } let label = ''; if (radio.labels && radio.labels.length) { label = clean(Array.from(radio.labels).map((l) => l.innerText || l.textContent || '').join(' ')); } "
            "if (!label) { label = clean(radio.getAttribute('aria-label') || radio.value || ''); } return label; }"
        )
        result = self.web.evaluate_javascript("html", script, arg=[str(group_name)], all_elements=False)
        return str(result or "")



    @keyword("Generic Capture Checked Checkbox Count")
    def generic_capture_checked_checkbox_count(self, container_locator=None):
        """Returns the number of checked checkboxes, optionally scoped to a container.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Integer count of checked checkboxes.

        Example:
        | ${result}= | Generic Capture Checked Checkbox Count |
        """
        return len(self.generic_capture_checked_checkbox_values(container_locator))

    @keyword("Generic Capture Indeterminate Checkbox Count")
    def generic_capture_indeterminate_checkbox_count(self):
        """Returns the number of checkboxes currently in the indeterminate state.

        Arguments:
        No arguments.

        Returns:
        Integer count of indeterminate checkboxes.

        Example:
        | ${result}= | Generic Capture Indeterminate Checkbox Count |
        """
        return len(self.generic_capture_indeterminate_checkboxes())



    @keyword("Generic Capture Checkbox Names")
    def generic_capture_checkbox_names(self):
        """Returns the name (or id fallback) of every checkbox on the page.

        Arguments:
        No arguments.

        Returns:
        List of checkbox name/id strings in DOM order.

        Example:
        | ${result}= | Generic Capture Checkbox Names |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('input[type=checkbox]'))"
            ".map((box) => String(box.name || box.id || '')).filter((value) => value !== ''); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Capture Selected Radio Button Count")
    def generic_capture_selected_radio_button_count(self):
        """Returns the number of currently selected radio buttons on the page.

        Arguments:
        No arguments.

        Returns:
        Integer count of checked radio inputs.

        Example:
        | ${result}= | Generic Capture Selected Radio Button Count |
        """
        return len(self.generic_capture_selected_radio_buttons())



    @keyword("Generic Capture Disabled Checkboxes Count")
    def generic_capture_disabled_checkboxes_count(self):
        """Returns the number of disabled checkboxes on the page.

        Arguments:
        No arguments.

        Returns:
        Integer count of disabled checkboxes.

        Example:
        | ${result}= | Generic Capture Disabled Checkboxes Count |
        """
        return len(self.generic_capture_disabled_checkboxes())

    @keyword("Generic Capture Unchecked Checkboxes Count")
    def generic_capture_unchecked_checkboxes_count(self):
        """Returns the number of unchecked checkboxes on the page.

        Arguments:
        No arguments.

        Returns:
        Integer count of unchecked checkboxes.

        Example:
        | ${result}= | Generic Capture Unchecked Checkboxes Count |
        """
        return len(self.generic_capture_unchecked_checkboxes())



    @keyword("Generic Capture Checkbox Ids")
    def generic_capture_checkbox_ids(self):
        """Returns the id attribute of every checkbox on the page that has one.

        Arguments:
        No arguments.

        Returns:
        List of checkbox id strings in DOM order.

        Example:
        | ${result}= | Generic Capture Checkbox Ids |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('input[type=checkbox]'))"
            ".map((box) => String(box.id || '')).filter((value) => value !== ''); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Capture Radio Button Group Option Values")
    def generic_capture_radio_button_group_option_values(self, group_name):
        """Returns the option values of all radio buttons in a named group.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.

        Returns:
        List of radio option value strings for the group.

        Example:
        | ${result}= | Generic Capture Radio Button Group Option Values | plan |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const group = String(arg[0]); return Array.from(document.querySelectorAll('input[type=radio]'))"
            ".filter((radio) => radio.getAttribute('name') === group).map((radio) => String(radio.value || '')); }",
            arg=[str(group_name)],
            all_elements=False,
        )
        return [str(item) for item in (result or [])]



    @keyword("Generic Assert Radio Button Group Has Option Value")
    def generic_assert_radio_button_group_has_option_value(self, group_name, option_value, fail_on_error=True):
        """Asserts a named radio button group contains an option with the given value.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``option_value`` (required): Option value expected inside the group.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the group contains the option value.

        Example:
        | ${result}= | Generic Assert Radio Button Group Has Option Value | plan | annual |
        """
        values = self.generic_capture_radio_button_group_option_values(group_name)
        ok = str(option_value) in values
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has values {values}, expected '{option_value}'")
        return ok

    @keyword("Generic Capture Checkbox Label By Name")
    def generic_capture_checkbox_label_by_name(self, field_name):
        """Returns the resolved visible label of a checkbox matched by name, or an empty string.

        Arguments:
        - ``field_name`` (required): Checkbox ``name`` attribute.

        Returns:
        Resolved label string, or an empty string when the checkbox is missing or unlabeled.

        Example:
        | ${result}= | Generic Capture Checkbox Label By Name | agree_terms |
        """
        script = (
            "(elements,arg)=>{ const name = String(arg[0]); const box = document.querySelector('input[type=checkbox][name=\"' + CSS.escape(name) + '\"]'); "
            "if (!box) { return ''; } const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); let label = ''; "
            "if (box.labels && box.labels.length) { label = clean(Array.from(box.labels).map((l) => l.innerText || l.textContent || '').join(' ')); } "
            "if (!label && box.closest) { const wrap = box.closest('label'); if (wrap) { label = clean(wrap.innerText || wrap.textContent || ''); } } "
            "if (!label) { label = clean(box.getAttribute('aria-label') || box.getAttribute('title') || box.value || ''); } return label; }"
        )
        result = self.web.evaluate_javascript("html", script, arg=[field_name], all_elements=False)
        return str(result or "")



    @keyword("Generic Assert Checkbox By Label Unchecked")
    def generic_assert_checkbox_by_label_unchecked(self, label_text, fail_on_error=True):
        """Asserts a checkbox matched by label/aria-label exists and is unchecked.

        Arguments:
        - ``label_text`` (required): Visible label text used to locate the checkbox.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checkbox exists and is unchecked.

        Example:
        | ${result}= | Generic Assert Checkbox By Label Unchecked | Newsletter |
        """
        return self.generic_assert_checkbox_by_label_checked(label_text, expected=False, fail_on_error=fail_on_error)

    @keyword("Generic Assert Radio Button Group Option Count At Least")
    def generic_assert_radio_button_group_option_count_at_least(self, group_name, minimum_count, fail_on_error=True):
        """Asserts a radio button group has at least the minimum number of options.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``minimum_count`` (required): Minimum number of radio options required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the group has at least the minimum options.

        Example:
        | ${result}= | Generic Assert Radio Button Group Option Count At Least | plan | 2 |
        """
        actual = self.generic_capture_radio_button_group_count(group_name)
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has {actual} option(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Check Checkbox By Label")
    def generic_check_checkbox_by_label(self, label_text, exact=True):
        """Checks a checkbox located by its visible label.

        Arguments:
        - ``label_text`` (required): Visible label text associated with the checkbox.
        - ``exact`` (default ``True``): When ``True``, require exact normalized label matching; ``False`` allows substring matching.

        Returns:
        None. Performs the check action and fails if the checkbox is not found.

        Example:
        | Generic Check Checkbox By Label | Accept terms |
        """
        self.generic_toggle_checkbox_by_label(label_text, checked=True, exact=exact)

    @keyword("Generic Uncheck Checkbox By Label")
    def generic_uncheck_checkbox_by_label(self, label_text, exact=True):
        """Unchecks a checkbox located by its visible label.

        Arguments:
        - ``label_text`` (required): Visible label text associated with the checkbox.
        - ``exact`` (default ``True``): When ``True``, require exact normalized label matching; ``False`` allows substring matching.

        Returns:
        None. Performs the uncheck action and fails if the checkbox is not found.

        Example:
        | Generic Uncheck Checkbox By Label | Subscribe |
        """
        self.generic_toggle_checkbox_by_label(label_text, checked=False, exact=exact)

    @keyword("Generic Capture Checkbox State By Label")
    def generic_capture_checkbox_state_by_label(self, label_text, exact=True):
        """Returns the checked state of a checkbox located by its visible label.

        Arguments:
        - ``label_text`` (required): Visible label text associated with the checkbox.
        - ``exact`` (default ``True``): When ``True``, require exact normalized label matching; ``False`` allows substring matching.

        Returns:
        Boolean checked state of the checkbox.

        Example:
        | ${result}= | Generic Capture Checkbox State By Label | Accept terms |
        """
        script = (
            "(elements,arg)=>{ const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim(); "
            "const exact = arg[1]; const norm = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "const labels = Array.from(document.querySelectorAll('label')); "
            "let label = labels.find((item) => exact ? norm(item.textContent) === wanted : norm(item.textContent).includes(wanted)); "
            "if (!label) { return null; } let control = null; "
            "if (label.htmlFor) { control = document.getElementById(label.htmlFor); } "
            "if (!control) { control = label.querySelector('input[type=checkbox]'); } "
            "if (!control) { let sibling = label.nextElementSibling; while (sibling && !control) { "
            "if (sibling.matches && sibling.matches('input[type=checkbox]')) { control = sibling; } "
            "else if (sibling.querySelector) { control = sibling.querySelector('input[type=checkbox]'); } "
            "sibling = sibling.nextElementSibling; } } "
            "if (!control) { return null; } return Boolean(control.checked); }"
        )
        result = self.web.evaluate_javascript(
            "body",
            script,
            arg=[label_text, self._bool(exact)],
            all_elements=False,
        )
        if result is None:
            self._fail(f"Checkbox with label '{label_text}' was not found")
        return bool(result)

    @keyword("Generic Assert Radio Button Group Option Count Equals")
    def generic_assert_radio_button_group_option_count_equals(self, group_name, expected_count, fail_on_error=True):
        """Asserts a radio button group has exactly the expected number of options.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``expected_count`` (required): Exact expected number of radio options.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the group has the expected option count.

        Example:
        | ${result}= | Generic Assert Radio Button Group Option Count Equals | plan | 3 |
        """
        actual = self.generic_capture_radio_button_group_count(group_name)
        ok = int(actual) == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has {actual} option(s), expected {expected_count}")
        return ok

    @keyword("Generic Capture Radio Button Group Selected Index")
    def generic_capture_radio_button_group_selected_index(self, group_name):
        """Returns the zero-based index of the selected radio in a named group, or -1 when none is selected.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.

        Returns:
        Integer zero-based index of the checked radio, or ``-1`` when none is selected.

        Example:
        | ${result}= | Generic Capture Radio Button Group Selected Index | plan |
        """
        script = (
            "(elements,arg)=>{ const group = String(arg[0]); "
            "const radios = Array.from(document.querySelectorAll('input[type=radio]')).filter((item) => item.getAttribute('name') === group); "
            "return radios.findIndex((item) => Boolean(item.checked)); }"
        )
        result = self.web.evaluate_javascript("html", script, arg=[str(group_name)], all_elements=False)
        return int(result if result is not None else -1)

    @keyword("Generic Assert Radio Button Group Option Count At Most")
    def generic_assert_radio_button_group_option_count_at_most(self, group_name, maximum_count, fail_on_error=True):
        """Asserts a radio button group has at most the maximum number of options.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``maximum_count`` (required): Maximum allowed number of radio options.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the group has at most the maximum option count.

        Example:
        | ${result}= | Generic Assert Radio Button Group Option Count At Most | plan | 5 |
        """
        actual = self.generic_capture_radio_button_group_count(group_name)
        ok = int(actual) <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has {actual} option(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Capture Radio Button Group Disabled Count")
    def generic_capture_radio_button_group_disabled_count(self, group_name):
        """Returns the number of disabled radio buttons in a named group.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.

        Returns:
        Integer count of disabled radio buttons in the group.

        Example:
        | ${result}= | Generic Capture Radio Button Group Disabled Count | plan |
        """
        script = (
            "(elements,arg)=>{ const group = String(arg[0]); return Array.from(document.querySelectorAll('input[type=radio]'))"
            ".filter((item) => item.getAttribute('name') === group && Boolean(item.disabled)).length; }"
        )
        result = self.web.evaluate_javascript("html", script, arg=[str(group_name)], all_elements=False)
        return int(result or 0)

    @keyword("Generic Assert Radio Button Group Disabled Count Equals")
    def generic_assert_radio_button_group_disabled_count_equals(self, group_name, expected_count, fail_on_error=True):
        """Asserts a radio button group has exactly the expected number of disabled options.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``expected_count`` (required): Exact expected number of disabled radio buttons.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the disabled option count matches.

        Example:
        | ${result}= | Generic Assert Radio Button Group Disabled Count Equals | plan | 1 |
        """
        actual = self.generic_capture_radio_button_group_disabled_count(group_name)
        ok = int(actual) == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has {actual} disabled option(s), expected exactly {expected_count}")
        return ok

    @keyword("Generic Capture Radio Button Group Enabled Count")
    def generic_capture_radio_button_group_enabled_count(self, group_name):
        """Returns the number of enabled radio buttons in a named group.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.

        Returns:
        Integer count of enabled radio buttons in the group.

        Example:
        | ${result}= | Generic Capture Radio Button Group Enabled Count | plan |
        """
        script = (
            "(elements,arg)=>{ const group = String(arg[0]); return Array.from(document.querySelectorAll('input[type=radio]'))"
            ".filter((item) => item.getAttribute('name') === group && !item.disabled).length; }"
        )
        result = self.web.evaluate_javascript("html", script, arg=[str(group_name)], all_elements=False)
        return int(result or 0)

    @keyword("Generic Assert Radio Button Group Enabled Count At Least")
    def generic_assert_radio_button_group_enabled_count_at_least(self, group_name, minimum_count, fail_on_error=True):
        """Asserts a radio button group has at least the minimum number of enabled options.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``minimum_count`` (required): Minimum number of enabled radio buttons required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the enabled option count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Radio Button Group Enabled Count At Least | plan | 1 |
        """
        actual = self.generic_capture_radio_button_group_enabled_count(group_name)
        ok = int(actual) >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has {actual} enabled option(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Index Equals")
    def generic_assert_radio_button_group_selected_index_equals(self, group_name, expected_index, fail_on_error=True):
        """Asserts a radio button group's selected option index equals the expected index.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``expected_index`` (required): Exact expected zero-based selected index.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected radio index matches.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Index Equals | plan | 1 |
        """
        actual = self.generic_capture_radio_button_group_selected_index(group_name)
        ok = int(actual) == int(expected_index)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected index was {actual}, expected {expected_index}")
        return ok

    @keyword("Generic Assert Radio Button Group Enabled Count Equals")
    def generic_assert_radio_button_group_enabled_count_equals(self, group_name, expected_count, fail_on_error=True):
        """Asserts a radio button group has exactly the expected number of enabled options.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``expected_count`` (required): Exact expected number of enabled radio buttons.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the enabled option count matches.

        Example:
        | ${result}= | Generic Assert Radio Button Group Enabled Count Equals | plan | 2 |
        """
        actual = self.generic_capture_radio_button_group_enabled_count(group_name)
        ok = int(actual) == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has {actual} enabled option(s), expected exactly {expected_count}")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Label Equals")
    def generic_assert_radio_button_group_selected_label_equals(self, group_name, expected_label, ignore_case=False, fail_on_error=True):
        """Asserts a radio button group's selected option label equals the expected label.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``expected_label`` (required): Expected visible label of the selected radio option.
        - ``ignore_case`` (default ``False``): When ``True``, compare labels case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected option label matches.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Label Equals | plan | Annual |
        """
        actual = self.generic_capture_radio_button_group_selected_label(group_name)
        expected = str(expected_label)
        ok = str(actual).lower() == expected.lower() if self._bool(ignore_case) else str(actual) == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected label was '{actual}', expected '{expected_label}'")
        return ok

    @keyword("Generic Assert Radio Button Group Disabled Count At Most")
    def generic_assert_radio_button_group_disabled_count_at_most(self, group_name, maximum_count, fail_on_error=True):
        """Asserts a radio button group has at most the maximum number of disabled options.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``maximum_count`` (required): Maximum allowed number of disabled radio buttons.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the disabled option count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Radio Button Group Disabled Count At Most | plan | 1 |
        """
        actual = self.generic_capture_radio_button_group_disabled_count(group_name)
        ok = int(actual) <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has {actual} disabled option(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Index At Least")
    def generic_assert_radio_button_group_selected_index_at_least(self, group_name, minimum_index, fail_on_error=True):
        """Asserts a radio button group's selected option index is at least the minimum.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``minimum_index`` (required): Minimum allowed zero-based selected index.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected radio index is at least the minimum.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Index At Least | plan | 1 |
        """
        actual = self.generic_capture_radio_button_group_selected_index(group_name)
        ok = int(actual) >= int(minimum_index)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected index was {actual}, expected at least {minimum_index}")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Index At Most")
    def generic_assert_radio_button_group_selected_index_at_most(self, group_name, maximum_index, fail_on_error=True):
        """Asserts a radio button group's selected option index is at most the maximum.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``maximum_index`` (required): Maximum allowed zero-based selected index.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected radio index is at most the maximum.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Index At Most | plan | 2 |
        """
        actual = self.generic_capture_radio_button_group_selected_index(group_name)
        ok = int(actual) <= int(maximum_index)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected index was {actual}, expected at most {maximum_index}")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Label Contains")
    def generic_assert_radio_button_group_selected_label_contains(self, group_name, expected_fragment, ignore_case=False, fail_on_error=True):
        """Asserts a radio button group's selected option label contains the expected fragment.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``expected_fragment`` (required): Substring expected in the selected option label.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected option label contains the fragment.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Label Contains | plan | Ann |
        """
        actual = self.generic_capture_radio_button_group_selected_label(group_name)
        needle = str(expected_fragment)
        ok = needle.lower() in str(actual).lower() if self._bool(ignore_case) else needle in str(actual)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected label was '{actual}', expected to contain '{expected_fragment}'")
        return ok

    @keyword("Generic Assert Radio Button Group Disabled Count At Least")
    def generic_assert_radio_button_group_disabled_count_at_least(self, group_name, minimum_count, fail_on_error=True):
        """Asserts a radio button group has at least the minimum number of disabled options.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``minimum_count`` (required): Minimum number of disabled radio buttons required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the disabled option count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Radio Button Group Disabled Count At Least | plan | 1 |
        """
        actual = self.generic_capture_radio_button_group_disabled_count(group_name)
        ok = int(actual) >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has {actual} disabled option(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Label Not Contains")
    def generic_assert_radio_button_group_selected_label_not_contains(self, group_name, unexpected_fragment, ignore_case=False, fail_on_error=True):
        """Asserts a radio button group's selected option label does not contain the fragment.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``unexpected_fragment`` (required): Substring that must not appear in the selected option label.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected option label does not contain the fragment.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Label Not Contains | plan | Legacy |
        """
        actual = self.generic_capture_radio_button_group_selected_label(group_name)
        needle = str(unexpected_fragment)
        ok = needle.lower() not in str(actual).lower() if self._bool(ignore_case) else needle not in str(actual)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected label was '{actual}', expected not to contain '{unexpected_fragment}'")
        return ok

    @keyword("Generic Assert Radio Button Group Enabled Count At Most")
    def generic_assert_radio_button_group_enabled_count_at_most(self, group_name, maximum_count, fail_on_error=True):
        """Asserts a radio button group has at most the maximum number of enabled options.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``maximum_count`` (required): Maximum number of enabled radio buttons allowed.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the enabled option count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Radio Button Group Enabled Count At Most | plan | 3 |
        """
        actual = self.generic_capture_radio_button_group_enabled_count(group_name)
        ok = int(actual) <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has {actual} enabled option(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Checkbox Count At Most")
    def generic_assert_checkbox_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts the page contains at most the given number of checkboxes.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checkbox count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Checkbox Count At Most | 10 |
        """
        actual = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.querySelectorAll('input[type=checkbox]').length; }",
            all_elements=False,
        ) or 0)
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} checkbox(es), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Radio Button Group Option Count Not Equals")
    def generic_assert_radio_button_group_option_count_not_equals(self, group_name, unexpected_count, fail_on_error=True):
        """Asserts a radio button group does not have the unexpected number of options.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``unexpected_count`` (required): Option count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the group option count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Radio Button Group Option Count Not Equals | plan | 0 |
        """
        actual = len(self.generic_capture_radio_button_group_option_values(group_name))
        ok = int(actual) != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has {actual} option(s), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Checkbox Count Equals")
    def generic_assert_checkbox_count_equals(self, expected_count, container_locator=None, fail_on_error=True):
        """Asserts the page or container contains exactly the expected number of checkboxes.

        Arguments:
        - ``expected_count`` (required): Exact expected number of checkboxes.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checkbox count equals the expected count.

        Example:
        | ${result}= | Generic Assert Checkbox Count Equals | 4 |
        """
        actual = self.generic_capture_checkbox_count(container_locator)
        ok = int(actual) == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} checkbox(es), expected exactly {expected_count}")
        return ok

    @keyword("Generic Assert Checkbox Count Not Equals")
    def generic_assert_checkbox_count_not_equals(self, unexpected_count, container_locator=None, fail_on_error=True):
        """Asserts the page or container does not contain the unexpected number of checkboxes.

        Arguments:
        - ``unexpected_count`` (required): Checkbox count that must not match.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checkbox count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Checkbox Count Not Equals | 0 |
        """
        actual = self.generic_capture_checkbox_count(container_locator)
        ok = int(actual) != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} checkbox(es), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Checkbox Count By Name Equals")
    def generic_assert_checkbox_count_by_name_equals(self, group_name, expected_count, fail_on_error=True):
        """Asserts a checkbox name group contains exactly the expected number of checkboxes.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``expected_count`` (required): Exact expected checkbox count for the group.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the named group checkbox count equals the expected count.

        Example:
        | ${result}= | Generic Assert Checkbox Count By Name Equals | interests | 4 |
        """
        counts = self.generic_capture_checkbox_count_by_name(group_name)
        actual = int(counts.get("total", 0) or 0)
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} checkbox(es), expected exactly {expected_count}")
        return ok

    @keyword("Generic Assert Checkbox Count By Name At Least")
    def generic_assert_checkbox_count_by_name_at_least(self, group_name, minimum_count, fail_on_error=True):
        """Asserts a checkbox name group contains at least the minimum number of checkboxes.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``minimum_count`` (required): Minimum required checkbox count for the group.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the named group checkbox count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Checkbox Count By Name At Least | interests | 1 |
        """
        counts = self.generic_capture_checkbox_count_by_name(group_name)
        actual = int(counts.get("total", 0) or 0)
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} checkbox(es), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Index Not Equals")
    def generic_assert_radio_button_group_selected_index_not_equals(self, group_name, unexpected_index, fail_on_error=True):
        """Asserts a radio button group's selected option index differs from the unexpected index.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``unexpected_index`` (required): Selected index that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected option index differs from the unexpected index.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Index Not Equals | plan | 0 |
        """
        actual = int(self.generic_capture_radio_button_group_selected_index(group_name))
        ok = actual != int(unexpected_index)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected index was {actual}, expected something other than {unexpected_index}")
        return ok

    @keyword("Generic Assert Radio Button Group Disabled Count Not Equals")
    def generic_assert_radio_button_group_disabled_count_not_equals(self, group_name, unexpected_count, fail_on_error=True):
        """Asserts a radio button group's disabled option count differs from the unexpected count.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``unexpected_count`` (required): Disabled option count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the disabled option count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Radio Button Group Disabled Count Not Equals | plan | 0 |
        """
        actual = int(self.generic_capture_radio_button_group_disabled_count(group_name))
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has {actual} disabled option(s), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Checked Checkbox Count At Least")
    def generic_assert_checked_checkbox_count_at_least(self, minimum_count, container_locator=None, fail_on_error=True):
        """Asserts at least the minimum number of checkboxes are checked.

        Arguments:
        - ``minimum_count`` (required): Minimum number of checked checkboxes required.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checked checkbox count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Checked Checkbox Count At Least | 1 |
        """
        actual = int(self.generic_capture_checked_checkbox_count(container_locator))
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} checked checkbox(es), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Checked Checkbox Count At Most")
    def generic_assert_checked_checkbox_count_at_most(self, maximum_count, container_locator=None, fail_on_error=True):
        """Asserts at most the maximum number of checkboxes are checked.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of checked checkboxes.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checked checkbox count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Checked Checkbox Count At Most | 3 |
        """
        actual = int(self.generic_capture_checked_checkbox_count(container_locator))
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} checked checkbox(es), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Unchecked Checkbox Count At Least")
    def generic_assert_unchecked_checkbox_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts at least the minimum number of checkboxes are unchecked.

        Arguments:
        - ``minimum_count`` (required): Minimum number of unchecked checkboxes required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the unchecked checkbox count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Unchecked Checkbox Count At Least | 1 |
        """
        actual = len(self.generic_capture_unchecked_checkboxes())
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} unchecked checkbox(es), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Unchecked Checkbox Count At Most")
    def generic_assert_unchecked_checkbox_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts at most the maximum number of checkboxes are unchecked.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of unchecked checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the unchecked checkbox count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Unchecked Checkbox Count At Most | 5 |
        """
        actual = len(self.generic_capture_unchecked_checkboxes())
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} unchecked checkbox(es), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Checked Checkbox Count Not Equals")
    def generic_assert_checked_checkbox_count_not_equals(self, unexpected_count, fail_on_error=True):
        """Asserts the checked checkbox count differs from the unexpected count.

        Arguments:
        - ``unexpected_count`` (required): Checked checkbox count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checked checkbox count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Checked Checkbox Count Not Equals | 0 |
        """
        actual = int(self.generic_capture_checked_checkbox_count() or 0)
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} checked checkbox(es), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Unchecked Checkbox Count Not Equals")
    def generic_assert_unchecked_checkbox_count_not_equals(self, unexpected_count, fail_on_error=True):
        """Asserts the unchecked checkbox count differs from the unexpected count.

        Arguments:
        - ``unexpected_count`` (required): Unchecked checkbox count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the unchecked checkbox count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Unchecked Checkbox Count Not Equals | 0 |
        """
        actual = int(self.generic_capture_unchecked_checkboxes_count() or 0)
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} unchecked checkbox(es), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Checked Checkbox Count Equals")
    def generic_assert_checked_checkbox_count_equals(self, expected_count, fail_on_error=True):
        """Asserts the checked checkbox count equals the expected count.

        Arguments:
        - ``expected_count`` (required): Expected number of checked checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checked checkbox count equals the expected count.

        Example:
        | ${result}= | Generic Assert Checked Checkbox Count Equals | 2 |
        """
        actual = int(self.generic_capture_checked_checkbox_count() or 0)
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} checked checkbox(es), expected {expected_count}")
        return ok

    @keyword("Generic Assert Unchecked Checkbox Count Equals")
    def generic_assert_unchecked_checkbox_count_equals(self, expected_count, fail_on_error=True):
        """Asserts the unchecked checkbox count equals the expected count.

        Arguments:
        - ``expected_count`` (required): Expected number of unchecked checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the unchecked checkbox count equals the expected count.

        Example:
        | ${result}= | Generic Assert Unchecked Checkbox Count Equals | 2 |
        """
        actual = int(self.generic_capture_unchecked_checkboxes_count() or 0)
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} unchecked checkbox(es), expected {expected_count}")
        return ok

    @keyword("Generic Assert Disabled Checkboxes Count Equals")
    def generic_assert_disabled_checkboxes_count_equals(self, expected_count, fail_on_error=True):
        """Asserts the disabled checkbox count equals the expected count.

        Arguments:
        - ``expected_count`` (required): Expected number of disabled checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the disabled checkbox count equals the expected count.

        Example:
        | ${result}= | Generic Assert Disabled Checkboxes Count Equals | 0 |
        """
        actual = int(self.generic_capture_disabled_checkboxes_count() or 0)
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} disabled checkbox(es), expected {expected_count}")
        return ok

    @keyword("Generic Assert Disabled Checkboxes Count Not Equals")
    def generic_assert_disabled_checkboxes_count_not_equals(self, unexpected_count, fail_on_error=True):
        """Asserts the disabled checkbox count differs from the unexpected count.

        Arguments:
        - ``unexpected_count`` (required): Disabled checkbox count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the disabled checkbox count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Disabled Checkboxes Count Not Equals | 2 |
        """
        actual = int(self.generic_capture_disabled_checkboxes_count() or 0)
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} disabled checkbox(es), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Disabled Checkboxes Count At Least")
    def generic_assert_disabled_checkboxes_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts the disabled checkbox count is at least the minimum.

        Arguments:
        - ``minimum_count`` (required): Minimum required number of disabled checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the disabled checkbox count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Disabled Checkboxes Count At Least | 1 |
        """
        actual = int(self.generic_capture_disabled_checkboxes_count() or 0)
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} disabled checkbox(es), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Disabled Checkboxes Count At Most")
    def generic_assert_disabled_checkboxes_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts the disabled checkbox count is at most the maximum.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of disabled checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the disabled checkbox count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Disabled Checkboxes Count At Most | 3 |
        """
        actual = int(self.generic_capture_disabled_checkboxes_count() or 0)
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} disabled checkbox(es), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Checkbox Count By Name Not Equals")
    def generic_assert_checkbox_count_by_name_not_equals(self, group_name, unexpected_count, fail_on_error=True):
        """Asserts a checkbox name group count differs from the unexpected count.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``unexpected_count`` (required): Checkbox count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the named group checkbox count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Checkbox Count By Name Not Equals | interests | 0 |
        """
        counts = self.generic_capture_checkbox_count_by_name(group_name)
        actual = int(counts.get("total", 0) or 0)
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} checkbox(es), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Checkbox Count By Name At Most")
    def generic_assert_checkbox_count_by_name_at_most(self, group_name, maximum_count, fail_on_error=True):
        """Asserts a checkbox name group contains at most the maximum number of checkboxes.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``maximum_count`` (required): Maximum allowed checkbox count for the group.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the named group checkbox count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Checkbox Count By Name At Most | interests | 5 |
        """
        counts = self.generic_capture_checkbox_count_by_name(group_name)
        actual = int(counts.get("total", 0) or 0)
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} checkbox(es), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Label Not Equals")
    def generic_assert_radio_button_group_selected_label_not_equals(self, group_name, unexpected_label, ignore_case=False, fail_on_error=True):
        """Asserts the selected radio button label differs from the unexpected label.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``unexpected_label`` (required): Label that must not match the selected radio button label.
        - ``ignore_case`` (default ``False``): When ``True``, compare labels case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected label differs from the unexpected label.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Label Not Equals | plan | Basic |
        """
        actual = str(self.generic_capture_radio_button_group_selected_label(group_name) or "")
        unexpected = str(unexpected_label)
        ok = actual.lower() != unexpected.lower() if self._bool(ignore_case) else actual != unexpected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected label was '{actual}', expected something other than '{unexpected_label}'")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Label Empty")
    def generic_assert_radio_button_group_selected_label_empty(self, group_name, fail_on_error=True):
        """Asserts the radio button group has no selected label.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no radio button in the group is selected.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Label Empty | plan |
        """
        actual = str(self.generic_capture_radio_button_group_selected_label(group_name) or "").strip()
        ok = actual == ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected label was '{actual}', expected empty")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Label Not Empty")
    def generic_assert_radio_button_group_selected_label_not_empty(self, group_name, fail_on_error=True):
        """Asserts the radio button group has a non-empty selected label.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a radio button is selected and its label is non-empty.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Label Not Empty | plan |
        """
        actual = str(self.generic_capture_radio_button_group_selected_label(group_name) or "").strip()
        ok = actual != ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' has no selected label")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Label Matches Regex")
    def generic_assert_radio_button_group_selected_label_matches_regex(self, group_name, pattern, ignore_case=False, fail_on_error=True):
        """Asserts the selected radio button label matches a regular expression.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``pattern`` (required): Regular expression pattern expected to match the selected label.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected label matches the pattern.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Label Matches Regex | plan | ^Annual |
        """
        import re
        actual = str(self.generic_capture_radio_button_group_selected_label(group_name) or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected label '{actual}' did not match '{pattern}'")
        return ok

    @keyword("Generic Assert Radio Button Group Selected Label Not Matches Regex")
    def generic_assert_radio_button_group_selected_label_not_matches_regex(self, group_name, pattern, ignore_case=False, fail_on_error=True):
        """Asserts the selected radio button label does not match a regular expression.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``pattern`` (required): Regular expression pattern that must not match the selected label.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected label does not match the pattern.

        Example:
        | ${result}= | Generic Assert Radio Button Group Selected Label Not Matches Regex | plan | ^Basic |
        """
        import re
        actual = str(self.generic_capture_radio_button_group_selected_label(group_name) or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected label '{actual}' unexpectedly matched '{pattern}'")
        return ok

    @keyword("Generic Assert Radio Button Group Has Option Label")
    def generic_assert_radio_button_group_has_option_label(self, group_name, expected_label, ignore_case=False, fail_on_error=True):
        """Asserts a radio button group contains an option with the expected label.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``expected_label`` (required): Label expected among the group options.
        - ``ignore_case`` (default ``False``): When ``True``, compare labels case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when an option with the expected label exists.

        Example:
        | ${result}= | Generic Assert Radio Button Group Has Option Label | plan | Annual Plan |
        """
        labels = [str(label) for label in (self.generic_capture_radio_button_group_labels(group_name) or [])]
        expected = str(expected_label)
        ok = any((label.lower() == expected.lower()) if self._bool(ignore_case) else (label == expected) for label in labels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' does not contain label '{expected_label}'; found {labels}")
        return ok

    @keyword("Generic Assert Checked Checkbox Count By Name Equals")
    def generic_assert_checked_checkbox_count_by_name_equals(self, group_name, expected_count, fail_on_error=True):
        """Asserts the number of checked checkboxes in a name group equals the expected count.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``expected_count`` (required): Expected number of checked checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checked checkbox count matches.

        Example:
        | ${result}= | Generic Assert Checked Checkbox Count By Name Equals | interests | 2 |
        """
        counts = self.generic_capture_checkbox_count_by_name(group_name) or {}
        actual = int(counts.get("checked", 0) or 0)
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} checked checkbox(es), expected {expected_count}")
        return ok

    @keyword("Generic Assert Unchecked Checkbox Count By Name Equals")
    def generic_assert_unchecked_checkbox_count_by_name_equals(self, group_name, expected_count, fail_on_error=True):
        """Asserts the number of unchecked checkboxes in a name group equals the expected count.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``expected_count`` (required): Expected number of unchecked checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the unchecked checkbox count matches.

        Example:
        | ${result}= | Generic Assert Unchecked Checkbox Count By Name Equals | interests | 1 |
        """
        counts = self.generic_capture_checkbox_count_by_name(group_name) or {}
        actual = int(counts.get("unchecked", 0) or 0)
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} unchecked checkbox(es), expected {expected_count}")
        return ok

    @keyword("Generic Assert Checked Checkbox Count By Name At Least")
    def generic_assert_checked_checkbox_count_by_name_at_least(self, group_name, minimum_count, fail_on_error=True):
        """Asserts the number of checked checkboxes in a name group is at least the minimum.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``minimum_count`` (required): Minimum required number of checked checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checked checkbox count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Checked Checkbox Count By Name At Least | interests | 2 |
        """
        counts = self.generic_capture_checkbox_count_by_name(group_name) or {}
        actual = int(counts.get("checked", 0) or 0)
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} checked checkbox(es), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Checked Checkbox Count By Name At Most")
    def generic_assert_checked_checkbox_count_by_name_at_most(self, group_name, maximum_count, fail_on_error=True):
        """Asserts the number of checked checkboxes in a name group is at most the maximum.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``maximum_count`` (required): Maximum allowed number of checked checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the checked checkbox count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Checked Checkbox Count By Name At Most | interests | 4 |
        """
        counts = self.generic_capture_checkbox_count_by_name(group_name) or {}
        actual = int(counts.get("checked", 0) or 0)
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} checked checkbox(es), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Unchecked Checkbox Count By Name At Least")
    def generic_assert_unchecked_checkbox_count_by_name_at_least(self, group_name, minimum_count, fail_on_error=True):
        """Asserts the number of unchecked checkboxes in a name group is at least the minimum.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``minimum_count`` (required): Minimum required number of unchecked checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the unchecked checkbox count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Unchecked Checkbox Count By Name At Least | interests | 1 |
        """
        counts = self.generic_capture_checkbox_count_by_name(group_name) or {}
        actual = int(counts.get("unchecked", 0) or 0)
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} unchecked checkbox(es), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Unchecked Checkbox Count By Name At Most")
    def generic_assert_unchecked_checkbox_count_by_name_at_most(self, group_name, maximum_count, fail_on_error=True):
        """Asserts the number of unchecked checkboxes in a name group is at most the maximum.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``maximum_count`` (required): Maximum allowed number of unchecked checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the unchecked checkbox count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Unchecked Checkbox Count By Name At Most | interests | 3 |
        """
        counts = self.generic_capture_checkbox_count_by_name(group_name) or {}
        actual = int(counts.get("unchecked", 0) or 0)
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} unchecked checkbox(es), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Radio Button Group Value Equals")
    def generic_assert_radio_button_group_value_equals(self, group_name, expected_value, ignore_case=False, fail_on_error=True):
        """Asserts the selected value of a named radio button group equals the expected value.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``expected_value`` (required): Expected selected radio value.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a radio button is selected and its value matches.

        Example:
        | ${result}= | Generic Assert Radio Button Group Value Equals | plan | annual |
        """
        actual = self.generic_capture_radio_button_group_value(group_name)
        expected = str(expected_value)
        ok = actual is not None and ((actual.lower() == expected.lower()) if self._bool(ignore_case) else (actual == expected))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected value was '{actual}', expected '{expected_value}'")
        return ok

    @keyword("Generic Assert Radio Button Group Value Not Equals")
    def generic_assert_radio_button_group_value_not_equals(self, group_name, unexpected_value, ignore_case=False, fail_on_error=True):
        """Asserts the selected value of a named radio button group differs from the unexpected value.

        Arguments:
        - ``group_name`` (required): Radio button group ``name`` attribute.
        - ``unexpected_value`` (required): Selected value that must not match.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a radio button is selected and its value differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Radio Button Group Value Not Equals | plan | basic |
        """
        actual = self.generic_capture_radio_button_group_value(group_name)
        unexpected = str(unexpected_value)
        ok = actual is not None and ((actual.lower() != unexpected.lower()) if self._bool(ignore_case) else (actual != unexpected))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Radio group '{group_name}' selected value was '{actual}', expected something other than '{unexpected_value}'")
        return ok

    @keyword("Generic Capture Checkbox Indeterminate Count By Name")
    def generic_capture_checkbox_indeterminate_count_by_name(self, group_name=None):
        """Returns the indeterminate checkbox count for a name group.

        Arguments:
        - ``group_name`` (default ``None``): Checkbox group ``name`` attribute; counts all checkboxes when omitted.

        Returns:
        Integer count of indeterminate checkboxes.

        Example:
        | ${result}= | Generic Capture Checkbox Indeterminate Count By Name | interests |
        """
        counts = self.generic_capture_checkbox_count_by_name(group_name) or {}
        return int(counts.get("indeterminate", 0) or 0)

    @keyword("Generic Assert Checkbox Indeterminate Count By Name Equals")
    def generic_assert_checkbox_indeterminate_count_by_name_equals(self, group_name, expected_count, fail_on_error=True):
        """Asserts the indeterminate checkbox count for a name group equals the expected count.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``expected_count`` (required): Expected number of indeterminate checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the indeterminate checkbox count matches.

        Example:
        | ${result}= | Generic Assert Checkbox Indeterminate Count By Name Equals | interests | 0 |
        """
        actual = self.generic_capture_checkbox_indeterminate_count_by_name(group_name)
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} indeterminate checkbox(es), expected {expected_count}")
        return ok

    @keyword("Generic Assert Checkbox Indeterminate Count By Name At Least")
    def generic_assert_checkbox_indeterminate_count_by_name_at_least(self, group_name, minimum_count, fail_on_error=True):
        """Asserts the indeterminate checkbox count for a name group is at least the minimum.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``minimum_count`` (required): Minimum required number of indeterminate checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the indeterminate checkbox count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Checkbox Indeterminate Count By Name At Least | interests | 0 |
        """
        actual = self.generic_capture_checkbox_indeterminate_count_by_name(group_name)
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} indeterminate checkbox(es), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Checkbox Indeterminate Count By Name At Most")
    def generic_assert_checkbox_indeterminate_count_by_name_at_most(self, group_name, maximum_count, fail_on_error=True):
        """Asserts the indeterminate checkbox count for a name group is at most the maximum.

        Arguments:
        - ``group_name`` (required): Checkbox group ``name`` attribute.
        - ``maximum_count`` (required): Maximum allowed number of indeterminate checkboxes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the indeterminate checkbox count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Checkbox Indeterminate Count By Name At Most | interests | 0 |
        """
        actual = self.generic_capture_checkbox_indeterminate_count_by_name(group_name)
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Checkbox group '{group_name}' has {actual} indeterminate checkbox(es), expected at most {maximum_count}")
        return ok

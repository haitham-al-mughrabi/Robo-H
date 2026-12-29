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

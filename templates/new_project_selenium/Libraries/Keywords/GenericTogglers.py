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
        clicked = self._click_control_by_label(label_text, "input[type='radio']", exact)
        if not clicked:
            clicked = self._click_control_by_label(label_text, "input", exact)
        if not clicked:
            self._fail(f"Radio button with label '{label_text}' was not found")

    @keyword("Generic Toggle Checkbox By Label")
    def generic_toggle_checkbox_by_label(self, label_text, checked=True, exact=True):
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
        """Checks every checkbox inside the container (or on the page when omitted)."""
        return self._set_all_checkboxes(container_locator, True)

    @keyword("Generic Uncheck All Checkboxes")
    def generic_uncheck_all_checkboxes(self, container_locator=None):
        """Unchecks every checkbox inside the container (or on the page when omitted)."""
        return self._set_all_checkboxes(container_locator, False)

    @keyword("Generic Capture Checked Checkbox Values")
    def generic_capture_checked_checkbox_values(self, container_locator=None):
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
        """Returns checkboxes with resolved labels, checked and indeterminate states."""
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
        """Asserts the page contains at least the given number of checkboxes."""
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
        """Returns checked radio buttons with name, value, id and resolved label."""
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
        """Returns checkboxes currently in the indeterminate state."""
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
        """Asserts a checkbox matched by its label/aria-label has the expected checked state."""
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
        """Asserts at least one checkbox is checked, optionally within a container."""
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
        """Returns checkbox counts (checked, unchecked, disabled, indeterminate) for a name group."""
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
        """Asserts a checkbox matched by its name attribute has the expected checked state."""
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
        """Returns checkboxes that are not checked with name, id, value and label."""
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
        """Returns disabled checkboxes with name, id, value and label."""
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
        """Sets a page-level checkbox matched by name to the requested checked state."""
        script = (
            "(elements,arg)=>{ const name = String(arg[0]); const box = document.querySelector('input[type=checkbox][name=\"' + CSS.escape(name) + '\"]'); "
            "if (!box) { return false; } box.checked = Boolean(arg[1]); box.dispatchEvent(new Event('input', {bubbles: true})); "
            "box.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript("html", script, arg=[field_name, self._bool(checked)], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Checkbox with name '{field_name}' was not found")
        return True

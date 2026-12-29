from robot.api import logger
from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericForms(GenericSupport):
    """Useful HTML form keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    _RESOLVE_FORM = (
        "(elements,arg)=>{ let form = elements; "
        "if (form && form.tagName !== 'FORM') { form = (form.tagName === 'FORM' ? form : "
        "(form.querySelector ? form.querySelector('form') : null)) || (form.closest ? form.closest('form') : null); } "
        "if (!form) { form = document.querySelector('form'); } "
    )

    def _finish_assert(self, ok, message, fail_on_error=True):
        if not ok:
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return bool(ok)

    @keyword("Generic Fill Form")
    def generic_fill_form(self, values, form_locator=None):
        """Fills form fields from a dictionary keyed by name/id/placeholder/label.

        Arguments:
        - ``values`` (required): List of values to process or select.
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Fill Form | ${VALUES} |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {}; } const values = arg[0] || {}; const results = {}; "
            "const fields = Array.from(form.querySelectorAll('input, textarea, select')); "
            "const findField = (key) => { "
            "  let field = form.querySelector('[name=\"' + CSS.escape(key) + '\"]'); "
            "  if (!field) { field = form.querySelector('#' + CSS.escape(key)); } "
            "  if (!field) { field = form.querySelector('[data-testid=\"' + CSS.escape(key) + '\"]'); } "
            "  if (!field) { field = form.querySelector('[placeholder=\"' + CSS.escape(key) + '\"]'); } "
            "  if (!field) { const label = Array.from((form.querySelectorAll ? form : document).querySelectorAll('label')).find((item) => String(item.textContent || '').replace(/\\s+/g, ' ').trim().toLowerCase() === String(key).toLowerCase()); "
            "    if (label) { field = label.htmlFor ? document.getElementById(label.htmlFor) : null; "
            "      if (!field) { field = label.querySelector('input, textarea, select'); } } } "
            "  return field; }; "
            "Object.keys(values).forEach((key) => { const field = findField(key); if (!field) { results[key] = false; return; } "
            "const value = values[key]; "
            "if (field.type === 'checkbox') { field.checked = Boolean(value); field.dispatchEvent(new Event('change', {bubbles: true})); } "
            "else if (field.type === 'radio') { if (String(field.value) === String(value) || value === true) { field.checked = true; field.dispatchEvent(new Event('change', {bubbles: true})); } } "
            "else if (field.tagName === 'SELECT') { const wanted = Array.isArray(value) ? value.map(String) : [String(value)]; "
            "  Array.from(field.options).forEach((option) => { option.selected = wanted.includes(option.value) || wanted.includes(String(option.textContent || '').trim()); }); field.dispatchEvent(new Event('change', {bubbles: true})); } "
            "else { field.focus(); field.value = Array.isArray(value) ? value.join(', ') : String(value ?? ''); field.dispatchEvent(new Event('input', {bubbles: true})); field.dispatchEvent(new Event('change', {bubbles: true})); } "
            "results[key] = true; }); return results; }"
        )
        result = self.web.evaluate_javascript(
            locator, script, arg=[dict(values or {})], all_elements=False
        )
        return dict(result or {})

    @keyword("Generic Submit Form")
    def generic_submit_form(self, form_locator=None):
        """Performs the submit form keyword.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Submit Form |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } "
            "if (form.requestSubmit) { form.requestSubmit(); } else { form.submit(); } return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, all_elements=False)
        if not self._bool(ok):
            self._fail("No form was found to submit")

    @keyword("Generic Reset Form")
    def generic_reset_form(self, form_locator=None):
        """Performs the reset form keyword.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Reset Form |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } form.reset(); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, all_elements=False)
        if not self._bool(ok):
            self._fail("No form was found to reset")

    @keyword("Generic Validate Form")
    def generic_validate_form(self, form_locator=None):
        """Validates a form using HTML5 constraint validation.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        Dictionary with keys: ``valid``, ``invalid_fields``.

        Example:
        | ${result}= | Generic Validate Form |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {'valid': False, 'error': 'form not found', 'invalid_fields': []}; } "
            "const invalid = Array.from(form.elements).filter((el) => el.willValidate && !el.checkValidity())"
            ".map((el) => ({name: el.name || '', id: el.id || '', message: el.validationMessage || ''})); "
            "return {'valid': Boolean(form.checkValidity()), 'invalid_fields': invalid}; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return dict(result or {"valid": False, "invalid_fields": []})

    @keyword("Generic Assert Form Valid")
    def generic_assert_form_valid(self, form_locator=None, fail_on_error=True):
        """Asserts form valid.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Form Valid |
        """
        result = self.generic_validate_form(form_locator)
        if not result.get("valid") and self._bool(fail_on_error):
            details = "; ".join(
                f"{item.get('name') or item.get('id')}: {item.get('message')}"
                for item in result.get("invalid_fields", [])
            )
            message = f"Form is invalid: {details or 'unknown validation error'}"
            logger.error(message)
            self._fail(message)
        return bool(result.get("valid"))

    @keyword("Generic Capture Form Field Labels")
    def generic_capture_form_field_labels(self, form_locator=None):
        """Returns name/label/type/required metadata for every field in a form.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Form Field Labels |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return []; } "
            "return Array.from(form.querySelectorAll('input, textarea, select')).map((el) => { "
            "let label = ''; "
            "if (el.labels && el.labels.length) { label = String(el.labels[0].textContent || '').trim(); } "
            "if (!label && el.closest) { const wrapper = el.closest('label'); if (wrapper) { label = String(wrapper.textContent || '').trim(); } } "
            "if (!label) { label = el.getAttribute('aria-label') || el.getAttribute('placeholder') || el.name || el.id || ''; } "
            "return {name: el.name || '', id: el.id || '', label: label, type: el.type || el.tagName.toLowerCase(), required: Boolean(el.required)}; }); }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture Invalid Form Fields")
    def generic_capture_invalid_form_fields(self, form_locator=None):
        """Returns list of invalid fields with their validation messages.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Invalid Form Fields |
        """
        result = self.generic_validate_form(form_locator)
        return list(result.get("invalid_fields", []))

    @keyword("Generic Capture Form Field Count")
    def generic_capture_form_field_count(self, form_locator=None):
        """Captures form field count.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Capture Form Field Count |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return 0; } return form.querySelectorAll('input, textarea, select').length; }"
        )
        return int(self.web.evaluate_javascript(locator, script, all_elements=False) or 0)

    @keyword("Generic Assert Form Invalid")
    def generic_assert_form_invalid(self, form_locator=None, fail_on_error=True):
        """Asserts that HTML5 validation reports at least one invalid field.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Form Invalid |
        """
        result = self.generic_validate_form(form_locator)
        is_invalid = not bool(result.get("valid"))
        if not is_invalid and self._bool(fail_on_error):
            message = "Form was expected to be invalid but validation passed"
            logger.error(message)
            self._fail(message)
        return is_invalid

    @keyword("Generic Focus First Invalid Field")
    def generic_focus_first_invalid_field(self, form_locator=None):
        """Scrolls to and focuses the first HTML5-invalid field; returns its info or None.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Focus First Invalid Field |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return null; } "
            "const invalid = Array.from(form.elements).find((el) => el.willValidate && !el.checkValidity()); "
            "if (!invalid) { return null; } invalid.scrollIntoView({block: 'center'}); invalid.focus(); "
            "return {name: invalid.name || '', id: invalid.id || '', message: invalid.validationMessage || ''}; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return dict(result) if result is not None else None

    @keyword("Generic Capture Form Values By Label")
    def generic_capture_form_values_by_label(self, form_locator=None):
        """Returns a dictionary of field label -> current value.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Form Values By Label |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {}; } const out = {}; "
            "Array.from(form.querySelectorAll('input, textarea, select')).forEach((el) => { "
            "let label = ''; if (el.labels && el.labels.length) { label = String(el.labels[0].textContent || '').trim(); } "
            "if (!label && el.closest) { const wrapper = el.closest('label'); if (wrapper) { label = String(wrapper.textContent || '').trim(); } } "
            "if (!label) { label = el.getAttribute('aria-label') || el.getAttribute('placeholder') || el.name || el.id || ''; } "
            "if (!label) { return; } "
            "if (el.type === 'checkbox' || el.type === 'radio') { out[label] = Boolean(el.checked); } "
            "else if (el.tagName === 'SELECT' && el.multiple) { out[label] = Array.from(el.selectedOptions || []).map((o) => o.value); } "
            "else { out[label] = el.value; } }); return out; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return dict(result or {})

    @keyword("Generic Capture Required Form Fields")
    def generic_capture_required_form_fields(self, form_locator=None):
        """Returns metadata for all required fields in a form.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Required Form Fields |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return []; } return Array.from(form.querySelectorAll('[required], [aria-required=true]')).map((el) => { "
            "let label = ''; if (el.labels && el.labels.length) { label = String(el.labels[0].textContent || '').trim(); } "
            "if (!label) { label = el.getAttribute('aria-label') || el.getAttribute('placeholder') || el.name || el.id || ''; } "
            "return {label: label, name: el.name || '', id: el.id || '', type: el.type || el.tagName.toLowerCase()}; }); }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Form Action")
    def generic_capture_form_action(self, form_locator=None):
        """Returns the action URL of a form (empty string when not set).

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Form Action |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return null; } return String(form.getAttribute('action') || form.action || ''); }"
        )
        return str(self.web.evaluate_javascript(locator, script, all_elements=False) or "")

    @keyword("Generic Capture Form Method")
    def generic_capture_form_method(self, form_locator=None):
        """Returns the HTTP method of a form (lower-cased, default get).

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Form Method |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return null; } return String(form.getAttribute('method') || form.method || 'get').toLowerCase(); }"
        )
        return str(self.web.evaluate_javascript(locator, script, all_elements=False) or "get")

    @keyword("Generic Capture Form Input Types")
    def generic_capture_form_input_types(self, form_locator=None):
        """Returns the field types of all inputs/selects/textareas in a form.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Form Input Types |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return []; } return Array.from(form.querySelectorAll('input, textarea, select'))"
            ".map((el) => el.tagName === 'SELECT' ? 'select' : (el.tagName === 'TEXTAREA' ? 'textarea' : String(el.type || 'text').toLowerCase())); }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [str(item) for item in (result or [])]

    @keyword("Generic Clear Form Field By Name")
    def generic_clear_form_field_by_name(self, form_locator, field_name):
        """Clears a form field matched by name or id and fires input/change events.

        Arguments:
        - ``form_locator`` (required): Optional form locator; defaults to the first form or page-level lookup.
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Clear Form Field By Name | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "let field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]'); "
            "if (!field) { field = form.querySelector('#' + CSS.escape(name)); } if (!field) { return false; } "
            "if (field.type === 'checkbox' || field.type === 'radio') { field.checked = false; } "
            "else if (field.tagName === 'SELECT') { Array.from(field.options).forEach((option) => { option.selected = false; }); } "
            "else { field.value = ''; } field.dispatchEvent(new Event('input', {bubbles: true})); "
            "field.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Form field '{field_name}' was not found in '{locator}'")
        return True


    @keyword("Generic Capture Form Summary")
    def generic_capture_form_summary(self, form_locator=None):
        """Returns a form summary with action, method, field counts and validity.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Form Summary |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {}; } const fields = Array.from(form.querySelectorAll('input, textarea, select')); "
            "const invalid = fields.filter((field) => field.willValidate && !field.checkValidity()).length; "
            "const submitButtons = form.querySelectorAll('button[type=submit], input[type=submit], button:not([type])').length; "
            "return { action: String(form.getAttribute('action') || form.action || ''), "
            "method: String(form.getAttribute('method') || form.method || 'get').toLowerCase(), "
            "field_count: fields.length, required_count: fields.filter((field) => field.required).length, "
            "invalid_count: invalid, valid: invalid === 0, submit_buttons: submitButtons, "
            "enctype: String(form.getAttribute('enctype') || form.enctype || ''), "
            "has_file_upload: Boolean(form.querySelector('input[type=file]')) }; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return dict(result or {})

    @keyword("Generic Assert Form Has Field")
    def generic_assert_form_has_field(self, field_name, form_locator=None, fail_on_error=True):
        """Asserts a form contains a field matched by name or id.

        Arguments:
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Form Has Field | email |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "return Boolean(form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name))); }"
        )
        ok = self._bool(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Form field '{field_name}' was not found in '{locator}'")
        return ok

    @keyword("Generic Capture Form Field Names")
    def generic_capture_form_field_names(self, form_locator=None):
        """Returns field names/ids and types for a form.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Form Field Names |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return []; } return Array.from(form.querySelectorAll('input, textarea, select')).map((field) => ({ "
            "name: field.getAttribute('name') || '', id: field.id || '', "
            "type: field.tagName === 'SELECT' ? 'select' : (field.tagName === 'TEXTAREA' ? 'textarea' : String(field.type || 'text').toLowerCase()), "
            "required: Boolean(field.required), disabled: Boolean(field.disabled) })); }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Form Submit Buttons")
    def generic_capture_form_submit_buttons(self, form_locator=None):
        """Returns submit buttons/inputs in a form with labels and enabled state.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Form Submit Buttons |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return []; } const selector = 'button, input[type=submit], input[type=image], input[type=button]'; "
            "return Array.from(form.querySelectorAll(selector)).filter((el) => el.tagName === 'BUTTON' ? String(el.type || 'submit').toLowerCase() === 'submit' : true)"
            ".map((el) => ({ tag: String(el.tagName || '').toLowerCase(), type: String(el.getAttribute('type') || (el.tagName === 'BUTTON' ? 'submit' : '')).toLowerCase(), "
            "name: el.getAttribute('name') || '', id: el.id || '', value: el.getAttribute('value') || '', "
            "text: String(el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim(), disabled: Boolean(el.disabled) })); }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert Form Field Enabled")
    def generic_assert_form_field_enabled(self, field_name, form_locator=None, fail_on_error=True):
        """Asserts a form field exists and is enabled/editable.

        Arguments:
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Form Field Enabled | email |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return false; } return !field.disabled && !field.readOnly && field.getAttribute('aria-disabled') !== 'true'; }"
        )
        ok = self._bool(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Form field '{field_name}' is missing or disabled in '{locator}'")
        return ok


    @keyword("Generic Capture Form Values By Name")
    def generic_capture_form_values_by_name(self, form_locator=None):
        """Returns a dictionary of form field values keyed by field name.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Form Values By Name |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {}; } const out = {}; Array.from(form.querySelectorAll('input, textarea, select')).forEach((field) => { "
            "const name = field.getAttribute('name'); if (!name) { return; } "
            "if (field.type === 'checkbox') { out[name] = Boolean(field.checked); } "
            "else if (field.type === 'radio') { if (field.checked) { out[name] = field.value; } else if (!(name in out)) { out[name] = null; } } "
            "else if (field.tagName === 'SELECT' && field.multiple) { out[name] = Array.from(field.selectedOptions).map((option) => option.value); } "
            "else { out[name] = field.value !== undefined ? String(field.value) : ''; } }); return out; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return dict(result or {})

    @keyword("Generic Assert Form Field Disabled")
    def generic_assert_form_field_disabled(self, field_name, form_locator=None, fail_on_error=True):
        """Asserts a form field exists and is disabled/read-only.

        Arguments:
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Form Field Disabled | email |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return false; } return Boolean(field.disabled) || Boolean(field.readOnly) || field.getAttribute('aria-disabled') === 'true'; }"
        )
        ok = self._bool(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Form field '{field_name}' is missing or not disabled in '{locator}'")
        return ok


    @keyword("Generic Capture Form Validation Messages")
    def generic_capture_form_validation_messages(self, form_locator=None):
        """Returns HTML5 validation error messages for invalid form fields.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Form Validation Messages |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return []; } return Array.from(form.querySelectorAll('input, textarea, select'))"
            ".filter((field) => field.willValidate && !field.checkValidity())"
            ".map((field) => ({ name: field.getAttribute('name') || '', id: field.id || '', type: String(field.type || field.tagName).toLowerCase(), "
            "message: field.validationMessage || '', value_missing: Boolean(field.validity && field.validity.valueMissing), "
            "pattern_mismatch: Boolean(field.validity && field.validity.patternMismatch), range_overflow: Boolean(field.validity && field.validity.rangeOverflow), "
            "range_underflow: Boolean(field.validity && field.validity.rangeUnderflow), type_mismatch: Boolean(field.validity && field.validity.typeMismatch), "
            "too_short: Boolean(field.validity && field.validity.tooShort), too_long: Boolean(field.validity && field.validity.tooLong) })); }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Focus Form Field By Name")
    def generic_focus_form_field_by_name(self, form_locator, field_name):
        """Focuses a form field matched by name or id.

        Arguments:
        - ``form_locator`` (required): Optional form locator; defaults to the first form or page-level lookup.
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Focus Form Field By Name | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return false; } field.focus(); if (field.scrollIntoView) { field.scrollIntoView({block: 'center'}); } return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Form field '{field_name}' was not found in '{locator}'")
        return True


    @keyword("Generic Capture Form Dirty Fields")
    def generic_capture_form_dirty_fields(self, form_locator=None):
        """Returns form fields whose current value differs from their default value.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Form Dirty Fields |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return []; } const dirty = []; Array.from(form.querySelectorAll('input, textarea, select')).forEach((field) => { "
            "const type = String(field.getAttribute('type') || '').toLowerCase(); const name = field.getAttribute('name') || field.id || ''; "
            "if (type === 'checkbox' || type === 'radio') { if (Boolean(field.checked) !== Boolean(field.defaultChecked)) { dirty.push({ name: name, id: field.id || '', type: type, current: Boolean(field.checked), default: Boolean(field.defaultChecked) }); } } "
            "else if (field.tagName === 'SELECT') { const current = Array.from(field.options).filter((option) => option.selected).map((option) => option.value); "
            "const defaults = Array.from(field.options).filter((option) => option.defaultSelected).map((option) => option.value); "
            "if (JSON.stringify(current) !== JSON.stringify(defaults)) { dirty.push({ name: name, id: field.id || '', type: 'select', current: current, default: defaults }); } } "
            "else if (String(field.value || '') !== String(field.defaultValue || '')) { dirty.push({ name: name, id: field.id || '', type: type || field.tagName.toLowerCase(), current: String(field.value || ''), default: String(field.defaultValue || '') }); } }); return dirty; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Reset Form Field By Name")
    def generic_reset_form_field_by_name(self, form_locator, field_name):
        """Resets a single form field matched by name or id to its default value.

        Arguments:
        - ``form_locator`` (required): Optional form locator; defaults to the first form or page-level lookup.
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Reset Form Field By Name | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); if (!field) { return false; } "
            "if (field.type === 'checkbox' || field.type === 'radio') { field.checked = Boolean(field.defaultChecked); } "
            "else if (field.tagName === 'SELECT') { Array.from(field.options).forEach((option) => { option.selected = Boolean(option.defaultSelected); }); } "
            "else { field.value = ''; field.defaultValue !== undefined ? field.value = field.defaultValue : null; } "
            "field.dispatchEvent(new Event('input', {bubbles: true})); field.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Form field '{field_name}' was not found in '{locator}'")
        return True


    @keyword("Generic Capture Form Field Info")
    def generic_capture_form_field_info(self, form_locator=None):
        """Returns detailed metadata for every field in a form.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Form Field Info |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return []; } const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(form.querySelectorAll('input, textarea, select')).map((field) => { "
            "let label = ''; if (field.labels && field.labels.length) { label = clean(Array.from(field.labels).map((item) => item.innerText || item.textContent || '').join(' ')); } "
            "if (!label) { label = clean(field.getAttribute('aria-label') || field.getAttribute('placeholder') || field.getAttribute('title') || ''); } "
            "const type = field.tagName === 'SELECT' ? 'select' : (field.tagName === 'TEXTAREA' ? 'textarea' : String(field.type || 'text').toLowerCase()); "
            "return { name: field.getAttribute('name') || '', id: field.id || '', type: type, label: label, "
            "value: field.type === 'checkbox' || field.type === 'radio' ? String(Boolean(field.checked)) : String(field.value !== undefined ? field.value : ''), "
            "placeholder: field.getAttribute('placeholder') || '', required: Boolean(field.required), disabled: Boolean(field.disabled), "
            "readonly: Boolean(field.readOnly), valid: field.willValidate ? Boolean(field.checkValidity()) : true, "
            "validation_message: field.validationMessage || '', options_count: field.tagName === 'SELECT' ? field.options.length : null }; }); }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Clear Form Fields By Name")
    def generic_clear_form_fields_by_name(self, form_locator, field_names):
        """Clears one or more form fields matched by name or id.

        Arguments:
        - ``form_locator`` (required): Optional form locator; defaults to the first form or page-level lookup.
        - ``field_names`` (required): List of form field names to process.

        Returns:
        Result of the cleanup action.

        Example:
        | ${result}= | Generic Clear Form Fields By Name | //form | email |
        """
        if isinstance(field_names, str):
            names = [part for part in field_names.replace(",", " ").split() if part]
        elif isinstance(field_names, (list, tuple)):
            names = [str(part).strip() for part in field_names if str(part).strip()]
        else:
            names = [str(field_names)]
        if not names:
            self._fail("No field names provided")
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return []; } const names = arg[0] || []; const cleared = []; "
            "names.forEach((name) => { const field = form.querySelector('[name=\"' + CSS.escape(String(name)) + '\"]') || form.querySelector('#' + CSS.escape(String(name))); "
            "if (!field) { return; } if (field.type === 'checkbox' || field.type === 'radio') { field.checked = false; } "
            "else if (field.tagName === 'SELECT') { Array.from(field.options).forEach((option) => { option.selected = false; }); } "
            "else { field.value = ''; } field.dispatchEvent(new Event('input', {bubbles: true})); field.dispatchEvent(new Event('change', {bubbles: true})); cleared.push(String(name)); }); return cleared; }"
        )
        cleared = list(self.web.evaluate_javascript(locator, script, arg=[names], all_elements=False) or [])
        if not cleared:
            self._fail(f"None of the fields were found in '{locator}': {names}")
        return cleared


    @keyword("Generic Submit Form By Button Text")
    def generic_submit_form_by_button_text(self, button_text, form_locator=None, exact=True):
        """Clicks the submit button matching button_text inside a form.

        Arguments:
        - ``button_text`` (required): Visible text of the button to locate.
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Submit Form By Button Text | Submit |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); const exact = Boolean(arg[1]); "
            "const buttons = Array.from(form.querySelectorAll('button, input[type=submit], input[type=button], [role=button]')); "
            "const match = buttons.find((el) => { const text = String(el.innerText || el.textContent || el.value || el.getAttribute('aria-label') || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "return exact ? text === wanted : text.includes(wanted); }); "
            "if (!match || match.disabled) { return false; } match.scrollIntoView({block: 'center'}); match.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[button_text, self._bool(exact)], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Submit button with text '{button_text}' was not found in '{locator}'")
        return True

    @keyword("Generic Assert Form Field Required")
    def generic_assert_form_field_required(self, field_name, form_locator=None, fail_on_error=True):
        """Asserts a form field exists and is marked required.

        Arguments:
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Form Field Required | email |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return false; } return Boolean(field.required) || field.getAttribute('required') !== null || field.getAttribute('aria-required') === 'true'; }"
        )
        ok = self._bool(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Form field '{field_name}' is missing or not required in '{locator}'")
        return ok


    @keyword("Generic Enable Form Field By Name")
    def generic_enable_form_field_by_name(self, form_locator, field_name):
        """Enables a form field matched by name or id.

        Arguments:
        - ``form_locator`` (required): Optional form locator; defaults to the first form or page-level lookup.
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Enable Form Field By Name | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); if (!field) { return false; } "
            "field.disabled = false; field.removeAttribute('disabled'); field.removeAttribute('aria-disabled'); field.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Form field '{field_name}' was not found in '{locator}'")
        return True

    @keyword("Generic Disable Form Field By Name")
    def generic_disable_form_field_by_name(self, form_locator, field_name):
        """Disables a form field matched by name or id.

        Arguments:
        - ``form_locator`` (required): Optional form locator; defaults to the first form or page-level lookup.
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Disable Form Field By Name | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); if (!field) { return false; } "
            "field.disabled = true; field.setAttribute('disabled', ''); field.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Form field '{field_name}' was not found in '{locator}'")
        return True


    @keyword("Generic Set Form Field Value By Name")
    def generic_set_form_field_value_by_name(self, form_locator, field_name, value):
        """Sets a form field's value directly by name/id and fires input/change events.

        Arguments:
        - ``form_locator`` (required): Optional form locator; defaults to the first form or page-level lookup.
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).
        - ``value`` (required): Value to use or validate.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Set Form Field Value By Name | //form | email | 42 |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); if (!field) { return false; } "
            "if (field.type === 'checkbox' || field.type === 'radio') { field.checked = Boolean(arg[2]); } "
            "else if (field.tagName === 'SELECT') { const wanted = String(arg[1]); const option = Array.from(field.options).find((item) => item.value === wanted || String(item.textContent || '').trim() === wanted); if (option) { option.selected = true; } } "
            "else { field.value = String(arg[1] === null || arg[1] === undefined ? '' : arg[1]); } "
            "field.dispatchEvent(new Event('input', {bubbles: true})); field.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[field_name, value, self._bool(value)], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Form field '{field_name}' was not found in '{locator}'")
        return True

    @keyword("Generic Set Checkbox In Form By Name")
    def generic_set_checkbox_in_form_by_name(self, form_locator, field_name, checked=True):
        """Sets a checkbox's checked state by field name/id within a form.

        Arguments:
        - ``form_locator`` (required): Optional form locator; defaults to the first form or page-level lookup.
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).
        - ``checked`` (default ``True``): Desired checked state (``True`` or ``False``).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Set Checkbox In Form By Name | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field || String(field.type || '').toLowerCase() !== 'checkbox') { return false; } "
            "field.checked = Boolean(arg[1]); field.dispatchEvent(new Event('input', {bubbles: true})); field.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[field_name, self._bool(checked)], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Checkbox field '{field_name}' was not found in '{locator}'")
        return True


    @keyword("Generic Capture Form Field Value By Name")
    def generic_capture_form_field_value_by_name(self, form_locator, field_name):
        """Returns the value of a form field matched by name or id.

        Arguments:
        - ``form_locator`` (required): Optional form locator; defaults to the first form or page-level lookup.
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).

        Returns:
        Current field value (string, boolean for checkboxes, or ``None`` when the field is not found).

        Example:
        | ${result}= | Generic Capture Form Field Value By Name | ${FORM_LOCATOR} | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, value: null}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, value: null}; } "
            "if (field.type === 'checkbox' || field.type === 'radio') { return {found: true, value: Boolean(field.checked)}; } "
            "if (field.tagName === 'SELECT' && field.multiple) { return {found: true, value: Array.from(field.selectedOptions).map((option) => option.value)}; } "
            "return {found: true, value: String(field.value !== undefined ? field.value : '')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            self._fail(f"Form field '{field_name}' was not found in '{locator}'")
        return result.get("value")

    @keyword("Generic Assert Form Field Empty")
    def generic_assert_form_field_empty(self, field_name, form_locator=None, fail_on_error=True):
        """Asserts a form field exists and is empty/unchecked.

        Arguments:
        - ``field_name`` (required): Checkbox or form field ``name`` attribute (fallback matching by id/label is handled by the keyword).
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and is empty or unchecked.

        Example:
        | ${result}= | Generic Assert Form Field Empty | email |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, empty: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, empty: false}; } "
            "let empty = false; if (field.type === 'checkbox' || field.type === 'radio') { empty = !field.checked; } "
            "else if (field.tagName === 'SELECT') { empty = field.selectedIndex < 0 || String(field.value || '') === ''; } "
            "else { empty = String(field.value || '').trim() === ''; } return {found: true, empty: empty}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(
            bool(result.get("empty")),
            f"Form field '{field_name}' is not empty",
            fail_on_error,
        )


    @keyword("Generic Assert Form Has Submit Button")
    def generic_assert_form_has_submit_button(self, form_locator=None, fail_on_error=True):
        """Asserts a form contains a submit button.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the form contains a submit button.

        Example:
        | ${result}= | Generic Assert Form Has Submit Button |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } return Boolean(form.querySelector('button[type=submit], input[type=submit], button:not([type])')); }"
        )
        ok = self._bool(self.web.evaluate_javascript(locator, script, all_elements=False))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Form '{locator}' has no submit button")
        return ok



    @keyword("Generic Assert Form Field Not Empty")
    def generic_assert_form_field_not_empty(self, field_name, form_locator=None, fail_on_error=True):
        """Asserts a form field exists and has a non-empty value / is checked.

        Arguments:
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and is not empty.

        Example:
        | ${result}= | Generic Assert Form Field Not Empty | email |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, empty: true}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, empty: true}; } "
            "let empty = false; if (field.type === 'checkbox' || field.type === 'radio') { empty = !field.checked; } "
            "else if (field.tagName === 'SELECT') { empty = field.selectedIndex < 0 || String(field.value || '') === ''; } "
            "else { empty = String(field.value || '').trim() === ''; } return {found: true, empty: empty}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(not bool(result.get("empty")), f"Form field '{field_name}' is empty", fail_on_error)

    @keyword("Generic Capture Form Field Max Length")
    def generic_capture_form_field_max_length(self, form_locator, field_name):
        """Returns the maxlength attribute of a form field as an integer, or None when absent.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        Integer maxlength value, or ``None`` when no maxlength attribute is set.

        Example:
        | ${result}= | Generic Capture Form Field Max Length | //form | username |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return null; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return null; } const raw = field.getAttribute('maxlength'); "
            "if (raw === null || raw === '') { return null; } const parsed = parseInt(raw, 10); return Number.isNaN(parsed) ? null : parsed; }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return None if result is None else int(result)



    @keyword("Generic Capture Form Field Min Length")
    def generic_capture_form_field_min_length(self, form_locator, field_name):
        """Returns the minlength attribute of a form field as an integer, or None when absent.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        Integer minlength value, or ``None`` when no minlength attribute is set.

        Example:
        | ${result}= | Generic Capture Form Field Min Length | //form | username |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return null; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return null; } const raw = field.getAttribute('minlength'); "
            "if (raw === null || raw === '') { return null; } const parsed = parseInt(raw, 10); return Number.isNaN(parsed) ? null : parsed; }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return None if result is None else int(result)

    @keyword("Generic Assert Form Field Readonly")
    def generic_assert_form_field_readonly(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and is read-only.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and is read-only.

        Example:
        | ${result}= | Generic Assert Form Field Readonly | //form | employee_id |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return false; } return Boolean(field.readOnly || field.hasAttribute('readonly') || field.getAttribute('aria-readonly') === 'true'); }"
        )
        ok = self._bool(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False))
        return self._finish_assert(ok, f"Form field '{field_name}' in '{locator}' is missing or not readonly", fail_on_error)



    @keyword("Generic Assert Form Field Has Value")
    def generic_assert_form_field_has_value(self, field_name, expected_value, form_locator=None, fail_on_error=True):
        """Asserts a form field exists and has the expected value.

        Arguments:
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_value`` (required): Expected field value (boolean text for checkboxes/radios).
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field value matches the expected value.

        Example:
        | ${result}= | Generic Assert Form Field Has Value | email | user@example.com |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, value: null}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, value: null}; } "
            "if (field.type === 'checkbox' || field.type === 'radio') { return {found: true, value: Boolean(field.checked)}; } "
            "if (field.tagName === 'SELECT' && field.multiple) { return {found: true, value: Array.from(field.selectedOptions).map((option) => option.value)}; } "
            "return {found: true, value: String(field.value !== undefined ? field.value : '')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = result.get("value")
        if isinstance(actual, str):
            ok = actual == str(expected_value)
        else:
            ok = str(actual) == str(expected_value)
        return self._finish_assert(ok, f"Form field '{field_name}' value was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Capture Form Field Autocomplete")
    def generic_capture_form_field_autocomplete(self, form_locator, field_name):
        """Returns the autocomplete attribute of a form field, or an empty string when absent.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        String ``autocomplete`` attribute value, or an empty string when not set or field not found.

        Example:
        | ${result}= | Generic Capture Form Field Autocomplete | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return ''; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return ''; } return String(field.getAttribute('autocomplete') || ''); }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return str(result or "")



    @keyword("Generic Capture Form Field Pattern")
    def generic_capture_form_field_pattern(self, form_locator, field_name):
        """Returns the pattern attribute of a form field, or an empty string when absent.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        String ``pattern`` attribute value, or an empty string when not set or field not found.

        Example:
        | ${result}= | Generic Capture Form Field Pattern | //form | phone |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return ''; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return ''; } return String(field.getAttribute('pattern') || ''); }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return str(result or "")

    @keyword("Generic Assert Form Field Not Readonly")
    def generic_assert_form_field_not_readonly(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and is editable (not read-only).

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and is not read-only.

        Example:
        | ${result}= | Generic Assert Form Field Not Readonly | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return false; } return !(field.readOnly || field.hasAttribute('readonly') || field.getAttribute('aria-readonly') === 'true'); }"
        )
        ok = self._bool(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False))
        return self._finish_assert(ok, f"Form field '{field_name}' in '{locator}' is missing or readonly", fail_on_error)



    @keyword("Generic Capture Form Field Step")
    def generic_capture_form_field_step(self, form_locator, field_name):
        """Returns the step attribute of a form field, or an empty string when absent.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        String ``step`` attribute value (for example ``1`` or ``0.01``), or empty string.

        Example:
        | ${result}= | Generic Capture Form Field Step | //form | quantity |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return ''; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return ''; } return String(field.getAttribute('step') || ''); }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return str(result or "")

    @keyword("Generic Assert Form Field Optional")
    def generic_assert_form_field_optional(self, field_name, form_locator=None, fail_on_error=True):
        """Asserts a form field exists and is not required.

        Arguments:
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and is optional.

        Example:
        | ${result}= | Generic Assert Form Field Optional | nickname |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, required: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, required: false}; } "
            "return {found: true, required: Boolean(field.required || field.hasAttribute('required') || field.getAttribute('aria-required') === 'true')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(not bool(result.get("required")), f"Form field '{field_name}' is required but expected optional", fail_on_error)



    @keyword("Generic Capture Form Field Input Mode")
    def generic_capture_form_field_input_mode(self, form_locator, field_name):
        """Returns the inputmode attribute/property of a form field, or an empty string.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        String input mode value (for example ``numeric``, ``email`` or ``tel``), or empty string.

        Example:
        | ${result}= | Generic Capture Form Field Input Mode | //form | phone |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return ''; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return ''; } return String(field.getAttribute('inputmode') || field.inputMode || ''); }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return str(result or "")

    @keyword("Generic Assert Form Field Has Pattern")
    def generic_assert_form_field_has_pattern(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and defines a non-empty pattern attribute.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and has a non-empty pattern.

        Example:
        | ${result}= | Generic Assert Form Field Has Pattern | //form | phone |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, has_pattern: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, has_pattern: false}; } "
            "return {found: true, has_pattern: Boolean(String(field.getAttribute('pattern') || '').trim())}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(bool(result.get("has_pattern")), f"Form field '{field_name}' has no pattern attribute", fail_on_error)



    @keyword("Generic Capture Form Field Placeholder")
    def generic_capture_form_field_placeholder(self, form_locator, field_name):
        """Returns the placeholder attribute of a form field, or an empty string.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        Placeholder string, or empty string when absent.

        Example:
        | ${result}= | Generic Capture Form Field Placeholder | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return ''; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return ''; } return String(field.getAttribute('placeholder') || ''); }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return str(result or "")

    @keyword("Generic Assert Form Field Has Placeholder")
    def generic_assert_form_field_has_placeholder(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and defines a non-empty placeholder.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and has a non-empty placeholder.

        Example:
        | ${result}= | Generic Assert Form Field Has Placeholder | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, has_placeholder: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, has_placeholder: false}; } "
            "return {found: true, has_placeholder: Boolean(String(field.getAttribute('placeholder') || '').trim())}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(bool(result.get("has_placeholder")), f"Form field '{field_name}' has no placeholder", fail_on_error)



    @keyword("Generic Capture Form Field Size")
    def generic_capture_form_field_size(self, form_locator, field_name):
        """Returns the integer size attribute of a form field, or 0 when unset.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        Integer size value, or 0 when the field has no valid size attribute.

        Example:
        | ${result}= | Generic Capture Form Field Size | //form | search |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return 0; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return 0; } const raw = field.getAttribute('size'); const num = parseInt(raw || '0', 10); "
            "return Number.isFinite(num) ? num : 0; }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        try:
            return int(result or 0)
        except (TypeError, ValueError):
            return 0

    @keyword("Generic Assert Form Field Has Autocomplete")
    def generic_assert_form_field_has_autocomplete(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and defines a non-empty autocomplete attribute.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and has a non-empty autocomplete attribute.

        Example:
        | ${result}= | Generic Assert Form Field Has Autocomplete | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, has_autocomplete: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, has_autocomplete: false}; } "
            "return {found: true, has_autocomplete: Boolean(String(field.getAttribute('autocomplete') || '').trim())}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(bool(result.get("has_autocomplete")), f"Form field '{field_name}' has no autocomplete attribute", fail_on_error)



    @keyword("Generic Capture Form Field Type")
    def generic_capture_form_field_type(self, form_locator, field_name):
        """Returns the HTML type of a form field, or an empty string when unavailable.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        Lowercase field type string such as ``text``, ``email``, ``number`` or ``checkbox``.

        Example:
        | ${result}= | Generic Capture Form Field Type | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return ''; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return ''; } return String(field.type || field.getAttribute('type') || ''); }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return str(result or "")

    @keyword("Generic Assert Form Field Has Min Length")
    def generic_assert_form_field_has_min_length(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and defines a non-empty minlength attribute.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and has a non-empty minlength attribute.

        Example:
        | ${result}= | Generic Assert Form Field Has Min Length | //form | password |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, has_min_length: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, has_min_length: false}; } "
            "return {found: true, has_min_length: Boolean(String(field.getAttribute('minlength') || '').trim())}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(bool(result.get("has_min_length")), f"Form field '{field_name}' has no minlength attribute", fail_on_error)



    @keyword("Generic Assert Form Field Has Max Length")
    def generic_assert_form_field_has_max_length(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and defines a non-empty maxlength attribute.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and has a non-empty maxlength attribute.

        Example:
        | ${result}= | Generic Assert Form Field Has Max Length | //form | bio |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, has_max_length: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, has_max_length: false}; } "
            "return {found: true, has_max_length: Boolean(String(field.getAttribute('maxlength') || '').trim())}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(bool(result.get("has_max_length")), f"Form field '{field_name}' has no maxlength attribute", fail_on_error)

    @keyword("Generic Assert Form Field Has Size")
    def generic_assert_form_field_has_size(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and defines a positive size attribute.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and has a positive size attribute.

        Example:
        | ${result}= | Generic Assert Form Field Has Size | //form | search |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, has_size: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, has_size: false}; } const num = parseInt(String(field.getAttribute('size') || '0'), 10); "
            "return {found: true, has_size: Number.isFinite(num) && num > 0}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(bool(result.get("has_size")), f"Form field '{field_name}' has no positive size attribute", fail_on_error)



    @keyword("Generic Assert Form Field Has Type")
    def generic_assert_form_field_has_type(self, form_locator, field_name, expected_type, fail_on_error=True):
        """Asserts a form field exists and its HTML type equals the expected type.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_type`` (required): Expected field type such as ``email`` or ``checkbox``.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and its type matches.

        Example:
        | ${result}= | Generic Assert Form Field Has Type | //form | email | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, type: ''}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, type: ''}; } "
            "return {found: true, type: String(field.type || field.getAttribute('type') || '')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        actual = str(result.get("type", "")).lower()
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        ok = actual == str(expected_type).strip().lower()
        return self._finish_assert(ok, f"Form field '{field_name}' type was '{actual}', expected '{expected_type}'", fail_on_error)

    @keyword("Generic Assert Form Field Has Step")
    def generic_assert_form_field_has_step(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and defines a non-empty step attribute.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and has a non-empty step attribute.

        Example:
        | ${result}= | Generic Assert Form Field Has Step | //form | quantity |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, has_step: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, has_step: false}; } "
            "return {found: true, has_step: Boolean(String(field.getAttribute('step') || '').trim())}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(bool(result.get("has_step")), f"Form field '{field_name}' has no step attribute", fail_on_error)



    @keyword("Generic Capture Form Field Validation Message")
    def generic_capture_form_field_validation_message(self, form_locator, field_name):
        """Returns the browser validation message for a form field, or an empty string.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        Validation message string, or an empty string when the field is valid or missing.

        Example:
        | ${result}= | Generic Capture Form Field Validation Message | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return ''; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return ''; } return String(field.validationMessage || ''); }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return str(result or "")

    @keyword("Generic Assert Form Field Is Valid")
    def generic_assert_form_field_is_valid(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and passes browser constraint validation.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and is valid.

        Example:
        | ${result}= | Generic Assert Form Field Is Valid | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, valid: false, message: 'form not found'}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, valid: false, message: 'field not found'}; } "
            "return {found: true, valid: Boolean(field.checkValidity()), message: String(field.validationMessage || '')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        ok = bool(result.get("valid"))
        return self._finish_assert(ok, f"Form field '{field_name}' is invalid: {result.get('message', '')}", fail_on_error)

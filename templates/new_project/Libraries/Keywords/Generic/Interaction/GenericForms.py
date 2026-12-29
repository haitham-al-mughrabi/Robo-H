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

    @keyword("Generic Capture Invalid Form Field Names")
    def generic_capture_invalid_form_field_names(self, form_locator=None):
        """Returns names or ids of invalid form fields in DOM order.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        List of invalid field names (falling back to field id when name is absent).

        Example:
        | ${result}= | Generic Capture Invalid Form Field Names |
        """
        fields = self.generic_capture_invalid_form_fields(form_locator)
        names = []
        for item in fields:
            name = item.get("name") or item.get("id") or ""
            if str(name).strip():
                names.append(str(name))
        return names

    @keyword("Generic Assert Form Field Validation Message Contains")
    def generic_assert_form_field_validation_message_contains(self, form_locator, field_name, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts a form field's browser validation message contains expected text.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_text`` (required): Substring expected in the validation message.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the validation message contains the expected text.

        Example:
        | ${result}= | Generic Assert Form Field Validation Message Contains | //form | email | valid email |
        """
        actual = self.generic_capture_form_field_validation_message(form_locator, field_name)
        expected = str(expected_text)
        ok = expected.lower() in str(actual).lower() if self._bool(ignore_case) else expected in str(actual)
        return self._finish_assert(
            ok,
            f"Validation message for '{field_name}' was '{actual}', expected to contain '{expected_text}'",
            fail_on_error,
        )

    @keyword("Generic Assert Form Field Validation Message Not Empty")
    def generic_assert_form_field_validation_message_not_empty(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field reports a non-empty browser validation message.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field has a non-empty validation message.

        Example:
        | ${result}= | Generic Assert Form Field Validation Message Not Empty | //form | email |
        """
        actual = self.generic_capture_form_field_validation_message(form_locator, field_name)
        return self._finish_assert(
            bool(str(actual).strip()),
            f"Form field '{field_name}' has no validation message",
            fail_on_error,
        )

    @keyword("Generic Capture Form Field Validity State")
    def generic_capture_form_field_validity_state(self, form_locator, field_name):
        """Returns the HTML5 Constraint Validation validity state of a form field.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        Dictionary with keys: ``valid``, ``value_missing``, ``type_mismatch``, ``pattern_mismatch``, ``too_short``, ``too_long``, ``range_underflow``, ``range_overflow``, ``step_mismatch``, ``bad_input``, ``custom_error``, ``message``.

        Example:
        | ${result}= | Generic Capture Form Field Validity State | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {'found': False}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {'found': False}; } const v = field.validity || {}; "
            "return {'found': True, 'valid': Boolean(field.checkValidity()), 'value_missing': Boolean(v.valueMissing), "
            "'type_mismatch': Boolean(v.typeMismatch), 'pattern_mismatch': Boolean(v.patternMismatch), "
            "'too_short': Boolean(v.tooShort), 'too_long': Boolean(v.tooLong), 'range_underflow': Boolean(v.rangeUnderflow), "
            "'range_overflow': Boolean(v.rangeOverflow), 'step_mismatch': Boolean(v.stepMismatch), "
            "'bad_input': Boolean(v.badInput), 'custom_error': Boolean(v.customError), 'message': String(field.validationMessage || '')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            self._fail(f"Form field '{field_name}' was not found in '{locator}'")
        result.pop("found", None)
        return result

    @keyword("Generic Capture Form Field Error Count")
    def generic_capture_form_field_error_count(self, form_locator=None):
        """Returns the number of form fields currently failing HTML5 validation.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        Integer count of invalid fields in the form.

        Example:
        | ${result}= | Generic Capture Form Field Error Count |
        """
        return len(self.generic_capture_form_validation_messages(form_locator))

    @keyword("Generic Assert Form Field Is Invalid")
    def generic_assert_form_field_is_invalid(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and fails browser constraint validation.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and is invalid.

        Example:
        | ${result}= | Generic Assert Form Field Is Invalid | //form | email |
        """
        state = self.generic_capture_form_field_validity_state(form_locator, field_name)
        valid = bool(state.get("valid"))
        return self._finish_assert(
            not valid,
            f"Form field '{field_name}' was expected to be invalid but passed validation",
            fail_on_error,
        )

    @keyword("Generic Capture Form Field Min Value")
    def generic_capture_form_field_min_value(self, form_locator, field_name):
        """Returns the min attribute of a form field as a string, or None when absent.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        String ``min`` attribute value, or ``None`` when unset or the field is missing.

        Example:
        | ${result}= | Generic Capture Form Field Min Value | //form | quantity |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return null; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return null; } const raw = field.getAttribute('min'); "
            "return raw === null || raw === '' ? null : String(raw); }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return None if result is None else str(result)

    @keyword("Generic Capture Form Field Max Value")
    def generic_capture_form_field_max_value(self, form_locator, field_name):
        """Returns the max attribute of a form field as a string, or None when absent.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        String ``max`` attribute value, or ``None`` when unset or the field is missing.

        Example:
        | ${result}= | Generic Capture Form Field Max Value | //form | quantity |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return null; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return null; } const raw = field.getAttribute('max'); "
            "return raw === null || raw === '' ? null : String(raw); }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return None if result is None else str(result)

    @keyword("Generic Assert Form Field Has Min Value")
    def generic_assert_form_field_has_min_value(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and defines a non-empty min attribute.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and has a non-empty min attribute.

        Example:
        | ${result}= | Generic Assert Form Field Has Min Value | //form | quantity |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, has_value: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, has_value: false}; } "
            "return {found: true, has_value: Boolean(String(field.getAttribute('min') || '').trim())}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(bool(result.get("has_value")), f"Form field '{field_name}' has no min attribute", fail_on_error)

    @keyword("Generic Assert Form Field Has Max Value")
    def generic_assert_form_field_has_max_value(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and defines a non-empty max attribute.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and has a non-empty max attribute.

        Example:
        | ${result}= | Generic Assert Form Field Has Max Value | //form | quantity |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, has_value: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, has_value: false}; } "
            "return {found: true, has_value: Boolean(String(field.getAttribute('max') || '').trim())}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(bool(result.get("has_value")), f"Form field '{field_name}' has no max attribute", fail_on_error)

    @keyword("Generic Capture Form Field Multiple")
    def generic_capture_form_field_multiple(self, form_locator, field_name):
        """Returns whether a form field allows multiple values (multiple attribute).

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        Boolean ``True`` when the field exists and has the multiple attribute enabled.

        Example:
        | ${result}= | Generic Capture Form Field Multiple | //form | files |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return false; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return false; } return Boolean(field.multiple || field.hasAttribute('multiple')); }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return bool(result)

    @keyword("Generic Assert Form Field Multiple")
    def generic_assert_form_field_multiple(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and allows multiple values.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and has the multiple attribute enabled.

        Example:
        | ${result}= | Generic Assert Form Field Multiple | //form | files |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, multiple: false}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, multiple: false}; } "
            "return {found: true, multiple: Boolean(field.multiple || field.hasAttribute('multiple'))}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        return self._finish_assert(bool(result.get("multiple")), f"Form field '{field_name}' does not allow multiple values", fail_on_error)

    @keyword("Generic Capture Form Field Tab Index")
    def generic_capture_form_field_tab_index(self, form_locator, field_name):
        """Returns the tabindex of a form field as an integer, or None when the field is missing.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        Integer tabindex value (0 when no tabindex attribute is set), or ``None`` when the field is not found.

        Example:
        | ${result}= | Generic Capture Form Field Tab Index | //form | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return null; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return null; } const raw = field.getAttribute('tabindex'); "
            "if (raw === null) { return 0; } const parsed = parseInt(raw, 10); return Number.isNaN(parsed) ? 0 : parsed; }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False)
        return None if result is None else int(result)

    @keyword("Generic Assert Form Field Tab Index Equals")
    def generic_assert_form_field_tab_index_equals(self, form_locator, field_name, expected_tab_index, fail_on_error=True):
        """Asserts a form field exists and its tabindex equals the expected integer.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_tab_index`` (required): Expected integer tabindex value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field tabindex matches the expected value.

        Example:
        | ${result}= | Generic Assert Form Field Tab Index Equals | //form | email | 0 |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, tabindex: 0}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, tabindex: 0}; } const raw = field.getAttribute('tabindex'); "
            "let value = 0; if (raw !== null) { const parsed = parseInt(raw, 10); value = Number.isNaN(parsed) ? 0 : parsed; } "
            "return {found: true, tabindex: value}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = int(result.get("tabindex", 0))
        return self._finish_assert(actual == int(expected_tab_index), f"Form field '{field_name}' tabindex was {actual}, expected {expected_tab_index}", fail_on_error)

    @keyword("Generic Assert Form Field Autocomplete Equals")
    def generic_assert_form_field_autocomplete_equals(self, form_locator, field_name, expected_value, fail_on_error=True):
        """Asserts a form field exists and its autocomplete attribute equals the expected value.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_value`` (required): Expected autocomplete attribute value (for example ``email`` or ``off``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field autocomplete value matches.

        Example:
        | ${result}= | Generic Assert Form Field Autocomplete Equals | //form | email | email |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, value: ''}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, value: ''}; } "
            "return {found: true, value: String(field.getAttribute('autocomplete') || '')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = str(result.get("value", ""))
        ok = actual.strip().lower() == str(expected_value).strip().lower()
        return self._finish_assert(ok, f"Form field '{field_name}' autocomplete was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Form Field Size Equals")
    def generic_assert_form_field_size_equals(self, form_locator, field_name, expected_size, fail_on_error=True):
        """Asserts a form field exists and its size attribute equals the expected integer.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_size`` (required): Expected integer size attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field size matches the expected value.

        Example:
        | ${result}= | Generic Assert Form Field Size Equals | //form | search | 30 |
        """
        actual = int(self.generic_capture_form_field_size(form_locator, field_name))
        return self._finish_assert(actual == int(expected_size), f"Form field '{field_name}' size was {actual}, expected {expected_size}", fail_on_error)

    @keyword("Generic Assert Form Field Min Length Equals")
    def generic_assert_form_field_min_length_equals(self, form_locator, field_name, expected_length, fail_on_error=True):
        """Asserts a form field exists and its minlength attribute equals the expected integer.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_length`` (required): Expected integer minlength value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field minlength matches the expected value.

        Example:
        | ${result}= | Generic Assert Form Field Min Length Equals | //form | password | 8 |
        """
        actual = self.generic_capture_form_field_min_length(form_locator, field_name)
        ok = actual is not None and int(actual) == int(expected_length)
        return self._finish_assert(ok, f"Form field '{field_name}' minlength was {actual}, expected {expected_length}", fail_on_error)

    @keyword("Generic Assert Form Field Max Length Equals")
    def generic_assert_form_field_max_length_equals(self, form_locator, field_name, expected_length, fail_on_error=True):
        """Asserts a form field exists and its maxlength attribute equals the expected integer.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_length`` (required): Expected integer maxlength value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field maxlength matches the expected value.

        Example:
        | ${result}= | Generic Assert Form Field Max Length Equals | //form | username | 20 |
        """
        actual = self.generic_capture_form_field_max_length(form_locator, field_name)
        ok = actual is not None and int(actual) == int(expected_length)
        return self._finish_assert(ok, f"Form field '{field_name}' maxlength was {actual}, expected {expected_length}", fail_on_error)

    @keyword("Generic Assert Form Field Step Equals")
    def generic_assert_form_field_step_equals(self, form_locator, field_name, expected_step, fail_on_error=True):
        """Asserts a form field exists and its step attribute equals the expected value.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_step`` (required): Expected step attribute value (for example ``1`` or ``0.01``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field step matches the expected value.

        Example:
        | ${result}= | Generic Assert Form Field Step Equals | //form | quantity | 1 |
        """
        actual = self.generic_capture_form_field_step(form_locator, field_name)
        ok = str(actual).strip() == str(expected_step).strip()
        return self._finish_assert(ok, f"Form field '{field_name}' step was '{actual}', expected '{expected_step}'", fail_on_error)

    @keyword("Generic Assert Form Field Min Value Equals")
    def generic_assert_form_field_min_value_equals(self, form_locator, field_name, expected_value, fail_on_error=True):
        """Asserts a form field exists and its min attribute equals the expected value.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_value`` (required): Expected min attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field min value matches.

        Example:
        | ${result}= | Generic Assert Form Field Min Value Equals | //form | quantity | 1 |
        """
        actual = self.generic_capture_form_field_min_value(form_locator, field_name)
        ok = actual is not None and str(actual).strip() == str(expected_value).strip()
        return self._finish_assert(ok, f"Form field '{field_name}' min value was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Form Field Max Value Equals")
    def generic_assert_form_field_max_value_equals(self, form_locator, field_name, expected_value, fail_on_error=True):
        """Asserts a form field exists and its max attribute equals the expected value.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_value`` (required): Expected max attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field max value matches.

        Example:
        | ${result}= | Generic Assert Form Field Max Value Equals | //form | quantity | 100 |
        """
        actual = self.generic_capture_form_field_max_value(form_locator, field_name)
        ok = actual is not None and str(actual).strip() == str(expected_value).strip()
        return self._finish_assert(ok, f"Form field '{field_name}' max value was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Form Field Min Value Not Equals")
    def generic_assert_form_field_min_value_not_equals(self, form_locator, field_name, unexpected_value, fail_on_error=True):
        """Asserts a form field exists and its min attribute differs from the unexpected value.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``unexpected_value`` (required): Min attribute value that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field min value differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Form Field Min Value Not Equals | //form | quantity | 0 |
        """
        actual = self.generic_capture_form_field_min_value(form_locator, field_name)
        ok = actual is not None and str(actual).strip() != str(unexpected_value).strip()
        return self._finish_assert(ok, f"Form field '{field_name}' min value was '{actual}', expected something other than '{unexpected_value}'", fail_on_error)

    @keyword("Generic Assert Form Field Max Value Not Equals")
    def generic_assert_form_field_max_value_not_equals(self, form_locator, field_name, unexpected_value, fail_on_error=True):
        """Asserts a form field exists and its max attribute differs from the unexpected value.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``unexpected_value`` (required): Max attribute value that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field max value differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Form Field Max Value Not Equals | //form | quantity | 10 |
        """
        actual = self.generic_capture_form_field_max_value(form_locator, field_name)
        ok = actual is not None and str(actual).strip() != str(unexpected_value).strip()
        return self._finish_assert(ok, f"Form field '{field_name}' max value was '{actual}', expected something other than '{unexpected_value}'", fail_on_error)

    @keyword("Generic Assert Form Field Size Not Equals")
    def generic_assert_form_field_size_not_equals(self, form_locator, field_name, unexpected_size, fail_on_error=True):
        """Asserts a form field size attribute differs from the unexpected size.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``unexpected_size`` (required): Size attribute value that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field size differs from the unexpected size.

        Example:
        | ${result}= | Generic Assert Form Field Size Not Equals | //form | search | 20 |
        """
        actual = int(self.generic_capture_form_field_size(form_locator, field_name) or 0)
        ok = actual != int(unexpected_size)
        return self._finish_assert(ok, f"Form field '{field_name}' size was {actual}, expected something other than {unexpected_size}", fail_on_error)

    @keyword("Generic Assert Form Field Min Length Not Equals")
    def generic_assert_form_field_min_length_not_equals(self, form_locator, field_name, unexpected_length, fail_on_error=True):
        """Asserts a form field minlength attribute differs from the unexpected length.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``unexpected_length`` (required): Minlength value that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field minlength differs from the unexpected length.

        Example:
        | ${result}= | Generic Assert Form Field Min Length Not Equals | //form | username | 10 |
        """
        actual = self.generic_capture_form_field_min_length(form_locator, field_name)
        ok = actual is not None and int(actual) != int(unexpected_length)
        return self._finish_assert(ok, f"Form field '{field_name}' minlength was '{actual}', expected something other than {unexpected_length}", fail_on_error)

    @keyword("Generic Assert Form Field Pattern Not Empty")
    def generic_assert_form_field_pattern_not_empty(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field exists and its pattern attribute is non-empty.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field pattern attribute is non-empty.

        Example:
        | ${result}= | Generic Assert Form Field Pattern Not Empty | //form | phone |
        """
        actual = self.generic_capture_form_field_pattern(form_locator, field_name)
        ok = actual is not None and str(actual).strip() != ""
        return self._finish_assert(ok, f"Form field '{field_name}' pattern was missing or empty", fail_on_error)

    @keyword("Generic Assert Form Field Placeholder Not Equals")
    def generic_assert_form_field_placeholder_not_equals(self, form_locator, field_name, unexpected_placeholder, fail_on_error=True):
        """Asserts a form field placeholder attribute differs from the unexpected text.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``unexpected_placeholder`` (required): Placeholder text that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field placeholder differs from the unexpected text.

        Example:
        | ${result}= | Generic Assert Form Field Placeholder Not Equals | //form | email | old@example.com |
        """
        actual = self.generic_capture_form_field_placeholder(form_locator, field_name)
        ok = actual is not None and str(actual).strip() != str(unexpected_placeholder).strip()
        return self._finish_assert(ok, f"Form field '{field_name}' placeholder was '{actual}', expected something other than '{unexpected_placeholder}'", fail_on_error)

    @keyword("Generic Assert Form Field Size At Least")
    def generic_assert_form_field_size_at_least(self, form_locator, field_name, minimum_size, fail_on_error=True):
        """Asserts a form field size attribute is at least the minimum.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``minimum_size`` (required): Minimum required size attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field size is at least the minimum.

        Example:
        | ${result}= | Generic Assert Form Field Size At Least | //form | search | 10 |
        """
        actual = int(self.generic_capture_form_field_size(form_locator, field_name) or 0)
        ok = actual >= int(minimum_size)
        return self._finish_assert(ok, f"Form field '{field_name}' size was {actual}, expected at least {minimum_size}", fail_on_error)

    @keyword("Generic Assert Form Field Size At Most")
    def generic_assert_form_field_size_at_most(self, form_locator, field_name, maximum_size, fail_on_error=True):
        """Asserts a form field size attribute is at most the maximum.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``maximum_size`` (required): Maximum allowed size attribute value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field size is at most the maximum.

        Example:
        | ${result}= | Generic Assert Form Field Size At Most | //form | search | 50 |
        """
        actual = int(self.generic_capture_form_field_size(form_locator, field_name) or 0)
        ok = actual <= int(maximum_size)
        return self._finish_assert(ok, f"Form field '{field_name}' size was {actual}, expected at most {maximum_size}", fail_on_error)

    @keyword("Generic Assert Form Field Min Length At Least")
    def generic_assert_form_field_min_length_at_least(self, form_locator, field_name, minimum_length, fail_on_error=True):
        """Asserts a form field minlength attribute is at least the minimum.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``minimum_length`` (required): Minimum required minlength value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field minlength is at least the minimum.

        Example:
        | ${result}= | Generic Assert Form Field Min Length At Least | //form | username | 6 |
        """
        actual = self.generic_capture_form_field_min_length(form_locator, field_name)
        ok = actual is not None and int(actual) >= int(minimum_length)
        return self._finish_assert(ok, f"Form field '{field_name}' minlength was '{actual}', expected at least {minimum_length}", fail_on_error)

    @keyword("Generic Assert Form Field Max Length Not Equals")
    def generic_assert_form_field_max_length_not_equals(self, form_locator, field_name, unexpected_length, fail_on_error=True):
        """Asserts a form field maxlength attribute differs from the unexpected length.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``unexpected_length`` (required): Maxlength value that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field maxlength differs from the unexpected length.

        Example:
        | ${result}= | Generic Assert Form Field Max Length Not Equals | //form | username | 50 |
        """
        actual = self.generic_capture_form_field_max_length(form_locator, field_name)
        ok = actual is not None and int(actual) != int(unexpected_length)
        return self._finish_assert(ok, f"Form field '{field_name}' maxlength was '{actual}', expected something other than {unexpected_length}", fail_on_error)

    @keyword("Generic Assert Form Field Max Length At Least")
    def generic_assert_form_field_max_length_at_least(self, form_locator, field_name, minimum_length, fail_on_error=True):
        """Asserts a form field maxlength attribute is at least the minimum.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``minimum_length`` (required): Minimum required maxlength value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field maxlength is at least the minimum.

        Example:
        | ${result}= | Generic Assert Form Field Max Length At Least | //form | bio | 100 |
        """
        actual = self.generic_capture_form_field_max_length(form_locator, field_name)
        ok = actual is not None and int(actual) >= int(minimum_length)
        return self._finish_assert(ok, f"Form field '{field_name}' maxlength was '{actual}', expected at least {minimum_length}", fail_on_error)

    @keyword("Generic Assert Form Field Min Length At Most")
    def generic_assert_form_field_min_length_at_most(self, form_locator, field_name, maximum_length, fail_on_error=True):
        """Asserts a form field minlength attribute is at most the maximum.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``maximum_length`` (required): Maximum allowed minlength value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field minlength is at most the maximum.

        Example:
        | ${result}= | Generic Assert Form Field Min Length At Most | //form | username | 10 |
        """
        actual = self.generic_capture_form_field_min_length(form_locator, field_name)
        ok = actual is not None and int(actual) <= int(maximum_length)
        return self._finish_assert(ok, f"Form field '{field_name}' minlength was '{actual}', expected at most {maximum_length}", fail_on_error)

    @keyword("Generic Assert Form Field Max Length At Most")
    def generic_assert_form_field_max_length_at_most(self, form_locator, field_name, maximum_length, fail_on_error=True):
        """Asserts a form field maxlength attribute is at most the maximum.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``maximum_length`` (required): Maximum allowed maxlength value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field maxlength is at most the maximum.

        Example:
        | ${result}= | Generic Assert Form Field Max Length At Most | //form | bio | 200 |
        """
        actual = self.generic_capture_form_field_max_length(form_locator, field_name)
        ok = actual is not None and int(actual) <= int(maximum_length)
        return self._finish_assert(ok, f"Form field '{field_name}' maxlength was '{actual}', expected at most {maximum_length}", fail_on_error)

    @keyword("Generic Assert Form Field Step Not Equals")
    def generic_assert_form_field_step_not_equals(self, form_locator, field_name, unexpected_step, fail_on_error=True):
        """Asserts a form field step attribute differs from the unexpected value.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``unexpected_step`` (required): Step value that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field step differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Form Field Step Not Equals | //form | quantity | 0.5 |
        """
        actual = self.generic_capture_form_field_step(form_locator, field_name)
        ok = actual is not None and str(actual).strip() != str(unexpected_step).strip()
        return self._finish_assert(ok, f"Form field '{field_name}' step was '{actual}', expected something other than '{unexpected_step}'", fail_on_error)

    @keyword("Generic Assert Form Field Placeholder Empty")
    def generic_assert_form_field_placeholder_empty(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field placeholder attribute is empty or absent.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field placeholder is empty.

        Example:
        | ${result}= | Generic Assert Form Field Placeholder Empty | //form | email |
        """
        actual = self.generic_capture_form_field_placeholder(form_locator, field_name)
        ok = str(actual or "").strip() == ""
        return self._finish_assert(ok, f"Form field '{field_name}' placeholder was '{actual}', expected empty", fail_on_error)

    @keyword("Generic Assert Form Field Input Mode Equals")
    def generic_assert_form_field_input_mode_equals(self, form_locator, field_name, expected_input_mode, fail_on_error=True):
        """Asserts a form field inputmode attribute equals the expected mode.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_input_mode`` (required): Expected input mode value (for example ``numeric`` or ``email``).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field input mode matches.

        Example:
        | ${result}= | Generic Assert Form Field Input Mode Equals | //form | phone | numeric |
        """
        actual = str(self.generic_capture_form_field_input_mode(form_locator, field_name) or "").strip()
        expected = str(expected_input_mode).strip()
        ok = actual.lower() == expected.lower()
        return self._finish_assert(ok, f"Form field '{field_name}' inputmode was '{actual}', expected '{expected_input_mode}'", fail_on_error)

    @keyword("Generic Assert Form Field Placeholder Not Empty")
    def generic_assert_form_field_placeholder_not_empty(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field placeholder attribute is non-empty.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field placeholder is non-empty.

        Example:
        | ${result}= | Generic Assert Form Field Placeholder Not Empty | //form | email |
        """
        actual = self.generic_capture_form_field_placeholder(form_locator, field_name)
        ok = str(actual or "").strip() != ""
        return self._finish_assert(ok, f"Form field '{field_name}' placeholder was empty", fail_on_error)

    @keyword("Generic Assert Form Field Input Mode Not Equals")
    def generic_assert_form_field_input_mode_not_equals(self, form_locator, field_name, unexpected_input_mode, fail_on_error=True):
        """Asserts a form field inputmode attribute differs from the unexpected mode.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``unexpected_input_mode`` (required): Input mode value that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field input mode differs from the unexpected mode.

        Example:
        | ${result}= | Generic Assert Form Field Input Mode Not Equals | //form | phone | email |
        """
        actual = str(self.generic_capture_form_field_input_mode(form_locator, field_name) or "").strip()
        unexpected = str(unexpected_input_mode).strip()
        ok = actual.lower() != unexpected.lower()
        return self._finish_assert(ok, f"Form field '{field_name}' inputmode was '{actual}', expected something other than '{unexpected_input_mode}'", fail_on_error)

    @keyword("Generic Assert Form Field Placeholder Equals")
    def generic_assert_form_field_placeholder_equals(self, form_locator, field_name, expected_placeholder, ignore_case=False, fail_on_error=True):
        """Asserts a form field placeholder attribute equals the expected text.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_placeholder`` (required): Expected placeholder text.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field placeholder matches the expected text.

        Example:
        | ${result}= | Generic Assert Form Field Placeholder Equals | //form | email | Enter email |
        """
        actual = str(self.generic_capture_form_field_placeholder(form_locator, field_name) or "")
        expected = str(expected_placeholder)
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        return self._finish_assert(ok, f"Form field '{field_name}' placeholder was '{actual}', expected '{expected_placeholder}'", fail_on_error)

    @keyword("Generic Assert Form Field Input Mode Empty")
    def generic_assert_form_field_input_mode_empty(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field inputmode attribute is empty or absent.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field input mode is empty.

        Example:
        | ${result}= | Generic Assert Form Field Input Mode Empty | //form | email |
        """
        actual = str(self.generic_capture_form_field_input_mode(form_locator, field_name) or "").strip()
        ok = actual == ""
        return self._finish_assert(ok, f"Form field '{field_name}' inputmode was '{actual}', expected empty", fail_on_error)

    @keyword("Generic Assert Form Field Pattern Equals")
    def generic_assert_form_field_pattern_equals(self, form_locator, field_name, expected_pattern, fail_on_error=True):
        """Asserts a form field pattern attribute equals the expected regular expression text.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_pattern`` (required): Expected pattern attribute text.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field pattern equals the expected pattern.

        Example:
        | ${result}= | Generic Assert Form Field Pattern Equals | //form | phone | ^[0-9]+$ |
        """
        actual = str(self.generic_capture_form_field_pattern(form_locator, field_name) or "")
        expected = str(expected_pattern)
        ok = actual == expected
        return self._finish_assert(ok, f"Form field '{field_name}' pattern was '{actual}', expected '{expected_pattern}'", fail_on_error)

    @keyword("Generic Assert Form Field Autocomplete Not Equals")
    def generic_assert_form_field_autocomplete_not_equals(self, form_locator, field_name, unexpected_autocomplete, fail_on_error=True):
        """Asserts a form field autocomplete attribute differs from the unexpected value.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``unexpected_autocomplete`` (required): Autocomplete value that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field autocomplete differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Form Field Autocomplete Not Equals | //form | email | off |
        """
        actual = str(self.generic_capture_form_field_autocomplete(form_locator, field_name) or "").strip()
        unexpected = str(unexpected_autocomplete).strip()
        ok = actual.lower() != unexpected.lower()
        return self._finish_assert(ok, f"Form field '{field_name}' autocomplete was '{actual}', expected something other than '{unexpected_autocomplete}'", fail_on_error)

    @keyword("Generic Assert Form Field Pattern Empty")
    def generic_assert_form_field_pattern_empty(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field pattern attribute is empty or absent.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field pattern is empty.

        Example:
        | ${result}= | Generic Assert Form Field Pattern Empty | //form | notes |
        """
        actual = str(self.generic_capture_form_field_pattern(form_locator, field_name) or "").strip()
        ok = actual == ""
        return self._finish_assert(ok, f"Form field '{field_name}' pattern was '{actual}', expected empty", fail_on_error)

    @keyword("Generic Assert Form Field Input Mode Not Empty")
    def generic_assert_form_field_input_mode_not_empty(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field inputmode attribute is non-empty.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field input mode is non-empty.

        Example:
        | ${result}= | Generic Assert Form Field Input Mode Not Empty | //form | phone |
        """
        actual = str(self.generic_capture_form_field_input_mode(form_locator, field_name) or "").strip()
        ok = actual != ""
        return self._finish_assert(ok, f"Form field '{field_name}' inputmode was empty", fail_on_error)

    @keyword("Generic Assert Form Field Autocomplete Not Empty")
    def generic_assert_form_field_autocomplete_not_empty(self, form_locator, field_name, fail_on_error=True):
        """Asserts a form field autocomplete attribute is non-empty.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field autocomplete value is non-empty.

        Example:
        | ${result}= | Generic Assert Form Field Autocomplete Not Empty | //form | email |
        """
        actual = str(self.generic_capture_form_field_autocomplete(form_locator, field_name) or "").strip()
        ok = actual != ""
        return self._finish_assert(ok, f"Form field '{field_name}' autocomplete was empty", fail_on_error)

    @keyword("Generic Assert Form Field Pattern Not Matches Regex")
    def generic_assert_form_field_pattern_not_matches_regex(self, form_locator, field_name, pattern, fail_on_error=True):
        """Asserts a form field pattern attribute does not match a regular expression.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``pattern`` (required): Regular expression pattern that must not match the field pattern text.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field pattern does not match the regular expression.

        Example:
        | ${result}= | Generic Assert Form Field Pattern Not Matches Regex | //form | phone | ^\\d+$ |
        """
        import re
        actual = str(self.generic_capture_form_field_pattern(form_locator, field_name) or "")
        ok = re.search(str(pattern), actual) is None
        return self._finish_assert(ok, f"Form field '{field_name}' pattern '{actual}' unexpectedly matched '{pattern}'", fail_on_error)

    @keyword("Generic Assert Form Field Autocomplete Not Matches Regex")
    def generic_assert_form_field_autocomplete_not_matches_regex(self, form_locator, field_name, pattern, fail_on_error=True):
        """Asserts a form field autocomplete attribute does not match a regular expression.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``pattern`` (required): Regular expression pattern that must not match the autocomplete value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field autocomplete does not match the pattern.

        Example:
        | ${result}= | Generic Assert Form Field Autocomplete Not Matches Regex | //form | email | ^off$ |
        """
        import re
        actual = str(self.generic_capture_form_field_autocomplete(form_locator, field_name) or "")
        ok = re.search(str(pattern), actual) is None
        return self._finish_assert(ok, f"Form field '{field_name}' autocomplete '{actual}' unexpectedly matched '{pattern}'", fail_on_error)

    @keyword("Generic Assert Form Field Placeholder Not Matches Regex")
    def generic_assert_form_field_placeholder_not_matches_regex(self, form_locator, field_name, pattern, fail_on_error=True):
        """Asserts a form field placeholder attribute does not match a regular expression.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``pattern`` (required): Regular expression pattern that must not match the placeholder text.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field placeholder does not match the pattern.

        Example:
        | ${result}= | Generic Assert Form Field Placeholder Not Matches Regex | //form | email | ^Phone |
        """
        import re
        actual = str(self.generic_capture_form_field_placeholder(form_locator, field_name) or "")
        ok = re.search(str(pattern), actual) is None
        return self._finish_assert(ok, f"Form field '{field_name}' placeholder '{actual}' unexpectedly matched '{pattern}'", fail_on_error)

    @keyword("Generic Assert Form Field Placeholder Matches Regex")
    def generic_assert_form_field_placeholder_matches_regex(self, form_locator, field_name, pattern, fail_on_error=True):
        """Asserts a form field placeholder attribute matches a regular expression.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``pattern`` (required): Regular expression pattern expected to match the placeholder text.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field placeholder matches the pattern.

        Example:
        | ${result}= | Generic Assert Form Field Placeholder Matches Regex | //form | email | ^Enter |
        """
        import re
        actual = str(self.generic_capture_form_field_placeholder(form_locator, field_name) or "")
        ok = re.search(str(pattern), actual) is not None
        return self._finish_assert(ok, f"Form field '{field_name}' placeholder '{actual}' did not match '{pattern}'", fail_on_error)

    @keyword("Generic Assert Form Field Autocomplete Matches Regex")
    def generic_assert_form_field_autocomplete_matches_regex(self, form_locator, field_name, pattern, fail_on_error=True):
        """Asserts a form field autocomplete attribute matches a regular expression.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``pattern`` (required): Regular expression pattern expected to match the autocomplete value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field autocomplete matches the pattern.

        Example:
        | ${result}= | Generic Assert Form Field Autocomplete Matches Regex | //form | email | ^email$ |
        """
        import re
        actual = str(self.generic_capture_form_field_autocomplete(form_locator, field_name) or "")
        ok = re.search(str(pattern), actual) is not None
        return self._finish_assert(ok, f"Form field '{field_name}' autocomplete '{actual}' did not match '{pattern}'", fail_on_error)

    @keyword("Generic Assert Form Field Pattern Matches Regex")
    def generic_assert_form_field_pattern_matches_regex(self, form_locator, field_name, pattern, fail_on_error=True):
        """Asserts a form field pattern attribute matches a regular expression.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``pattern`` (required): Regular expression pattern expected to match the field pattern text.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field pattern matches the regular expression.

        Example:
        | ${result}= | Generic Assert Form Field Pattern Matches Regex | //form | phone | ^\\d+$ |
        """
        import re
        actual = str(self.generic_capture_form_field_pattern(form_locator, field_name) or "")
        ok = re.search(str(pattern), actual) is not None
        return self._finish_assert(ok, f"Form field '{field_name}' pattern '{actual}' did not match '{pattern}'", fail_on_error)

    @keyword("Generic Assert Form Field Type Equals")
    def generic_assert_form_field_type_equals(self, form_locator, field_name, expected_type, ignore_case=False, fail_on_error=True):
        """Asserts a form field's HTML type equals the expected type.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_type`` (required): Expected HTML field type (for example ``email``, ``number`` or ``checkbox``).
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field type matches.

        Example:
        | ${result}= | Generic Assert Form Field Type Equals | //form | email | email |
        """
        actual = str(self.generic_capture_form_field_type(form_locator, field_name) or "")
        expected = str(expected_type)
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        return self._finish_assert(ok, f"Form field '{field_name}' type was '{actual}', expected '{expected_type}'", fail_on_error)

    @keyword("Generic Assert Form Field Value Matches Regex")
    def generic_assert_form_field_value_matches_regex(self, form_locator, field_name, pattern, ignore_case=False, fail_on_error=True):
        """Asserts a form field value matches a regular expression.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``pattern`` (required): Regular expression pattern expected to match the field value.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and its value matches the pattern.

        Example:
        | ${result}= | Generic Assert Form Field Value Matches Regex | //form | email | @example\\.com$ |
        """
        import re
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, value: null}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, value: null}; } "
            "if (field.type === 'checkbox' || field.type === 'radio') { return {found: true, value: String(Boolean(field.checked))}; } "
            "if (field.tagName === 'SELECT' && field.multiple) { return {found: true, value: Array.from(field.selectedOptions).map((option) => option.value).join(',')}; } "
            "return {found: true, value: String(field.value !== undefined ? field.value : '')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = str(result.get("value"))
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is not None
        return self._finish_assert(ok, f"Form field '{field_name}' value '{actual}' did not match '{pattern}'", fail_on_error)

    @keyword("Generic Assert Form Field Value Not Matches Regex")
    def generic_assert_form_field_value_not_matches_regex(self, form_locator, field_name, pattern, ignore_case=False, fail_on_error=True):
        """Asserts a form field value does not match a regular expression.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``pattern`` (required): Regular expression pattern that must not match the field value.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and its value does not match the pattern.

        Example:
        | ${result}= | Generic Assert Form Field Value Not Matches Regex | //form | email | ^invalid |
        """
        import re
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, value: null}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, value: null}; } "
            "if (field.type === 'checkbox' || field.type === 'radio') { return {found: true, value: String(Boolean(field.checked))}; } "
            "if (field.tagName === 'SELECT' && field.multiple) { return {found: true, value: Array.from(field.selectedOptions).map((option) => option.value).join(',')}; } "
            "return {found: true, value: String(field.value !== undefined ? field.value : '')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = str(result.get("value"))
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is None
        return self._finish_assert(ok, f"Form field '{field_name}' value '{actual}' unexpectedly matched '{pattern}'", fail_on_error)

    @keyword("Generic Assert Form Field Value Length At Least")
    def generic_assert_form_field_value_length_at_least(self, form_locator, field_name, minimum_length, fail_on_error=True):
        """Asserts a form field's trimmed value length is at least the minimum.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``minimum_length`` (required): Minimum required trimmed value length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and its trimmed value length is at least the minimum.

        Example:
        | ${result}= | Generic Assert Form Field Value Length At Least | //form | email | 5 |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, value: null}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, value: null}; } "
            "if (field.type === 'checkbox' || field.type === 'radio') { return {found: true, value: String(Boolean(field.checked))}; } "
            "if (field.tagName === 'SELECT' && field.multiple) { return {found: true, value: Array.from(field.selectedOptions).map((option) => option.value).join(',')}; } "
            "return {found: true, value: String(field.value !== undefined ? field.value : '')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = str(result.get("value") or "").strip()
        ok = len(actual) >= int(minimum_length)
        return self._finish_assert(ok, f"Form field '{field_name}' value length was {len(actual)}, expected at least {minimum_length}", fail_on_error)

    @keyword("Generic Assert Form Field Value Length At Most")
    def generic_assert_form_field_value_length_at_most(self, form_locator, field_name, maximum_length, fail_on_error=True):
        """Asserts a form field's trimmed value length is at most the maximum.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``maximum_length`` (required): Maximum allowed trimmed value length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and its trimmed value length is at most the maximum.

        Example:
        | ${result}= | Generic Assert Form Field Value Length At Most | //form | email | 50 |
        """
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, value: null}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, value: null}; } "
            "if (field.type === 'checkbox' || field.type === 'radio') { return {found: true, value: String(Boolean(field.checked))}; } "
            "if (field.tagName === 'SELECT' && field.multiple) { return {found: true, value: Array.from(field.selectedOptions).map((option) => option.value).join(',')}; } "
            "return {found: true, value: String(field.value !== undefined ? field.value : '')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = str(result.get("value") or "").strip()
        ok = len(actual) <= int(maximum_length)
        return self._finish_assert(ok, f"Form field '{field_name}' value length was {len(actual)}, expected at most {maximum_length}", fail_on_error)

    def _get_form_field_value_result(self, form_locator, field_name):
        locator = self._strip_locator(form_locator)
        script = (
            self._RESOLVE_FORM
            + "if (!form) { return {found: false, value: null}; } const name = String(arg[0]); "
            "const field = form.querySelector('[name=\"' + CSS.escape(name) + '\"]') || form.querySelector('#' + CSS.escape(name)); "
            "if (!field) { return {found: false, value: null}; } "
            "if (field.type === 'checkbox' || field.type === 'radio') { return {found: true, value: String(Boolean(field.checked))}; } "
            "if (field.tagName === 'SELECT' && field.multiple) { return {found: true, value: Array.from(field.selectedOptions).map((option) => option.value).join(',')}; } "
            "return {found: true, value: String(field.value !== undefined ? field.value : '')}; }"
        )
        result = dict(self.web.evaluate_javascript(locator, script, arg=[field_name], all_elements=False) or {})
        return locator, result

    @keyword("Generic Capture Form Field Value Trimmed")
    def generic_capture_form_field_value_trimmed(self, form_locator, field_name):
        """Returns a form field's trimmed value, or an empty string when missing.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.

        Returns:
        Trimmed field value string, or an empty string when the field is missing.

        Example:
        | ${result}= | Generic Capture Form Field Value Trimmed | //form | email |
        """
        _, result = self._get_form_field_value_result(form_locator, field_name)
        if not result.get("found"):
            return ""
        return str(result.get("value") or "").strip()

    @keyword("Generic Assert Form Field Value Trimmed Equals")
    def generic_assert_form_field_value_trimmed_equals(self, form_locator, field_name, expected_value, ignore_case=False, fail_on_error=True):
        """Asserts a form field's trimmed value equals the expected value.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_value`` (required): Expected trimmed value.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and its trimmed value matches.

        Example:
        | ${result}= | Generic Assert Form Field Value Trimmed Equals | //form | email | user@example.com |
        """
        locator, result = self._get_form_field_value_result(form_locator, field_name)
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = str(result.get("value") or "").strip()
        expected = str(expected_value).strip()
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        return self._finish_assert(ok, f"Form field '{field_name}' trimmed value was '{actual}', expected '{expected_value}'", fail_on_error)

    @keyword("Generic Assert Form Field Value Starts With")
    def generic_assert_form_field_value_starts_with(self, form_locator, field_name, expected_prefix, ignore_case=False, fail_on_error=True):
        """Asserts a form field's trimmed value starts with the expected prefix.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_prefix`` (required): Prefix expected at the start of the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and its trimmed value starts with the prefix.

        Example:
        | ${result}= | Generic Assert Form Field Value Starts With | //form | code | INV- |
        """
        locator, result = self._get_form_field_value_result(form_locator, field_name)
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = str(result.get("value") or "").strip()
        prefix = str(expected_prefix)
        ok = actual.lower().startswith(prefix.lower()) if self._bool(ignore_case) else actual.startswith(prefix)
        return self._finish_assert(ok, f"Form field '{field_name}' value was '{actual}', expected to start with '{expected_prefix}'", fail_on_error)

    @keyword("Generic Assert Form Field Value Ends With")
    def generic_assert_form_field_value_ends_with(self, form_locator, field_name, expected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts a form field's trimmed value ends with the expected suffix.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_suffix`` (required): Suffix expected at the end of the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and its trimmed value ends with the suffix.

        Example:
        | ${result}= | Generic Assert Form Field Value Ends With | //form | email | @example.com |
        """
        locator, result = self._get_form_field_value_result(form_locator, field_name)
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = str(result.get("value") or "").strip()
        suffix = str(expected_suffix)
        ok = actual.lower().endswith(suffix.lower()) if self._bool(ignore_case) else actual.endswith(suffix)
        return self._finish_assert(ok, f"Form field '{field_name}' value was '{actual}', expected to end with '{expected_suffix}'", fail_on_error)

    @keyword("Generic Assert Form Field Value Contains")
    def generic_assert_form_field_value_contains(self, form_locator, field_name, expected_substring, ignore_case=False, fail_on_error=True):
        """Asserts a form field's trimmed value contains the expected substring.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``expected_substring`` (required): Substring expected in the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and its trimmed value contains the substring.

        Example:
        | ${result}= | Generic Assert Form Field Value Contains | //form | email | @example.com |
        """
        locator, result = self._get_form_field_value_result(form_locator, field_name)
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = str(result.get("value") or "").strip()
        expected = str(expected_substring)
        ok = expected.lower() in actual.lower() if self._bool(ignore_case) else expected in actual
        return self._finish_assert(ok, f"Form field '{field_name}' value was '{actual}', expected to contain '{expected_substring}'", fail_on_error)

    @keyword("Generic Assert Form Field Value Not Contains")
    def generic_assert_form_field_value_not_contains(self, form_locator, field_name, unexpected_substring, ignore_case=False, fail_on_error=True):
        """Asserts a form field's trimmed value does not contain the unexpected substring.

        Arguments:
        - ``form_locator`` (required): Form locator or ``html`` for the first form.
        - ``field_name`` (required): Form field ``name`` or id attribute.
        - ``unexpected_substring`` (required): Substring that must not appear in the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the field exists and its trimmed value does not contain the substring.

        Example:
        | ${result}= | Generic Assert Form Field Value Not Contains | //form | email | invalid |
        """
        locator, result = self._get_form_field_value_result(form_locator, field_name)
        if not result.get("found"):
            return self._finish_assert(False, f"Form field '{field_name}' was not found in '{locator}'", fail_on_error)
        actual = str(result.get("value") or "").strip()
        unexpected = str(unexpected_substring)
        ok = unexpected.lower() not in actual.lower() if self._bool(ignore_case) else unexpected not in actual
        return self._finish_assert(ok, f"Form field '{field_name}' value was '{actual}', expected not to contain '{unexpected_substring}'", fail_on_error)

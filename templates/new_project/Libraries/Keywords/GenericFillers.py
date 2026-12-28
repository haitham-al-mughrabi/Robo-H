from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericFillers(GenericSupport):
    """Generic input filling/clearing keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    @keyword("Generic Fill Input Field Element")
    def generic_fill_input_field_element(
        self,
        element_locator,
        text_to_fill,
        scroll_to_element=True,
        wait_for_element_state=True,
        secret_txt=False,
        take_screen_shot=False,
    ):
        self._fill_impl(
            element_locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Unfilled Input Field Element")
    def generic_unfilled_input_field_element(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        self._unfilled_impl(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Fill Input Field Using Javascript")
    def fill_input_field_using_javascript(
        self,
        element_locator,
        text_to_fill,
        scroll_to_element=True,
        wait_for_element_state=True,
        trigger_action=False,
        action=None,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ elements.value = arg[0]; "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); "
            "elements.dispatchEvent(new Event('change', {bubbles: true})); }",
            arg=[str(text_to_fill)],
            all_elements=False,
        )
        if self._bool(trigger_action):
            self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ elements.dispatchEvent(new Event(arg[0])); }",
                arg=[action],
                all_elements=False,
            )

    @keyword("Generic Fill Secret Input Field Element")
    def generic_fill_secret_input_field_element(
        self,
        element_locator,
        text_to_fill,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        self._fill_impl(
            element_locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=True,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Append Text To Input Field")
    def generic_append_text_to_input_field(
        self,
        element_locator,
        text_to_append,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        self.web.fill_text(locator, text_to_append, clear=False)

    @keyword("Generic Fill Input Field By Label")
    def generic_fill_input_field_by_label(
        self,
        label_text,
        text_to_fill,
        exact_match=True,
        scroll_to_element=True,
        take_screen_shot=False,
    ):
        script = (
            "(elements,arg)=>{ const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim(); "
            "const value = arg[1]; const exact = arg[2]; "
            "const norm = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "const labels = Array.from(document.querySelectorAll('label')); "
            "let label = labels.find((item) => exact ? norm(item.textContent) === wanted : norm(item.textContent).includes(wanted)); "
            "if (!label) { return false; } "
            "let control = null; "
            "if (label.htmlFor) { control = document.getElementById(label.htmlFor); } "
            "if (!control) { control = label.querySelector('input, textarea, select'); } "
            "if (!control) { let sibling = label.nextElementSibling; while (sibling && !control) { "
            "if (sibling.matches && sibling.matches('input, textarea, select')) { control = sibling; } "
            "else if (sibling.querySelector) { control = sibling.querySelector('input, textarea, select'); } "
            "sibling = sibling.nextElementSibling; } } "
            "if (!control) { return false; } "
            "if (arg[3]) { control.scrollIntoView({block: 'center'}); } "
            "control.focus(); control.value = value; "
            "control.dispatchEvent(new Event('input', {bubbles: true})); "
            "control.dispatchEvent(new Event('change', {bubbles: true})); "
            "return true; }"
        )
        result = self.web.evaluate_javascript(
            "body",
            script,
            arg=[label_text, str(text_to_fill), self._bool(exact_match), self._bool(scroll_to_element)],
            all_elements=False,
        )
        if not self._bool(result):
            self._fail(f"Input field with label '{label_text}' was not found")
        if self._bool(take_screen_shot):
            self.web.take_screenshot()

    @keyword("Generic Press Key")
    def generic_press_key(self, key, element_locator=None):
        locator = self._strip_locator(element_locator) if element_locator is not None else None
        self.web.press_keys(locator, str(key))

    @keyword("Generic Press Key Sequence")
    def generic_press_key_sequence(self, element_locator, *keys):
        locator = self._strip_locator(element_locator) if element_locator is not None else None
        if not keys:
            raise AssertionError("At least one key is required")
        self.web.press_keys(locator, *[str(key) for key in keys])

    @keyword("Generic Fill Input Field By Placeholder")
    def generic_fill_input_field_by_placeholder(
        self,
        placeholder,
        text_to_fill,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        secret_txt=False,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@placeholder={self._xpath_literal(placeholder)}]"
        self._fill_impl(
            locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Fill Input Field By Test Id")
    def generic_fill_input_field_by_test_id(
        self,
        test_id,
        text_to_fill,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        secret_txt=False,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@data-testid={self._xpath_literal(test_id)}]"
        self._fill_impl(
            locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Clear Input Field By Label")
    def generic_clear_input_field_by_label(
        self,
        label_text,
        exact_match=True,
        scroll_to_element=True,
        take_screen_shot=False,
    ):
        self.generic_fill_input_field_by_label(
            label_text=label_text,
            text_to_fill="",
            exact_match=exact_match,
            scroll_to_element=scroll_to_element,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Type Text With Delay")
    def generic_type_text_with_delay(
        self,
        element_locator,
        text_to_fill,
        delay="0.2s",
        scroll_to_element=True,
        wait_for_element_state=True,
        secret_txt=False,
        take_screen_shot=False,
    ):
        self._fill_impl(
            element_locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
            delay=delay,
        )

    @keyword("Generic Fill Content Editable")
    def generic_fill_content_editable(
        self,
        element_locator,
        text_to_fill,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        ok = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } "
            "elements.focus(); elements.innerText = String(arg[0] ?? ''); "
            "elements.dispatchEvent(new InputEvent('input', {bubbles: true, inputType: 'insertText', data: String(arg[0] ?? '')})); "
            "elements.dispatchEvent(new Event('change', {bubbles: true})); return true; }",
            arg=[str(text_to_fill)],
            all_elements=False,
        )
        if not ok:
            self._fail(f"Content editable element '{locator}' was not found")

    @keyword("Generic Clear Content Editable")
    def generic_clear_content_editable(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
    ):
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } "
            "elements.focus(); elements.innerHTML = ''; "
            "elements.dispatchEvent(new InputEvent('input', {bubbles: true, inputType: 'deleteContentBackward'})); "
            "elements.dispatchEvent(new Event('change', {bubbles: true})); return true; }",
            all_elements=False,
        )

    @keyword("Generic Fill Input Field By Name")
    def generic_fill_input_field_by_name(
        self,
        name,
        text_to_fill,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        secret_txt=False,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@name={self._xpath_literal(name)}]"
        self._fill_impl(
            locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Fill Input Field By Id")
    def generic_fill_input_field_by_id(
        self,
        element_id,
        text_to_fill,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        secret_txt=False,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@id={self._xpath_literal(element_id)}]"
        self._fill_impl(
            locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Fill Input Field By Aria Label")
    def generic_fill_input_field_by_aria_label(
        self,
        label,
        text_to_fill,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        secret_txt=False,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@aria-label={self._xpath_literal(label)}]"
        self._fill_impl(
            locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Fill Input Field By Title")
    def generic_fill_input_field_by_title(
        self,
        title,
        text_to_fill,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        secret_txt=False,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@title={self._xpath_literal(title)}]"
        self._fill_impl(
            locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Fill Input Field If Visible")
    def generic_fill_input_field_if_visible(
        self,
        element_locator,
        text_to_fill,
        scroll_to_element=True,
        secret_txt=False,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        if not self._element_visible_js(locator):
            return False
        self._fill_impl(
            locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=False,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
        )
        return True

    @keyword("Generic Set Range Input")
    def generic_set_range_input(
        self,
        element_locator,
        value,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        ok = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } "
            "elements.value = String(arg[0]); "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); "
            "elements.dispatchEvent(new Event('change', {bubbles: true})); return true; }",
            arg=[value],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Range input '{locator}' was not found")
        return True

    @keyword("Generic Append Text By Label")
    def generic_append_text_by_label(
        self,
        label_text,
        text_to_append,
        exact_match=True,
        scroll_to_element=True,
    ):
        script = (
            "(elements,arg)=>{ const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim(); "
            "const append = String(arg[1] ?? ''); const exact = arg[2]; "
            "const norm = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "const labels = Array.from(document.querySelectorAll('label')); "
            "let label = labels.find((item) => exact ? norm(item.textContent) === wanted : norm(item.textContent).includes(wanted)); "
            "if (!label) { return false; } let control = null; "
            "if (label.htmlFor) { control = document.getElementById(label.htmlFor); } "
            "if (!control) { control = label.querySelector('input, textarea'); } "
            "if (!control) { let sibling = label.nextElementSibling; while (sibling && !control) { "
            "if (sibling.matches && sibling.matches('input, textarea')) { control = sibling; } "
            "else if (sibling.querySelector) { control = sibling.querySelector('input, textarea'); } "
            "sibling = sibling.nextElementSibling; } } if (!control) { return false; } "
            "if (arg[3]) { control.scrollIntoView({block: 'center'}); } control.focus(); "
            "control.value = String(control.value || '') + append; "
            "control.dispatchEvent(new Event('input', {bubbles: true})); "
            "control.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body",
            script,
            arg=[label_text, str(text_to_append), self._bool(exact_match), self._bool(scroll_to_element)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Input field with label '{label_text}' was not found")
        return True

    @keyword("Generic Fill Input Field By Attribute")
    def generic_fill_input_field_by_attribute(
        self,
        attribute_name,
        attribute_value,
        text_to_fill,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        secret_txt=False,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@{attribute_name}={self._xpath_literal(attribute_value)}]"
        self._fill_impl(
            locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Fill OTP Inputs")
    def generic_fill_otp_inputs(self, otp_code, container_locator=None, input_selector=None):
        """
        Fills a multi-box OTP input group, dispatching input/change events per box.
        """
        code = "".join(ch for ch in str(otp_code) if ch.isalnum())
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; const code = String(arg[0] || ''); "
            "const selector = arg[1]; "
            "let inputs = selector ? Array.from(root.querySelectorAll(selector)) : "
            "Array.from(root.querySelectorAll(\"input[maxlength='1'], input[autocomplete='one-time-code'], input[data-otp]\")); "
            "if (!inputs.length && root.querySelectorAll) { inputs = Array.from(root.querySelectorAll(\"input[inputmode='numeric'], input[type='tel'], input[type='number']\")); } "
            "if (!inputs.length) { inputs = Array.from(root.querySelectorAll('input')); } "
            "if (!inputs.length) { return 0; } "
            "inputs.forEach((input, index) => { const value = code[index] || ''; input.focus(); input.value = value; "
            "input.dispatchEvent(new Event('input', {bubbles: true})); "
            "input.dispatchEvent(new Event('change', {bubbles: true})); }); return inputs.length; }"
        )
        count = int(self.web.evaluate_javascript(
            locator, script, arg=[code, input_selector], all_elements=False
        ) or 0)
        if count <= 0:
            self._fail("No OTP input fields were found")
        return count

    @keyword("Generic Capture OTP Value")
    def generic_capture_otp_value(self, container_locator=None, input_selector=None):
        """Reads and concatenates the current values of OTP input boxes."""
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; const selector = arg[0]; "
            "let inputs = selector ? Array.from(root.querySelectorAll(selector)) : "
            "Array.from(root.querySelectorAll(\"input[maxlength='1'], input[autocomplete='one-time-code'], input[data-otp]\")); "
            "if (!inputs.length && root.querySelectorAll) { inputs = Array.from(root.querySelectorAll(\"input[inputmode='numeric'], input[type='tel'], input[type='number']\")); } "
            "return inputs.map((input) => String(input.value || '')).join(''); }"
        )
        value = self.web.evaluate_javascript(
            locator, script, arg=[input_selector], all_elements=False
        )
        return str(value or "")

    @keyword("Generic Fill Input Field And Press Enter")
    def generic_fill_input_field_and_press_enter(
        self,
        element_locator,
        text_to_fill,
        scroll_to_element=True,
        wait_for_element_state=True,
        secret_txt=False,
        take_screen_shot=False,
    ):
        """Fills an input field and presses Enter in the same element."""
        self._fill_impl(
            element_locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
        )
        locator = self._strip_locator(element_locator)
        self.web.press_keys(locator, "Enter")

import re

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
        """Fills input field element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``text_to_fill`` (required): Text to fill value.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``secret_txt`` (default ``False``): Optional secret txt value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Input Field Element | //div | Hello |
        """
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
        """Performs the unfilled input field element keyword.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Unfilled Input Field Element | //div |
        """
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
        """Fills input field using javascript.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``text_to_fill`` (required): Text to fill value.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``trigger_action`` (default ``False``): Optional trigger action value; the default or a generated value is used when omitted.
        - ``action`` (default ``None``): Optional action value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Fill Input Field Using Javascript | //div | Hello |
        """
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
        """Fills secret input field element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``text_to_fill`` (required): Text to fill value.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Secret Input Field Element | //div | Hello |
        """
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
        """Appends text to input field.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``text_to_append`` (required): Text to append value.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Append Text To Input Field | //div |  extra |
        """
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
        """Fills input field by label.

        Arguments:
        - ``label_text`` (required): Visible label text.
        - ``text_to_fill`` (required): Text to fill value.
        - ``exact_match`` (default ``True``): Boolean flag controlling exact match.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Input Field By Label | Email | Hello |
        """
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
        """Presses key.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Key | session_key |
        """
        locator = self._strip_locator(element_locator) if element_locator is not None else None
        self.web.press_keys(locator, str(key))

    @keyword("Generic Press Key Sequence")
    def generic_press_key_sequence(self, element_locator, *keys):
        """Presses key sequence.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Key Sequence | //div |
        """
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
        """Fills input field by placeholder.

        Arguments:
        - ``placeholder`` (required): Placeholder text used to locate the input.
        - ``text_to_fill`` (required): Text to fill value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``secret_txt`` (default ``False``): Optional secret txt value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Input Field By Placeholder | Search | Hello |
        """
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
        """Fills input field by test ID.

        Arguments:
        - ``test_id`` (required): ``data-testid`` attribute value.
        - ``text_to_fill`` (required): Text to fill value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``secret_txt`` (default ``False``): Optional secret txt value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Input Field By Test Id | submit | Hello |
        """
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
        """Clears input field by label.

        Arguments:
        - ``label_text`` (required): Visible label text.
        - ``exact_match`` (default ``True``): Boolean flag controlling exact match.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Clear Input Field By Label | Email |
        """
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
        """Types text with delay.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``text_to_fill`` (required): Text to fill value.
        - ``delay`` (default ``'0.2s'``): Optional delay value; the default or a generated value is used when omitted.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``secret_txt`` (default ``False``): Optional secret txt value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Type Text With Delay | //div | Hello |
        """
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
        """Fills content editable.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``text_to_fill`` (required): Text to fill value.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Content Editable | //div | Hello |
        """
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
        """Clears content editable.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Clear Content Editable | //div |
        """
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
        """Fills input field by name.

        Arguments:
        - ``name`` (required): Optional display name override.
        - ``text_to_fill`` (required): Text to fill value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``secret_txt`` (default ``False``): Optional secret txt value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Input Field By Name | Sample | Hello |
        """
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
        """Fills input field by ID.

        Arguments:
        - ``element_id`` (required): HTML ``id`` attribute of the element.
        - ``text_to_fill`` (required): Text to fill value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``secret_txt`` (default ``False``): Optional secret txt value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Input Field By Id | login-button | Hello |
        """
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
        """Fills input field by ARIA label.

        Arguments:
        - ``label`` (required): Visible label text used to locate the field.
        - ``text_to_fill`` (required): Text to fill value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``secret_txt`` (default ``False``): Optional secret txt value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Input Field By Aria Label | Email | Hello |
        """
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
        """Fills input field by title.

        Arguments:
        - ``title`` (required): Optional title shown for the attachment.
        - ``text_to_fill`` (required): Text to fill value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``secret_txt`` (default ``False``): Optional secret txt value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Input Field By Title | Sample | Hello |
        """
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
        """Fills input field if visible.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``text_to_fill`` (required): Text to fill value.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``secret_txt`` (default ``False``): Optional secret txt value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Fill Input Field If Visible | //div | Hello |
        """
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
        """Sets range input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``value`` (required): Value to use or validate.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Set Range Input | //div | 42 |
        """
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
        """Appends text by label.

        Arguments:
        - ``label_text`` (required): Visible label text.
        - ``text_to_append`` (required): Text to append value.
        - ``exact_match`` (default ``True``): Boolean flag controlling exact match.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Append Text By Label | Email |  extra |
        """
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
        """Fills input field by attribute.

        Arguments:
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``attribute_value`` (required): Expected or supplied HTML attribute value.
        - ``text_to_fill`` (required): Text to fill value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``secret_txt`` (default ``False``): Optional secret txt value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Input Field By Attribute | data-testid | active | Hello |
        """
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
        """Fills a multi-box OTP input group, dispatching input/change events per box.

        Arguments:
        - ``otp_code`` (required): One-time password code value.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``input_selector`` (default ``None``): Selector for the input.

        Returns:
        None or boolean success flag after filling the fields.

        Example:
        | ${result}= | Generic Fill OTP Inputs | 123456 |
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
        """Reads and concatenates the current values of OTP input boxes.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``input_selector`` (default ``None``): Selector for the input.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture OTP Value |
        """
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
        """Fills an input field and presses Enter in the same element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``text_to_fill`` (required): Text to fill value.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``secret_txt`` (default ``False``): Optional secret txt value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Input Field And Press Enter | //div | Hello |
        """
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

    @keyword("Generic Fill Input Field By Data Attribute")
    def generic_fill_input_field_by_data_attribute(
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
        """Fills an input field located by a data-* attribute value.

        Arguments:
        - ``attribute_name`` (required): Data attribute name, with or without the ``data-`` prefix.
        - ``attribute_value`` (required): Expected data attribute value.
        - ``text_to_fill`` (required): Text to enter into the field.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Wait for the element before filling when ``True``.
        - ``secret_txt`` (default ``False``): Mask the entered text in logs when ``True``.
        - ``take_screen_shot`` (default ``False``): Take a screenshot before filling when ``True``.

        Returns:
        None. Performs the fill action and fails if the field is not found.

        Example:
        | Generic Fill Input Field By Data Attribute | testid | email | user@example.com |
        """
        name = str(attribute_name).strip()
        if not name.lower().startswith("data-"):
            name = "data-" + re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", name).replace("_", "-").lower()
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@{name}={self._xpath_literal(attribute_value)}]"
        self._fill_impl(
            locator,
            text_to_fill,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            secret_txt=secret_txt,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Clear Input Field By Test Id")
    def generic_clear_input_field_by_test_id(self, test_id, scroll_to_element=True):
        """Clears an input field located by its data-testid attribute.

        Arguments:
        - ``test_id`` (required): Value of the ``data-testid`` attribute.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the field into view before clearing.

        Returns:
        Boolean ``True`` when the field was found and cleared.

        Example:
        | ${result}= | Generic Clear Input Field By Test Id | email |
        """
        script = (
            "(elements,arg)=>{ const id = String(arg[0]); "
            "const escaped = (window.CSS && CSS.escape) ? CSS.escape(id) : id; "
            "const el = document.querySelector('[data-testid=\"' + escaped + '\"]'); "
            "if (!el) { return false; } if (arg[1] && el.scrollIntoView) { el.scrollIntoView({block: 'center'}); } "
            "el.focus(); el.value = ''; "
            "el.dispatchEvent(new Event('input', {bubbles: true})); "
            "el.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body", script, arg=[test_id, self._bool(scroll_to_element)], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Input field with data-testid '{test_id}' was not found")
        return True

    @keyword("Generic Append Text By Placeholder")
    def generic_append_text_by_placeholder(self, placeholder, text_to_append, scroll_to_element=True):
        """Appends text to an input/textarea located by its placeholder attribute.

        Arguments:
        - ``placeholder`` (required): Placeholder attribute value used to locate the field.
        - ``text_to_append`` (required): Text to append to the current value.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the field into view before appending.

        Returns:
        Boolean ``True`` when the field was found and text was appended.

        Example:
        | ${result}= | Generic Append Text By Placeholder | Search |  extra |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const escaped = (window.CSS && CSS.escape) ? CSS.escape(key) : key; "
            "const el = document.querySelector('[placeholder=\"' + escaped + '\"]'); if (!el) { return false; } "
            "if (arg[2] && el.scrollIntoView) { el.scrollIntoView({block: 'center'}); } el.focus(); "
            "el.value = String(el.value || '') + String(arg[1] ?? ''); "
            "el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body", script,
            arg=[placeholder, str(text_to_append), self._bool(scroll_to_element)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Input field with placeholder '{placeholder}' was not found")
        return True

    @keyword("Generic Append Text By Test Id")
    def generic_append_text_by_test_id(self, test_id, text_to_append, scroll_to_element=True):
        """Appends text to an input/textarea located by its data-testid attribute.

        Arguments:
        - ``test_id`` (required): Value of the ``data-testid`` attribute.
        - ``text_to_append`` (required): Text to append to the current value.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the field into view before appending.

        Returns:
        Boolean ``True`` when the field was found and text was appended.

        Example:
        | ${result}= | Generic Append Text By Test Id | email |  extra |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const escaped = (window.CSS && CSS.escape) ? CSS.escape(key) : key; "
            "const el = document.querySelector('[data-testid=\"' + escaped + '\"]'); if (!el) { return false; } "
            "if (arg[2] && el.scrollIntoView) { el.scrollIntoView({block: 'center'}); } el.focus(); "
            "el.value = String(el.value || '') + String(arg[1] ?? ''); "
            "el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body", script,
            arg=[test_id, str(text_to_append), self._bool(scroll_to_element)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Input field with data-testid '{test_id}' was not found")
        return True

    @keyword("Generic Append Text By Name")
    def generic_append_text_by_name(self, field_name, text_to_append, scroll_to_element=True):
        """Appends text to an input/textarea located by its name attribute.

        Arguments:
        - ``field_name`` (required): Value of the field ``name`` attribute.
        - ``text_to_append`` (required): Text to append to the current value.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the field into view before appending.

        Returns:
        Boolean ``True`` when the field was found and text was appended.

        Example:
        | ${result}= | Generic Append Text By Name | search |  extra |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const escaped = (window.CSS && CSS.escape) ? CSS.escape(key) : key; "
            "const el = document.querySelector('[name=\\\"' + escaped + '\\\"]'); if (!el) { return false; } "
            "if (arg[2] && el.scrollIntoView) { el.scrollIntoView({block: 'center'}); } el.focus(); "
            "el.value = String(el.value || '') + String(arg[1] ?? ''); "
            "el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body", script,
            arg=[field_name, str(text_to_append), self._bool(scroll_to_element)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Input field with name '{field_name}' was not found")
        return True

    @keyword("Generic Append Text By Id")
    def generic_append_text_by_id(self, field_id, text_to_append, scroll_to_element=True):
        """Appends text to an input/textarea located by its id attribute.

        Arguments:
        - ``field_id`` (required): HTML ``id`` attribute of the field.
        - ``text_to_append`` (required): Text to append to the current value.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the field into view before appending.

        Returns:
        Boolean ``True`` when the field was found and text was appended.

        Example:
        | ${result}= | Generic Append Text By Id | email-input |  extra |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const escaped = (window.CSS && CSS.escape) ? CSS.escape(key) : key; "
            "const el = document.getElementById(key) || document.querySelector('#' + escaped); if (!el) { return false; } "
            "if (arg[2] && el.scrollIntoView) { el.scrollIntoView({block: 'center'}); } el.focus(); "
            "el.value = String(el.value || '') + String(arg[1] ?? ''); "
            "el.dispatchEvent(new Event('input', {bubbles: true})); el.dispatchEvent(new Event('change', {bubbles: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body", script,
            arg=[field_id, str(text_to_append), self._bool(scroll_to_element)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Input field with id '{field_id}' was not found")
        return True

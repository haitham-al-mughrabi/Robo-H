from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericClickables(GenericSupport):
    """Generic click/hover/menu keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    @keyword("Generic Click Element")
    def generic_click_element(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        self._click_impl(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Hover On Element")
    def generic_hover_on_element(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        self._hover_impl(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Menu Element Picker")
    def generic_menu_element_picker(
        self,
        menu_locator,
        menu_item_name=None,
        menu_main_action="click",
        custom_menu_item_locator=None,
        wait_for_elements=True,
        scroll_to_elements=True,
    ):
        menu = self._strip_locator(menu_locator)
        action = str(menu_main_action).strip().lower()
        if action == "click":
            self._click_impl(
                menu,
                scroll_to_element=scroll_to_elements,
                wait_for_element_state=wait_for_elements,
            )
        elif action == "hover":
            self._hover_impl(
                menu,
                scroll_to_element=scroll_to_elements,
                wait_for_element_state=wait_for_elements,
            )
        else:
            self._fail("Given Action Not Declared. Aborting!")

        if custom_menu_item_locator is not None:
            item_locator = custom_menu_item_locator
        else:
            item_locator = self.generic_xpath_creator_by_element_attribute(
                attribute_value=menu_item_name,
                element_attribute=self._var(
                    "TEXT_ATTRIBUTE_WITH_NORMALIZED_SPACES", "normalize-space(text())"
                ),
            )
        self._click_impl(
            item_locator,
            scroll_to_element=scroll_to_elements,
            wait_for_element_state=wait_for_elements,
        )

    # Local XPath helper (same formulas as GenericGetters) so this library has
    # no dependency on another imported keyword library.
    def generic_xpath_creator_by_element_attribute(
        self,
        attribute_value,
        element_attribute="text()",
        element_type="*",
        is_sub_string=False,
        is_unique=True,
        element_index=None,
        is_element_group=False,
    ):
        literal = self._xpath_literal(attribute_value)
        if self._bool(is_unique):
            if self._bool(is_sub_string):
                return (
                    f"//{element_type}[contains({element_attribute},"
                    f"{literal})]"
                )
            return f"//{element_type}[{element_attribute}={literal}]"
        if self._bool(is_sub_string):
            if self._bool(is_element_group):
                return (
                    f"(//{element_type}[contains({element_attribute},"
                    f"{literal})])[{element_index}]"
                )
            return (
                f"//{element_type}[contains({element_attribute},"
                f"{literal})][{element_index}]"
            )
        if self._bool(is_element_group):
            return (
                f"(//{element_type}[contains({element_attribute},"
                f"{literal})])[{element_index}]"
            )
        return f"//{element_type}[{element_attribute}={literal}][{element_index}]"

    def _js_dispatch_click(self, locator, event, native):
        script = (
            "(elements,arg)=>{"
            "if (arg[1]) { elements.dispatchEvent(new MouseEvent('click', "
            "{bubbles: true, cancelable: true})); }"
            "else { elements.dispatchEvent(new Event(arg[0])); }"
            "}"
        )
        self.web.evaluate_javascript(
            locator, script, arg=[event, self._bool(native)], all_elements=False
        )

    @keyword("Generic Click Element Using Javascript")
    def generic_click_element_using_javascript(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        check_action="click",
        fire_click_natively=False,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        if self._bool(wait_for_element_state):
            message = self._message(
                "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                "Element did not reach the expected state",
            )
            self._wait(locator, "visible", timeout, message)
            self._wait(locator, "enabled", timeout, message)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        self._js_dispatch_click(locator, check_action, fire_click_natively)

    @keyword("Generic Click Invisible Element")
    def generic_click_invisible_element(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
        parent_wrapper=None,
    ):
        locator = self._strip_locator(element_locator)
        if parent_wrapper is not None:
            parent = self._strip_locator(parent_wrapper)
        else:
            parent = f"{locator}/parent::*"
        self._click_impl(
            parent,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Invisible Element Using Javascript")
    def generic_click_invisible_element_using_javascript(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        check_action="click",
        fire_click_natively=False,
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
        self._js_dispatch_click(locator, check_action, fire_click_natively)

    def _click_with_options(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
        button="left",
        click_count=1,
        modifiers=None,
    ):
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state, timeout)
        if self._bool(wait_for_element_state):
            self._wait(locator, "enabled", timeout, None)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        self.web.click(
            locator,
            button=button,
            click_count=int(click_count),
            modifiers=modifiers,
        )

    @keyword("Generic Double Click Element")
    def generic_double_click_element(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        self._click_with_options(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
            click_count=2,
        )

    @keyword("Generic Right Click Element")
    def generic_right_click_element(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        self._click_with_options(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
            button="right",
        )

    @keyword("Generic Click Element With Modifier Key")
    def generic_click_element_with_modifier_key(
        self,
        element_locator,
        modifier="ctrl",
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        modifiers = [modifier] if isinstance(modifier, str) else list(modifier)
        self._click_with_options(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
            modifiers=modifiers,
        )

    @keyword("Generic Click Element By Text")
    def generic_click_element_by_text(
        self,
        element_text,
        element_type=None,
        is_sub_string=False,
        is_unique=True,
        element_index=None,
        is_element_group=False,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(element_text)
        if self._bool(is_unique):
            if self._bool(is_sub_string):
                locator = f"//{tag}[contains(text(),{literal})]"
            else:
                locator = f"//{tag}[text()={literal}]"
        elif self._bool(is_sub_string):
            if self._bool(is_element_group):
                locator = f"(//{tag}[contains(text(),{literal})])[{element_index}]"
            else:
                locator = f"//{tag}[contains(text(),{literal})][{element_index}]"
        elif self._bool(is_element_group):
            locator = f"(//{tag}[text()={literal}])[{element_index}]"
        else:
            locator = f"//{tag}[text()={literal}][{element_index}]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Drag And Drop")
    def generic_drag_and_drop(
        self,
        source_locator,
        target_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        source = self._strip_locator(source_locator)
        target = self._strip_locator(target_locator)
        self._wait_ready(source, wait_for_element_state, timeout)
        self._wait_ready(target, wait_for_element_state, timeout)
        self._scroll_if_needed(source, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, source)
        self.web.drag_and_drop(source, target)

    @keyword("Generic Focus Element")
    def generic_focus_element(self, element_locator):
        locator = self._strip_locator(element_locator)
        self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (elements) { elements.focus(); } return Boolean(elements); }",
            all_elements=False,
        )

    @keyword("Generic Blur Element")
    def generic_blur_element(self, element_locator):
        locator = self._strip_locator(element_locator)
        self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (elements) { elements.blur(); } return Boolean(elements); }",
            all_elements=False,
        )

    @keyword("Generic Hover Element By Text")
    def generic_hover_element_by_text(
        self,
        element_text,
        element_type=None,
        is_sub_string=False,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(element_text)
        if self._bool(is_sub_string):
            locator = f"//{tag}[contains(text(),{literal})]"
        else:
            locator = f"//{tag}[text()={literal}]"
        self._hover_impl(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element By Role")
    def generic_click_element_by_role(
        self,
        role,
        name=None,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        role_literal = self._xpath_literal(role)
        if name is None:
            locator = f"//{tag}[@role={role_literal}]"
        else:
            name_literal = self._xpath_literal(name)
            locator = (
                f"//{tag}[@role={role_literal} and "
                f"(normalize-space(.)={name_literal} or @aria-label={name_literal} "
                f"or @title={name_literal})]"
            )
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element If Visible")
    def generic_click_element_if_visible(
        self,
        element_locator,
        scroll_to_element=True,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        if not self._element_visible_js(locator):
            return False
        self._click_impl(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=False,
            take_screen_shot=take_screen_shot,
        )
        return True

    @keyword("Generic Click Link By Text")
    def generic_click_link_by_text(
        self,
        element_text,
        is_sub_string=False,
        is_unique=True,
        element_index=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        literal = self._xpath_literal(element_text)
        if self._bool(is_unique):
            locator = (
                f"//a[contains(normalize-space(.),{literal})]"
                if self._bool(is_sub_string)
                else f"//a[normalize-space(.)={literal}]"
            )
        elif self._bool(is_sub_string):
            locator = f"//a[contains(normalize-space(.),{literal})][{element_index}]"
        else:
            locator = f"//a[normalize-space(.)={literal}][{element_index}]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element By Test Id")
    def generic_click_element_by_test_id(
        self,
        test_id,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@data-testid={self._xpath_literal(test_id)}]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Hover Element By Role")
    def generic_hover_element_by_role(
        self,
        role,
        name=None,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        role_literal = self._xpath_literal(role)
        if name is None:
            locator = f"//{tag}[@role={role_literal}]"
        else:
            name_literal = self._xpath_literal(name)
            locator = (
                f"//{tag}[@role={role_literal} and "
                f"(normalize-space(.)={name_literal} or @aria-label={name_literal} "
                f"or @title={name_literal})]"
            )
        self._hover_impl(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element By Placeholder")
    def generic_click_element_by_placeholder(
        self,
        placeholder,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@placeholder={self._xpath_literal(placeholder)}]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element By Label")
    def generic_click_element_by_label(
        self,
        label_text,
        exact_match=True,
        scroll_to_element=True,
        take_screen_shot=False,
    ):
        script = (
            "(elements,arg)=>{ const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim(); "
            "const exact = arg[1]; const scroll = arg[2]; "
            "const norm = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "const labels = Array.from(document.querySelectorAll('label')); "
            "let label = labels.find((item) => exact ? norm(item.textContent) === wanted : norm(item.textContent).includes(wanted)); "
            "if (!label) { return false; } "
            "let control = null; "
            "if (label.htmlFor) { control = document.getElementById(label.htmlFor); } "
            "if (!control) { control = label.querySelector('input, textarea, select, button'); } "
            "if (!control) { let sibling = label.nextElementSibling; while (sibling && !control) { "
            "if (sibling.matches && sibling.matches('input, textarea, select, button')) { control = sibling; } "
            "else if (sibling.querySelector) { control = sibling.querySelector('input, textarea, select, button'); } "
            "sibling = sibling.nextElementSibling; } } "
            "if (!control) { control = label; } "
            "if (scroll) { control.scrollIntoView({block: 'center', inline: 'center'}); } "
            "control.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body",
            script,
            arg=[label_text, self._bool(exact_match), self._bool(scroll_to_element)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Element with label '{label_text}' was not found")
        if self._bool(take_screen_shot):
            self.web.take_screenshot()

    @keyword("Generic Click First Visible Element")
    def generic_click_first_visible_element(
        self,
        element_locator,
        scroll_to_element=True,
        timeout=None,
    ):
        locator = self._strip_locator(element_locator)
        self._wait(
            locator,
            "attached",
            timeout,
            self._message(
                "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                "No element matched the locator",
            ),
        )
        script = (
            "(elements,arg)=>{ if (!Array.isArray(elements)) { elements = [elements]; } "
            "const scroll = Boolean(arg[0]); "
            "for (const el of elements) { if (!el) { continue; } "
            "const s = window.getComputedStyle(el); const r = el.getBoundingClientRect(); "
            "const visible = s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0; "
            "if (visible) { if (scroll) { el.scrollIntoView({block: 'center', inline: 'center'}); } "
            "el.dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true})); return true; } } "
            "return false; }"
        )

        def predicate():
            return bool(
                self.web.evaluate_javascript(
                    locator,
                    script,
                    arg=[self._bool(scroll_to_element)],
                    all_elements=True,
                )
            )

        self._wait_until(
            predicate,
            timeout,
            f"No visible element was found for '{locator}'",
        )
        return True

    @keyword("Generic Click Element By Aria Label")
    def generic_click_element_by_aria_label(
        self,
        label,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@aria-label={self._xpath_literal(label)}]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element By Title")
    def generic_click_element_by_title(
        self,
        title,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@title={self._xpath_literal(title)}]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element If Enabled")
    def generic_click_element_if_enabled(
        self,
        element_locator,
        scroll_to_element=True,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        enabled = bool(
            self.web.evaluate_javascript(
                locator,
                "(elements,arg)=>{ if (!elements || elements.disabled) { return false; } "
                "return elements.getAttribute('aria-disabled') !== 'true'; }",
                all_elements=False,
            )
        )
        if not enabled:
            return False
        self._click_impl(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=False,
            take_screen_shot=take_screen_shot,
        )
        return True

    @keyword("Generic Click Element By Href")
    def generic_click_element_by_href(
        self,
        href,
        exact=True,
        element_type="a",
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or "a"
        literal = self._xpath_literal(href)
        locator = (
            f"//{tag}[@href={literal}]"
            if self._bool(exact)
            else f"//{tag}[contains(@href,{literal})]"
        )
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element If Exists")
    def generic_click_element_if_exists(
        self,
        element_locator,
        scroll_to_element=True,
        timeout=None,
        take_screen_shot=False,
    ):
        locator = self._strip_locator(element_locator)
        try:
            count = int(self.web.get_element_count(locator))
        except Exception:
            count = 0
        if count <= 0:
            return False
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=True,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )
        return True

    @keyword("Generic Drag And Drop By Offset")
    def generic_drag_and_drop_by_offset(
        self,
        element_locator,
        x=0,
        y=0,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state, timeout)
        self._scroll_if_needed(locator, scroll_to_element)
        self.web.drag_and_drop_by_offset(locator, x, y)

    @keyword("Generic Click Element By Index")
    def generic_click_element_by_index(
        self,
        element_locator,
        index=0,
        scroll_to_element=True,
        timeout=None,
    ):
        locator = self._strip_locator(element_locator)
        self._wait(
            locator,
            "attached",
            timeout,
            self._message(
                "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                "No element matched the locator",
            ),
        )
        script = (
            "(elements,arg)=>{ if (!Array.isArray(elements)) { elements = [elements]; } "
            "const el = elements[Number(arg[0])]; if (!el) { return false; } "
            "if (arg[1]) { el.scrollIntoView({block: 'center', inline: 'center'}); } "
            "el.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            locator,
            script,
            arg=[int(index), self._bool(scroll_to_element)],
            all_elements=True,
        )
        if not self._bool(ok):
            self._fail(f"Element at index {index} was not found for '{locator}'")
        return True

    @keyword("Generic Click Submit Button")
    def generic_click_submit_button(self, form_locator=None):
        locator = self._strip_locator(form_locator) if form_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "let form = root.tagName === 'FORM' ? root : (root.querySelector ? root.querySelector('form') : null); "
            "if (!form) { form = document.querySelector('form'); } "
            "let button = null; if (form) { button = form.querySelector('[type=submit], button:not([type]), input[type=submit]'); } "
            "if (!button) { button = document.querySelector('[type=submit], input[type=submit], button[type=submit]'); } "
            "if (!button) { return false; } button.scrollIntoView({block: 'center'}); button.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, all_elements=False)
        if not self._bool(ok):
            self._fail("No submit button was found")
        return True

    @keyword("Generic Click Element By Text If Exists")
    def generic_click_element_by_text_if_exists(
        self,
        element_text,
        element_type=None,
        is_sub_string=False,
        scroll_to_element=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(element_text)
        locator = (
            f"//{tag}[contains(text(),{literal})]"
            if self._bool(is_sub_string)
            else f"//{tag}[text()={literal}]"
        )
        try:
            if int(self.web.get_element_count(locator)) <= 0:
                return False
        except Exception:
            return False
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=True,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )
        return True

    @keyword("Generic Hover Element By Test Id")
    def generic_hover_element_by_test_id(
        self,
        test_id,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@data-testid={self._xpath_literal(test_id)}]"
        self._hover_impl(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Last Visible Element")
    def generic_click_last_visible_element(
        self,
        element_locator,
        scroll_to_element=True,
        timeout=None,
    ):
        locator = self._strip_locator(element_locator)
        self._wait(
            locator,
            "attached",
            timeout,
            self._message(
                "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                "No element matched the locator",
            ),
        )
        script = (
            "(elements,arg)=>{ if (!Array.isArray(elements)) { elements = [elements]; } const scroll = Boolean(arg[0]); "
            "for (let i = elements.length - 1; i >= 0; i--) { const el = elements[i]; if (!el) { continue; } "
            "const s = window.getComputedStyle(el); const r = el.getBoundingClientRect(); "
            "const visible = s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0; "
            "if (visible) { if (scroll) { el.scrollIntoView({block: 'center', inline: 'center'}); } "
            "el.dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true})); return true; } } return false; }"
        )

        def predicate():
            return bool(self.web.evaluate_javascript(
                locator, script, arg=[self._bool(scroll_to_element)], all_elements=True
            ))

        self._wait_until(predicate, timeout, f"No visible element was found for '{locator}'")
        return True

    @keyword("Generic Click Element By Id")
    def generic_click_element_by_id(
        self,
        element_id,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@id={self._xpath_literal(element_id)}]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element By Name")
    def generic_click_element_by_name(
        self,
        name,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@name={self._xpath_literal(name)}]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element By Class")
    def generic_click_element_by_class(
        self,
        class_name,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(str(class_name).strip())
        locator = f"//{tag}[contains(concat(' ', normalize-space(@class), ' '), concat(' ', {literal}, ' '))]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Image By Alt")
    def generic_click_image_by_alt(
        self,
        alt_text,
        exact=True,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        literal = self._xpath_literal(alt_text)
        locator = f"//img[@alt={literal}]" if self._bool(exact) else f"//img[contains(@alt,{literal})]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Hover Element By Placeholder")
    def generic_hover_element_by_placeholder(
        self,
        placeholder,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@placeholder={self._xpath_literal(placeholder)}]"
        self._hover_impl(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element By Attribute")
    def generic_click_element_by_attribute(
        self,
        attribute_name,
        attribute_value,
        element_type=None,
        exact=True,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(attribute_value)
        locator = (
            f"//{tag}[@{attribute_name}={literal}]"
            if self._bool(exact)
            else f"//{tag}[contains(@{attribute_name},{literal})]"
        )
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Click Element At Position")
    def generic_click_element_at_position(
        self,
        element_locator,
        x_offset=0,
        y_offset=0,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Clicks an element at a pixel offset relative to its top-left corner."""
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state, timeout)
        self._scroll_if_needed(locator, scroll_to_element)
        self.web.click_at_position(locator, x_offset, y_offset)

    @keyword("Generic Click First Available Element")
    def generic_click_first_available_element(
        self,
        element_locators,
        scroll_to_element=True,
        timeout=None,
        take_screen_shot=False,
    ):
        """Clicks the first locator from a list that matches a visible element."""
        if isinstance(element_locators, str):
            locators = [item.strip() for item in element_locators.splitlines() if item.strip()]
        else:
            locators = [str(item) for item in element_locators]
        if not locators:
            self._fail("No locators provided")

        for locator in locators:
            try:
                if self._element_visible_js(locator):
                    self._click_with_options(
                        locator,
                        scroll_to_element=scroll_to_element,
                        wait_for_element_state=False,
                        timeout=timeout,
                        take_screen_shot=take_screen_shot,
                    )
                    return locator
            except Exception:
                continue
        self._fail(f"No visible element found among locators: {locators}")

    @keyword("Generic Double Click Element By Text")
    def generic_double_click_element_by_text(
        self,
        element_text,
        element_type=None,
        is_sub_string=False,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(element_text)
        locator = f"//{tag}[contains(text(),{literal})]" if self._bool(is_sub_string) else f"//{tag}[text()={literal}]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
            click_count=2,
        )

    @keyword("Generic Right Click Element By Text")
    def generic_right_click_element_by_text(
        self,
        element_text,
        element_type=None,
        is_sub_string=False,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(element_text)
        locator = f"//{tag}[contains(text(),{literal})]" if self._bool(is_sub_string) else f"//{tag}[text()={literal}]"
        self._click_with_options(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
            take_screen_shot=take_screen_shot,
            button="right",
        )

    @keyword("Generic Hover Element By Id")
    def generic_hover_element_by_id(
        self,
        element_id,
        element_type=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        locator = f"//{tag}[@id={self._xpath_literal(element_id)}]"
        self._hover_impl(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            take_screen_shot=take_screen_shot,
        )

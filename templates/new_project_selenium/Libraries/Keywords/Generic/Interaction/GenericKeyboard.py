from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericKeyboard(GenericSupport):
    """Keyboard and input-selection helpers (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    @keyword("Generic Press Enter")
    def generic_press_enter(self, element_locator=None):
        """Presses Enter on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Enter |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "Enter")

    @keyword("Generic Press Escape")
    def generic_press_escape(self, element_locator=None):
        """Presses Escape on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Escape |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "Escape")

    @keyword("Generic Press Tab")
    def generic_press_tab(self, element_locator=None):
        """Presses Tab on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Tab |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "Tab")

    @keyword("Generic Submit By Enter")
    def generic_submit_by_enter(self, element_locator):
        """Focuses an input and presses Enter to submit its form.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Submit By Enter | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, True)
        self.web.press_keys(locator, "Enter")

    @keyword("Generic Select All Text In Input")
    def generic_select_all_text_in_input(self, element_locator):
        """Focuses an input/textarea and selects all its text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select All Text In Input | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, True)
        ok = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } elements.focus(); "
            "if (typeof elements.select === 'function') { elements.select(); } "
            "else if (elements.setSelectionRange) { elements.setSelectionRange(0, String(elements.value || '').length); } "
            "return true; }",
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Input '{locator}' was not found")
        return True

    @keyword("Generic Press Shortcut")
    def generic_press_shortcut(self, shortcut, element_locator=None):
        """Presses a key combination such as Control+A, Shift+Tab or Control+Shift+N.

        Arguments:
        - ``shortcut`` (required): Keyboard shortcut string, for example ``Control+a``.
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Shortcut | Control+a |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, str(shortcut))

    @keyword("Generic Clear Input Field By Shortcut")
    def generic_clear_input_field_by_shortcut(self, element_locator):
        """Selects all text in an input and clears it with Backspace.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Clear Input Field By Shortcut | //div |
        """
        locator = self._strip_locator(element_locator)
        self.generic_select_all_text_in_input(locator)
        self.web.press_keys(locator, "Backspace")
        return True

    @keyword("Generic Press Space")
    def generic_press_space(self, element_locator=None):
        """Presses space.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Space |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "Space")

    @keyword("Generic Press Arrow Down")
    def generic_press_arrow_down(self, element_locator=None):
        """Presses arrow down.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Arrow Down |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "ArrowDown")

    @keyword("Generic Press Arrow Up")
    def generic_press_arrow_up(self, element_locator=None):
        """Presses arrow up.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Arrow Up |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "ArrowUp")

    @keyword("Generic Press Arrow Left")
    def generic_press_arrow_left(self, element_locator=None):
        """Presses arrow left.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Arrow Left |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "ArrowLeft")

    @keyword("Generic Press Arrow Right")
    def generic_press_arrow_right(self, element_locator=None):
        """Presses arrow right.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Arrow Right |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "ArrowRight")


    @keyword("Generic Press Home")
    def generic_press_home(self, element_locator=None):
        """Presses the Home key on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Home |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "Home")

    @keyword("Generic Press End")
    def generic_press_end(self, element_locator=None):
        """Presses the End key on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press End |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "End")

    @keyword("Generic Press Page Up")
    def generic_press_page_up(self, element_locator=None):
        """Presses the Page Up key on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Page Up |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "PageUp")

    @keyword("Generic Press Page Down")
    def generic_press_page_down(self, element_locator=None):
        """Presses the Page Down key on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Page Down |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "PageDown")


    @keyword("Generic Press Backspace")
    def generic_press_backspace(self, element_locator=None):
        """Presses Backspace on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Backspace |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "Backspace")

    @keyword("Generic Press Delete")
    def generic_press_delete(self, element_locator=None):
        """Presses Delete on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Delete |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "Delete")


    @keyword("Generic Press Function Key")
    def generic_press_function_key(self, key_number, element_locator=None):
        """Presses a function key F1-F12 on an element or the active page.

        Arguments:
        - ``key_number`` (required): Numeric key value or key identifier.
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Function Key | 1 |
        """
        number = int(key_number)
        if number < 1 or number > 12:
            self._fail(f"Function key number must be between 1 and 12, got {number}")
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, f"F{number}")

    @keyword("Generic Press Shift Tab")
    def generic_press_shift_tab(self, element_locator=None):
        """Presses Shift+Tab to move focus backwards.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Shift Tab |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "Shift+Tab")


    @keyword("Generic Press Key Multiple Times")
    def generic_press_key_multiple_times(self, key, times=2, element_locator=None, delay_ms=0):
        """Presses a key repeatedly on an element or the active page.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``times`` (default ``2``): Optional times value; the default or a generated value is used when omitted.
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Optional delay ms value; the default or a generated value is used when omitted.

        Returns:
        Result of the keyword; see the description for details.

        Example:
        | ${result}= | Generic Press Key Multiple Times | session_key |
        """
        import time as time_module
        count = int(times)
        if count < 1 or count > 100:
            self._fail(f"times must be between 1 and 100, got {count}")
        locator = self._strip_locator(element_locator) if element_locator else None
        pause = max(0, int(delay_ms)) / 1000.0
        for index in range(count):
            self.web.press_keys(locator, str(key))
            if pause and index < count - 1:
                time_module.sleep(pause)
        return count


    @keyword("Generic Press Context Menu Key")
    def generic_press_context_menu_key(self, element_locator=None):
        """Presses the Context Menu key on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Press Context Menu Key |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "ContextMenu")


    @keyword("Generic Press Shift Enter")
    def generic_press_shift_enter(self, element_locator=None):
        """Presses Shift+Enter on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        None. The key combination is sent to the element or active page.

        Example:
        | Generic Press Shift Enter |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "Shift+Enter")



    @keyword("Generic Press Control Enter")
    def generic_press_control_enter(self, element_locator=None):
        """Presses Control+Enter on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element; focuses it before pressing the shortcut when provided.

        Returns:
        None. The key combination is sent to the element or active page.

        Example:
        | Generic Press Control Enter | //textarea |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "Control+Enter")



    @keyword("Generic Press Tab Multiple Times")
    def generic_press_tab_multiple_times(self, count=1, element_locator=None):
        """Presses Tab the specified number of times to move keyboard focus.

        Arguments:
        - ``count`` (default ``1``): Number of Tab key presses.
        - ``element_locator`` (default ``None``): Optional element to focus before pressing Tab.

        Returns:
        Integer number of Tab presses performed.

        Example:
        | ${result}= | Generic Press Tab Multiple Times | 3 | //input[@name='first'] |
        """
        times = max(0, int(count))
        locator = self._strip_locator(element_locator) if element_locator else None
        for _ in range(times):
            self.web.press_keys(locator, "Tab")
        return times



    @keyword("Generic Press Shift End")
    def generic_press_shift_end(self, element_locator=None):
        """Presses Shift+End on an element or the active page.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element; focuses it before pressing the shortcut when provided.

        Returns:
        None. The key combination is sent to the element or active page.

        Example:
        | Generic Press Shift End | //input[@name='notes'] |
        """
        locator = self._strip_locator(element_locator) if element_locator else None
        self.web.press_keys(locator, "Shift+End")

    @keyword("Generic Press Enter Multiple Times")
    def generic_press_enter_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses Enter repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press Enter.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press Enter Multiple Times | 2 |
        """
        return self.generic_press_key_multiple_times("Enter", times=times, element_locator=element_locator, delay_ms=delay_ms)

    @keyword("Generic Press Escape Multiple Times")
    def generic_press_escape_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses Escape repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press Escape.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press Escape Multiple Times | 2 |
        """
        return self.generic_press_key_multiple_times("Escape", times=times, element_locator=element_locator, delay_ms=delay_ms)

    @keyword("Generic Press Backspace Multiple Times")
    def generic_press_backspace_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses Backspace repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press Backspace.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press Backspace Multiple Times | 3 | //input |
        """
        return self.generic_press_key_multiple_times("Backspace", times=times, element_locator=element_locator, delay_ms=delay_ms)

    @keyword("Generic Press Delete Multiple Times")
    def generic_press_delete_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses Delete repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press Delete.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press Delete Multiple Times | 2 | //input |
        """
        return self.generic_press_key_multiple_times("Delete", times=times, element_locator=element_locator, delay_ms=delay_ms)

    @keyword("Generic Press Arrow Down Multiple Times")
    def generic_press_arrow_down_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses Arrow Down repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press Arrow Down.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press Arrow Down Multiple Times | 3 | //input |
        """
        return self.generic_press_key_multiple_times("ArrowDown", times=times, element_locator=element_locator, delay_ms=delay_ms)

    @keyword("Generic Press Arrow Up Multiple Times")
    def generic_press_arrow_up_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses Arrow Up repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press Arrow Up.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press Arrow Up Multiple Times | 3 | //input |
        """
        return self.generic_press_key_multiple_times("ArrowUp", times=times, element_locator=element_locator, delay_ms=delay_ms)

    @keyword("Generic Press Page Down Multiple Times")
    def generic_press_page_down_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses Page Down repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press Page Down.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press Page Down Multiple Times | 3 |
        """
        return self.generic_press_key_multiple_times("PageDown", times=times, element_locator=element_locator, delay_ms=delay_ms)

    @keyword("Generic Press Page Up Multiple Times")
    def generic_press_page_up_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses Page Up repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press Page Up.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press Page Up Multiple Times | 3 |
        """
        return self.generic_press_key_multiple_times("PageUp", times=times, element_locator=element_locator, delay_ms=delay_ms)

    @keyword("Generic Press Home Multiple Times")
    def generic_press_home_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses Home repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press Home.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press Home Multiple Times | 2 | //input |
        """
        return self.generic_press_key_multiple_times("Home", times=times, element_locator=element_locator, delay_ms=delay_ms)

    @keyword("Generic Press End Multiple Times")
    def generic_press_end_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses End repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press End.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press End Multiple Times | 2 | //input |
        """
        return self.generic_press_key_multiple_times("End", times=times, element_locator=element_locator, delay_ms=delay_ms)

    @keyword("Generic Press Arrow Left Multiple Times")
    def generic_press_arrow_left_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses Arrow Left repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press Arrow Left.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press Arrow Left Multiple Times | 3 | //input |
        """
        return self.generic_press_key_multiple_times("ArrowLeft", times=times, element_locator=element_locator, delay_ms=delay_ms)

    @keyword("Generic Press Arrow Right Multiple Times")
    def generic_press_arrow_right_multiple_times(self, times=2, element_locator=None, delay_ms=0):
        """Presses Arrow Right repeatedly on an element or the active page.

        Arguments:
        - ``times`` (default ``2``): Number of times to press Arrow Right.
        - ``element_locator`` (default ``None``): Optional XPath or CSS selector for the target element.
        - ``delay_ms`` (default ``0``): Delay in milliseconds between key presses.

        Returns:
        Integer number of key presses sent.

        Example:
        | ${result}= | Generic Press Arrow Right Multiple Times | 3 | //input |
        """
        return self.generic_press_key_multiple_times("ArrowRight", times=times, element_locator=element_locator, delay_ms=delay_ms)

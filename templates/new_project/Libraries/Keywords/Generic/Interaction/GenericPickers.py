import time

from robot.api import logger
from robot.api.deco import keyword

from Libraries.Keywords.CalendarConverterLibrary import CalendarConverterLibrary
from Libraries.Keywords.DateFormatter import DateFormatter
from Libraries.Utilities.GenericSupport import GenericSupport


class GenericPickers(GenericSupport):
    """Generic date picker keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    DEFAULT_LOCATORS = {
        "SHARED_CALENDER_CURRENT_SELECTED_DAY_BUTTON": (
            '//div[@role="dialog"]//button[@aria-selected="true"]'
        ),
        "SHARED_CALENDER_CURRENT_SELECTED_MOTH_YEAR_TXT": (
            '//div[contains(@class,"MuiPickersCalendarHeader-label") and text()]'
        ),
        "SHARED_CALENDER_NAVIGATE_BACK_TO_PREVIOUS_MONTH_BUTTON": (
            '//*[*[@data-name="arrowRight"]]'
        ),
        "SHARED_CALENDER_NAVIGATE_TO_NEXT_MONTH_BUTTON": (
            '//*[*[@data-name="arrowRight"]]'
        ),
    }

    def __init__(self):
        super().__init__()
        self._date_formatter = DateFormatter()
        self._calendar_converter = CalendarConverterLibrary()

    def _locator(self, name):
        return self._var(name, self.DEFAULT_LOCATORS[name])

    def _current_month_year_button(self):
        header = self._locator("SHARED_CALENDER_CURRENT_SELECTED_MOTH_YEAR_TXT")
        return f"{header}/following-sibling::button"

    def _year_button(self, year):
        return f"//button[normalize-space(text())='{year}']"

    def _day_button(self, day):
        return f"//button[normalize-space(text())='{day}']"

    def _click(self, locator):
        self._click_impl(
            element_locator=locator,
            scroll_to_element=True,
            wait_for_element_state=True,
            timeout=None,
            take_screen_shot=False,
        )

    @keyword("Generic Date Picker")
    def generic_date_picker(self, desired_date):
        """Interacts with the date picker.

        Arguments:
        - ``desired_date`` (required): Target date to select or compare (ISO date).

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Date Picker | 2026-01-15 |
        """
        desired_date_dict = self._date_formatter.parse_date_to_dictionary(
            desired_date, dayfirst=True
        )
        month_year_dict = self.generic_date_picker_get_current_selected_month_and_year()
        same_year = self.generic_date_picker_check_current_selected_year(
            month_year_dict, desired_date_dict
        )
        self.generic_date_picker_pick_desired_year(same_year, desired_date_dict)
        month_year_dict = self.generic_date_picker_get_current_selected_month_and_year()
        self.generic_date_picker_pick_desired_month(month_year_dict, desired_date_dict)
        self.generic_date_picker_pick_desired_day(desired_date_dict)

    @keyword("Generic Date Picker Check Current Selected Day")
    def generic_date_picker_check_current_selected_day(self):
        """Checks the date picker current selected day.

        Arguments:
        No arguments.

        Returns:
        String text captured from the element.

        Example:
        | ${result}= | Generic Date Picker Check Current Selected Day |
        """
        return self._capture_text_impl(
            self._locator("SHARED_CALENDER_CURRENT_SELECTED_DAY_BUTTON")
        )

    @keyword("Generic Date Picker Get Current Selected Month & Year")
    def generic_date_picker_get_current_selected_month_and_year(self):
        """Gets date picker current selected month & year.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``month``, ``year``.

        Example:
        | ${result}= | Generic Date Picker Get Current Selected Month & Year |
        """
        selected = self._capture_text_impl(
            self._locator("SHARED_CALENDER_CURRENT_SELECTED_MOTH_YEAR_TXT")
        )
        parts = str(selected).split()
        month_number = self._calendar_converter.get_number_from_name(
            month_name=parts[0], calendar_name="standard_arabic"
        )
        return {"month": int(month_number), "year": int(parts[1])}

    @keyword("Generic Date Picker Check Current Selected Year")
    def generic_date_picker_check_current_selected_year(
        self, current_month_year_dict, desired_date_dict
    ):
        """Checks the date picker current selected year.

        Arguments:
        - ``current_month_year_dict`` (required): Dictionary with ``month`` and ``year`` values of the currently displayed calendar.
        - ``desired_date_dict`` (required): Dictionary with ``day``, ``month`` and ``year`` values for the desired date.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Date Picker Check Current Selected Year | ${CURRENT_MONTH_YEAR_DICT} | ${DESIRED_DATE_DICT} |
        """
        return int(current_month_year_dict["year"]) == int(desired_date_dict["year"])

    @keyword("Generic Date Picker Pick Desired Year")
    def generic_date_picker_pick_desired_year(self, same_year, desired_date_dict):
        """Picks a date in the date picker desired year.

        Arguments:
        - ``same_year`` (required): Restrict the search/selection to the same year when ``True``.
        - ``desired_date_dict`` (required): Dictionary with ``day``, ``month`` and ``year`` values for the desired date.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Date Picker Pick Desired Year | ${SAME_YEAR} | ${DESIRED_DATE_DICT} |
        """
        if not self._bool(same_year):
            self._click(self._current_month_year_button())
            self._click(self._year_button(desired_date_dict["year"]))

    @keyword("Generic Date Picker Check Current Selected Month")
    def generic_date_picker_check_current_selected_month(
        self, current_month_year_dict, desired_date_dict
    ):
        """Checks the date picker current selected month.

        Arguments:
        - ``current_month_year_dict`` (required): Dictionary with ``month`` and ``year`` values of the currently displayed calendar.
        - ``desired_date_dict`` (required): Dictionary with ``day``, ``month`` and ``year`` values for the desired date.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Date Picker Check Current Selected Month | ${CURRENT_MONTH_YEAR_DICT} | ${DESIRED_DATE_DICT} |
        """
        current = int(current_month_year_dict["month"])
        desired = int(desired_date_dict["month"])
        if current < desired:
            self.generic_date_picker_navigate_to_next_month()
            return False
        if current > desired:
            self.generic_date_picker_navigate_back_to_previous_month()
            return False
        return True

    @keyword("Generic Date Picker Navigate To Next Month")
    def generic_date_picker_navigate_to_next_month(self):
        """Navigates the date picker to next month.

        Arguments:
        No arguments.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Date Picker Navigate To Next Month |
        """
        self._click(self._locator("SHARED_CALENDER_NAVIGATE_TO_NEXT_MONTH_BUTTON"))

    @keyword("Generic Date Picker Navigate Back To Previous Month")
    def generic_date_picker_navigate_back_to_previous_month(self):
        """Navigates the date picker back to previous month.

        Arguments:
        No arguments.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Date Picker Navigate Back To Previous Month |
        """
        self._click(
            self._locator("SHARED_CALENDER_NAVIGATE_BACK_TO_PREVIOUS_MONTH_BUTTON")
        )

    @keyword("Generic Date Picker Pick Desired Month")
    def generic_date_picker_pick_desired_month(
        self, current_month_year_dict, desired_date_dict
    ):
        """Picks a date in the date picker desired month.

        Arguments:
        - ``current_month_year_dict`` (required): Dictionary with ``month`` and ``year`` values of the currently displayed calendar.
        - ``desired_date_dict`` (required): Dictionary with ``day``, ``month`` and ``year`` values for the desired date.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Date Picker Pick Desired Month | ${CURRENT_MONTH_YEAR_DICT} | ${DESIRED_DATE_DICT} |
        """
        matched = False
        while not matched:
            current_month_year_dict = (
                self.generic_date_picker_get_current_selected_month_and_year()
            )
            matched = self.generic_date_picker_check_current_selected_month(
                current_month_year_dict, desired_date_dict
            )
            if not matched:
                time.sleep(1)

    @keyword("Generic Date Picker Pick Desired Day")
    def generic_date_picker_pick_desired_day(self, desired_date_dict):
        """Picks a date in the date picker desired day.

        Arguments:
        - ``desired_date_dict`` (required): Dictionary with ``day``, ``month`` and ``year`` values for the desired date.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Date Picker Pick Desired Day | ${DESIRED_DATE_DICT} |
        """
        self._click(self._day_button(desired_date_dict["day"]))

    @keyword("Generic Select Dropdown Option")
    def generic_select_dropdown_option(
        self,
        element_locator,
        option=None,
        by="label",
        index=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects dropdown option.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``option`` (default ``None``): Option label/value to select.
        - ``by`` (default ``'label'``): Optional by value; the default or a generated value is used when omitted.
        - ``index`` (default ``None``): Zero-based tab or chip index; negative values count from the end where supported.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the selection (selected option data or boolean success flag).

        Example:
        | ${result}= | Generic Select Dropdown Option | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state, timeout)
        self._scroll_if_needed(locator, scroll_to_element)
        script = (
            "(elements,arg)=>{ if (!elements || elements.tagName !== 'SELECT') { return null; } "
            "const wanted = arg[0]; const by = String(arg[1] || 'label').toLowerCase(); "
            "const index = arg[2]; const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "const options = Array.from(elements.options); let targetIndex = -1; "
            "if (index !== null && index !== undefined && String(index) !== '') { targetIndex = Number(index); } "
            "else { "
            "targetIndex = options.findIndex((item) => by === 'value' ? item.value === String(wanted) : normalize(item.textContent) === normalize(wanted)); "
            "if (targetIndex < 0) { targetIndex = options.findIndex((item) => by === 'value' ? item.value === String(wanted) : normalize(item.textContent).toLowerCase().includes(normalize(wanted).toLowerCase())); } "
            "} "
            "if (targetIndex < 0 || targetIndex >= options.length) { return null; } "
            "elements.selectedIndex = targetIndex; "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); "
            "elements.dispatchEvent(new Event('change', {bubbles: true})); "
            "return {label: normalize(options[targetIndex].textContent), value: options[targetIndex].value, index: targetIndex}; }"
        )
        result = self.web.evaluate_javascript(
            locator,
            script,
            arg=[option, by, index],
            all_elements=False,
        )
        if result is None:
            self._fail(
                f"Dropdown option '{option}' (by {by}, index {index}) was not found in '{locator}'"
            )
        return result

    @keyword("Generic Select Multiple Dropdown Options")
    def generic_select_multiple_dropdown_options(
        self,
        element_locator,
        options,
        by="label",
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects multiple dropdown options.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``options`` (required): List of option labels/values to select.
        - ``by`` (default ``'label'``): Optional by value; the default or a generated value is used when omitted.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Select Multiple Dropdown Options | //div | ${OPTIONS} |
        """
        if isinstance(options, str):
            wanted = [line.strip() for line in options.splitlines() if line.strip()]
        else:
            wanted = [str(item) for item in options]
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state, timeout)
        self._scroll_if_needed(locator, scroll_to_element)
        script = (
            "(elements,arg)=>{ if (!elements || elements.tagName !== 'SELECT') { return null; } "
            "const wanted = arg[0]; const by = String(arg[1] || 'label').toLowerCase(); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "const selected = []; "
            "Array.from(elements.options).forEach((item) => { "
            "const matches = wanted.some((value) => by === 'value' ? item.value === String(value) : normalize(item.textContent) === normalize(value)); "
            "if (matches) { item.selected = true; selected.push(normalize(item.textContent)); } }); "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); "
            "elements.dispatchEvent(new Event('change', {bubbles: true})); "
            "return selected; }"
        )
        result = self.web.evaluate_javascript(
            locator,
            script,
            arg=[wanted, by],
            all_elements=False,
        )
        if not result:
            self._fail(f"No dropdown options matched {wanted} in '{locator}'")
        return list(result)

    @keyword("Generic Get Selected Dropdown Option")
    def generic_get_selected_dropdown_option(self, element_locator, by="label"):
        """Gets selected dropdown option.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``by`` (default ``'label'``): Optional by value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Get Selected Dropdown Option | //div |
        """
        locator = self._strip_locator(element_locator)
        script = (
            "(elements,arg)=>{ if (!elements || elements.tagName !== 'SELECT') { return null; } "
            "const by = String(arg[0] || 'label').toLowerCase(); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "const selected = Array.from(elements.selectedOptions || []).map((item) => by === 'value' ? item.value : normalize(item.textContent)); "
            "return elements.multiple ? selected : (selected.length ? selected[0] : null); }"
        )
        return self.web.evaluate_javascript(
            locator, script, arg=[by], all_elements=False
        )

    @keyword("Generic Clear Dropdown Selection")
    def generic_clear_dropdown_selection(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Clears dropdown selection.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Clear Dropdown Selection | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state, timeout)
        self._scroll_if_needed(locator, scroll_to_element)
        return self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || elements.tagName !== 'SELECT') { return false; } "
            "Array.from(elements.options).forEach((item) => { item.selected = false; }); "
            "elements.selectedIndex = -1; "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); "
            "elements.dispatchEvent(new Event('change', {bubbles: true})); "
            "return true; }",
            all_elements=False,
        )

    @keyword("Generic Select Autocomplete Option")
    def generic_select_autocomplete_option(
        self,
        input_locator,
        text_to_type,
        option_text=None,
        option_locator=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects autocomplete option.

        Arguments:
        - ``input_locator`` (required): XPath or CSS selector for the input/textarea element.
        - ``text_to_type`` (required): Text to type.
        - ``option_text`` (default ``None``): Visible option text to select or compare.
        - ``option_locator`` (default ``None``): XPath or CSS selector for the option element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the selection (selected option data or boolean success flag).

        Example:
        | ${result}= | Generic Select Autocomplete Option | //input | Hello |
        """
        self._fill_impl(
            input_locator,
            text_to_type,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
        )
        wanted = text_to_type if option_text is None else option_text
        locator = option_locator
        if locator is None:
            literal = self._xpath_literal(wanted)
            locator = f"//*[normalize-space(.)={literal} or normalize-space(text())={literal}]"
        self._click_impl(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=True,
            timeout=timeout,
        )
        return wanted

    @keyword("Generic Fill Date Input")
    def generic_fill_date_input(
        self,
        element_locator,
        desired_date,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        """Fills date input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``desired_date`` (required): Target date to select or compare (ISO date).
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Date Input | //div | 2026-01-15 |
        """
        self._fill_impl(
            element_locator,
            desired_date,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Capture Dropdown Options")
    def generic_capture_dropdown_options(
        self,
        element_locator,
        by="label",
        scroll_to_element=False,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Captures dropdown options.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``by`` (default ``'label'``): Optional by value; the default or a generated value is used when omitted.
        - ``scroll_to_element`` (default ``False``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Dropdown Options | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state, timeout)
        self._scroll_if_needed(locator, scroll_to_element)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || elements.tagName !== 'SELECT') { return []; } "
            "const by = String(arg[0] || 'label').toLowerCase(); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(elements.options).map((item) => by === 'value' ? item.value : normalize(item.textContent)); }",
            arg=[by],
            all_elements=False,
        )
        return list(result or [])

    @keyword("Generic Select Dropdown Option By Value")
    def generic_select_dropdown_option_by_value(
        self,
        element_locator,
        value,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects dropdown option by value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``value`` (required): Value to use or validate.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the selection (selected option data or boolean success flag).

        Example:
        | ${result}= | Generic Select Dropdown Option By Value | //div | 42 |
        """
        return self.generic_select_dropdown_option(
            element_locator=element_locator,
            option=value,
            by="value",
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
        )

    @keyword("Generic Select Dropdown Option By Index")
    def generic_select_dropdown_option_by_index(
        self,
        element_locator,
        index,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects dropdown option by index.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``index`` (required): Zero-based tab or chip index; negative values count from the end where supported.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the selection (selected option data or boolean success flag).

        Example:
        | ${result}= | Generic Select Dropdown Option By Index | //div | 0 |
        """
        return self.generic_select_dropdown_option(
            element_locator=element_locator,
            option=None,
            by="label",
            index=index,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
        )

    @keyword("Generic Assert Dropdown Has Option")
    def generic_assert_dropdown_has_option(
        self,
        element_locator,
        option,
        by="label",
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts dropdown has option.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``option`` (required): Option label/value to select.
        - ``by`` (default ``'label'``): Optional by value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Dropdown Has Option | //div | Option 1 |
        """
        options = self.generic_capture_dropdown_options(element_locator, by=by)
        ok = any(
            self._match_text(item, option, "exact", ignore_case)
            for item in options
        )
        if not ok:
            message = f"Dropdown '{element_locator}' does not contain option '{option}' (by {by}). Options: {options}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Assert Dropdown Selected Option")
    def generic_assert_dropdown_selected_option(
        self,
        element_locator,
        expected_option,
        by="label",
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts dropdown selected option.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_option`` (required): Expected dropdown option text or value.
        - ``by`` (default ``'label'``): Optional by value; the default or a generated value is used when omitted.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Dropdown Selected Option | //div | Option 1 |
        """
        actual = self.generic_get_selected_dropdown_option(element_locator, by=by)
        if isinstance(actual, list):
            ok = any(self._match_text(item, expected_option, "exact", ignore_case) for item in actual)
        else:
            ok = self._match_text(actual, expected_option, "exact", ignore_case)
        if not ok:
            message = f"Dropdown '{element_locator}' selected '{actual}', expected '{expected_option}' (by {by})"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Select Date Range")
    def generic_select_date_range(
        self,
        start_date_locator,
        start_date,
        end_date_locator,
        end_date,
        scroll_to_element=True,
        wait_for_element_state=True,
    ):
        """Selects date range.

        Arguments:
        - ``start_date_locator`` (required): Locator for the start-date input.
        - ``start_date`` (required): Start date value (ISO date).
        - ``end_date_locator`` (required): Locator for the end-date input.
        - ``end_date`` (required): End date value (ISO date).
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Select Date Range | #start-date | 2026-01-01 | #end-date | 2026-01-31 |
        """
        self._fill_impl(
            start_date_locator,
            start_date,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
        )
        self._fill_impl(
            end_date_locator,
            end_date,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
        )

    @keyword("Generic Select Dropdown Option By Label")
    def generic_select_dropdown_option_by_label(
        self,
        element_locator,
        label,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects dropdown option by label.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``label`` (required): Visible label text used to locate the field.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the selection (selected option data or boolean success flag).

        Example:
        | ${result}= | Generic Select Dropdown Option By Label | //div | Email |
        """
        return self.generic_select_dropdown_option(
            element_locator=element_locator,
            option=label,
            by="label",
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
        )

    @keyword("Generic Fill Time Input")
    def generic_fill_time_input(
        self,
        element_locator,
        time_value,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        """Fills time input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``time_value`` (required): Time value, typically ``HH:MM``.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill Time Input | //div | 12:00 |
        """
        self._fill_impl(
            element_locator,
            time_value,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Select Dropdown Options By Label")
    def generic_select_dropdown_options_by_label(
        self,
        element_locator,
        labels,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects dropdown options by label.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``labels`` (required): List of label texts.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the selection (selected option data or boolean success flag).

        Example:
        | ${result}= | Generic Select Dropdown Options By Label | //div | ${LABELS} |
        """
        return self.generic_select_multiple_dropdown_options(
            element_locator=element_locator,
            options=labels,
            by="label",
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
        )

    @keyword("Generic Select Dropdown Option If Present")
    def generic_select_dropdown_option_if_present(
        self,
        element_locator,
        option,
        by="label",
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects dropdown option if present.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``option`` (required): Option label/value to select.
        - ``by`` (default ``'label'``): Optional by value; the default or a generated value is used when omitted.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Dropdown Option If Present | //div | Option 1 |
        """
        options = self.generic_capture_dropdown_options(
            element_locator, by=by, scroll_to_element=False,
            wait_for_element_state=wait_for_element_state, timeout=timeout,
        )
        found = any(self._match_text(item, option, "exact", True) for item in options)
        if not found:
            return False
        self.generic_select_dropdown_option(
            element_locator=element_locator,
            option=option,
            by=by,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
        )
        return True

    @keyword("Generic Select Radio Button By Value")
    def generic_select_radio_button_by_value(self, value, name=None, exact=True):
        """Selects radio button by value.

        Arguments:
        - ``value`` (required): Value to use or validate.
        - ``name`` (default ``None``): Optional display name override.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Radio Button By Value | 42 |
        """
        script = (
            "(elements,arg)=>{ const value = String(arg[0] ?? ''); const name = arg[1]; const exact = Boolean(arg[2]); "
            "const radios = Array.from(document.querySelectorAll('input[type=radio]')); "
            "const match = radios.find((radio) => { "
            "if (name && radio.name !== String(name)) { return false; } "
            "const current = String(radio.value ?? ''); return exact ? current === value : current.includes(value); }); "
            "if (!match) { return false; } match.scrollIntoView({block: 'center'}); match.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body", script, arg=[value, name, self._bool(exact)], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Radio button with value '{value}' was not found")
        return True

    @keyword("Generic Select Dropdown Option Exact Label")
    def generic_select_dropdown_option_exact_label(
        self,
        element_locator,
        label,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects dropdown option exact label.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``label`` (required): Visible label text used to locate the field.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the selection (selected option data or boolean success flag).

        Example:
        | ${result}= | Generic Select Dropdown Option Exact Label | //div | Email |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state, timeout)
        self._scroll_if_needed(locator, scroll_to_element)
        script = (
            "(elements,arg)=>{ if (!elements || elements.tagName !== 'SELECT') { return null; } "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "const wanted = normalize(arg[0]); "
            "const index = Array.from(elements.options).findIndex((option) => normalize(option.textContent) === wanted); "
            "if (index < 0) { return null; } elements.selectedIndex = index; "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); "
            "elements.dispatchEvent(new Event('change', {bubbles: true})); "
            "return {label: normalize(elements.options[index].textContent), value: elements.options[index].value, index: index}; }"
        )
        result = self.web.evaluate_javascript(
            locator, script, arg=[label], all_elements=False
        )
        if result is None:
            self._fail(f"Dropdown option label '{label}' was not found in '{locator}'")
        return result

    @keyword("Generic Capture Dropdown Selected Options")
    def generic_capture_dropdown_selected_options(self, element_locator, by="label"):
        """Captures dropdown selected options.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``by`` (default ``'label'``): Optional by value; the default or a generated value is used when omitted.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Dropdown Selected Options | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || elements.tagName !== 'SELECT') { return []; } "
            "const by = String(arg[0] || 'label').toLowerCase(); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(elements.selectedOptions || []).map((item) => by === 'value' ? item.value : normalize(item.textContent)); }",
            arg=[by],
            all_elements=False,
        )
        return list(result or [])

    @keyword("Generic Assert Dropdown Option Count")
    def generic_assert_dropdown_option_count(
        self,
        element_locator,
        expected_count,
        fail_on_error=True,
    ):
        """Asserts dropdown option count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_count`` (required): Expected number of matching elements.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Dropdown Option Count | //div | 2 |
        """
        options = self.generic_capture_dropdown_options(element_locator)
        ok = len(options) == int(expected_count)
        if not ok:
            message = (
                f"Dropdown '{element_locator}' has {len(options)} options, expected {expected_count}"
            )
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Select Dropdown Option By Text Contains")
    def generic_select_dropdown_option_by_text_contains(
        self,
        element_locator,
        text,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects dropdown option by text contains.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``text`` (required): Visible text to locate and scroll to.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the selection (selected option data or boolean success flag).

        Example:
        | ${result}= | Generic Select Dropdown Option By Text Contains | //div | Welcome |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state, timeout)
        self._scroll_if_needed(locator, scroll_to_element)
        script = (
            "(elements,arg)=>{ if (!elements || elements.tagName !== 'SELECT') { return null; } "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const wanted = normalize(arg[0]); "
            "const options = Array.from(elements.options); "
            "const index = options.findIndex((item) => normalize(item.textContent).includes(wanted)); "
            "if (index < 0) { return null; } elements.selectedIndex = index; "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); "
            "elements.dispatchEvent(new Event('change', {bubbles: true})); "
            "return {label: String(options[index].textContent || '').trim(), value: options[index].value, index: index}; }"
        )
        result = self.web.evaluate_javascript(
            locator, script, arg=[text], all_elements=False
        )
        if result is None:
            self._fail(f"Dropdown option containing text '{text}' was not found in '{locator}'")
        return result

    @keyword("Generic Select Dropdown Options By Value")
    def generic_select_dropdown_options_by_value(
        self,
        element_locator,
        values,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects dropdown options by value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``values`` (required): List of values to process or select.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the selection (selected option data or boolean success flag).

        Example:
        | ${result}= | Generic Select Dropdown Options By Value | //div | ${VALUES} |
        """
        return self.generic_select_multiple_dropdown_options(
            element_locator=element_locator,
            options=values,
            by="value",
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            timeout=timeout,
        )

    @keyword("Generic Capture Dropdown Option Count")
    def generic_capture_dropdown_option_count(self, element_locator):
        """Captures dropdown option count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Numeric value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Dropdown Option Count | //div |
        """
        return len(self.generic_capture_dropdown_options(element_locator))

    @keyword("Generic Select Autocomplete Option Containing")
    def generic_select_autocomplete_option_containing(
        self,
        input_locator,
        text_to_type,
        option_text=None,
        option_locator=None,
        scroll_to_element=True,
        wait_for_element_state=True,
        timeout=None,
    ):
        """Selects autocomplete option containing.

        Arguments:
        - ``input_locator`` (required): XPath or CSS selector for the input/textarea element.
        - ``text_to_type`` (required): Text to type.
        - ``option_text`` (default ``None``): Visible option text to select or compare.
        - ``option_locator`` (default ``None``): XPath or CSS selector for the option element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the selection (selected option data or boolean success flag).

        Example:
        | ${result}= | Generic Select Autocomplete Option Containing | //input | Hello |
        """
        self._fill_impl(
            input_locator,
            text_to_type,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
        )
        wanted = option_text or text_to_type
        locator = option_locator
        if locator is None:
            literal = self._xpath_literal(wanted)
            locator = f"//*[contains(normalize-space(.),{literal})]"
        self._click_impl(
            locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=True,
            timeout=timeout,
        )
        return wanted

    @keyword("Generic Fill DateTime Input")
    def generic_fill_datetime_input(
        self,
        element_locator,
        datetime_value,
        scroll_to_element=True,
        wait_for_element_state=True,
        take_screen_shot=False,
    ):
        """Fills datetime input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``datetime_value`` (required): Date/time value, typically ISO-8601 text.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Fill DateTime Input | //div | ${DATETIME_VALUE} |
        """
        self._fill_impl(
            element_locator,
            datetime_value,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            take_screen_shot=take_screen_shot,
        )


    @keyword("Generic Capture Radio Button Count")
    def generic_capture_radio_button_count(self, group_name=None):
        """Returns the number of radio buttons, optionally filtered by name group.

        Arguments:
        - ``group_name`` (default ``None``): Radio button group name attribute.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Capture Radio Button Count |
        """
        script = (
            "(elements,arg)=>{ const radios = Array.from(document.querySelectorAll('input[type=radio]')); "
            "if (arg[0] === null || arg[0] === undefined || arg[0] === '') { return radios.length; } "
            "return radios.filter((radio) => radio.getAttribute('name') === String(arg[0])).length; }"
        )
        result = self.web.evaluate_javascript(
            "html", script, arg=[group_name], all_elements=False
        )
        return int(result or 0)

    @keyword("Generic Select Radio Button By Text")
    def generic_select_radio_button_by_text(self, label_text, exact=False, group_name=None):
        """Selects a radio button whose label/aria-label/value matches the given text.

        Arguments:
        - ``label_text`` (required): Visible label text.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.
        - ``group_name`` (default ``None``): Radio button group name attribute.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Radio Button By Text | Email |
        """
        wanted = str(label_text)
        script = (
            "(elements,arg)=>{ const wanted = String(arg[0]); const exact = Boolean(arg[1]); const group = arg[2]; "
            "const normalize = (value) => String(value || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const radios = Array.from(document.querySelectorAll('input[type=radio]'))"
            ".filter((radio) => !group || radio.getAttribute('name') === String(group)); "
            "const labelFor = (radio) => { let text = radio.getAttribute('aria-label') || radio.getAttribute('title') || ''; "
            "if (radio.labels && radio.labels.length) { text = Array.from(radio.labels).map((l) => l.innerText || l.textContent || '').join(' '); } "
            "if (!text && radio.closest) { const label = radio.closest('label'); if (label) { text = label.innerText || label.textContent || ''; } } "
            "if (!text) { text = radio.getAttribute('data-label') || radio.value || ''; } return normalize(text); }; "
            "const target = wanted.toLowerCase(); const radio = radios.find((item) => exact ? labelFor(item) === target : labelFor(item).includes(target)); "
            "if (!radio) { return false; } radio.scrollIntoView({block: 'center'}); radio.click(); "
            "if (!radio.checked) { radio.checked = true; radio.dispatchEvent(new Event('input', {bubbles: true})); radio.dispatchEvent(new Event('change', {bubbles: true})); } "
            "return true; }"
        )
        ok = self.web.evaluate_javascript(
            "html",
            script,
            arg=[wanted, self._bool(exact), group_name],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Radio button with text '{wanted}' was not found")
        return True


    @keyword("Generic Capture Dropdown Disabled Options")
    def generic_capture_dropdown_disabled_options(self, select_locator):
        """Returns disabled options of a <select> element with index, value and text.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Dropdown Disabled Options | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options) { return []; } "
            "return Array.from(elements.options).map((option, index) => ({ index: index, value: option.value, "
            "text: String(option.textContent || '').trim(), disabled: Boolean(option.disabled), selected: Boolean(option.selected) }))"
            ".filter((option) => option.disabled); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert Dropdown Option Absent")
    def generic_assert_dropdown_option_absent(self, select_locator, option_text, exact=False, ignore_case=True, fail_on_error=True):
        """Asserts a dropdown does not contain an option matching the given text.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``option_text`` (required): Visible option text to select or compare.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Dropdown Option Absent | //select | Option 1 |
        """
        locator = self._strip_locator(select_locator)
        script = (
            "(elements,arg)=>{ if (!elements || !elements.options) { return true; } "
            "const normalize = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "let wanted = String(arg[0]); const exact = Boolean(arg[1]); const ignore = Boolean(arg[2]); "
            "if (ignore) { wanted = wanted.toLowerCase(); } "
            "return !Array.from(elements.options).some((option) => { let text = normalize(option.textContent); if (ignore) { text = text.toLowerCase(); } "
            "return exact ? text === wanted : text.includes(wanted); }); }"
        )
        absent = self._bool(self.web.evaluate_javascript(
            locator, script, arg=[option_text, self._bool(exact), self._bool(ignore_case)], all_elements=False
        ))
        if not absent and self._bool(fail_on_error):
            self._fail(f"Dropdown '{locator}' unexpectedly contains option '{option_text}'")
        return absent

    @keyword("Generic Capture Dropdown Optgroups")
    def generic_capture_dropdown_optgroups(self, select_locator):
        """Returns optgroup labels and their options for a <select> element.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Dropdown Optgroups | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return []; } return Array.from(elements.querySelectorAll('optgroup')).map((group) => ({ "
            "label: group.getAttribute('label') || '', disabled: Boolean(group.disabled), "
            "options: Array.from(group.querySelectorAll('option')).map((option) => ({ value: option.value, "
            "text: String(option.textContent || '').trim(), selected: Boolean(option.selected), disabled: Boolean(option.disabled) })) })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Dropdown Option Index")
    def generic_capture_dropdown_option_index(self, select_locator, option_text, exact=False, ignore_case=True):
        """Returns the zero-based index of a dropdown option matching text/value.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``option_text`` (required): Visible option text to select or compare.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.

        Returns:
        Numeric value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Dropdown Option Index | //select | Option 1 |
        """
        locator = self._strip_locator(select_locator)
        script = (
            "(elements,arg)=>{ if (!elements || !elements.options) { return -1; } "
            "const wanted = String(arg[0]); const exact = Boolean(arg[1]); const ignore = Boolean(arg[2]); "
            "const normalize = (value) => { let text = String(value || '').replace(/\\s+/g, ' ').trim(); if (ignore) { text = text.toLowerCase(); } return text; }; "
            "const target = normalize(wanted); const options = Array.from(elements.options); "
            "for (let index = 0; index < options.length; index++) { const text = normalize(options[index].textContent); const value = normalize(options[index].value); "
            "if (exact ? (text === target || value === target) : (text.includes(target) || value.includes(target))) { return index; } } return -1; }"
        )
        index = int(self.web.evaluate_javascript(
            locator, script, arg=[option_text, self._bool(exact), self._bool(ignore_case)], all_elements=False
        ) or -1)
        if index < 0:
            self._fail(f"Dropdown option '{option_text}' was not found in '{locator}'")
        return index

    @keyword("Generic Select Dropdown Options By Index")
    def generic_select_dropdown_options_by_index(self, select_locator, indexes):
        """Selects one or more options by zero-based indexes and dispatches change.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``indexes`` (required): Indexes value.

        Returns:
        Result of the selection (selected option data or boolean success flag).

        Example:
        | ${result}= | Generic Select Dropdown Options By Index | //select | ${INDEXES} |
        """
        if isinstance(indexes, str):
            raw = indexes.replace(",", " ").split()
            index_list = [int(item) for item in raw if item.strip()]
        elif isinstance(indexes, (list, tuple)):
            index_list = [int(item) for item in indexes]
        else:
            index_list = [int(indexes)]
        if not index_list:
            self._fail("No option indexes provided")
        locator = self._strip_locator(select_locator)
        script = (
            "(elements,arg)=>{ if (!elements || !elements.options) { return []; } "
            "const wanted = (arg[0] || []).map(Number); const options = Array.from(elements.options); "
            "options.forEach((option) => { option.selected = false; }); "
            "wanted.forEach((index) => { if (index >= 0 && index < options.length) { options[index].selected = true; } }); "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); elements.dispatchEvent(new Event('change', {bubbles: true})); "
            "return options.filter((option) => option.selected).map((option) => ({ index: option.index, value: option.value, text: String(option.textContent || '').trim() })); }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[index_list], all_elements=False)
        selected = [dict(item) for item in (result or [])]
        if not selected:
            self._fail(f"No valid option indexes selected in '{locator}': {index_list}")
        return selected


    @keyword("Generic Capture Dropdown Options Containing")
    def generic_capture_dropdown_options_containing(self, select_locator, text_fragment, exact=False, ignore_case=True):
        """Returns dropdown options whose text/value matches the given fragment.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``text_fragment`` (required): Substring matched inside visible text.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Dropdown Options Containing | //select | ${TEXT_FRAGMENT} |
        """
        locator = self._strip_locator(select_locator)
        script = (
            "(elements,arg)=>{ if (!elements || !elements.options) { return []; } "
            "const wanted = String(arg[0]); const exact = Boolean(arg[1]); const ignore = Boolean(arg[2]); "
            "const normalize = (value) => { let text = String(value || '').replace(/\\s+/g, ' ').trim(); if (ignore) { text = text.toLowerCase(); } return text; }; "
            "const target = normalize(wanted); return Array.from(elements.options).map((option, index) => ({ index: index, value: option.value, "
            "text: String(option.textContent || '').trim(), selected: Boolean(option.selected), disabled: Boolean(option.disabled) }))"
            ".filter((option) => { const text = normalize(option.text); const value = normalize(option.value); "
            "return exact ? (text === target || value === target) : (text.includes(target) || value.includes(target)); }); }"
        )
        result = self.web.evaluate_javascript(
            locator, script, arg=[text_fragment, self._bool(exact), self._bool(ignore_case)], all_elements=False
        )
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Dropdown Selected Option Texts")
    def generic_capture_dropdown_selected_option_texts(self, select_locator):
        """Returns the texts of all currently selected options in a dropdown.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Dropdown Selected Option Texts | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options) { return []; } return Array.from(elements.selectedOptions || [])"
            ".map((option) => String(option.textContent || '').replace(/\\s+/g, ' ').trim()); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]


    @keyword("Generic Capture Dropdown Enabled Options")
    def generic_capture_dropdown_enabled_options(self, select_locator):
        """Returns enabled options of a <select> element with index, value and text.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Dropdown Enabled Options | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options) { return []; } "
            "return Array.from(elements.options).map((option, index) => ({ index: index, value: option.value, "
            "text: String(option.textContent || '').trim(), selected: Boolean(option.selected), disabled: Boolean(option.disabled) }))"
            ".filter((option) => !option.disabled); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Radio Button Groups")
    def generic_capture_radio_button_groups(self):
        """Returns radio button groups keyed by name with selected value and options.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Radio Button Groups |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); const groups = {}; "
            "Array.from(document.querySelectorAll('input[type=radio]')).forEach((radio) => { "
            "const name = radio.getAttribute('name') || '__unnamed__'; if (!groups[name]) { groups[name] = { name: name, selected: null, options: [] }; } "
            "let label = ''; if (radio.labels && radio.labels.length) { label = clean(Array.from(radio.labels).map((l) => l.innerText || l.textContent || '').join(' ')); } "
            "if (!label && radio.closest) { const wrap = radio.closest('label'); if (wrap) { label = clean(wrap.innerText || wrap.textContent || ''); } } "
            "if (!label) { label = clean(radio.getAttribute('aria-label') || radio.value); } "
            "if (radio.checked) { groups[name].selected = radio.value; } "
            "groups[name].options.push({ value: radio.value, label: label, checked: Boolean(radio.checked), disabled: Boolean(radio.disabled) }); }); "
            "Object.keys(groups).forEach((key) => { groups[key].count = groups[key].options.length; }); return groups; }",
            all_elements=False,
        )
        return dict(result or {})


    @keyword("Generic Assert Dropdown Enabled")
    def generic_assert_dropdown_enabled(self, select_locator, fail_on_error=True):
        """Asserts a <select> element exists and is enabled.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Dropdown Enabled | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || elements.tagName !== 'SELECT') { return false; } return !elements.disabled && elements.getAttribute('disabled') === null && elements.getAttribute('aria-disabled') !== 'true'; }",
            all_elements=False,
        )
        ok = self._bool(result)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Dropdown '{locator}' is missing or disabled")
        return ok


    @keyword("Generic Capture Dropdown Selected Option Index")
    def generic_capture_dropdown_selected_option_index(self, select_locator):
        """Returns the selectedIndex of a dropdown (-1 when nothing is selected).

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        Integer selectedIndex of the dropdown, or ``-1`` when nothing is selected.

        Example:
        | ${result}= | Generic Capture Dropdown Selected Option Index | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || typeof elements.selectedIndex !== 'number') { return -1; } return elements.selectedIndex; }",
            all_elements=False,
        )
        return int(result if result is not None else -1)


    @keyword("Generic Select Dropdown Option By Value Contains")
    def generic_select_dropdown_option_by_value_contains(self, select_locator, value_fragment, ignore_case=True):
        """Selects the first dropdown option whose value contains the given fragment.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``value_fragment`` (required): Substring matched against option values.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.

        Returns:
        Dictionary with ``value``, ``text`` and ``index`` of the selected option.

        Example:
        | ${result}= | Generic Select Dropdown Option By Value Contains | //select | annual |
        """
        locator = self._strip_locator(select_locator)
        script = (
            "(elements,arg)=>{ if (!elements || !elements.options) { return null; } const wanted = String(arg[0]); const ignore = Boolean(arg[1]); "
            "const normalize = (value) => { let text = String(value || ''); if (ignore) { text = text.toLowerCase(); } return text; }; "
            "const target = normalize(wanted); const options = Array.from(elements.options); "
            "const match = options.find((option) => normalize(option.value).includes(target)); if (!match) { return null; } "
            "options.forEach((option) => { option.selected = false; }); match.selected = true; "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); elements.dispatchEvent(new Event('change', {bubbles: true})); return { value: match.value, text: String(match.textContent || '').trim(), index: match.index }; }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[value_fragment, self._bool(ignore_case)], all_elements=False)
        if not result:
            self._fail(f"No dropdown option value in '{locator}' contains '{value_fragment}'")
        return dict(result)

    @keyword("Generic Capture Dropdown Selected Option Values")
    def generic_capture_dropdown_selected_option_values(self, select_locator):
        """Returns the values of all currently selected options in a dropdown.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        List of value strings for all currently selected options.

        Example:
        | ${result}= | Generic Capture Dropdown Selected Option Values | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options) { return []; } return Array.from(elements.selectedOptions || []).map((option) => String(option.value)); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]



    @keyword("Generic Select Dropdown Option By Value Exact")
    def generic_select_dropdown_option_by_value_exact(self, select_locator, value):
        """Selects the dropdown option whose value exactly matches the given value.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``value`` (required): Exact option value to select.

        Returns:
        Dictionary with ``value``, ``text`` and ``index`` of the selected option.

        Example:
        | ${result}= | Generic Select Dropdown Option By Value Exact | //select | SA |
        """
        locator = self._strip_locator(select_locator)
        script = (
            "(elements,arg)=>{ if (!elements || !elements.options) { return null; } const wanted = String(arg[0]); "
            "const options = Array.from(elements.options); const match = options.find((option) => String(option.value) === wanted); "
            "if (!match) { return null; } options.forEach((option) => { option.selected = false; }); match.selected = true; "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); elements.dispatchEvent(new Event('change', {bubbles: true})); "
            "return { value: match.value, text: String(match.textContent || '').trim(), index: match.index }; }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[str(value)], all_elements=False)
        if not result:
            self._fail(f"No dropdown option in '{locator}' has value exactly '{value}'")
        return dict(result)

    @keyword("Generic Capture Dropdown Option Labels")
    def generic_capture_dropdown_option_labels(self, select_locator):
        """Returns the visible labels of all options in a dropdown.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        List of trimmed option label strings.

        Example:
        | ${result}= | Generic Capture Dropdown Option Labels | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options) { return []; } return Array.from(elements.options)"
            ".map((option) => String(option.textContent || '').replace(/\\s+/g, ' ').trim()); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Capture Dropdown Selected Option Text")
    def generic_capture_dropdown_selected_option_text(self, select_locator):
        """Returns the visible text of the currently selected dropdown option.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        Trimmed text of the selected option, or an empty string when nothing is selected.

        Example:
        | ${result}= | Generic Capture Dropdown Selected Option Text | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options || elements.selectedIndex < 0) { return ''; } "
            "const option = elements.options[elements.selectedIndex]; return String(option.textContent || '').replace(/\\s+/g, ' ').trim(); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Dropdown Option Values")
    def generic_capture_dropdown_option_values(self, select_locator):
        """Returns the value attributes of all options in a dropdown.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        List of option value strings.

        Example:
        | ${result}= | Generic Capture Dropdown Option Values | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options) { return []; } return Array.from(elements.options).map((option) => String(option.value)); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Assert Dropdown Option Count At Least")
    def generic_assert_dropdown_option_count_at_least(self, select_locator, minimum_count, fail_on_error=True):
        """Asserts a dropdown contains at least the minimum number of options.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``minimum_count`` (required): Minimum number of options required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the dropdown has at least the minimum number of options.

        Example:
        | ${result}= | Generic Assert Dropdown Option Count At Least | //select | 3 |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options) { return -1; } return elements.options.length; }",
            all_elements=False,
        )
        actual = int(result) if result is not None else -1
        ok = actual >= int(minimum_count)
        if not ok:
            message = f"Dropdown '{locator}' has {actual} options, expected at least {minimum_count}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok



    @keyword("Generic Select First Dropdown Option")
    def generic_select_first_dropdown_option(self, select_locator):
        """Selects the first option (index 0) in a dropdown.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        Dictionary with ``value``, ``text`` and ``index`` of the selected option.

        Example:
        | ${result}= | Generic Select First Dropdown Option | //select |
        """
        locator = self._strip_locator(select_locator)
        script = (
            "(elements,arg)=>{ if (!elements || !elements.options || !elements.options.length) { return null; } "
            "const options = Array.from(elements.options); options.forEach((option) => { option.selected = false; }); "
            "const first = options[0]; first.selected = true; elements.selectedIndex = 0; "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); elements.dispatchEvent(new Event('change', {bubbles: true})); "
            "return { value: first.value, text: String(first.textContent || '').trim(), index: 0 }; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        if not result:
            self._fail(f"Dropdown '{locator}' has no options")
        return dict(result)

    @keyword("Generic Assert Dropdown Has No Options")
    def generic_assert_dropdown_has_no_options(self, select_locator, fail_on_error=True):
        """Asserts a dropdown contains zero options.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the dropdown has no options.

        Example:
        | ${result}= | Generic Assert Dropdown Has No Options | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options) { return -1; } return elements.options.length; }",
            all_elements=False,
        )
        actual = int(result) if result is not None else -1
        ok = actual == 0
        if not ok:
            message = f"Dropdown '{locator}' has {actual} options, expected none"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok



    @keyword("Generic Select Last Dropdown Option")
    def generic_select_last_dropdown_option(self, select_locator):
        """Selects the last option in a dropdown.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        Dictionary with ``value``, ``text`` and ``index`` of the selected option.

        Example:
        | ${result}= | Generic Select Last Dropdown Option | //select |
        """
        locator = self._strip_locator(select_locator)
        script = (
            "(elements,arg)=>{ if (!elements || !elements.options || !elements.options.length) { return null; } "
            "const options = Array.from(elements.options); options.forEach((option) => { option.selected = false; }); "
            "const last = options[options.length - 1]; last.selected = true; elements.selectedIndex = options.length - 1; "
            "elements.dispatchEvent(new Event('input', {bubbles: true})); elements.dispatchEvent(new Event('change', {bubbles: true})); "
            "return { value: last.value, text: String(last.textContent || '').trim(), index: options.length - 1 }; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        if not result:
            self._fail(f"Dropdown '{locator}' has no options")
        return dict(result)

    @keyword("Generic Capture Dropdown Selected Option Count")
    def generic_capture_dropdown_selected_option_count(self, select_locator):
        """Returns the number of selected options in a dropdown.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        Integer count of selected options.

        Example:
        | ${result}= | Generic Capture Dropdown Selected Option Count | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options) { return 0; } return Array.from(elements.selectedOptions || []).length; }",
            all_elements=False,
        )
        return int(result or 0)



    @keyword("Generic Assert Dropdown Selected Option Index")
    def generic_assert_dropdown_selected_option_index(self, select_locator, expected_index, fail_on_error=True):
        """Asserts the selectedIndex of a dropdown equals the expected index.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``expected_index`` (required): Expected zero-based selected option index.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the dropdown selectedIndex matches.

        Example:
        | ${result}= | Generic Assert Dropdown Selected Option Index | //select | 2 |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || elements.tagName !== 'SELECT') { return -1; } return Number(elements.selectedIndex); }",
            all_elements=False,
        )
        actual = int(result) if result is not None else -1
        ok = actual == int(expected_index)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Dropdown '{locator}' selectedIndex was {actual}, expected {expected_index}")
        return ok

    @keyword("Generic Capture Dropdown Option By Index")
    def generic_capture_dropdown_option_by_index(self, select_locator, index):
        """Returns value, text and index for the dropdown option at the given zero-based index.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``index`` (required): Zero-based option index.

        Returns:
        Dictionary with ``value``, ``text`` and ``index``.

        Example:
        | ${result}= | Generic Capture Dropdown Option By Index | //select | 0 |
        """
        locator = self._strip_locator(select_locator)
        script = (
            "(elements,arg)=>{ if (!elements || !elements.options) { return null; } const idx = Number(arg[0]); "
            "const option = elements.options[idx]; if (!option) { return null; } "
            "return { value: String(option.value), text: String(option.textContent || '').replace(/\\s+/g, ' ').trim(), index: idx }; }"
        )
        result = self.web.evaluate_javascript(locator, script, arg=[int(index)], all_elements=False)
        if not result:
            self._fail(f"Dropdown '{locator}' has no option at index {index}")
        return dict(result)



    @keyword("Generic Capture Dropdown First Option Text")
    def generic_capture_dropdown_first_option_text(self, select_locator):
        """Returns the visible text of the first option in a dropdown, or empty string.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        Trimmed text of the first option, or an empty string when no options exist.

        Example:
        | ${result}= | Generic Capture Dropdown First Option Text | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options || !elements.options.length) { return ''; } return String(elements.options[0].textContent || '').replace(/\\s+/g, ' ').trim(); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Dropdown Last Option Text")
    def generic_capture_dropdown_last_option_text(self, select_locator):
        """Returns the visible text of the last option in a dropdown, or empty string.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        Trimmed text of the last option, or an empty string when no options exist.

        Example:
        | ${result}= | Generic Capture Dropdown Last Option Text | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options || !elements.options.length) { return ''; } const last = elements.options[elements.options.length - 1]; return String(last.textContent || '').replace(/\\s+/g, ' ').trim(); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Dropdown First Option Value")
    def generic_capture_dropdown_first_option_value(self, select_locator):
        """Returns the value of the first option in a dropdown, or an empty string.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        Value string of the first option, or an empty string when no options exist.

        Example:
        | ${result}= | Generic Capture Dropdown First Option Value | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options || !elements.options.length) { return ''; } return String(elements.options[0].value || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Dropdown Last Option Value")
    def generic_capture_dropdown_last_option_value(self, select_locator):
        """Returns the value of the last option in a dropdown, or an empty string.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.

        Returns:
        Value string of the last option, or an empty string when no options exist.

        Example:
        | ${result}= | Generic Capture Dropdown Last Option Value | //select |
        """
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options || !elements.options.length) { return ''; } const last = elements.options[elements.options.length - 1]; return String(last.value || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Assert Dropdown First Option Text Equals")
    def generic_assert_dropdown_first_option_text_equals(self, select_locator, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts the first dropdown option's text equals the expected text.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``expected_text`` (required): Expected first option text.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first option text matches.

        Example:
        | ${result}= | Generic Assert Dropdown First Option Text Equals | //select | Select a country |
        """
        actual = self.generic_capture_dropdown_first_option_text(select_locator)
        expected = str(expected_text)
        ok = str(actual).lower() == expected.lower() if self._bool(ignore_case) else str(actual) == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"First dropdown option text was '{actual}', expected '{expected_text}'")
        return ok

    @keyword("Generic Assert Dropdown Last Option Text Equals")
    def generic_assert_dropdown_last_option_text_equals(self, select_locator, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts the last dropdown option's text equals the expected text.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``expected_text`` (required): Expected last option text.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last option text matches.

        Example:
        | ${result}= | Generic Assert Dropdown Last Option Text Equals | //select | Saudi Arabia |
        """
        actual = self.generic_capture_dropdown_last_option_text(select_locator)
        expected = str(expected_text)
        ok = str(actual).lower() == expected.lower() if self._bool(ignore_case) else str(actual) == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Last dropdown option text was '{actual}', expected '{expected_text}'")
        return ok



    @keyword("Generic Assert Dropdown First Option Value Equals")
    def generic_assert_dropdown_first_option_value_equals(self, select_locator, expected_value, fail_on_error=True):
        """Asserts the first dropdown option's value equals the expected value.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``expected_value`` (required): Expected first option value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first option value matches.

        Example:
        | ${result}= | Generic Assert Dropdown First Option Value Equals | //select | none |
        """
        actual = self.generic_capture_dropdown_first_option_value(select_locator)
        ok = str(actual) == str(expected_value)
        if not ok and self._bool(fail_on_error):
            self._fail(f"First dropdown option value was '{actual}', expected '{expected_value}'")
        return ok

    @keyword("Generic Assert Dropdown Last Option Value Equals")
    def generic_assert_dropdown_last_option_value_equals(self, select_locator, expected_value, fail_on_error=True):
        """Asserts the last dropdown option's value equals the expected value.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``expected_value`` (required): Expected last option value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last option value matches.

        Example:
        | ${result}= | Generic Assert Dropdown Last Option Value Equals | //select | SA |
        """
        actual = self.generic_capture_dropdown_last_option_value(select_locator)
        ok = str(actual) == str(expected_value)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Last dropdown option value was '{actual}', expected '{expected_value}'")
        return ok



    @keyword("Generic Assert Dropdown First Option Text Contains")
    def generic_assert_dropdown_first_option_text_contains(self, select_locator, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts the first dropdown option's text contains the expected text.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``expected_text`` (required): Substring expected inside the first option text.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first option text contains the expected substring.

        Example:
        | ${result}= | Generic Assert Dropdown First Option Text Contains | //select | Select |
        """
        actual = self.generic_capture_dropdown_first_option_text(select_locator)
        expected = str(expected_text)
        ok = expected.lower() in str(actual).lower() if self._bool(ignore_case) else expected in str(actual)
        if not ok and self._bool(fail_on_error):
            self._fail(f"First dropdown option text was '{actual}', expected to contain '{expected_text}'")
        return ok

    @keyword("Generic Assert Dropdown Last Option Text Contains")
    def generic_assert_dropdown_last_option_text_contains(self, select_locator, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts the last dropdown option's text contains the expected text.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``expected_text`` (required): Substring expected inside the last option text.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last option text contains the expected substring.

        Example:
        | ${result}= | Generic Assert Dropdown Last Option Text Contains | //select | Arabia |
        """
        actual = self.generic_capture_dropdown_last_option_text(select_locator)
        expected = str(expected_text)
        ok = expected.lower() in str(actual).lower() if self._bool(ignore_case) else expected in str(actual)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Last dropdown option text was '{actual}', expected to contain '{expected_text}'")
        return ok



    @keyword("Generic Assert Dropdown Has Option By Text")
    def generic_assert_dropdown_has_option_by_text(self, select_locator, option_text, ignore_case=False, fail_on_error=True):
        """Asserts a dropdown contains an option whose visible text matches.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``option_text`` (required): Visible option text to look for.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a matching option text exists.

        Example:
        | ${result}= | Generic Assert Dropdown Has Option By Text | //select | Saudi Arabia |
        """
        labels = self.generic_capture_dropdown_option_labels(select_locator)
        needle = str(option_text)
        if self._bool(ignore_case):
            ok = any(needle.lower() == label.lower() for label in labels)
        else:
            ok = needle in labels
        if not ok and self._bool(fail_on_error):
            self._fail(f"Dropdown options {labels} do not include text '{option_text}'")
        return ok

    @keyword("Generic Assert Dropdown Has Option By Value")
    def generic_assert_dropdown_has_option_by_value(self, select_locator, option_value, fail_on_error=True):
        """Asserts a dropdown contains an option whose value attribute matches.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``option_value`` (required): Option value to look for.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a matching option value exists.

        Example:
        | ${result}= | Generic Assert Dropdown Has Option By Value | //select | SA |
        """
        values = self.generic_capture_dropdown_option_values(select_locator)
        ok = str(option_value) in values
        if not ok and self._bool(fail_on_error):
            self._fail(f"Dropdown values {values} do not include '{option_value}'")
        return ok



    @keyword("Generic Assert Dropdown Selected Option Text Equals")
    def generic_assert_dropdown_selected_option_text_equals(self, select_locator, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts the selected dropdown option's visible text equals the expected text.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``expected_text`` (required): Exact expected selected option text.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected option text matches.

        Example:
        | ${result}= | Generic Assert Dropdown Selected Option Text Equals | //select | Saudi Arabia |
        """
        actual = self.generic_capture_dropdown_selected_option_text(select_locator)
        expected = str(expected_text)
        ok = str(actual).lower() == expected.lower() if self._bool(ignore_case) else str(actual) == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Selected dropdown option text was '{actual}', expected '{expected_text}'")
        return ok

    @keyword("Generic Assert Dropdown Selected Option Value Equals")
    def generic_assert_dropdown_selected_option_value_equals(self, select_locator, expected_value, fail_on_error=True):
        """Asserts the selected dropdown option's value equals the expected value.

        Arguments:
        - ``select_locator`` (required): XPath or CSS selector for the ``<select>`` element.
        - ``expected_value`` (required): Exact expected selected option value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected option value matches.

        Example:
        | ${result}= | Generic Assert Dropdown Selected Option Value Equals | //select | SA |
        """
        values = self.generic_capture_dropdown_selected_option_values(select_locator)
        actual = values[0] if values else ""
        ok = str(actual) == str(expected_value)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Selected dropdown option value was '{actual}', expected '{expected_value}'")
        return ok

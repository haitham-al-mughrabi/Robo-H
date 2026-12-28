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
        return self._capture_text_impl(
            self._locator("SHARED_CALENDER_CURRENT_SELECTED_DAY_BUTTON")
        )

    @keyword("Generic Date Picker Get Current Selected Month & Year")
    def generic_date_picker_get_current_selected_month_and_year(self):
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
        return int(current_month_year_dict["year"]) == int(desired_date_dict["year"])

    @keyword("Generic Date Picker Pick Desired Year")
    def generic_date_picker_pick_desired_year(self, same_year, desired_date_dict):
        if not self._bool(same_year):
            self._click(self._current_month_year_button())
            self._click(self._year_button(desired_date_dict["year"]))

    @keyword("Generic Date Picker Check Current Selected Month")
    def generic_date_picker_check_current_selected_month(
        self, current_month_year_dict, desired_date_dict
    ):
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
        self._click(self._locator("SHARED_CALENDER_NAVIGATE_TO_NEXT_MONTH_BUTTON"))

    @keyword("Generic Date Picker Navigate Back To Previous Month")
    def generic_date_picker_navigate_back_to_previous_month(self):
        self._click(
            self._locator("SHARED_CALENDER_NAVIGATE_BACK_TO_PREVIOUS_MONTH_BUTTON")
        )

    @keyword("Generic Date Picker Pick Desired Month")
    def generic_date_picker_pick_desired_month(
        self, current_month_year_dict, desired_date_dict
    ):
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
        self._fill_impl(
            element_locator,
            datetime_value,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            take_screen_shot=take_screen_shot,
        )


    @keyword("Generic Capture Radio Button Count")
    def generic_capture_radio_button_count(self, group_name=None):
        """Returns the number of radio buttons, optionally filtered by name group."""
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
        """Selects a radio button whose label/aria-label/value matches the given text."""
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
        """Returns disabled options of a <select> element with index, value and text."""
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
        """Asserts a dropdown does not contain an option matching the given text."""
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
        """Returns optgroup labels and their options for a <select> element."""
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
        """Returns the zero-based index of a dropdown option matching text/value."""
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
        """Selects one or more options by zero-based indexes and dispatches change."""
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
        """Returns dropdown options whose text/value matches the given fragment."""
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
        """Returns the texts of all currently selected options in a dropdown."""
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
        """Returns enabled options of a <select> element with index, value and text."""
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
        """Returns radio button groups keyed by name with selected value and options."""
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
        """Asserts a <select> element exists and is enabled."""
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
        """Returns the selectedIndex of a dropdown (-1 when nothing is selected)."""
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || typeof elements.selectedIndex !== 'number') { return -1; } return elements.selectedIndex; }",
            all_elements=False,
        )
        return int(result if result is not None else -1)


    @keyword("Generic Select Dropdown Option By Value Contains")
    def generic_select_dropdown_option_by_value_contains(self, select_locator, value_fragment, ignore_case=True):
        """Selects the first dropdown option whose value contains the given fragment."""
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
        """Returns the values of all currently selected options in a dropdown."""
        locator = self._strip_locator(select_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.options) { return []; } return Array.from(elements.selectedOptions || []).map((option) => String(option.value)); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]

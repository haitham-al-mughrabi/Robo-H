import re

from robot.api import logger
from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericTables(GenericSupport):
    """Useful generic HTML table keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    _ROWS_JS = (
        "(elements,arg)=>{ if (!elements) { return []; } "
        "let table = elements; "
        "if (table.tagName !== 'TABLE') { table = (table.closest ? table.closest('table') : null) || "
        "(table.querySelector ? table.querySelector('table') : null); } "
        "if (!table) { return []; } "
        "const strip = Boolean(arg[0]); "
        "return Array.from(table.querySelectorAll('tr')).map((row) => "
        "Array.from(row.querySelectorAll('th,td')).map((cell) => { "
        "const text = String(cell.innerText || cell.textContent || ''); "
        "return strip ? text.trim() : text; })).filter((row) => row.length > 0); }"
    )

    @staticmethod
    def _normalize(value):
        return " ".join(str("" if value is None else value).replace("\n", " ").split())

    def _rows(self, table_locator, strip_text=True, include_header=True, wait_for_table=True):
        locator = self._strip_locator(table_locator)
        if self._bool(wait_for_table):
            self._wait(
                locator,
                "attached",
                None,
                self._message(
                    "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                    "Table did not appear",
                ),
            )
        rows = self.web.evaluate_javascript(
            locator, self._ROWS_JS, arg=[self._bool(strip_text)], all_elements=False
        )
        rows = [list(row) for row in (rows or [])]
        if not self._bool(include_header) and rows:
            rows = rows[1:]
        return rows

    @keyword("Generic Capture Table Rows")
    def generic_capture_table_rows(
        self,
        table_locator,
        strip_text=True,
        include_header=True,
        wait_for_table=True,
    ):
        """Returns all table rows as a list of lists of cell texts.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``wait_for_table`` (default ``True``): Optional wait for table value; the default or a generated value is used when omitted.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Table Rows | //table |
        """
        return self._rows(table_locator, strip_text, include_header, wait_for_table)

    @keyword("Generic Capture Table Headers")
    def generic_capture_table_headers(self, table_locator, strip_text=True, wait_for_table=True):
        """Returns the first row (headers) of a table.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.
        - ``wait_for_table`` (default ``True``): Optional wait for table value; the default or a generated value is used when omitted.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Table Headers | //table |
        """
        rows = self._rows(table_locator, strip_text, True, wait_for_table)
        return rows[0] if rows else []

    @keyword("Generic Capture Table Column")
    def generic_capture_table_column(
        self,
        table_locator,
        column_index,
        strip_text=True,
        include_header=True,
        wait_for_table=True,
    ):
        """Returns all cell values for a zero-based column index.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``wait_for_table`` (default ``True``): Optional wait for table value; the default or a generated value is used when omitted.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Table Column | //table | 0 |
        """
        rows = self._rows(table_locator, strip_text, include_header, wait_for_table)
        index = int(column_index)
        return [row[index] if index < len(row) else None for row in rows]

    @keyword("Generic Capture Table Cell Text")
    def generic_capture_table_cell_text(
        self,
        table_locator,
        row_index,
        column_index,
        strip_text=True,
        wait_for_table=True,
    ):
        """Returns the text of one cell by zero-based row and column index.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.
        - ``wait_for_table`` (default ``True``): Optional wait for table value; the default or a generated value is used when omitted.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Table Cell Text | //table | 0 | 0 |
        """
        rows = self._rows(table_locator, strip_text, True, wait_for_table)
        r, c = int(row_index), int(column_index)
        if r < 0 or r >= len(rows) or c < 0 or c >= len(rows[r]):
            self._fail(f"Table cell ({r}, {c}) is out of range for {len(rows)} rows")
        return rows[r][c]

    def _find_cell(self, table_locator, text, column_index=None, exact=False, wait_for_table=True):
        locator = self._strip_locator(table_locator)
        script = (
            "(elements,arg)=>{ if (!elements) { return null; } "
            "let table = elements; "
            "if (table.tagName !== 'TABLE') { table = (table.closest ? table.closest('table') : null) || "
            "(table.querySelector ? table.querySelector('table') : null); } "
            "if (!table) { return null; } "
            "const wanted = String(arg[0] ?? '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const exact = Boolean(arg[1]); const column = arg[2]; "
            "const rows = Array.from(table.querySelectorAll('tr')); "
            "for (let r = 0; r < rows.length; r++) { "
            "  const cells = Array.from(rows[r].querySelectorAll('th,td')); "
            "  for (let c = 0; c < cells.length; c++) { "
            "    if (column !== null && column !== undefined && column !== '' && Number(column) !== c) { continue; } "
            "    const value = String(cells[c].innerText || cells[c].textContent || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "    const matches = exact ? value === wanted : value.includes(wanted); "
            "    if (matches) { return {row: r, column: c, text: String(cells[c].innerText || cells[c].textContent || '').trim()}; } "
            "  } } return null; }"
        )
        return self.web.evaluate_javascript(
            locator,
            script,
            arg=[text, self._bool(exact), column_index],
            all_elements=False,
        )

    @keyword("Generic Click Table Cell By Text")
    def generic_click_table_cell_by_text(
        self,
        table_locator,
        text,
        column_index=None,
        exact=False,
        scroll_to_element=True,
    ):
        """Finds a table cell containing the text and clicks it via JavaScript.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``text`` (required): Visible text to locate and scroll to.
        - ``column_index`` (default ``None``): Zero-based column index.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.

        Returns:
        Result of the operation.

        Example:
        | ${result}= | Generic Click Table Cell By Text | //table | Welcome |
        """
        locator = self._strip_locator(table_locator)
        self._wait(locator, "attached", None, None)
        script = (
            "(elements,arg)=>{ if (!elements) { return null; } "
            "let table = elements; "
            "if (table.tagName !== 'TABLE') { table = (table.closest ? table.closest('table') : null) || "
            "(table.querySelector ? table.querySelector('table') : null); } "
            "if (!table) { return null; } "
            "const wanted = String(arg[0] ?? '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const exact = Boolean(arg[1]); const column = arg[2]; const scroll = Boolean(arg[3]); "
            "const rows = Array.from(table.querySelectorAll('tr')); "
            "for (let r = 0; r < rows.length; r++) { "
            "  const cells = Array.from(rows[r].querySelectorAll('th,td')); "
            "  for (let c = 0; c < cells.length; c++) { "
            "    if (column !== null && column !== undefined && column !== '' && Number(column) !== c) { continue; } "
            "    const value = String(cells[c].innerText || cells[c].textContent || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "    const matches = exact ? value === wanted : value.includes(wanted); "
            "    if (matches) { if (scroll) { cells[c].scrollIntoView({block: 'center', inline: 'center'}); } "
            "      cells[c].dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true})); "
            "      return {row: r, column: c}; } "
            "  } } return null; }"
        )
        result = self.web.evaluate_javascript(
            locator,
            script,
            arg=[text, self._bool(exact), column_index, self._bool(scroll_to_element)],
            all_elements=False,
        )
        if result is None:
            self._fail(f"Table cell containing '{text}' was not found in '{locator}'")
        return result

    @keyword("Generic Get Table Row Index")
    def generic_get_table_row_index(
        self,
        table_locator,
        text,
        column_index=None,
        exact=False,
    ):
        """Returns the zero-based row index containing the text, or -1 when not found.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``text`` (required): Visible text to locate and scroll to.
        - ``column_index`` (default ``None``): Zero-based column index.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Get Table Row Index | //table | Welcome |
        """
        found = self._find_cell(table_locator, text, column_index, exact)
        return -1 if found is None else int(found["row"])

    @keyword("Generic Assert Table Contains Row")
    def generic_assert_table_contains_row(
        self,
        table_locator,
        expected_row,
        exact_row=False,
        fail_on_error=True,
    ):
        """Asserts that a row contains all expected values (or equals them when exact_row=True).

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``expected_row`` (required): Expected row values or row count.
        - ``exact_row`` (default ``False``): Boolean flag controlling exact row.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Contains Row | //table | 1 |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=True)
        expected = [self._normalize(cell) for cell in (expected_row if isinstance(expected_row, (list, tuple)) else [expected_row])]
        found = False
        for row in rows:
            normalized = [self._normalize(cell) for cell in row]
            if self._bool(exact_row):
                if normalized == expected:
                    found = True
                    break
            elif all(any(value == cell for cell in normalized) for value in expected):
                found = True
                break
        if not found:
            message = f"Table '{table_locator}' does not contain row {expected}. Rows: {rows}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return found

    @keyword("Generic Assert Table Cell Equals")
    def generic_assert_table_cell_equals(
        self,
        table_locator,
        row_index,
        column_index,
        expected_value,
        fail_on_error=True,
    ):
        """Asserts one table cell value equals the expected text.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Cell Equals | //table | 0 | 0 | annual |
        """
        actual = self.generic_capture_table_cell_text(table_locator, row_index, column_index)
        ok = self._normalize(actual) == self._normalize(expected_value)
        if not ok:
            message = (
                f"Table cell ({row_index}, {column_index}) was '{actual}', "
                f"expected '{expected_value}'"
            )
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Assert Table Row Count")
    def generic_assert_table_row_count(
        self,
        table_locator,
        expected_count,
        include_header=True,
        fail_on_error=True,
    ):
        """Asserts the number of rows in a table.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``expected_count`` (required): Expected number of matching elements.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Row Count | //table | 2 |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        expected = int(expected_count)
        if len(rows) != expected:
            message = (
                f"Table '{table_locator}' has {len(rows)} rows, expected {expected}"
            )
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return len(rows) == expected

    @keyword("Generic Capture Table Row By Index")
    def generic_capture_table_row_by_index(self, table_locator, row_index, include_header=True):
        """Captures table row by index.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Numeric value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Table Row By Index | //table | 0 |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        index = int(row_index)
        if index < 0 or index >= len(rows):
            self._fail(f"Row index {index} is out of range for {len(rows)} rows")
        return rows[index]

    @keyword("Generic Capture Table Row By Text")
    def generic_capture_table_row_by_text(
        self,
        table_locator,
        text,
        column_index=None,
        exact=False,
    ):
        """Captures table row by text.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``text`` (required): Visible text to locate and scroll to.
        - ``column_index`` (default ``None``): Zero-based column index.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Table Row By Text | //table | Welcome |
        """
        found = self._find_cell(table_locator, text, column_index, exact)
        if found is None:
            return None
        rows = self._rows(table_locator, strip_text=True, include_header=True)
        row_index = int(found["row"])
        return rows[row_index] if 0 <= row_index < len(rows) else None

    @keyword("Generic Get Table Column Index")
    def generic_get_table_column_index(self, table_locator, header_text, exact=False, ignore_case=True):
        """Gets table column index.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``header_text`` (required): Expected table header text.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.

        Returns:
        Requested value or count from the page.

        Example:
        | ${result}= | Generic Get Table Column Index | //table | ${HEADER_TEXT} |
        """
        headers = self.generic_capture_table_headers(table_locator)
        for index, header in enumerate(headers):
            if self._match_text(header, header_text, "exact" if self._bool(exact) else "contains", ignore_case):
                return index
        return -1

    @keyword("Generic Capture Table Rows Where")
    def generic_capture_table_rows_where(
        self,
        table_locator,
        column_index,
        text,
        exact=False,
        strip_text=True,
        include_header=True,
    ):
        """Returns all rows whose given column matches the text.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``text`` (required): Visible text to locate and scroll to.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Result of the operation.

        Example:
        | ${result}= | Generic Capture Table Rows Where | //table | 0 | Welcome |
        """
        rows = self._rows(table_locator, strip_text, include_header)
        col = int(column_index)
        result = []
        for row in rows:
            if col < 0 or col >= len(row):
                continue
            if self._match_text(row[col], text, "exact" if self._bool(exact) else "contains", True):
                result.append(row)
        return result

    @keyword("Generic Capture Table Row Count")
    def generic_capture_table_row_count(self, table_locator, include_header=True):
        """Captures table row count.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Table Row Count | //table |
        """
        return len(self._rows(table_locator, strip_text=True, include_header=include_header))

    @keyword("Generic Click Table Row By Text")
    def generic_click_table_row_by_text(
        self,
        table_locator,
        text,
        column_index=None,
        exact=False,
        scroll_to_element=True,
    ):
        """Finds the first row containing the text and clicks that row.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``text`` (required): Visible text to locate and scroll to.
        - ``column_index`` (default ``None``): Zero-based column index.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Click Table Row By Text | //table | Welcome |
        """
        locator = self._strip_locator(table_locator)
        self._wait(locator, "attached", None, None)
        script = (
            "(elements,arg)=>{ if (!elements) { return null; } "
            "let table = elements; if (table.tagName !== 'TABLE') { "
            "table = (table.closest ? table.closest('table') : null) || "
            "(table.querySelector ? table.querySelector('table') : null); } "
            "if (!table) { return null; } "
            "const wanted = String(arg[0] ?? '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const exact = Boolean(arg[1]); const column = arg[2]; const scroll = Boolean(arg[3]); "
            "const rows = Array.from(table.querySelectorAll('tr')); "
            "for (let r = 0; r < rows.length; r++) { "
            "  if (column !== null && column !== undefined && column !== '') { "
            "    const cells = Array.from(rows[r].querySelectorAll('th,td')); "
            "    const cell = cells[Number(column)]; if (!cell) { continue; } "
            "    const value = String(cell.innerText || cell.textContent || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "    if (exact ? value !== wanted : !value.includes(wanted)) { continue; } "
            "  } else { "
            "    const rowText = String(rows[r].innerText || rows[r].textContent || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "    if (exact ? rowText !== wanted : !rowText.includes(wanted)) { continue; } "
            "  } "
            "  if (scroll) { rows[r].scrollIntoView({block: 'center', inline: 'center'}); } "
            "  rows[r].dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true})); "
            "  return r; } return null; }"
        )
        result = self.web.evaluate_javascript(
            locator,
            script,
            arg=[text, self._bool(exact), column_index, self._bool(scroll_to_element)],
            all_elements=False,
        )
        if result is None:
            self._fail(f"Table row containing '{text}' was not found in '{locator}'")
        return int(result)

    @keyword("Generic Capture Table Column By Header")
    def generic_capture_table_column_by_header(
        self,
        table_locator,
        header_text,
        include_header=False,
    ):
        """Captures table column by header.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``header_text`` (required): Expected table header text.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Table Column By Header | //table | ${HEADER_TEXT} |
        """
        column_index = self.generic_get_table_column_index(table_locator, header_text)
        if column_index < 0:
            self._fail(f"Column header '{header_text}' was not found in '{table_locator}'")
        return self.generic_capture_table_column(
            table_locator, column_index, include_header=include_header
        )

    @keyword("Generic Click Table Cell By Coordinates")
    def generic_click_table_cell_by_coordinates(
        self,
        table_locator,
        row_index,
        column_index,
        scroll_to_element=True,
    ):
        """Clicks table cell by coordinates.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Click Table Cell By Coordinates | //table | 0 | 0 |
        """
        locator = self._strip_locator(table_locator)
        self._wait(locator, "attached", None, None)
        script = (
            "(elements,arg)=>{ if (!elements) { return false; } "
            "let table = elements; if (table.tagName !== 'TABLE') { "
            "table = (table.closest ? table.closest('table') : null) || "
            "(table.querySelector ? table.querySelector('table') : null); } "
            "if (!table) { return false; } "
            "const rows = Array.from(table.querySelectorAll('tr')); const row = rows[Number(arg[0])]; "
            "if (!row) { return false; } const cells = Array.from(row.querySelectorAll('th,td')); "
            "const cell = cells[Number(arg[1])]; if (!cell) { return false; } "
            "if (arg[2]) { cell.scrollIntoView({block: 'center', inline: 'center'}); } "
            "cell.dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true})); return true; }"
        )
        ok = self.web.evaluate_javascript(
            locator,
            script,
            arg=[int(row_index), int(column_index), self._bool(scroll_to_element)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(
                f"Table cell ({row_index}, {column_index}) was not found in '{locator}'"
            )
        return True

    @keyword("Generic Capture Table Cell By Header")
    def generic_capture_table_cell_by_header(
        self,
        table_locator,
        row_index,
        header_text,
        include_header=True,
    ):
        """Captures table cell by header.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``header_text`` (required): Expected table header text.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Table Cell By Header | //table | 0 | ${HEADER_TEXT} |
        """
        column_index = self.generic_get_table_column_index(table_locator, header_text)
        if column_index < 0:
            self._fail(f"Column header '{header_text}' was not found in '{table_locator}'")
        effective_row = int(row_index) if self._bool(include_header) else int(row_index) + 1
        return self.generic_capture_table_cell_text(
            table_locator, effective_row, column_index
        )

    @keyword("Generic Assert Table Column Contains")
    def generic_assert_table_column_contains(
        self,
        table_locator,
        column_index,
        expected_value,
        ignore_case=True,
        include_header=False,
        fail_on_error=True,
    ):
        """Asserts table column contains.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Column Contains | //table | 0 | annual |
        """
        values = self.generic_capture_table_column(
            table_locator, column_index, include_header=include_header
        )
        ok = any(self._match_text(value, expected_value, "contains", ignore_case) for value in values)
        if not ok:
            message = (
                f"Column {column_index} in '{table_locator}' does not contain '{expected_value}'. "
                f"Values: {values}"
            )
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Assert Table Cell By Header Equals")
    def generic_assert_table_cell_by_header_equals(
        self,
        table_locator,
        row_index,
        header_text,
        expected_value,
        include_header=True,
        fail_on_error=True,
    ):
        """Asserts table cell by header equals.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``header_text`` (required): Expected table header text.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Cell By Header Equals | //table | 0 | ${HEADER_TEXT} | annual |
        """
        column_index = self.generic_get_table_column_index(table_locator, header_text)
        if column_index < 0:
            message = f"Column header '{header_text}' was not found in '{table_locator}'"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
            return False
        effective_row = int(row_index) if self._bool(include_header) else int(row_index) + 1
        return self.generic_assert_table_cell_equals(
            table_locator,
            effective_row,
            column_index,
            expected_value,
            fail_on_error=fail_on_error,
        )

    @keyword("Generic Click Table Cell By Header")
    def generic_click_table_cell_by_header(
        self,
        table_locator,
        row_index,
        header_text,
        include_header=True,
        scroll_to_element=True,
    ):
        """Clicks table cell by header.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``header_text`` (required): Expected table header text.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.

        Returns:
        Result of the click action (clicked locator or boolean, depending on the target).

        Example:
        | ${result}= | Generic Click Table Cell By Header | //table | 0 | ${HEADER_TEXT} |
        """
        column_index = self.generic_get_table_column_index(table_locator, header_text)
        if column_index < 0:
            self._fail(f"Column header '{header_text}' was not found in '{table_locator}'")
        effective_row = int(row_index) if self._bool(include_header) else int(row_index) + 1
        return self.generic_click_table_cell_by_coordinates(
            table_locator, effective_row, column_index, scroll_to_element=scroll_to_element
        )

    @keyword("Generic Capture Table Unique Column Values")
    def generic_capture_table_unique_column_values(
        self,
        table_locator,
        column_index,
        include_header=False,
    ):
        """Captures table unique column values.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Table Unique Column Values | //table | 0 |
        """
        values = self.generic_capture_table_column(
            table_locator, column_index, include_header=include_header
        )
        seen = []
        for value in values:
            if value not in seen:
                seen.append(value)
        return seen

    @keyword("Generic Click Table Header To Sort")
    def generic_click_table_header_to_sort(self, table_locator, header_text, exact=False):
        """Clicks the table header cell whose text matches, to trigger sorting.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``header_text`` (required): Expected table header text.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Click Table Header To Sort | //table | ${HEADER_TEXT} |
        """
        locator = self._strip_locator(table_locator)
        self._wait(locator, "attached", None, None)
        script = (
            "(elements,arg)=>{ if (!elements) { return false; } let table = elements; "
            "if (table.tagName !== 'TABLE') { table = (table.closest ? table.closest('table') : null) || "
            "(table.querySelector ? table.querySelector('table') : null); } if (!table) { return false; } "
            "const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); const exact = Boolean(arg[1]); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const headers = Array.from(table.querySelectorAll('thead th, tr:first-child th, tr:first-child td')); "
            "const header = headers.find((cell) => exact ? normalize(cell.textContent) === wanted : normalize(cell.textContent).includes(wanted)); "
            "if (!header) { return false; } header.scrollIntoView({block: 'center'}); header.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            locator, script, arg=[header_text, self._bool(exact)], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Table header '{header_text}' was not found in '{locator}'")
        return True

    @keyword("Generic Capture Table Column Sum")
    def generic_capture_table_column_sum(self, table_locator, column_index, include_header=False):
        """Sums numeric values in a column (non-numeric cells are ignored).

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Table Column Sum | //table | 0 |
        """
        values = self.generic_capture_table_column(
            table_locator, column_index, include_header=include_header
        )
        total = 0.0
        for value in values:
            text = str(value or "").replace(",", "").replace("%", "").replace("SAR", "").strip()
            try:
                total += float(text)
            except ValueError:
                continue
        return round(total, 2)

    @keyword("Generic Assert Table Sorted By Column")
    def generic_assert_table_sorted_by_column(
        self,
        table_locator,
        column_index,
        descending=False,
        numeric=False,
        include_header=False,
        fail_on_error=True,
    ):
        """Asserts that table rows are sorted by the given column.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``descending`` (default ``False``): Optional descending value; the default or a generated value is used when omitted.
        - ``numeric`` (default ``False``): Optional numeric value; the default or a generated value is used when omitted.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Sorted By Column | //table | 0 |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        col = int(column_index)
        values = [row[col] for row in rows if col < len(row)]
        if self._bool(numeric):
            keys = [float(str(value).replace(",", "")) for value in values]
        else:
            keys = [str(value).lower() for value in values]
        expected = sorted(keys, reverse=self._bool(descending))
        ok = keys == expected
        if not ok:
            message = (
                f"Table '{table_locator}' is not sorted by column {col} "
                f"({'descending' if self._bool(descending) else 'ascending'}). Values: {values}"
            )
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Assert Table Header Contains")
    def generic_assert_table_header_contains(
        self,
        table_locator,
        header_text,
        ignore_case=True,
        fail_on_error=True,
    ):
        """Asserts table header contains.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``header_text`` (required): Expected table header text.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Header Contains | //table | ${HEADER_TEXT} |
        """
        headers = self.generic_capture_table_headers(table_locator)
        ok = any(self._match_text(header, header_text, "contains", ignore_case) for header in headers)
        if not ok:
            message = f"Table '{table_locator}' header does not contain '{header_text}'. Headers: {headers}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok


    @keyword("Generic Capture Table Column Numeric Stats")
    def generic_capture_table_column_numeric_stats(
        self,
        table_locator,
        column_index,
        include_header=False,
    ):
        """Returns count, min, max, sum and average for numeric values in a column.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Dictionary with keys: ``count``, ``min``, ``max``, ``sum``, ``average``.

        Example:
        | ${result}= | Generic Capture Table Column Numeric Stats | //table | 0 |
        """
        values = self.generic_capture_table_column(
            table_locator, column_index, include_header=include_header
        )
        numbers = []
        for value in values:
            text = str(value or "").replace(",", "").replace("%", "").replace("SAR", "").strip()
            try:
                numbers.append(float(text))
            except ValueError:
                continue
        if not numbers:
            return {"count": 0, "min": None, "max": None, "sum": 0.0, "average": None}
        total = sum(numbers)
        return {
            "count": len(numbers),
            "min": min(numbers),
            "max": max(numbers),
            "sum": round(total, 2),
            "average": round(total / len(numbers), 2),
        }

    @keyword("Generic Assert Table Cell Contains")
    def generic_assert_table_cell_contains(
        self,
        table_locator,
        row_index,
        column_index,
        expected_substring,
        include_header=True,
        ignore_case=True,
        fail_on_error=True,
    ):
        """Asserts a table cell contains the expected text.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``expected_substring`` (required): Substring expected in the value.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Cell Contains | //table | 0 | 0 | Welcome |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        r, c = int(row_index), int(column_index)
        if r < 0 or r >= len(rows) or c < 0 or c >= len(rows[r]):
            message = f"Table cell ({r}, {c}) is out of range for {len(rows)} rows"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
            return False
        actual = str(rows[r][c] or "")
        expected = str(expected_substring)
        ok = self._match_text(actual, expected, "contains", ignore_case)
        if not ok:
            message = f"Table cell ({r}, {c}) was '{actual}', expected to contain '{expected}'"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok


    @keyword("Generic Assert Table Cell Matches Regex")
    def generic_assert_table_cell_matches_regex(
        self,
        table_locator,
        row_index,
        column_index,
        pattern,
        include_header=True,
        ignore_case=False,
        fail_on_error=True,
    ):
        """Asserts a table cell matches a regular expression.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``pattern`` (required): Regular expression pattern.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Cell Matches Regex | //table | 0 | 0 | .* |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        r, c = int(row_index), int(column_index)
        if r < 0 or r >= len(rows) or c < 0 or c >= len(rows[r]):
            message = f"Table cell ({r}, {c}) is out of range for {len(rows)} rows"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
            return False
        actual = str(rows[r][c] or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is not None
        if not ok:
            message = f"Table cell ({r}, {c}) was '{actual}', did not match regex '{pattern}'"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok


    @keyword("Generic Capture Table Column Empty Count")
    def generic_capture_table_column_empty_count(self, table_locator, column_index, include_header=False):
        """Returns the number of empty cells in a table column.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Table Column Empty Count | //table | 0 |
        """
        values = self.generic_capture_table_column(
            table_locator, column_index, include_header=include_header
        )
        return sum(1 for value in values if value is None or str(value).strip() == "")

    @keyword("Generic Capture Table Cell By Row Text And Header")
    def generic_capture_table_cell_by_row_text_and_header(
        self,
        table_locator,
        row_text,
        header_text,
        exact=False,
    ):
        """Returns the cell value where a row matches row_text and a column matches header_text.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_text`` (required): Text identifying the table row.
        - ``header_text`` (required): Expected table header text.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Table Cell By Row Text And Header | //table | Total | ${HEADER_TEXT} |
        """
        headers = self.generic_capture_table_headers(table_locator, strip_text=True)
        header_index = None
        for index, header in enumerate(headers):
            if self._match_text(header, header_text, "exact" if self._bool(exact) else "contains", True):
                header_index = index
                break
        if header_index is None:
            self._fail(f"Header '{header_text}' was not found in table '{table_locator}'. Headers: {headers}")
        rows = self._rows(table_locator, strip_text=True, include_header=False)
        for row in rows:
            if any(self._match_text(cell, row_text, "exact" if self._bool(exact) else "contains", True) for cell in row):
                return row[header_index] if header_index < len(row) else None
        self._fail(f"Row containing '{row_text}' was not found in table '{table_locator}'")


    @keyword("Generic Assert Table Cell Greater Than")
    def generic_assert_table_cell_greater_than(
        self,
        table_locator,
        row_index,
        column_index,
        expected_value,
        include_header=True,
        fail_on_error=True,
    ):
        """Asserts a numeric table cell is greater than expected_value.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Cell Greater Than | //table | 0 | 0 | annual |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        r, c = int(row_index), int(column_index)
        if r < 0 or r >= len(rows) or c < 0 or c >= len(rows[r]):
            message = f"Table cell ({r}, {c}) is out of range for {len(rows)} rows"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
            return False
        raw = str(rows[r][c] or "").replace(",", "").replace("%", "").replace("SAR", "").strip()
        try:
            actual = float(raw)
            expected = float(str(expected_value).replace(",", "").strip())
            ok = actual > expected
            message = f"Table cell ({r}, {c}) was {actual}, expected greater than {expected}"
        except ValueError:
            ok = False
            message = f"Table cell ({r}, {c}) value '{raw}' is not numeric"
        if not ok:
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Assert Table Cell Less Than")
    def generic_assert_table_cell_less_than(
        self,
        table_locator,
        row_index,
        column_index,
        expected_value,
        include_header=True,
        fail_on_error=True,
    ):
        """Asserts a numeric table cell is less than expected_value.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Cell Less Than | //table | 0 | 0 | annual |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        r, c = int(row_index), int(column_index)
        if r < 0 or r >= len(rows) or c < 0 or c >= len(rows[r]):
            message = f"Table cell ({r}, {c}) is out of range for {len(rows)} rows"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
            return False
        raw = str(rows[r][c] or "").replace(",", "").replace("%", "").replace("SAR", "").strip()
        try:
            actual = float(raw)
            expected = float(str(expected_value).replace(",", "").strip())
            ok = actual < expected
            message = f"Table cell ({r}, {c}) was {actual}, expected less than {expected}"
        except ValueError:
            ok = False
            message = f"Table cell ({r}, {c}) value '{raw}' is not numeric"
        if not ok:
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok


    @keyword("Generic Capture Table Footer Cells")
    def generic_capture_table_footer_cells(self, table_locator, strip_text=True, wait_for_table=True):
        """Returns footer rows of a table as a list of cell text lists.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.
        - ``wait_for_table`` (default ``True``): Optional wait for table value; the default or a generated value is used when omitted.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Table Footer Cells | //table |
        """
        locator = self._strip_locator(table_locator)
        if self._bool(wait_for_table):
            self._wait_ready(locator, True)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const root = elements; if (!root) { return []; } "
            "return Array.from(root.querySelectorAll('tfoot tr')).map((row) => Array.from(row.querySelectorAll('th, td')).map((cell) => { "
            "let text = String(cell.innerText || cell.textContent || ''); if (arg[0]) { text = text.replace(/\\s+/g, ' ').trim(); } return text; })); }",
            arg=[self._bool(strip_text)],
            all_elements=False,
        )
        return [[str(cell) for cell in row] for row in (result or [])]


    @keyword("Generic Assert Table Column All Non Empty")
    def generic_assert_table_column_all_non_empty(
        self,
        table_locator,
        column_index,
        include_header=False,
        fail_on_error=True,
    ):
        """Asserts every body row has a non-empty value in the given column.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Column All Non Empty | //table | 0 |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        column = int(column_index)
        empty_rows = []
        for index, row in enumerate(rows):
            if column >= len(row) or row[column] is None or str(row[column]).strip() == "":
                empty_rows.append(index)
        ok = len(empty_rows) == 0
        if not ok:
            message = f"Table '{table_locator}' column {column} has empty cells at row indexes: {empty_rows}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok


    @keyword("Generic Assert Table Column All Numeric")
    def generic_assert_table_column_all_numeric(
        self,
        table_locator,
        column_index,
        include_header=False,
        fail_on_error=True,
    ):
        """Asserts every body row has a numeric value in the given column.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Table Column All Numeric | //table | 0 |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        column = int(column_index)
        non_numeric_rows = []
        for index, row in enumerate(rows):
            if column >= len(row):
                non_numeric_rows.append(index)
                continue
            raw = str(row[column] or "").replace(",", "").replace("%", "").replace("SAR", "").strip()
            try:
                float(raw)
            except ValueError:
                non_numeric_rows.append(index)
        ok = len(non_numeric_rows) == 0
        if not ok:
            message = f"Table '{table_locator}' column {column} has non-numeric cells at row indexes: {non_numeric_rows}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok


    @keyword("Generic Capture Table Column Duplicate Values")
    def generic_capture_table_column_duplicate_values(
        self,
        table_locator,
        column_index,
        include_header=False,
    ):
        """Returns values that appear more than once in the given table column.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Table Column Duplicate Values | //table | 0 |
        """
        values = self.generic_capture_table_column(
            table_locator, column_index, include_header=include_header
        )
        counts = {}
        order = []
        for value in values:
            text = "" if value is None else str(value).strip()
            if text == "":
                continue
            if text not in counts:
                counts[text] = 0
                order.append(text)
            counts[text] += 1
        return [text for text in order if counts[text] > 1]


    @keyword("Generic Assert Table Column Has No Duplicates")
    def generic_assert_table_column_has_no_duplicates(
        self,
        table_locator,
        column_index,
        include_header=False,
        fail_on_error=True,
    ):
        """Asserts a table column has no duplicate non-empty values.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the column contains no duplicate non-empty values.

        Example:
        | ${result}= | Generic Assert Table Column Has No Duplicates | //table | 0 |
        """
        duplicates = self.generic_capture_table_column_duplicate_values(
            table_locator, column_index, include_header=include_header
        )
        ok = len(duplicates) == 0
        if not ok:
            message = f"Table '{table_locator}' column {column_index} has duplicate values: {duplicates}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok


    @keyword("Generic Capture Table Cell Link Href")
    def generic_capture_table_cell_link_href(self, table_locator, row_index, column_index, include_header=True):
        """Returns the href of a link inside a table cell, or empty string when none exists.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        String href of the first link in the cell, or an empty string when no link exists.

        Example:
        | ${result}= | Generic Capture Table Cell Link Href | //table | 0 | 0 |
        """
        locator = self._strip_locator(table_locator)
        script = (
            "(elements,arg)=>{ const root = elements; if (!root) { return ''; } "
            "let rows = Array.from(root.querySelectorAll('tr')); if (!arg[2] && rows.length && rows[0].querySelector('th')) { rows = rows.slice(1); } "
            "const row = rows[Number(arg[0])]; if (!row) { return ''; } const cells = row.querySelectorAll('th, td'); const cell = cells[Number(arg[1])]; "
            "if (!cell) { return ''; } const link = cell.querySelector('a[href]'); return link ? String(link.getAttribute('href') || '') : ''; }"
        )
        result = self.web.evaluate_javascript(
            locator, script, arg=[int(row_index), int(column_index), self._bool(include_header)], all_elements=False
        )
        return str(result or "")

    @keyword("Generic Assert Table Cell Empty")
    def generic_assert_table_cell_empty(self, table_locator, row_index, column_index, include_header=True, fail_on_error=True):
        """Asserts a table cell exists and is empty.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the cell exists and is empty.

        Example:
        | ${result}= | Generic Assert Table Cell Empty | //table | 0 | 0 |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        r, c = int(row_index), int(column_index)
        if r < 0 or r >= len(rows) or c < 0 or c >= len(rows[r]):
            message = f"Table cell ({r}, {c}) is out of range for {len(rows)} rows"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
            return False
        value = rows[r][c]
        ok = value is None or str(value).strip() == ""
        if not ok:
            message = f"Table cell ({r}, {c}) was '{value}', expected empty"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok



    @keyword("Generic Capture Table Cell Attribute")
    def generic_capture_table_cell_attribute(self, table_locator, row_index, column_index, attribute_name, include_header=True):
        """Returns the value of an HTML attribute on a table cell.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``attribute_name`` (required): HTML attribute name to read from the cell.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        String attribute value, or an empty string when the cell/attribute does not exist.

        Example:
        | ${result}= | Generic Capture Table Cell Attribute | //table | 0 | 0 | colspan |
        """
        locator = self._strip_locator(table_locator)
        script = (
            "(elements,arg)=>{ const root = elements; if (!root) { return ''; } "
            "let rows = Array.from(root.querySelectorAll('tr')); if (!arg[2] && rows.length && rows[0].querySelector('th')) { rows = rows.slice(1); } "
            "const row = rows[Number(arg[0])]; if (!row) { return ''; } const cells = row.querySelectorAll('th, td'); const cell = cells[Number(arg[1])]; "
            "if (!cell) { return ''; } return String(cell.getAttribute(String(arg[3])) || ''); }"
        )
        result = self.web.evaluate_javascript(
            locator,
            script,
            arg=[int(row_index), int(column_index), self._bool(include_header), str(attribute_name)],
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Assert Table Cell Has Link")
    def generic_assert_table_cell_has_link(self, table_locator, row_index, column_index, include_header=True, fail_on_error=True):
        """Asserts a table cell within range contains a link with an href.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the cell exists and contains an anchor with an href.

        Example:
        | ${result}= | Generic Assert Table Cell Has Link | //table | 0 | 1 |
        """
        locator = self._strip_locator(table_locator)
        script = (
            "(elements,arg)=>{ const root = elements; if (!root) { return false; } "
            "let rows = Array.from(root.querySelectorAll('tr')); if (!arg[2] && rows.length && rows[0].querySelector('th')) { rows = rows.slice(1); } "
            "const row = rows[Number(arg[0])]; if (!row) { return false; } const cells = row.querySelectorAll('th, td'); const cell = cells[Number(arg[1])]; "
            "return Boolean(cell && cell.querySelector('a[href]')); }"
        )
        ok = self._bool(self.web.evaluate_javascript(
            locator,
            script,
            arg=[int(row_index), int(column_index), self._bool(include_header)],
            all_elements=False,
        ))
        if not ok:
            message = f"Table cell ({row_index}, {column_index}) in '{locator}' has no link"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok



    @keyword("Generic Capture Table Cell Text Length")
    def generic_capture_table_cell_text_length(self, table_locator, row_index, column_index, include_header=True):
        """Returns the character length of a table cell's stripped text.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Integer character length of the cell text.

        Example:
        | ${result}= | Generic Capture Table Cell Text Length | //table | 0 | 0 |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        r, c = int(row_index), int(column_index)
        if r < 0 or r >= len(rows) or c < 0 or c >= len(rows[r]):
            self._fail(f"Table cell ({r}, {c}) is out of range for {len(rows)} rows")
        return len(str(rows[r][c] or ""))

    @keyword("Generic Assert Table Has Footer")
    def generic_assert_table_has_footer(self, table_locator, fail_on_error=True):
        """Asserts a table has a footer row (``<tfoot>`` or a final header-style footer row).

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the table has a footer row.

        Example:
        | ${result}= | Generic Assert Table Has Footer | //table |
        """
        locator = self._strip_locator(table_locator)
        script = (
            "(elements,arg)=>{ const root = elements; if (!root) { return false; } "
            "if (root.querySelector('tfoot')) { return true; } const rows = Array.from(root.querySelectorAll('tr')); "
            "if (rows.length < 2) { return false; } const last = rows[rows.length - 1]; "
            "const cells = Array.from(last.children); return cells.length > 0 && cells.every((cell) => cell.tagName === 'TH' || cell.getAttribute('scope') === 'row'); }"
        )
        ok = self._bool(self.web.evaluate_javascript(locator, script, all_elements=False))
        if not ok:
            message = f"Table '{locator}' has no footer row"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok



    @keyword("Generic Capture Table Column Average")
    def generic_capture_table_column_average(self, table_locator, column_index, include_header=False):
        """Returns the average of numeric values in a table column, or None when no numbers exist.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Numeric average rounded to 2 decimals, or ``None`` when the column has no numeric values.

        Example:
        | ${result}= | Generic Capture Table Column Average | //table | 2 |
        """
        stats = self.generic_capture_table_column_numeric_stats(table_locator, column_index, include_header=include_header)
        return stats.get("average")

    @keyword("Generic Assert Table Cell Less Than Or Equal")
    def generic_assert_table_cell_less_than_or_equal(self, table_locator, row_index, column_index, expected_value, include_header=True, fail_on_error=True):
        """Asserts a numeric table cell is less than or equal to expected_value.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``expected_value`` (required): Maximum allowed numeric value.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the numeric cell value is less than or equal to the expected value.

        Example:
        | ${result}= | Generic Assert Table Cell Less Than Or Equal | //table | 1 | 2 | 100 |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        r, c = int(row_index), int(column_index)
        if r < 0 or r >= len(rows) or c < 0 or c >= len(rows[r]):
            message = f"Table cell ({r}, {c}) is out of range for {len(rows)} rows"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
            return False
        raw = str(rows[r][c] or "").replace(",", "").replace("%", "").replace("SAR", "").strip()
        try:
            actual = float(raw)
            expected = float(str(expected_value).replace(",", "").strip())
            ok = actual <= expected
            message = f"Table cell ({r}, {c}) was {actual}, expected less than or equal to {expected}"
        except ValueError:
            ok = False
            message = f"Table cell ({r}, {c}) value '{raw}' is not numeric"
        if not ok:
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok



    @keyword("Generic Capture Table Column Median")
    def generic_capture_table_column_median(self, table_locator, column_index, include_header=False):
        """Returns the median of numeric values in a table column, or None when no numbers exist.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Median numeric value, or ``None`` when the column has no numeric values.

        Example:
        | ${result}= | Generic Capture Table Column Median | //table | 2 |
        """
        values = self.generic_capture_table_column(table_locator, column_index, include_header=include_header)
        numbers = []
        for value in values:
            text = str(value or "").replace(",", "").replace("%", "").replace("SAR", "").strip()
            try:
                numbers.append(float(text))
            except ValueError:
                continue
        if not numbers:
            return None
        numbers.sort()
        mid = len(numbers) // 2
        if len(numbers) % 2 == 1:
            return round(numbers[mid], 2)
        return round((numbers[mid - 1] + numbers[mid]) / 2.0, 2)

    @keyword("Generic Assert Table Has Header")
    def generic_assert_table_has_header(self, table_locator, fail_on_error=True):
        """Asserts a table has a header row (``<thead>`` or first row containing ``<th>``).

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the table has a header row.

        Example:
        | ${result}= | Generic Assert Table Has Header | //table |
        """
        locator = self._strip_locator(table_locator)
        script = (
            "(elements,arg)=>{ const root = elements; if (!root) { return false; } "
            "if (root.querySelector('thead')) { return true; } const first = root.querySelector('tr'); "
            "return Boolean(first && first.querySelector('th')); }"
        )
        ok = self._bool(self.web.evaluate_javascript(locator, script, all_elements=False))
        if not ok:
            message = f"Table '{locator}' has no header row"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok



    @keyword("Generic Capture Table Column Standard Deviation")
    def generic_capture_table_column_standard_deviation(self, table_locator, column_index, include_header=False):
        """Returns the population standard deviation of numeric values in a table column.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Numeric standard deviation rounded to 2 decimals, or ``None`` when no numeric values exist.

        Example:
        | ${result}= | Generic Capture Table Column Standard Deviation | //table | 2 |
        """
        values = self.generic_capture_table_column(table_locator, column_index, include_header=include_header)
        numbers = []
        for value in values:
            text = str(value or "").replace(",", "").replace("%", "").replace("SAR", "").strip()
            try:
                numbers.append(float(text))
            except ValueError:
                continue
        if not numbers:
            return None
        mean = sum(numbers) / len(numbers)
        variance = sum((n - mean) ** 2 for n in numbers) / len(numbers)
        return round(variance ** 0.5, 2)

    @keyword("Generic Capture Table Row Cell Count")
    def generic_capture_table_row_cell_count(self, table_locator, row_index, include_header=True):
        """Returns the number of cells in a table row.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Integer number of cells in the row.

        Example:
        | ${result}= | Generic Capture Table Row Cell Count | //table | 0 |
        """
        rows = self._rows(table_locator, strip_text=True, include_header=include_header)
        r = int(row_index)
        if r < 0 or r >= len(rows):
            self._fail(f"Table row {r} is out of range for {len(rows)} rows")
        return len(rows[r])



    @keyword("Generic Capture Table Column Min Value")
    def generic_capture_table_column_min_value(self, table_locator, column_index, include_header=False):
        """Returns the minimum numeric value in a table column, or None when none exist.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Minimum numeric value, or ``None`` when the column has no numeric values.

        Example:
        | ${result}= | Generic Capture Table Column Min Value | //table | 2 |
        """
        return self.generic_capture_table_column_numeric_stats(table_locator, column_index, include_header=include_header).get("min")

    @keyword("Generic Capture Table Column Max Value")
    def generic_capture_table_column_max_value(self, table_locator, column_index, include_header=False):
        """Returns the maximum numeric value in a table column, or None when none exist.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Maximum numeric value, or ``None`` when the column has no numeric values.

        Example:
        | ${result}= | Generic Capture Table Column Max Value | //table | 2 |
        """
        return self.generic_capture_table_column_numeric_stats(table_locator, column_index, include_header=include_header).get("max")



    @keyword("Generic Capture Table Column Range")
    def generic_capture_table_column_range(self, table_locator, column_index, include_header=False):
        """Returns the numeric range (max minus min) of a table column, or None when unavailable.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Numeric range value, or ``None`` when the column has no numeric values.

        Example:
        | ${result}= | Generic Capture Table Column Range | //table | 2 |
        """
        stats = self.generic_capture_table_column_numeric_stats(table_locator, column_index, include_header=include_header)
        if stats.get("min") is None or stats.get("max") is None:
            return None
        return round(float(stats["max"]) - float(stats["min"]), 2)

    @keyword("Generic Capture Table Column Numeric Count")
    def generic_capture_table_column_numeric_count(self, table_locator, column_index, include_header=False):
        """Returns the count of numeric values in a table column.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Integer count of numeric values in the column.

        Example:
        | ${result}= | Generic Capture Table Column Numeric Count | //table | 2 |
        """
        stats = self.generic_capture_table_column_numeric_stats(table_locator, column_index, include_header=include_header)
        return int(stats.get("count", 0) or 0)



    @keyword("Generic Assert Table Column Has Duplicates")
    def generic_assert_table_column_has_duplicates(self, table_locator, column_index, include_header=False, fail_on_error=True):
        """Asserts a table column contains at least one duplicate non-empty value.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the column contains duplicate values.

        Example:
        | ${result}= | Generic Assert Table Column Has Duplicates | //table | 0 |
        """
        duplicates = self.generic_capture_table_column_duplicate_values(
            table_locator, column_index, include_header=include_header
        )
        ok = len(duplicates) > 0
        if not ok:
            message = f"Table '{table_locator}' column {column_index} has no duplicate values"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Assert Table Cell Not Empty")
    def generic_assert_table_cell_not_empty(self, table_locator, row_index, column_index, include_header=True, fail_on_error=True):
        """Asserts a table cell exists and contains non-empty text.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``row_index`` (required): Zero-based row index (after header handling).
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the cell exists and has non-empty text.

        Example:
        | ${result}= | Generic Assert Table Cell Not Empty | //table | 1 | 0 |
        """
        rows = self._rows(table_locator, True, self._bool(include_header), True)
        r, c = int(row_index), int(column_index)
        if r < 0 or r >= len(rows) or c < 0 or c >= len(rows[r]):
            ok = False
            message = f"Table cell ({r}, {c}) is out of range for {len(rows)} row(s)"
        else:
            actual = "" if rows[r][c] is None else str(rows[r][c]).strip()
            ok = actual != ""
            message = f"Table cell ({r}, {c}) is empty"
        if not ok:
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok



    @keyword("Generic Assert Table Column All Empty")
    def generic_assert_table_column_all_empty(self, table_locator, column_index, include_header=False, fail_on_error=True):
        """Asserts a table column has no non-empty values.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when all values in the column are empty.

        Example:
        | ${result}= | Generic Assert Table Column All Empty | //table | 3 |
        """
        values = self.generic_capture_table_column(
            table_locator, column_index, include_header=include_header
        )
        non_empty = ["" if value is None else str(value).strip() for value in values if str(value or "").strip() != ""]
        ok = len(non_empty) == 0
        if not ok:
            message = f"Table '{table_locator}' column {column_index} has non-empty values: {non_empty[:5]}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Assert Table Column Numeric Count At Least")
    def generic_assert_table_column_numeric_count_at_least(self, table_locator, column_index, minimum_count, include_header=False, fail_on_error=True):
        """Asserts a table column contains at least the minimum count of numeric values.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``minimum_count`` (required): Minimum number of numeric values required.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the column has at least the minimum numeric values.

        Example:
        | ${result}= | Generic Assert Table Column Numeric Count At Least | //table | 2 | 3 |
        """
        stats = self.generic_capture_table_column_numeric_stats(
            table_locator, column_index, include_header=include_header
        )
        actual = int(stats.get("count", 0) or 0)
        ok = actual >= int(minimum_count)
        if not ok:
            message = f"Table '{table_locator}' column {column_index} has {actual} numeric value(s), expected at least {minimum_count}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok



    @keyword("Generic Capture Table Column Unique Count")
    def generic_capture_table_column_unique_count(self, table_locator, column_index, include_header=False):
        """Returns the count of unique values in a table column.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Integer count of unique column values.

        Example:
        | ${result}= | Generic Capture Table Column Unique Count | //table | 0 |
        """
        return len(self.generic_capture_table_unique_column_values(
            table_locator, column_index, include_header=include_header
        ))

    @keyword("Generic Capture Table Column Non Empty Count")
    def generic_capture_table_column_non_empty_count(self, table_locator, column_index, include_header=False):
        """Returns the count of non-empty values in a table column.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.

        Returns:
        Integer count of non-empty column values.

        Example:
        | ${result}= | Generic Capture Table Column Non Empty Count | //table | 0 |
        """
        values = self.generic_capture_table_column(
            table_locator, column_index, include_header=include_header
        )
        return sum(1 for value in values if str(value or "").strip() != "")



    @keyword("Generic Assert Table Column Unique Count At Least")
    def generic_assert_table_column_unique_count_at_least(self, table_locator, column_index, minimum_count, include_header=False, fail_on_error=True):
        """Asserts a table column has at least the minimum number of unique values.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``minimum_count`` (required): Minimum number of unique values required.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the column has enough unique values.

        Example:
        | ${result}= | Generic Assert Table Column Unique Count At Least | //table | 0 | 3 |
        """
        actual = self.generic_capture_table_column_unique_count(table_locator, column_index, include_header=include_header)
        ok = actual >= int(minimum_count)
        if not ok:
            message = f"Table '{table_locator}' column {column_index} has {actual} unique value(s), expected at least {minimum_count}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Assert Table Column Non Empty Count At Least")
    def generic_assert_table_column_non_empty_count_at_least(self, table_locator, column_index, minimum_count, include_header=False, fail_on_error=True):
        """Asserts a table column has at least the minimum number of non-empty values.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``minimum_count`` (required): Minimum number of non-empty values required.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the column has enough non-empty values.

        Example:
        | ${result}= | Generic Assert Table Column Non Empty Count At Least | //table | 0 | 2 |
        """
        actual = self.generic_capture_table_column_non_empty_count(table_locator, column_index, include_header=include_header)
        ok = actual >= int(minimum_count)
        if not ok:
            message = f"Table '{table_locator}' column {column_index} has {actual} non-empty value(s), expected at least {minimum_count}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok



    @keyword("Generic Assert Table Column Empty Count At Most")
    def generic_assert_table_column_empty_count_at_most(self, table_locator, column_index, maximum_count, include_header=False, fail_on_error=True):
        """Asserts a table column has at most the maximum number of empty values.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``column_index`` (required): Zero-based column index.
        - ``maximum_count`` (required): Maximum allowed number of empty values.
        - ``include_header`` (default ``False``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the column has at most the maximum empty values.

        Example:
        | ${result}= | Generic Assert Table Column Empty Count At Most | //table | 0 | 1 |
        """
        values = self.generic_capture_table_column(
            table_locator, column_index, include_header=include_header
        )
        actual = sum(1 for value in values if str(value or "").strip() == "")
        ok = actual <= int(maximum_count)
        if not ok:
            message = f"Table '{table_locator}' column {column_index} has {actual} empty value(s), expected at most {maximum_count}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Assert Table Row Count At Most")
    def generic_assert_table_row_count_at_most(self, table_locator, maximum_count, include_header=True, fail_on_error=True):
        """Asserts a table has at most the maximum number of rows.

        Arguments:
        - ``table_locator`` (required): XPath or CSS selector for the table element.
        - ``maximum_count`` (required): Maximum allowed number of rows.
        - ``include_header`` (default ``True``): When ``False``, ignore the header row; when ``True``, count it as row 0.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the table row count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Table Row Count At Most | //table | 10 |
        """
        rows = self._rows(table_locator, True, self._bool(include_header), True)
        actual = len(rows)
        ok = actual <= int(maximum_count)
        if not ok:
            message = f"Table '{table_locator}' has {actual} row(s), expected at most {maximum_count}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

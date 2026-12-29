from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericUploaders(GenericSupport):
    """Generic file upload keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    @keyword("Generic Upload File")
    def generic_upload_file(
        self,
        element_locator,
        file_path,
        scroll_to_element=True,
        wait_for_element_state=True,
        custom_parent_locator=None,
    ):
        """Uploads file.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``file_path`` (required): Path to the file whose content should be read or uploaded.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``custom_parent_locator`` (default ``None``): XPath or CSS selector for the custom parent element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Upload File | //div | /tmp/data.yaml |
        """
        locator = self._strip_locator(element_locator)
        parent = (
            self._strip_locator(custom_parent_locator)
            if custom_parent_locator is not None
            else f"{locator}/.."
        )
        self._wait_ready(parent, wait_for_element_state)
        self._scroll_if_needed(parent, scroll_to_element)
        self.web.upload_file(locator, file_path)

    @keyword("Generic Upload Multiple Files")
    def generic_upload_multiple_files(
        self,
        element_locator,
        file_paths,
        scroll_to_element=True,
        wait_for_element_state=True,
        custom_parent_locator=None,
    ):
        """Uploads multiple files.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``file_paths`` (required): List of file paths to upload or read.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``custom_parent_locator`` (default ``None``): XPath or CSS selector for the custom parent element.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Upload Multiple Files | //div | /tmp/a.txt |
        """
        if isinstance(file_paths, str):
            paths = [line.strip() for line in file_paths.splitlines() if line.strip()]
        else:
            paths = [str(path) for path in file_paths]
        if not paths:
            self._fail("No file paths provided for upload")
        locator = self._strip_locator(element_locator)
        parent = (
            self._strip_locator(custom_parent_locator)
            if custom_parent_locator is not None
            else f"{locator}/.."
        )
        self._wait_ready(parent, wait_for_element_state)
        self._scroll_if_needed(parent, scroll_to_element)
        self.web.upload_file(locator, paths)

    @keyword("Generic Clear Upload Field")
    def generic_clear_upload_field(self, element_locator, scroll_to_element=True):
        """Clears upload field.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Clear Upload Field | //div |
        """
        locator = self._strip_locator(element_locator)
        self._scroll_if_needed(locator, scroll_to_element)
        self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } "
            "try { elements.value = ''; elements.dispatchEvent(new Event('input', {bubbles: true})); "
            "elements.dispatchEvent(new Event('change', {bubbles: true})); return true; } "
            "catch (e) { return false; } }",
            all_elements=False,
        )

    @keyword("Generic Verify File Selected")
    def generic_verify_file_selected(
        self,
        element_locator,
        expected_file_name=None,
        fail_on_error=True,
    ):
        """Verifies file selected.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_file_name`` (default ``None``): Expected file name used for comparison.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Result of the operation.

        Example:
        | ${result}= | Generic Verify File Selected | //div |
        """
        locator = self._strip_locator(element_locator)
        names = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files) { return []; } "
            "return Array.from(elements.files).map((file) => file.name); }",
            all_elements=False,
        )
        names = list(names or [])
        if expected_file_name is None:
            ok = len(names) > 0
        else:
            ok = any(str(name) == str(expected_file_name) for name in names)
        if not ok and self._bool(fail_on_error):
            self._fail(
                f"No matching file selected for '{locator}'. Found: {names}; expected: {expected_file_name}"
            )
        return ok


    @keyword("Generic Capture Upload Field Info")
    def generic_capture_upload_field_info(self, element_locator):
        """Returns accept, multiple, required and selected-file metadata for a file input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Upload Field Info | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } const files = elements.files ? Array.from(elements.files) : []; "
            "return { accept: elements.getAttribute('accept') || '', multiple: Boolean(elements.multiple), required: Boolean(elements.required), "
            "disabled: Boolean(elements.disabled), capture: elements.getAttribute('capture') || '', files_count: files.length, "
            "file_names: files.map((file) => file.name) }; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Upload File By Label")
    def generic_upload_file_by_label(self, label_text, file_path, exact=False):
        """Uploads a file to an input associated with a label containing the given text.

        Arguments:
        - ``label_text`` (required): Visible label text.
        - ``file_path`` (required): Path to the file whose content should be read or uploaded.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Upload File By Label | Email | /tmp/data.yaml |
        """
        literal = self._xpath_literal(str(label_text))
        match = f"normalize-space(.)={literal}" if self._bool(exact) else f"contains(normalize-space(.),{literal})"
        locator = (
            f"(//label[{match}]//input[@type='file']) | "
            f"(//label[{match}]/following-sibling::*[1][self::input[@type='file']]) | "
            f"(//input[@type='file'][@id=(//label[{match}]/@for)])"
        )
        self.generic_upload_file(
            locator,
            file_path,
            scroll_to_element=False,
            wait_for_element_state=False,
        )
        return True

    @keyword("Generic Capture Selected Upload Files")
    def generic_capture_selected_upload_files(self, element_locator):
        """Returns metadata (name, size, type) for files selected in a file input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Selected Upload Files | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files) { return []; } "
            "return Array.from(elements.files).map((file) => ({ name: file.name, size_bytes: file.size, type: file.type || '' })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert Upload Field Accepts")
    def generic_assert_upload_field_accepts(self, element_locator, expected_type, fail_on_error=True):
        """Asserts a file input accepts a given extension or MIME pattern (empty accept = any).

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``expected_type`` (required): Expected element or input type.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Upload Field Accepts | //div | text |
        """
        locator = self._strip_locator(element_locator)
        accept = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } return String(elements.getAttribute('accept') || ''); }",
            all_elements=False,
        )
        if accept is None:
            ok = False
            message = f"Upload field '{locator}' was not found"
        elif not str(accept).strip():
            ok = True
            message = ""
        else:
            tokens = [token.strip().lower() for token in str(accept).split(",") if token.strip()]
            wanted = str(expected_type).strip().lower()
            ok = any(
                token == wanted
                or token == "*/*"
                or (token.endswith("/*") and wanted.startswith(token[:-1]))
                or (wanted.startswith(".") and token == wanted)
                for token in tokens
            )
            message = f"Upload field '{locator}' accept='{accept}' does not accept '{expected_type}'"
        if not ok and self._bool(fail_on_error):
            self._fail(message)
        return ok


    @keyword("Generic Assert Upload Field Multiple")
    def generic_assert_upload_field_multiple(self, element_locator, fail_on_error=True):
        """Asserts a file input allows selecting multiple files.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Upload Field Multiple | //div |
        """
        locator = self._strip_locator(element_locator)
        multiple = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } return Boolean(elements.multiple); }",
            all_elements=False,
        )
        ok = self._bool(multiple)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{locator}' does not allow multiple files")
        return ok


    @keyword("Generic Upload Files From Directory")
    def generic_upload_files_from_directory(self, element_locator, directory_path, pattern="*", wait_for_element_state=False):
        """Uploads all files matching pattern from a local directory.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``directory_path`` (required): Filesystem directory path.
        - ``pattern`` (default ``'*'``): Regular expression pattern.
        - ``wait_for_element_state`` (default ``False``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        None or list of uploaded files.

        Example:
        | ${result}= | Generic Upload Files From Directory | //div | /tmp/output |
        """
        import glob as glob_module
        import os
        directory = str(directory_path)
        if not os.path.isdir(directory):
            self._fail(f"Directory does not exist: {directory}")
        paths = sorted(
            path for path in glob_module.glob(os.path.join(directory, str(pattern)))
            if os.path.isfile(path)
        )
        if not paths:
            self._fail(f"No files matching '{pattern}' found in '{directory}'")
        self.generic_upload_multiple_files(
            element_locator,
            paths,
            scroll_to_element=False,
            wait_for_element_state=wait_for_element_state,
        )
        return paths


    @keyword("Generic Assert No File Selected")
    def generic_assert_no_file_selected(self, element_locator, fail_on_error=True):
        """Asserts a file input currently has no selected files.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert No File Selected | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } const files = elements.files ? elements.files.length : 0; return files === 0; }",
            all_elements=False,
        )
        ok = self._bool(result)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{locator}' has one or more files selected")
        return ok


    @keyword("Generic Clear Upload Field By Label")
    def generic_clear_upload_field_by_label(self, label_text, exact=False):
        """Clears the file input associated with a label containing the given text.

        Arguments:
        - ``label_text`` (required): Visible label text.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Clear Upload Field By Label | Email |
        """
        literal = self._xpath_literal(str(label_text))
        match = f"normalize-space(.)={literal}" if self._bool(exact) else f"contains(normalize-space(.),{literal})"
        locator = (
            f"(//label[{match}]//input[@type='file']) | "
            f"(//label[{match}]/following-sibling::*[1][self::input[@type='file']]) | "
            f"(//input[@type='file'][@id=(//label[{match}]/@for)])"
        )
        self.generic_clear_upload_field(locator, scroll_to_element=False)
        return True


    @keyword("Generic Assert Upload Field Required")
    def generic_assert_upload_field_required(self, element_locator, fail_on_error=True):
        """Asserts a file input is marked as required.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Upload Field Required | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } return Boolean(elements.required) || elements.getAttribute('aria-required') === 'true'; }",
            all_elements=False,
        )
        ok = self._bool(result)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{locator}' is not required")
        return ok


    @keyword("Generic Assert Upload Field Disabled")
    def generic_assert_upload_field_disabled(self, element_locator, fail_on_error=True):
        """Asserts a file input is disabled.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Upload Field Disabled | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } return Boolean(elements.disabled) || elements.getAttribute('disabled') !== null || elements.getAttribute('aria-disabled') === 'true'; }",
            all_elements=False,
        )
        ok = self._bool(result)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{locator}' is not disabled")
        return ok


    @keyword("Generic Capture Upload Field Accept Types")
    def generic_capture_upload_field_accept_types(self, element_locator):
        """Returns the parsed list of accepted file types for a file input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        List of accepted file type tokens parsed from the input's accept attribute.

        Example:
        | ${result}= | Generic Capture Upload Field Accept Types | //div |
        """
        locator = self._strip_locator(element_locator)
        accept = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } return String(elements.getAttribute('accept') || ''); }",
            all_elements=False,
        )
        if accept is None:
            return []
        return [token.strip() for token in str(accept).split(",") if token.strip()]


    @keyword("Generic Upload File And Verify")
    def generic_upload_file_and_verify(self, element_locator, file_path, expected_file_name=None, fail_on_error=True):
        """Uploads a single file and verifies that the expected file name is selected.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``file_path`` (required): Path to the file whose content should be read or uploaded.
        - ``expected_file_name`` (default ``None``): Optional expected file name value used to override the generated default; a realistic value is chosen when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the expected file name is selected in the upload field.

        Example:
        | ${result}= | Generic Upload File And Verify | //div | /tmp/data.yaml |
        """
        import os as os_module
        self.generic_upload_file(element_locator, file_path)
        expected = expected_file_name or os_module.path.basename(str(file_path))
        return self.generic_verify_file_selected(element_locator, expected, fail_on_error=fail_on_error)



    @keyword("Generic Capture Upload Field File Count")
    def generic_capture_upload_field_file_count(self, element_locator):
        """Returns the number of files currently selected in a file input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Integer count of selected files (0 when none or when the input has no files).

        Example:
        | ${result}= | Generic Capture Upload Field File Count | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files) { return 0; } return elements.files.length; }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Assert Upload Field Accept Types Contains")
    def generic_assert_upload_field_accept_types_contains(self, element_locator, expected_type, fail_on_error=True):
        """Asserts a file input's accept attribute allows the expected type/token.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_type`` (required): Expected accept token such as ``.pdf``, ``image/png`` or ``image/*``.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the accept list contains the expected token (wildcards like ``image/*`` match image types).

        Example:
        | ${result}= | Generic Assert Upload Field Accept Types Contains | //input[@type='file'] | .pdf |
        """
        accepted = [str(token).strip().lower() for token in self.generic_capture_upload_field_accept_types(element_locator)]
        wanted = str(expected_type).strip().lower()
        ok = any(
            token == wanted
            or (token.endswith("/*") and wanted.startswith(token[:-1]))
            or (wanted.endswith("/*") and token.startswith(wanted[:-1]))
            for token in accepted
        )
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field accept types {accepted} do not include '{expected_type}'")
        return ok



    @keyword("Generic Capture Upload Field First File Name")
    def generic_capture_upload_field_first_file_name(self, element_locator):
        """Returns the file name of the first selected file in a file input, or an empty string.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        First selected file name, or an empty string when no file is selected.

        Example:
        | ${result}= | Generic Capture Upload Field First File Name | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files || !elements.files.length) { return ''; } return String(elements.files[0].name || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Assert Upload Field Accept Types Not Empty")
    def generic_assert_upload_field_accept_types_not_empty(self, element_locator, fail_on_error=True):
        """Asserts a file input defines at least one accepted file type in its accept attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the accept attribute contains at least one type token.

        Example:
        | ${result}= | Generic Assert Upload Field Accept Types Not Empty | //input[@type='file'] |
        """
        accepted = self.generic_capture_upload_field_accept_types(element_locator)
        ok = len(accepted) > 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' has no accept types")
        return ok



    @keyword("Generic Capture Upload Field File Names")
    def generic_capture_upload_field_file_names(self, element_locator):
        """Returns the list of selected file names in a file input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        List of selected file-name strings.

        Example:
        | ${result}= | Generic Capture Upload Field File Names | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files) { return []; } return Array.from(elements.files).map((file) => String(file.name || '')); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Capture Upload Field Total Size Bytes")
    def generic_capture_upload_field_total_size_bytes(self, element_locator):
        """Returns the total size in bytes of selected files in a file input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Integer total size in bytes (0 when no file is selected).

        Example:
        | ${result}= | Generic Capture Upload Field Total Size Bytes | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files) { return 0; } return Array.from(elements.files).reduce((sum, file) => sum + Number(file.size || 0), 0); }",
            all_elements=False,
        )
        return int(result or 0)



    @keyword("Generic Assert Upload Field File Count At Least")
    def generic_assert_upload_field_file_count_at_least(self, element_locator, minimum_count, fail_on_error=True):
        """Asserts a file input has at least the minimum number of selected files.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``minimum_count`` (required): Minimum number of selected files required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected file count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Upload Field File Count At Least | //input[@type='file'] | 1 |
        """
        actual = self.generic_capture_upload_field_file_count(element_locator)
        ok = int(actual) >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' has {actual} selected file(s), expected at least {minimum_count}")
        return ok



    @keyword("Generic Assert Upload Field Has File")
    def generic_assert_upload_field_has_file(self, element_locator, fail_on_error=True):
        """Asserts a file input has at least one selected file.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when at least one file is selected.

        Example:
        | ${result}= | Generic Assert Upload Field Has File | //input[@type='file'] |
        """
        count = self.generic_capture_upload_field_file_count(element_locator)
        ok = int(count) > 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' has no selected file")
        return ok

    @keyword("Generic Assert Upload Field First File Name Equals")
    def generic_assert_upload_field_first_file_name_equals(self, element_locator, expected_file_name, fail_on_error=True):
        """Asserts the first selected file name in a file input equals the expected name.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_file_name`` (required): Expected first file name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first selected file name matches.

        Example:
        | ${result}= | Generic Assert Upload Field First File Name Equals | //input[@type='file'] | contract.pdf |
        """
        actual = self.generic_capture_upload_field_first_file_name(element_locator)
        ok = str(actual) == str(expected_file_name)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' first file name was '{actual}', expected '{expected_file_name}'")
        return ok



    @keyword("Generic Capture Upload Field Accept Types Count")
    def generic_capture_upload_field_accept_types_count(self, element_locator):
        """Returns the number of accepted file type tokens declared by a file input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Integer count of accept tokens (0 when no accept attribute is set).

        Example:
        | ${result}= | Generic Capture Upload Field Accept Types Count | //input[@type='file'] |
        """
        return len(self.generic_capture_upload_field_accept_types(element_locator))



    @keyword("Generic Capture Upload Field Accept Attribute")
    def generic_capture_upload_field_accept_attribute(self, element_locator):
        """Returns the raw accept attribute value of a file input, or an empty string.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Raw accept attribute string, or an empty string when unset.

        Example:
        | ${result}= | Generic Capture Upload Field Accept Attribute | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(elements.getAttribute('accept') || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Assert Upload Field Accepts Image")
    def generic_assert_upload_field_accepts_image(self, element_locator, fail_on_error=True):
        """Asserts a file input accepts image files based on its accept attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file input accepts image types or extensions.

        Example:
        | ${result}= | Generic Assert Upload Field Accepts Image | //input[@type='file'] |
        """
        tokens = [str(token).strip().lower() for token in self.generic_capture_upload_field_accept_types(element_locator)]
        image_extensions = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".bmp", ".tif", ".tiff", ".avif")
        ok = any(
            token in ("image/*", "*/*", "*") or token.startswith("image/") or token.endswith(image_extensions)
            for token in tokens
        )
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' accept types {tokens} do not include image formats")
        return ok



    @keyword("Generic Assert Upload Field Accepts Pdf")
    def generic_assert_upload_field_accepts_pdf(self, element_locator, fail_on_error=True):
        """Asserts a file input accepts PDF files based on its accept attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file input accepts PDF types or extensions.

        Example:
        | ${result}= | Generic Assert Upload Field Accepts Pdf | //input[@type='file'] |
        """
        tokens = [str(token).strip().lower() for token in self.generic_capture_upload_field_accept_types(element_locator)]
        ok = any(token in ("application/pdf", "*/*", "*") or token.endswith(".pdf") for token in tokens)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' accept types {tokens} do not include PDF")
        return ok

    @keyword("Generic Capture Upload Field First File Size Bytes")
    def generic_capture_upload_field_first_file_size_bytes(self, element_locator):
        """Returns the size in bytes of the first selected file, or -1 when no file is selected.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Integer file size in bytes, or ``-1`` when no file is selected.

        Example:
        | ${result}= | Generic Capture Upload Field First File Size Bytes | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files || !elements.files.length) { return -1; } return Number(elements.files[0].size || 0); }",
            all_elements=False,
        )
        try:
            return int(result)
        except (TypeError, ValueError):
            return -1



    @keyword("Generic Capture Upload Field Last File Name")
    def generic_capture_upload_field_last_file_name(self, element_locator):
        """Returns the file name of the last selected file, or an empty string when none is selected.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        File name string of the last selected file, or an empty string.

        Example:
        | ${result}= | Generic Capture Upload Field Last File Name | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files || !elements.files.length) { return ''; } return String(elements.files[elements.files.length - 1].name || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Assert Upload Field File Count At Most")
    def generic_assert_upload_field_file_count_at_most(self, element_locator, maximum_count, fail_on_error=True):
        """Asserts a file input has selected at most the maximum number of files.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``maximum_count`` (required): Maximum allowed number of selected files.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected file count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Upload Field File Count At Most | //input[@type='file'] | 3 |
        """
        actual = int(self.generic_capture_upload_field_file_count(element_locator))
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' has {actual} file(s), expected at most {maximum_count}")
        return ok



    @keyword("Generic Assert Upload Field Accepts Video")
    def generic_assert_upload_field_accepts_video(self, element_locator, fail_on_error=True):
        """Asserts a file input accepts video files based on its accept attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file input accepts video types or extensions.

        Example:
        | ${result}= | Generic Assert Upload Field Accepts Video | //input[@type='file'] |
        """
        tokens = [str(token).strip().lower() for token in self.generic_capture_upload_field_accept_types(element_locator)]
        video_extensions = (".mp4", ".mov", ".avi", ".mkv", ".webm", ".wmv", ".m4v", ".mpeg", ".mpg", ".3gp", ".flv")
        ok = any(
            token in ("video/*", "*/*", "*") or token.startswith("video/") or token.endswith(video_extensions)
            for token in tokens
        )
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' accept types {tokens} do not include video formats")
        return ok

    @keyword("Generic Capture Upload Field Last File Size Bytes")
    def generic_capture_upload_field_last_file_size_bytes(self, element_locator):
        """Returns the size in bytes of the last selected file, or -1 when no file is selected.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Integer file size in bytes, or ``-1`` when no file is selected.

        Example:
        | ${result}= | Generic Capture Upload Field Last File Size Bytes | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files || !elements.files.length) { return -1; } return Number(elements.files[elements.files.length - 1].size || 0); }",
            all_elements=False,
        )
        try:
            return int(result)
        except (TypeError, ValueError):
            return -1



    @keyword("Generic Assert Upload Field Accepts Audio")
    def generic_assert_upload_field_accepts_audio(self, element_locator, fail_on_error=True):
        """Asserts a file input accepts audio files based on its accept attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file input accepts audio types or extensions.

        Example:
        | ${result}= | Generic Assert Upload Field Accepts Audio | //input[@type='file'] |
        """
        tokens = [str(token).strip().lower() for token in self.generic_capture_upload_field_accept_types(element_locator)]
        audio_extensions = (".mp3", ".wav", ".ogg", ".m4a", ".aac", ".flac", ".wma", ".aiff", ".opus")
        ok = any(
            token in ("audio/*", "*/*", "*") or token.startswith("audio/") or token.endswith(audio_extensions)
            for token in tokens
        )
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' accept types {tokens} do not include audio formats")
        return ok

    @keyword("Generic Capture Upload Field File Extensions")
    def generic_capture_upload_field_file_extensions(self, element_locator):
        """Returns lowercase file extensions (with leading dot) for selected upload files.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        List of file extension strings such as ``.pdf``; files without extensions are skipped.

        Example:
        | ${result}= | Generic Capture Upload Field File Extensions | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files) { return []; } "
            "return Array.from(elements.files).map((file) => { const name = String(file.name || ''); const idx = name.lastIndexOf('.'); "
            "return idx >= 0 ? name.slice(idx).toLowerCase() : ''; }).filter((ext) => ext !== ''); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]



    @keyword("Generic Assert Upload Field First File Name Ends With")
    def generic_assert_upload_field_first_file_name_ends_with(self, element_locator, expected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts the first selected file name ends with the expected suffix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_suffix`` (required): Expected suffix of the first file name.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first file name ends with the suffix.

        Example:
        | ${result}= | Generic Assert Upload Field First File Name Ends With | //input[@type='file'] | .pdf |
        """
        actual = self.generic_capture_upload_field_first_file_name(element_locator)
        suffix = str(expected_suffix)
        ok = str(actual).lower().endswith(suffix.lower()) if self._bool(ignore_case) else str(actual).endswith(suffix)
        if not ok and self._bool(fail_on_error):
            self._fail(f"First selected file name was '{actual}', expected to end with '{expected_suffix}'")
        return ok

    @keyword("Generic Capture Upload Field Last File Extension")
    def generic_capture_upload_field_last_file_extension(self, element_locator):
        """Returns the lowercase extension (with leading dot) of the last selected file, or an empty string.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        File extension string such as ``.pdf``, or an empty string when unavailable.

        Example:
        | ${result}= | Generic Capture Upload Field Last File Extension | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files || !elements.files.length) { return ''; } "
            "const name = String(elements.files[elements.files.length - 1].name || ''); const idx = name.lastIndexOf('.'); "
            "return idx >= 0 ? name.slice(idx).toLowerCase() : ''; }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Assert Upload Field File Count Equals")
    def generic_assert_upload_field_file_count_equals(self, element_locator, expected_count, fail_on_error=True):
        """Asserts a file input has exactly the expected number of selected files.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_count`` (required): Exact expected number of selected files.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected file count equals the expected count.

        Example:
        | ${result}= | Generic Assert Upload Field File Count Equals | //input[@type='file'] | 2 |
        """
        actual = self.generic_capture_upload_field_file_count(element_locator)
        ok = int(actual) == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' has {actual} selected file(s), expected {expected_count}")
        return ok

    @keyword("Generic Assert Upload Field Total Size Bytes At Least")
    def generic_assert_upload_field_total_size_bytes_at_least(self, element_locator, minimum_bytes, fail_on_error=True):
        """Asserts the total size of selected upload files is at least the minimum number of bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``minimum_bytes`` (required): Minimum required total size in bytes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the total selected file size is at least the minimum.

        Example:
        | ${result}= | Generic Assert Upload Field Total Size Bytes At Least | //input[@type='file'] | 1024 |
        """
        actual = self.generic_capture_upload_field_total_size_bytes(element_locator)
        ok = int(actual) >= int(minimum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' total size was {actual} byte(s), expected at least {minimum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Accepts Csv")
    def generic_assert_upload_field_accepts_csv(self, element_locator, fail_on_error=True):
        """Asserts a file input accepts CSV files based on its accept attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file input accepts CSV types or extensions.

        Example:
        | ${result}= | Generic Assert Upload Field Accepts Csv | //input[@type='file'] |
        """
        tokens = [str(token).strip().lower() for token in self.generic_capture_upload_field_accept_types(element_locator)]
        ok = any(token in ("text/csv", "application/vnd.ms-excel", "text/comma-separated-values", "*/*", "*") or token.endswith(".csv") for token in tokens)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' accept types {tokens} do not include CSV")
        return ok

    @keyword("Generic Assert Upload Field Last File Name Ends With")
    def generic_assert_upload_field_last_file_name_ends_with(self, element_locator, expected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts the last selected file name ends with the expected suffix.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_suffix`` (required): Expected suffix of the last file name.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last file name ends with the suffix.

        Example:
        | ${result}= | Generic Assert Upload Field Last File Name Ends With | //input[@type='file'] | .csv |
        """
        actual = self.generic_capture_upload_field_last_file_name(element_locator)
        suffix = str(expected_suffix)
        ok = bool(actual) and (str(actual).lower().endswith(suffix.lower()) if self._bool(ignore_case) else str(actual).endswith(suffix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Last selected file name was '{actual}', expected to end with '{expected_suffix}'")
        return ok

    @keyword("Generic Assert Upload Field Accepts Json")
    def generic_assert_upload_field_accepts_json(self, element_locator, fail_on_error=True):
        """Asserts a file input accepts JSON files based on its accept attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file input accepts JSON types or extensions.

        Example:
        | ${result}= | Generic Assert Upload Field Accepts Json | //input[@type='file'] |
        """
        tokens = [str(token).strip().lower() for token in self.generic_capture_upload_field_accept_types(element_locator)]
        ok = any(token in ("application/json", "text/json", "*/*", "*") or token.endswith(".json") for token in tokens)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' accept types {tokens} do not include JSON")
        return ok

    @keyword("Generic Assert Upload Field Accepts Zip")
    def generic_assert_upload_field_accepts_zip(self, element_locator, fail_on_error=True):
        """Asserts a file input accepts ZIP files based on its accept attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file input accepts ZIP types or extensions.

        Example:
        | ${result}= | Generic Assert Upload Field Accepts Zip | //input[@type='file'] |
        """
        tokens = [str(token).strip().lower() for token in self.generic_capture_upload_field_accept_types(element_locator)]
        ok = any(token in ("application/zip", "application/x-zip-compressed", "application/x-zip", "*/*", "*") or token.endswith(".zip") for token in tokens)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' accept types {tokens} do not include ZIP")
        return ok

    @keyword("Generic Assert Upload Field Accepts Excel")
    def generic_assert_upload_field_accepts_excel(self, element_locator, fail_on_error=True):
        """Asserts a file input accepts Excel files based on its accept attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file input accepts Excel types or extensions.

        Example:
        | ${result}= | Generic Assert Upload Field Accepts Excel | //input[@type='file'] |
        """
        tokens = [str(token).strip().lower() for token in self.generic_capture_upload_field_accept_types(element_locator)]
        excel_mimes = ("application/vnd.ms-excel", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        ok = any(token in excel_mimes + ("*/*", "*") or token.endswith((".xls", ".xlsx", ".xlsm")) for token in tokens)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' accept types {tokens} do not include Excel")
        return ok

    @keyword("Generic Assert Upload Field Accepts Text")
    def generic_assert_upload_field_accepts_text(self, element_locator, fail_on_error=True):
        """Asserts a file input accepts plain text files based on its accept attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file input accepts text types or extensions.

        Example:
        | ${result}= | Generic Assert Upload Field Accepts Text | //input[@type='file'] |
        """
        tokens = [str(token).strip().lower() for token in self.generic_capture_upload_field_accept_types(element_locator)]
        ok = any(token in ("text/plain", "*/*", "*") or token.startswith("text/") or token.endswith((".txt", ".log", ".md")) for token in tokens)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' accept types {tokens} do not include text files")
        return ok

    @keyword("Generic Capture Upload Field Largest File Size Bytes")
    def generic_capture_upload_field_largest_file_size_bytes(self, element_locator):
        """Returns the size in bytes of the largest selected file, or -1 when no file is selected.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Integer size in bytes of the largest selected file, or ``-1`` when no file is selected.

        Example:
        | ${result}= | Generic Capture Upload Field Largest File Size Bytes | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files || !elements.files.length) { return -1; } "
            "return Math.max(...Array.from(elements.files).map((file) => Number(file.size || 0))); }",
            all_elements=False,
        )
        try:
            return int(result)
        except (TypeError, ValueError):
            return -1

    @keyword("Generic Capture Upload Field Smallest File Size Bytes")
    def generic_capture_upload_field_smallest_file_size_bytes(self, element_locator):
        """Returns the size in bytes of the smallest selected file, or -1 when no file is selected.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Integer size in bytes of the smallest selected file, or ``-1`` when no file is selected.

        Example:
        | ${result}= | Generic Capture Upload Field Smallest File Size Bytes | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files || !elements.files.length) { return -1; } "
            "return Math.min(...Array.from(elements.files).map((file) => Number(file.size || 0))); }",
            all_elements=False,
        )
        try:
            return int(result)
        except (TypeError, ValueError):
            return -1

    @keyword("Generic Assert Upload Field File Count Not Equals")
    def generic_assert_upload_field_file_count_not_equals(self, element_locator, unexpected_count, fail_on_error=True):
        """Asserts a file input's selected file count differs from the unexpected count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``unexpected_count`` (required): File count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected file count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Upload Field File Count Not Equals | //input[@type='file'] | 0 |
        """
        actual = int(self.generic_capture_upload_field_file_count(element_locator))
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' file count was {actual}, expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Upload Field Total Size Bytes At Most")
    def generic_assert_upload_field_total_size_bytes_at_most(self, element_locator, maximum_bytes, fail_on_error=True):
        """Asserts the total size of selected files is at most the maximum number of bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``maximum_bytes`` (required): Maximum allowed total size in bytes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the total selected file size is at most the maximum.

        Example:
        | ${result}= | Generic Assert Upload Field Total Size Bytes At Most | //input[@type='file'] | 1048576 |
        """
        actual = int(self.generic_capture_upload_field_total_size_bytes(element_locator))
        ok = actual <= int(maximum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' total size was {actual} bytes, expected at most {maximum_bytes}")
        return ok

    @keyword("Generic Capture Upload Field Average File Size Bytes")
    def generic_capture_upload_field_average_file_size_bytes(self, element_locator):
        """Returns the average size in bytes of selected files, or -1 when no file is selected.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Integer average file size in bytes rounded down, or ``-1`` when no file is selected.

        Example:
        | ${result}= | Generic Capture Upload Field Average File Size Bytes | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files || !elements.files.length) { return -1; } "
            "const sizes = Array.from(elements.files).map((file) => Number(file.size || 0)); "
            "return Math.floor(sizes.reduce((sum, size) => sum + size, 0) / sizes.length); }",
            all_elements=False,
        )
        try:
            return int(result)
        except (TypeError, ValueError):
            return -1

    @keyword("Generic Capture Upload Field Median File Size Bytes")
    def generic_capture_upload_field_median_file_size_bytes(self, element_locator):
        """Returns the median size in bytes of selected files, or -1 when no file is selected.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Integer median file size in bytes rounded down, or ``-1`` when no file is selected.

        Example:
        | ${result}= | Generic Capture Upload Field Median File Size Bytes | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files || !elements.files.length) { return -1; } "
            "const sizes = Array.from(elements.files).map((file) => Number(file.size || 0)).sort((a, b) => a - b); "
            "const mid = Math.floor(sizes.length / 2); "
            "return sizes.length % 2 === 1 ? sizes[mid] : Math.floor((sizes[mid - 1] + sizes[mid]) / 2); }",
            all_elements=False,
        )
        try:
            return int(result)
        except (TypeError, ValueError):
            return -1

    @keyword("Generic Capture Upload Field File Sizes Bytes")
    def generic_capture_upload_field_file_sizes_bytes(self, element_locator):
        """Returns the sizes in bytes of all selected files in a file input.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        List of integer file sizes in bytes (empty list when no files are selected).

        Example:
        | ${result}= | Generic Capture Upload Field File Sizes Bytes | //input[@type='file'] |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements || !elements.files) { return []; } "
            "return Array.from(elements.files).map((file) => Number(file.size || 0)); }",
            all_elements=False,
        )
        return [int(size) for size in (result or [])]

    @keyword("Generic Assert Upload Field Total Size Bytes Equals")
    def generic_assert_upload_field_total_size_bytes_equals(self, element_locator, expected_bytes, fail_on_error=True):
        """Asserts the total size of selected files equals the expected number of bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_bytes`` (required): Exact expected total size in bytes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the total selected file size equals the expected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field Total Size Bytes Equals | //input[@type='file'] | 1024 |
        """
        actual = int(self.generic_capture_upload_field_total_size_bytes(element_locator))
        ok = actual == int(expected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' total size was {actual} bytes, expected {expected_bytes}")
        return ok

    @keyword("Generic Capture Upload Field File Size Range Bytes")
    def generic_capture_upload_field_file_size_range_bytes(self, element_locator):
        """Returns the byte range between the largest and smallest selected files.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Integer difference in bytes between largest and smallest selected files (0 when fewer than two files are selected).

        Example:
        | ${result}= | Generic Capture Upload Field File Size Range Bytes | //input[@type='file'] |
        """
        sizes = self.generic_capture_upload_field_file_sizes_bytes(element_locator)
        if len(sizes) < 2:
            return 0
        return int(max(sizes) - min(sizes))

    @keyword("Generic Assert Upload Field File Size Range Bytes At Most")
    def generic_assert_upload_field_file_size_range_bytes_at_most(self, element_locator, maximum_range, fail_on_error=True):
        """Asserts the byte range between largest and smallest selected files is at most the maximum.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``maximum_range`` (required): Maximum allowed difference in bytes between largest and smallest files.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected file size range is at most the maximum.

        Example:
        | ${result}= | Generic Assert Upload Field File Size Range Bytes At Most | //input[@type='file'] | 1024 |
        """
        actual = int(self.generic_capture_upload_field_file_size_range_bytes(element_locator))
        ok = actual <= int(maximum_range)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' file size range was {actual} bytes, expected at most {maximum_range}")
        return ok

    @keyword("Generic Assert Upload Field File Size Range Bytes At Least")
    def generic_assert_upload_field_file_size_range_bytes_at_least(self, element_locator, minimum_range, fail_on_error=True):
        """Asserts the byte range between largest and smallest selected files is at least the minimum.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``minimum_range`` (required): Minimum required difference in bytes between largest and smallest files.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected file size range is at least the minimum.

        Example:
        | ${result}= | Generic Assert Upload Field File Size Range Bytes At Least | //input[@type='file'] | 100 |
        """
        actual = int(self.generic_capture_upload_field_file_size_range_bytes(element_locator))
        ok = actual >= int(minimum_range)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' file size range was {actual} bytes, expected at least {minimum_range}")
        return ok

    @keyword("Generic Assert Upload Field Largest File Size Bytes At Most")
    def generic_assert_upload_field_largest_file_size_bytes_at_most(self, element_locator, maximum_bytes, fail_on_error=True):
        """Asserts the largest selected file size is at most the maximum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``maximum_bytes`` (required): Maximum allowed size in bytes for the largest selected file.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the largest selected file size is at most the maximum.

        Example:
        | ${result}= | Generic Assert Upload Field Largest File Size Bytes At Most | //input[@type='file'] | 1048576 |
        """
        actual = int(self.generic_capture_upload_field_largest_file_size_bytes(element_locator))
        ok = actual >= 0 and actual <= int(maximum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' largest file was {actual} bytes, expected at most {maximum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Smallest File Size Bytes At Least")
    def generic_assert_upload_field_smallest_file_size_bytes_at_least(self, element_locator, minimum_bytes, fail_on_error=True):
        """Asserts the smallest selected file size is at least the minimum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``minimum_bytes`` (required): Minimum allowed size in bytes for the smallest selected file.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the smallest selected file size is at least the minimum.

        Example:
        | ${result}= | Generic Assert Upload Field Smallest File Size Bytes At Least | //input[@type='file'] | 100 |
        """
        actual = int(self.generic_capture_upload_field_smallest_file_size_bytes(element_locator))
        ok = actual >= 0 and actual >= int(minimum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' smallest file was {actual} bytes, expected at least {minimum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Smallest File Size Bytes At Most")
    def generic_assert_upload_field_smallest_file_size_bytes_at_most(self, element_locator, maximum_bytes, fail_on_error=True):
        """Asserts the smallest selected file size is at most the maximum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``maximum_bytes`` (required): Maximum allowed size in bytes for the smallest selected file.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the smallest selected file size is at most the maximum.

        Example:
        | ${result}= | Generic Assert Upload Field Smallest File Size Bytes At Most | //input[@type='file'] | 2048 |
        """
        actual = int(self.generic_capture_upload_field_smallest_file_size_bytes(element_locator))
        ok = actual >= 0 and actual <= int(maximum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' smallest file was {actual} bytes, expected at most {maximum_bytes}")
        return ok

    @keyword("Generic Capture Upload Field First File Extension")
    def generic_capture_upload_field_first_file_extension(self, element_locator):
        """Returns the lowercase file extension of the first selected file.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Lowercase file extension without the leading dot, or an empty string when unavailable.

        Example:
        | ${result}= | Generic Capture Upload Field First File Extension | //input[@type='file'] |
        """
        name = str(self.generic_capture_upload_field_first_file_name(element_locator) or "")
        if "." not in name:
            return ""
        return name.rsplit(".", 1)[-1].strip().lower()

    @keyword("Generic Assert Upload Field First File Extension Equals")
    def generic_assert_upload_field_first_file_extension_equals(self, element_locator, expected_extension, fail_on_error=True):
        """Asserts the first selected file has the expected extension.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_extension`` (required): Expected extension without the leading dot, compared case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first selected file extension matches.

        Example:
        | ${result}= | Generic Assert Upload Field First File Extension Equals | //input[@type='file'] | pdf |
        """
        actual = self.generic_capture_upload_field_first_file_extension(element_locator)
        expected = str(expected_extension).strip().lower().lstrip(".")
        ok = actual != "" and actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' first file extension was '{actual}', expected '{expected}'")
        return ok

    @keyword("Generic Assert Upload Field Largest File Size Bytes At Least")
    def generic_assert_upload_field_largest_file_size_bytes_at_least(self, element_locator, minimum_bytes, fail_on_error=True):
        """Asserts the largest selected file size is at least the minimum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``minimum_bytes`` (required): Minimum allowed size in bytes for the largest selected file.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the largest selected file size is at least the minimum.

        Example:
        | ${result}= | Generic Assert Upload Field Largest File Size Bytes At Least | //input[@type='file'] | 500 |
        """
        actual = int(self.generic_capture_upload_field_largest_file_size_bytes(element_locator))
        ok = actual >= 0 and actual >= int(minimum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' largest file was {actual} bytes, expected at least {minimum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Smallest File Size Bytes Equals")
    def generic_assert_upload_field_smallest_file_size_bytes_equals(self, element_locator, expected_bytes, fail_on_error=True):
        """Asserts the smallest selected file size equals the expected bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_bytes`` (required): Exact expected size in bytes for the smallest selected file.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the smallest selected file size equals the expected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field Smallest File Size Bytes Equals | //input[@type='file'] | 100 |
        """
        actual = int(self.generic_capture_upload_field_smallest_file_size_bytes(element_locator))
        ok = actual >= 0 and actual == int(expected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' smallest file was {actual} bytes, expected {expected_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Last File Name Equals")
    def generic_assert_upload_field_last_file_name_equals(self, element_locator, expected_name, fail_on_error=True):
        """Asserts the last selected file name equals the expected name.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_name`` (required): Exact expected name for the last selected file.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last selected file name matches.

        Example:
        | ${result}= | Generic Assert Upload Field Last File Name Equals | //input[@type='file'] | photo.jpg |
        """
        actual = str(self.generic_capture_upload_field_last_file_name(element_locator) or "")
        ok = actual != "" and actual == str(expected_name)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' last file name was '{actual}', expected '{expected_name}'")
        return ok

    @keyword("Generic Assert Upload Field First File Name Contains")
    def generic_assert_upload_field_first_file_name_contains(self, element_locator, expected_fragment, ignore_case=False, fail_on_error=True):
        """Asserts the first selected file name contains the expected fragment.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_fragment`` (required): Substring expected in the first selected file name.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first selected file name contains the fragment.

        Example:
        | ${result}= | Generic Assert Upload Field First File Name Contains | //input[@type='file'] | report |
        """
        actual = str(self.generic_capture_upload_field_first_file_name(element_locator) or "")
        needle = str(expected_fragment)
        ok = needle.lower() in actual.lower() if self._bool(ignore_case) else needle in actual
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' first file name was '{actual}', expected to contain '{expected_fragment}'")
        return ok

    @keyword("Generic Assert Upload Field First File Size Bytes At Most")
    def generic_assert_upload_field_first_file_size_bytes_at_most(self, element_locator, maximum_bytes, fail_on_error=True):
        """Asserts the first selected file size is at most the maximum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``maximum_bytes`` (required): Maximum allowed size in bytes for the first selected file.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first selected file size is at most the maximum.

        Example:
        | ${result}= | Generic Assert Upload Field First File Size Bytes At Most | //input[@type='file'] | 1048576 |
        """
        actual = int(self.generic_capture_upload_field_first_file_size_bytes(element_locator))
        ok = actual >= 0 and actual <= int(maximum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' first file was {actual} bytes, expected at most {maximum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Last File Size Bytes At Least")
    def generic_assert_upload_field_last_file_size_bytes_at_least(self, element_locator, minimum_bytes, fail_on_error=True):
        """Asserts the last selected file size is at least the minimum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``minimum_bytes`` (required): Minimum allowed size in bytes for the last selected file.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last selected file size is at least the minimum.

        Example:
        | ${result}= | Generic Assert Upload Field Last File Size Bytes At Least | //input[@type='file'] | 100 |
        """
        actual = int(self.generic_capture_upload_field_last_file_size_bytes(element_locator))
        ok = actual >= 0 and actual >= int(minimum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' last file was {actual} bytes, expected at least {minimum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field First File Size Bytes At Least")
    def generic_assert_upload_field_first_file_size_bytes_at_least(self, element_locator, minimum_bytes, fail_on_error=True):
        """Asserts the first selected file size is at least the minimum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``minimum_bytes`` (required): Minimum allowed size in bytes for the first selected file.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first selected file size is at least the minimum.

        Example:
        | ${result}= | Generic Assert Upload Field First File Size Bytes At Least | ${LOCATOR} | 100 |
        """
        actual = int(self.generic_capture_upload_field_first_file_size_bytes(element_locator))
        ok = actual >= 0 and actual >= int(minimum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' first file was {actual} bytes, expected at least {minimum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Last File Size Bytes At Most")
    def generic_assert_upload_field_last_file_size_bytes_at_most(self, element_locator, maximum_bytes, fail_on_error=True):
        """Asserts the last selected file size is at most the maximum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``maximum_bytes`` (required): Maximum allowed size in bytes for the last selected file.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last selected file size is at most the maximum.

        Example:
        | ${result}= | Generic Assert Upload Field Last File Size Bytes At Most | ${LOCATOR} | 1048576 |
        """
        actual = int(self.generic_capture_upload_field_last_file_size_bytes(element_locator))
        ok = actual >= 0 and actual <= int(maximum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' last file was {actual} bytes, expected at most {maximum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field First File Size Bytes Not Equals")
    def generic_assert_upload_field_first_file_size_bytes_not_equals(self, element_locator, unexpected_bytes, fail_on_error=True):
        """Asserts the first selected file size differs from the unexpected bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``unexpected_bytes`` (required): File size in bytes that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first selected file size differs from the unexpected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field First File Size Bytes Not Equals | ${LOCATOR} | 0 |
        """
        actual = int(self.generic_capture_upload_field_first_file_size_bytes(element_locator))
        ok = actual >= 0 and actual != int(unexpected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' first file was {actual} bytes, expected something other than {unexpected_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Last File Size Bytes Not Equals")
    def generic_assert_upload_field_last_file_size_bytes_not_equals(self, element_locator, unexpected_bytes, fail_on_error=True):
        """Asserts the last selected file size differs from the unexpected bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``unexpected_bytes`` (required): File size in bytes that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last selected file size differs from the unexpected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field Last File Size Bytes Not Equals | ${LOCATOR} | 0 |
        """
        actual = int(self.generic_capture_upload_field_last_file_size_bytes(element_locator))
        ok = actual >= 0 and actual != int(unexpected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' last file was {actual} bytes, expected something other than {unexpected_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Total Size Bytes Not Equals")
    def generic_assert_upload_field_total_size_bytes_not_equals(self, element_locator, unexpected_bytes, fail_on_error=True):
        """Asserts the total selected file size differs from the unexpected bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``unexpected_bytes`` (required): Total size in bytes that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the total selected file size differs from the unexpected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field Total Size Bytes Not Equals | //input[@type='file'] | 0 |
        """
        actual = int(self.generic_capture_upload_field_total_size_bytes(element_locator))
        ok = actual != int(unexpected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' total size was {actual} bytes, expected something other than {unexpected_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Average File Size Bytes At Most")
    def generic_assert_upload_field_average_file_size_bytes_at_most(self, element_locator, maximum_bytes, fail_on_error=True):
        """Asserts the average selected file size is at most the maximum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``maximum_bytes`` (required): Maximum allowed average file size in bytes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the average selected file size is at most the maximum.

        Example:
        | ${result}= | Generic Assert Upload Field Average File Size Bytes At Most | //input[@type='file'] | 1048576 |
        """
        actual = int(self.generic_capture_upload_field_average_file_size_bytes(element_locator))
        ok = actual >= 0 and actual <= int(maximum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' average file size was {actual} bytes, expected at most {maximum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Average File Size Bytes At Least")
    def generic_assert_upload_field_average_file_size_bytes_at_least(self, element_locator, minimum_bytes, fail_on_error=True):
        """Asserts the average selected file size is at least the minimum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``minimum_bytes`` (required): Minimum allowed average file size in bytes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the average selected file size is at least the minimum.

        Example:
        | ${result}= | Generic Assert Upload Field Average File Size Bytes At Least | //input[@type='file'] | 100 |
        """
        actual = int(self.generic_capture_upload_field_average_file_size_bytes(element_locator))
        ok = actual >= 0 and actual >= int(minimum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' average file size was {actual} bytes, expected at least {minimum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Average File Size Bytes Not Equals")
    def generic_assert_upload_field_average_file_size_bytes_not_equals(self, element_locator, unexpected_bytes, fail_on_error=True):
        """Asserts the average selected file size differs from the unexpected bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``unexpected_bytes`` (required): Average file size in bytes that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the average selected file size differs from the unexpected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field Average File Size Bytes Not Equals | //input[@type='file'] | 0 |
        """
        actual = int(self.generic_capture_upload_field_average_file_size_bytes(element_locator))
        ok = actual >= 0 and actual != int(unexpected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' average file size was {actual} bytes, expected something other than {unexpected_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Largest File Size Bytes Equals")
    def generic_assert_upload_field_largest_file_size_bytes_equals(self, element_locator, expected_bytes, fail_on_error=True):
        """Asserts the largest selected file size equals the expected bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_bytes`` (required): Expected largest file size in bytes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the largest selected file size equals the expected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field Largest File Size Bytes Equals | //input[@type='file'] | 300 |
        """
        actual = int(self.generic_capture_upload_field_largest_file_size_bytes(element_locator))
        ok = actual >= 0 and actual == int(expected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' largest file was {actual} bytes, expected {expected_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Largest File Size Bytes Not Equals")
    def generic_assert_upload_field_largest_file_size_bytes_not_equals(self, element_locator, unexpected_bytes, fail_on_error=True):
        """Asserts the largest selected file size differs from the unexpected bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``unexpected_bytes`` (required): Largest file size in bytes that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the largest selected file size differs from the unexpected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field Largest File Size Bytes Not Equals | //input[@type='file'] | 0 |
        """
        actual = int(self.generic_capture_upload_field_largest_file_size_bytes(element_locator))
        ok = actual >= 0 and actual != int(unexpected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' largest file was {actual} bytes, expected something other than {unexpected_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Smallest File Size Bytes Not Equals")
    def generic_assert_upload_field_smallest_file_size_bytes_not_equals(self, element_locator, unexpected_bytes, fail_on_error=True):
        """Asserts the smallest selected file size differs from the unexpected bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``unexpected_bytes`` (required): File size in bytes that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the smallest selected file size differs from the unexpected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field Smallest File Size Bytes Not Equals | //input[@type='file'] | 0 |
        """
        actual = int(self.generic_capture_upload_field_smallest_file_size_bytes(element_locator))
        ok = actual >= 0 and actual != int(unexpected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' smallest file was {actual} bytes, expected something other than {unexpected_bytes}")
        return ok

    @keyword("Generic Assert Upload Field File Size Range Bytes Equals")
    def generic_assert_upload_field_file_size_range_bytes_equals(self, element_locator, expected_range, fail_on_error=True):
        """Asserts the byte range between largest and smallest selected files equals the expected range.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_range`` (required): Expected byte difference between largest and smallest files.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected file size range equals the expected range.

        Example:
        | ${result}= | Generic Assert Upload Field File Size Range Bytes Equals | //input[@type='file'] | 200 |
        """
        actual = int(self.generic_capture_upload_field_file_size_range_bytes(element_locator))
        ok = actual == int(expected_range)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' file size range was {actual} bytes, expected {expected_range}")
        return ok

    @keyword("Generic Assert Upload Field Average File Size Bytes Equals")
    def generic_assert_upload_field_average_file_size_bytes_equals(self, element_locator, expected_bytes, fail_on_error=True):
        """Asserts the average selected file size equals the expected bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_bytes`` (required): Expected average file size in bytes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the average selected file size equals the expected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field Average File Size Bytes Equals | //input[@type='file'] | 200 |
        """
        actual = int(self.generic_capture_upload_field_average_file_size_bytes(element_locator))
        ok = actual >= 0 and actual == int(expected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' average file size was {actual} bytes, expected {expected_bytes}")
        return ok

    @keyword("Generic Assert Upload Field File Size Range Bytes Not Equals")
    def generic_assert_upload_field_file_size_range_bytes_not_equals(self, element_locator, unexpected_range, fail_on_error=True):
        """Asserts the byte range between largest and smallest selected files differs from the unexpected range.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``unexpected_range`` (required): Byte range that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the selected file size range differs from the unexpected range.

        Example:
        | ${result}= | Generic Assert Upload Field File Size Range Bytes Not Equals | //input[@type='file'] | 0 |
        """
        actual = int(self.generic_capture_upload_field_file_size_range_bytes(element_locator))
        ok = actual != int(unexpected_range)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' file size range was {actual} bytes, expected something other than {unexpected_range}")
        return ok

    @keyword("Generic Assert Upload Field First File Extension Not Equals")
    def generic_assert_upload_field_first_file_extension_not_equals(self, element_locator, unexpected_extension, fail_on_error=True):
        """Asserts the first selected file extension differs from the unexpected extension.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``unexpected_extension`` (required): File extension that must not match (with or without leading dot).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first selected file extension differs from the unexpected extension.

        Example:
        | ${result}= | Generic Assert Upload Field First File Extension Not Equals | //input[@type='file'] | .exe |
        """
        actual = str(self.generic_capture_upload_field_first_file_extension(element_locator) or "").strip().lower().lstrip(".")
        unexpected = str(unexpected_extension).strip().lower().lstrip(".")
        ok = actual != unexpected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' first file extension was '.{actual}', expected something other than '.{unexpected}'")
        return ok

    @keyword("Generic Assert Upload Field Last File Extension Equals")
    def generic_assert_upload_field_last_file_extension_equals(self, element_locator, expected_extension, fail_on_error=True):
        """Asserts the last selected file extension equals the expected extension.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_extension`` (required): Expected file extension (with or without leading dot).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last selected file extension matches.

        Example:
        | ${result}= | Generic Assert Upload Field Last File Extension Equals | //input[@type='file'] | .jpg |
        """
        actual = str(self.generic_capture_upload_field_last_file_extension(element_locator) or "").strip().lower().lstrip(".")
        expected = str(expected_extension).strip().lower().lstrip(".")
        ok = actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' last file extension was '.{actual}', expected '.{expected}'")
        return ok

    @keyword("Generic Assert Upload Field Median File Size Bytes At Least")
    def generic_assert_upload_field_median_file_size_bytes_at_least(self, element_locator, minimum_bytes, fail_on_error=True):
        """Asserts the median selected file size is at least the minimum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``minimum_bytes`` (required): Minimum allowed median file size in bytes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when at least one file is selected and the median size is at least the minimum.

        Example:
        | ${result}= | Generic Assert Upload Field Median File Size Bytes At Least | //input[@type='file'] | 100 |
        """
        actual = int(self.generic_capture_upload_field_median_file_size_bytes(element_locator))
        ok = actual >= 0 and actual >= int(minimum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' median file size was {actual} bytes, expected at least {minimum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Median File Size Bytes At Most")
    def generic_assert_upload_field_median_file_size_bytes_at_most(self, element_locator, maximum_bytes, fail_on_error=True):
        """Asserts the median selected file size is at most the maximum bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``maximum_bytes`` (required): Maximum allowed median file size in bytes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when at least one file is selected and the median size is at most the maximum.

        Example:
        | ${result}= | Generic Assert Upload Field Median File Size Bytes At Most | //input[@type='file'] | 1048576 |
        """
        actual = int(self.generic_capture_upload_field_median_file_size_bytes(element_locator))
        ok = actual >= 0 and actual <= int(maximum_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' median file size was {actual} bytes, expected at most {maximum_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Median File Size Bytes Equals")
    def generic_assert_upload_field_median_file_size_bytes_equals(self, element_locator, expected_bytes, fail_on_error=True):
        """Asserts the median selected file size equals the expected bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_bytes`` (required): Expected median file size in bytes.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when at least one file is selected and the median size equals the expected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field Median File Size Bytes Equals | //input[@type='file'] | 2000 |
        """
        actual = int(self.generic_capture_upload_field_median_file_size_bytes(element_locator))
        ok = actual >= 0 and actual == int(expected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' median file size was {actual} bytes, expected {expected_bytes}")
        return ok

    @keyword("Generic Assert Upload Field Median File Size Bytes Not Equals")
    def generic_assert_upload_field_median_file_size_bytes_not_equals(self, element_locator, unexpected_bytes, fail_on_error=True):
        """Asserts the median selected file size differs from the unexpected bytes.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``unexpected_bytes`` (required): Median file size in bytes that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when at least one file is selected and the median size differs from the unexpected bytes.

        Example:
        | ${result}= | Generic Assert Upload Field Median File Size Bytes Not Equals | //input[@type='file'] | 0 |
        """
        actual = int(self.generic_capture_upload_field_median_file_size_bytes(element_locator))
        ok = actual >= 0 and actual != int(unexpected_bytes)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' median file size was {actual} bytes, expected something other than {unexpected_bytes}")
        return ok

    @keyword("Generic Capture Upload Field File Extension Count")
    def generic_capture_upload_field_file_extension_count(self, element_locator):
        """Returns the number of selected files that have a file extension.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Integer count of selected files with extensions.

        Example:
        | ${result}= | Generic Capture Upload Field File Extension Count | //input[@type='file'] |
        """
        return len(self.generic_capture_upload_field_file_extensions(element_locator))

    @keyword("Generic Assert Upload Field File Extension Count Equals")
    def generic_assert_upload_field_file_extension_count_equals(self, element_locator, expected_count, fail_on_error=True):
        """Asserts the number of selected files with extensions equals the expected count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_count`` (required): Expected number of selected files with extensions.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file extension count matches.

        Example:
        | ${result}= | Generic Assert Upload Field File Extension Count Equals | //input[@type='file'] | 2 |
        """
        actual = int(self.generic_capture_upload_field_file_extension_count(element_locator))
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' has {actual} file(s) with extensions, expected {expected_count}")
        return ok

    @keyword("Generic Assert Upload Field File Extension Count At Least")
    def generic_assert_upload_field_file_extension_count_at_least(self, element_locator, minimum_count, fail_on_error=True):
        """Asserts the number of selected files with extensions is at least the minimum.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``minimum_count`` (required): Minimum required number of selected files with extensions.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file extension count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Upload Field File Extension Count At Least | //input[@type='file'] | 1 |
        """
        actual = int(self.generic_capture_upload_field_file_extension_count(element_locator))
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' has {actual} file(s) with extensions, expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Upload Field File Extension Count At Most")
    def generic_assert_upload_field_file_extension_count_at_most(self, element_locator, maximum_count, fail_on_error=True):
        """Asserts the number of selected files with extensions is at most the maximum.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``maximum_count`` (required): Maximum allowed number of selected files with extensions.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file extension count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Upload Field File Extension Count At Most | //input[@type='file'] | 5 |
        """
        actual = int(self.generic_capture_upload_field_file_extension_count(element_locator))
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' has {actual} file(s) with extensions, expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Upload Field File Extension Count Not Equals")
    def generic_assert_upload_field_file_extension_count_not_equals(self, element_locator, unexpected_count, fail_on_error=True):
        """Asserts the number of selected files with extensions differs from the unexpected count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``unexpected_count`` (required): File extension count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the file extension count differs.

        Example:
        | ${result}= | Generic Assert Upload Field File Extension Count Not Equals | //input[@type='file'] | 0 |
        """
        actual = int(self.generic_capture_upload_field_file_extension_count(element_locator))
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' has {actual} file(s) with extensions, expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Upload Field All File Extensions Equal")
    def generic_assert_upload_field_all_file_extensions_equal(self, element_locator, fail_on_error=True):
        """Asserts every selected file has an extension and all extensions are equal.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when at least one file is selected and all selected files share the same extension.

        Example:
        | ${result}= | Generic Assert Upload Field All File Extensions Equal | //input[@type='file'] |
        """
        extensions = self.generic_capture_upload_field_file_extensions(element_locator)
        try:
            file_count = int(self.generic_capture_upload_field_file_count(element_locator))
        except Exception:
            file_count = 0
        ok = file_count > 0 and len(extensions) == file_count and len(set(extensions)) == 1
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' extensions were {extensions} for {file_count} selected file(s), expected all equal to one extension")
        return ok

    @keyword("Generic Capture Upload Field Unique File Extensions")
    def generic_capture_upload_field_unique_file_extensions(self, element_locator):
        """Returns sorted unique lowercase file extensions for selected upload files.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.

        Returns:
        Sorted list of unique extension strings such as ``['.jpg', '.pdf']``.

        Example:
        | ${result}= | Generic Capture Upload Field Unique File Extensions | //input[@type='file'] |
        """
        extensions = self.generic_capture_upload_field_file_extensions(element_locator)
        return sorted(set(extensions))

    @keyword("Generic Assert Upload Field Unique File Extension Count Equals")
    def generic_assert_upload_field_unique_file_extension_count_equals(self, element_locator, expected_count, fail_on_error=True):
        """Asserts the number of unique selected file extensions equals the expected count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the file input.
        - ``expected_count`` (required): Expected number of unique file extensions.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the unique file extension count matches.

        Example:
        | ${result}= | Generic Assert Upload Field Unique File Extension Count Equals | //input[@type='file'] | 2 |
        """
        extensions = self.generic_capture_upload_field_unique_file_extensions(element_locator)
        actual = len(extensions)
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Upload field '{element_locator}' has {actual} unique extension(s) {extensions}, expected {expected_count}")
        return ok

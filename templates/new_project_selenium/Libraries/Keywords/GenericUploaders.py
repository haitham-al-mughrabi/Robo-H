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

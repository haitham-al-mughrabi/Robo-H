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
        """Returns accept, multiple, required and selected-file metadata for a file input."""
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
        """Uploads a file to an input associated with a label containing the given text."""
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
        """Returns metadata (name, size, type) for files selected in a file input."""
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
        """Asserts a file input accepts a given extension or MIME pattern (empty accept = any)."""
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
        """Asserts a file input allows selecting multiple files."""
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
        """Uploads all files matching pattern from a local directory."""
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
        """Asserts a file input currently has no selected files."""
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
        """Clears the file input associated with a label containing the given text."""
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
        """Asserts a file input is marked as required."""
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
        """Asserts a file input is disabled."""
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
        """Returns the parsed list of accepted file types for a file input."""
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
        """Uploads a single file and verifies that the expected file name is selected."""
        import os as os_module
        self.generic_upload_file(element_locator, file_path)
        expected = expected_file_name or os_module.path.basename(str(file_path))
        return self.generic_verify_file_selected(element_locator, expected, fail_on_error=fail_on_error)

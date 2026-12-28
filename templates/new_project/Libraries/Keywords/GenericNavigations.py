import re

from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericNavigations(GenericSupport):
    """Useful browser navigation keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    def _settle(self, wait_until="load", timeout=None):
        if wait_until:
            self.web.wait_for_load_state(wait_until, self._timeout(timeout))

    @keyword("Generic Open URL")
    def generic_open_url(self, url, wait_until="load", timeout=None):
        """Navigates the current page to a URL and optionally waits for a load state.

        Arguments:
        - ``url`` (required): URL value.
        - ``wait_until`` (default ``'load'``): Optional wait until value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the navigation action.

        Example:
        | ${result}= | Generic Open URL | https://example.com/home |
        """
        self.web.go_to(str(url))
        self._settle(wait_until, timeout)
        return self.web.get_location()

    @keyword("Generic Reload Page")
    def generic_reload_page(self, wait_until="load", timeout=None):
        """Reloads the current page.

        Arguments:
        - ``wait_until`` (default ``'load'``): Optional wait until value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the navigation action.

        Example:
        | ${result}= | Generic Reload Page |
        """
        self.web.reload()
        self._settle(wait_until, timeout)
        return self.web.get_location()

    @keyword("Generic Go Back")
    def generic_go_back(self, wait_until="load", timeout=None):
        """Navigates back in browser history.

        Arguments:
        - ``wait_until`` (default ``'load'``): Optional wait until value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the navigation action.

        Example:
        | ${result}= | Generic Go Back |
        """
        self.web.go_back()
        self._settle(wait_until, timeout)
        return self.web.get_location()

    @keyword("Generic Go Forward")
    def generic_go_forward(self, wait_until="load", timeout=None):
        """Navigates forward in browser history.

        Arguments:
        - ``wait_until`` (default ``'load'``): Optional wait until value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the navigation action.

        Example:
        | ${result}= | Generic Go Forward |
        """
        self.web.go_forward()
        self._settle(wait_until, timeout)
        return self.web.get_location()

    @keyword("Generic Open URL In New Tab")
    def generic_open_url_in_new_tab(self, url, wait_until="load", timeout=None):
        """Opens a URL in a new browser tab and makes it active.

        Arguments:
        - ``url`` (required): URL value.
        - ``wait_until`` (default ``'load'``): Optional wait until value; the default or a generated value is used when omitted.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the navigation action.

        Example:
        | ${result}= | Generic Open URL In New Tab | https://example.com/home |
        """
        self.web.open_new_tab(str(url))
        self._settle(wait_until, timeout)
        return self.web.get_location()


    @keyword("Generic Capture URL Query Parameters")
    def generic_capture_url_query_parameters(self):
        """Returns URL query parameters as a dictionary (repeated keys become lists).

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture URL Query Parameters |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const out = {}; const params = new URLSearchParams(window.location.search || ''); "
            "params.forEach((value, key) => { if (Object.prototype.hasOwnProperty.call(out, key)) { "
            "if (!Array.isArray(out[key])) { out[key] = [out[key]]; } out[key].push(value); } "
            "else { out[key] = value; } }); return out; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Get URL Query Parameter")
    def generic_get_url_query_parameter(self, parameter_name):
        """Returns a single URL query parameter value, or None when absent.

        Arguments:
        - ``parameter_name`` (required): Name of the parameter/query key.

        Returns:
        Requested value or count from the page.

        Example:
        | ${result}= | Generic Get URL Query Parameter | ${PARAMETER_NAME} |
        """
        params = self.generic_capture_url_query_parameters()
        value = params.get(str(parameter_name))
        if isinstance(value, list):
            return value[0] if value else None
        return value

    @keyword("Generic Assert URL Starts With")
    def generic_assert_url_starts_with(self, expected_prefix, ignore_case=False, fail_on_error=True):
        """Asserts the current page URL starts with the expected prefix.

        Arguments:
        - ``expected_prefix`` (required): Expected value prefix.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert URL Starts With | btn- |
        """
        actual = str(self.web.get_location() or "")
        expected = str(expected_prefix)
        left, right = (actual.lower(), expected.lower()) if self._bool(ignore_case) else (actual, expected)
        ok = left.startswith(right)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL '{actual}' does not start with '{expected_prefix}'")
        return ok

    @keyword("Generic Assert URL Ends With")
    def generic_assert_url_ends_with(self, expected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts the current page URL ends with the expected suffix.

        Arguments:
        - ``expected_suffix`` (required): Expected value suffix.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert URL Ends With | .com |
        """
        actual = str(self.web.get_location() or "")
        expected = str(expected_suffix)
        left, right = (actual.lower(), expected.lower()) if self._bool(ignore_case) else (actual, expected)
        ok = left.endswith(right)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL '{actual}' does not end with '{expected_suffix}'")
        return ok

    @keyword("Generic Capture URL Hash")
    def generic_capture_url_hash(self):
        """Returns the current URL fragment/hash (including leading #) or empty string.

        Arguments:
        No arguments.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture URL Hash |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.location.hash || ''; }",
            all_elements=False,
        )
        return str(result or "")


    @keyword("Generic Capture URL Parts")
    def generic_capture_url_parts(self):
        """Returns parsed parts of the current URL (protocol, host, path, query, hash).

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture URL Parts |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const loc = window.location; return { href: loc.href, origin: loc.origin, "
            "protocol: loc.protocol, host: loc.host, hostname: loc.hostname, port: loc.port, "
            "pathname: loc.pathname, search: loc.search, hash: loc.hash }; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Assert URL Matches Regex")
    def generic_assert_url_matches_regex(self, pattern, ignore_case=False, fail_on_error=True):
        """Asserts the current page URL matches a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression pattern.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert URL Matches Regex | .* |
        """
        actual = str(self.web.get_location() or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL '{actual}' did not match regex '{pattern}'")
        return ok


    @keyword("Generic Capture URL Path Segments")
    def generic_capture_url_path_segments(self):
        """Returns the current URL pathname split into decoded non-empty segments.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture URL Path Segments |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.pathname || '').split('/').filter((part) => part !== '')"
            ".map((part) => { try { return decodeURIComponent(part); } catch (e) { return part; } }); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]


    @keyword("Generic Assert URL Path Equals")
    def generic_assert_url_path_equals(self, expected_path, ignore_case=False, fail_on_error=True):
        """Asserts the current URL pathname equals expected_path.

        Arguments:
        - ``expected_path`` (required): Expected URL path value.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert URL Path Equals | /home |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.pathname || ''); }",
            all_elements=False,
        ) or "")
        expected = str(expected_path)
        if not expected.startswith("/"):
            expected = "/" + expected
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path was '{actual}', expected '{expected}'")
        return ok

    @keyword("Generic Assert URL Origin Equals")
    def generic_assert_url_origin_equals(self, expected_origin, ignore_case=False, fail_on_error=True):
        """Asserts the current URL origin (scheme://host[:port]) equals expected_origin.

        Arguments:
        - ``expected_origin`` (required): Expected URL origin (scheme, host and port).
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert URL Origin Equals | https://example.com |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.origin || ''); }",
            all_elements=False,
        ) or "")
        expected = str(expected_origin).rstrip("/")
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL origin was '{actual}', expected '{expected}'")
        return ok


    @keyword("Generic Assert URL Contains")
    def generic_assert_url_contains(self, expected_fragment, ignore_case=False, fail_on_error=True):
        """Asserts the current URL contains the expected fragment.

        Arguments:
        - ``expected_fragment`` (required): Substring expected in the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert URL Contains | active |
        """
        actual = str(self.web.get_location() or "")
        expected = str(expected_fragment)
        ok = expected.lower() in actual.lower() if self._bool(ignore_case) else expected in actual
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL '{actual}' does not contain '{expected}'")
        return ok

    @keyword("Generic Assert URL Not Contains")
    def generic_assert_url_not_contains(self, unexpected_fragment, ignore_case=False, fail_on_error=True):
        """Asserts the current URL does not contain the given fragment.

        Arguments:
        - ``unexpected_fragment`` (required): Substring that must not appear.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert URL Not Contains | error |
        """
        actual = str(self.web.get_location() or "")
        fragment = str(unexpected_fragment)
        ok = fragment.lower() not in actual.lower() if self._bool(ignore_case) else fragment not in actual
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL '{actual}' unexpectedly contains '{fragment}'")
        return ok


    @keyword("Generic Assert URL Host Equals")
    def generic_assert_url_host_equals(self, expected_host, ignore_case=False, fail_on_error=True):
        """Asserts the current URL host (hostname:port) equals expected_host.

        Arguments:
        - ``expected_host`` (required): Expected URL host name.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert URL Host Equals | example.com |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.host || ''); }",
            all_elements=False,
        ) or "")
        expected = str(expected_host)
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL host was '{actual}', expected '{expected}'")
        return ok

    @keyword("Generic Assert URL Scheme Equals")
    def generic_assert_url_scheme_equals(self, expected_scheme, ignore_case=True, fail_on_error=True):
        """Asserts the current URL scheme/protocol matches expected (with or without colon).

        Arguments:
        - ``expected_scheme`` (required): Expected URL scheme (for example ``https``).
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert URL Scheme Equals | https |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.protocol || ''); }",
            all_elements=False,
        ) or "")
        expected = str(expected_scheme).strip()
        if not expected.endswith(":"):
            expected += ":"
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL scheme was '{actual}', expected '{expected}'")
        return ok


    @keyword("Generic Assert URL Path Starts With")
    def generic_assert_url_path_starts_with(self, expected_prefix, ignore_case=False, fail_on_error=True):
        """Asserts the current URL pathname starts with expected_prefix.

        Arguments:
        - ``expected_prefix`` (required): Expected value prefix.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert URL Path Starts With | btn- |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.pathname || ''); }",
            all_elements=False,
        ) or "")
        expected = str(expected_prefix)
        if not expected.startswith("/"):
            expected = "/" + expected
        ok = actual.lower().startswith(expected.lower()) if self._bool(ignore_case) else actual.startswith(expected)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path '{actual}' does not start with '{expected}'")
        return ok


    @keyword("Generic Capture URL Filename")
    def generic_capture_url_filename(self):
        """Returns the last path segment (filename) of the current URL pathname.

        Arguments:
        No arguments.

        Returns:
        String decoded filename (last path segment) of the current URL, or an empty string for the root path.

        Example:
        | ${result}= | Generic Capture URL Filename |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const parts = String(window.location.pathname || '').split('/').filter((part) => part !== ''); "
            "const last = parts.length ? parts[parts.length - 1] : ''; try { return decodeURIComponent(last); } catch (e) { return last; } }",
            all_elements=False,
        )
        return str(result or "")

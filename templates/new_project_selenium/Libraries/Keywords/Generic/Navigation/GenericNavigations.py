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



    @keyword("Generic Capture URL Hostname")
    def generic_capture_url_hostname(self):
        """Returns the current page hostname (without scheme or port).

        Arguments:
        No arguments.

        Returns:
        String hostname from ``window.location.hostname``, or an empty string when unavailable.

        Example:
        | ${result}= | Generic Capture URL Hostname |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.hostname || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Assert URL Query Parameter Equals")
    def generic_assert_url_query_parameter_equals(self, parameter_name, expected_value, fail_on_error=True):
        """Asserts a URL query parameter exists and equals the expected value.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to check.
        - ``expected_value`` (required): Expected parameter value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the query parameter matches the expected value.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Equals | page | 2 |
        """
        params = self.generic_capture_url_query_parameters()
        actual = params.get(str(parameter_name))
        if isinstance(actual, list):
            actual = actual[0] if actual else None
        expected = str(expected_value)
        ok = actual is not None and str(actual) == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' was '{actual}', expected '{expected}'")
        return ok



    @keyword("Generic Capture URL Port")
    def generic_capture_url_port(self):
        """Returns the current URL port, using the protocol default (80/443) when omitted.

        Arguments:
        No arguments.

        Returns:
        String port number such as ``443``, ``80`` or ``8080``.

        Example:
        | ${result}= | Generic Capture URL Port |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const loc = window.location; if (loc.port) { return String(loc.port); } "
            "return loc.protocol === 'https:' ? '443' : loc.protocol === 'http:' ? '80' : ''; }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Assert URL Hash Equals")
    def generic_assert_url_hash_equals(self, expected_hash, fail_on_error=True):
        """Asserts the current URL hash fragment equals the expected value.

        Arguments:
        - ``expected_hash`` (required): Expected hash including or excluding the leading ``#``.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL hash matches.

        Example:
        | ${result}= | Generic Assert URL Hash Equals | section-2 |
        """
        expected = str(expected_hash)
        if expected and not expected.startswith("#"):
            expected = "#" + expected
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.hash || ''); }",
            all_elements=False,
        ) or "")
        ok = actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL hash was '{actual}', expected '{expected}'")
        return ok



    @keyword("Generic Assert URL Path Not Contains")
    def generic_assert_url_path_not_contains(self, unexpected_fragment, fail_on_error=True):
        """Asserts the current URL pathname does not contain the given fragment.

        Arguments:
        - ``unexpected_fragment`` (required): Text that must not appear in the URL path.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL path does not contain the fragment.

        Example:
        | ${result}= | Generic Assert URL Path Not Contains | /admin |
        """
        path = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ try { return decodeURIComponent(String(window.location.pathname || '')); } catch (e) { return String(window.location.pathname || ''); } }",
            all_elements=False,
        ) or "")
        ok = str(unexpected_fragment) not in path
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path '{path}' unexpectedly contains '{unexpected_fragment}'")
        return ok

    @keyword("Generic Assert URL Query Parameter Present")
    def generic_assert_url_query_parameter_present(self, parameter_name, fail_on_error=True):
        """Asserts a URL query parameter is present (with any value).

        Arguments:
        - ``parameter_name`` (required): Query parameter name to check.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the query parameter exists.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Present | page |
        """
        params = self.generic_capture_url_query_parameters()
        ok = str(parameter_name) in params
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' is not present")
        return ok



    @keyword("Generic Capture URL Without Query")
    def generic_capture_url_without_query(self):
        """Returns the current URL without query string or hash fragment.

        Arguments:
        No arguments.

        Returns:
        String URL consisting of origin and pathname.

        Example:
        | ${result}= | Generic Capture URL Without Query |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.origin + window.location.pathname); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Assert URL Query Parameter Absent")
    def generic_assert_url_query_parameter_absent(self, parameter_name, fail_on_error=True):
        """Asserts a URL query parameter is not present.

        Arguments:
        - ``parameter_name`` (required): Query parameter name that must be absent.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the query parameter is absent.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Absent | debug |
        """
        params = self.generic_capture_url_query_parameters()
        ok = str(parameter_name) not in params
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' is present but expected absent")
        return ok



    @keyword("Generic Assert URL Path Ends With")
    def generic_assert_url_path_ends_with(self, expected_suffix, fail_on_error=True):
        """Asserts the current URL pathname ends with the expected suffix.

        Arguments:
        - ``expected_suffix`` (required): Required suffix of the URL path, without or with leading slash.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL path ends with the suffix.

        Example:
        | ${result}= | Generic Assert URL Path Ends With | /checkout |
        """
        path = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ try { return decodeURIComponent(String(window.location.pathname || '')); } catch (e) { return String(window.location.pathname || ''); } }",
            all_elements=False,
        ) or "")
        suffix = str(expected_suffix)
        ok = path.endswith(suffix)
        if not ok and suffix.startswith("/") and not path.endswith(suffix.lstrip("/")):
            ok = path.endswith("/" + suffix.lstrip("/"))
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path '{path}' does not end with '{expected_suffix}'")
        return ok

    @keyword("Generic Capture URL Path Depth")
    def generic_capture_url_path_depth(self):
        """Returns the number of non-empty path segments in the current URL path.

        Arguments:
        No arguments.

        Returns:
        Integer count of path segments (0 for the root path).

        Example:
        | ${result}= | Generic Capture URL Path Depth |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.pathname || '').split('/').filter((part) => part !== '').length; }",
            all_elements=False,
        )
        return int(result or 0)



    @keyword("Generic Capture URL Query Parameter Count")
    def generic_capture_url_query_parameter_count(self):
        """Returns the number of query parameters present in the current URL.

        Arguments:
        No arguments.

        Returns:
        Integer count of URL query parameters.

        Example:
        | ${result}= | Generic Capture URL Query Parameter Count |
        """
        params = self.generic_capture_url_query_parameters()
        return len(params or {})

    @keyword("Generic Assert URL Hash Present")
    def generic_assert_url_hash_present(self, fail_on_error=True):
        """Asserts the current URL has a non-empty hash fragment.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL has a non-empty hash fragment.

        Example:
        | ${result}= | Generic Assert URL Hash Present |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.hash || ''); }",
            all_elements=False,
        ) or "")
        ok = actual not in ("", "#")
        if not ok and self._bool(fail_on_error):
            self._fail("URL has no hash fragment")
        return ok



    @keyword("Generic Capture URL Path Last Segment")
    def generic_capture_url_path_last_segment(self):
        """Returns the last non-empty segment of the current URL path, or an empty string.

        Arguments:
        No arguments.

        Returns:
        Decoded last path segment, or an empty string at the site root.

        Example:
        | ${result}= | Generic Capture URL Path Last Segment |
        """
        segments = self.generic_capture_url_path_segments()
        return segments[-1] if segments else ""

    @keyword("Generic Assert URL Has Query String")
    def generic_assert_url_has_query_string(self, fail_on_error=True):
        """Asserts the current URL contains at least one query parameter.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL has at least one query parameter.

        Example:
        | ${result}= | Generic Assert URL Has Query String |
        """
        ok = self.generic_capture_url_query_parameter_count() > 0
        if not ok and self._bool(fail_on_error):
            self._fail("URL has no query parameters")
        return ok



    @keyword("Generic Assert URL Path Not Equals")
    def generic_assert_url_path_not_equals(self, expected_path, ignore_case=False, fail_on_error=True):
        """Asserts the current URL pathname does not equal the given path.

        Arguments:
        - ``expected_path`` (required): Path that must not match the current pathname.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL pathname differs from the expected path.

        Example:
        | ${result}= | Generic Assert URL Path Not Equals | /login |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.pathname || ''); }",
            all_elements=False,
        ) or "")
        expected = str(expected_path)
        if not expected.startswith("/"):
            expected = "/" + expected
        ok = actual.lower() != expected.lower() if self._bool(ignore_case) else actual != expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path was '{actual}', expected a path other than '{expected}'")
        return ok

    @keyword("Generic Capture URL Query Parameter Names")
    def generic_capture_url_query_parameter_names(self):
        """Returns the names of query parameters in the current URL.

        Arguments:
        No arguments.

        Returns:
        List of query parameter names in URL order.

        Example:
        | ${result}= | Generic Capture URL Query Parameter Names |
        """
        params = self.generic_capture_url_query_parameters()
        return list(params.keys())



    @keyword("Generic Assert URL Port Equals")
    def generic_assert_url_port_equals(self, expected_port, fail_on_error=True):
        """Asserts the current URL port equals the expected port (defaults 80/443 applied).

        Arguments:
        - ``expected_port`` (required): Expected port number or string.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the current URL port matches.

        Example:
        | ${result}= | Generic Assert URL Port Equals | 443 |
        """
        actual = str(self.generic_capture_url_port())
        ok = actual == str(expected_port)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL port was '{actual}', expected '{expected_port}'")
        return ok

    @keyword("Generic Capture URL Path First Segment")
    def generic_capture_url_path_first_segment(self):
        """Returns the first non-empty segment of the current URL path, or an empty string.

        Arguments:
        No arguments.

        Returns:
        Decoded first path segment, or an empty string at the site root.

        Example:
        | ${result}= | Generic Capture URL Path First Segment |
        """
        segments = self.generic_capture_url_path_segments()
        return segments[0] if segments else ""



    @keyword("Generic Assert URL Host Not Equals")
    def generic_assert_url_host_not_equals(self, unexpected_host, ignore_case=False, fail_on_error=True):
        """Asserts the current URL host (hostname:port) differs from the given host.

        Arguments:
        - ``unexpected_host`` (required): Host value that must not match the current URL host.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL host differs from the unexpected host.

        Example:
        | ${result}= | Generic Assert URL Host Not Equals | staging.example.com |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.host || ''); }",
            all_elements=False,
        ) or "")
        unexpected = str(unexpected_host)
        ok = actual.lower() != unexpected.lower() if self._bool(ignore_case) else actual != unexpected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL host was '{actual}', expected a host other than '{unexpected}'")
        return ok

    @keyword("Generic Assert URL Query Parameter Not Equals")
    def generic_assert_url_query_parameter_not_equals(self, parameter_name, unexpected_value, fail_on_error=True):
        """Asserts a URL query parameter is absent or differs from the given value.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.
        - ``unexpected_value`` (required): Value that must not match the parameter value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the parameter is absent or has a different value.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Not Equals | page | 1 |
        """
        params = self.generic_capture_url_query_parameters()
        actual = params.get(str(parameter_name))
        if isinstance(actual, list):
            actual = actual[0] if actual else None
        unexpected = str(unexpected_value)
        ok = actual is None or str(actual) != unexpected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' was '{actual}', expected something other than '{unexpected}'")
        return ok



    @keyword("Generic Assert URL Path Contains")
    def generic_assert_url_path_contains(self, path_contains, ignore_case=False, fail_on_error=True):
        """Asserts the current URL pathname contains the given text.

        Arguments:
        - ``path_contains`` (required): Substring expected in the URL pathname.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL pathname contains the text.

        Example:
        | ${result}= | Generic Assert URL Path Contains | /orders/ |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.pathname || ''); }",
            all_elements=False,
        ) or "")
        needle = str(path_contains)
        if self._bool(ignore_case):
            ok = needle.lower() in actual.lower()
        else:
            ok = needle in actual
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path was '{actual}', expected to contain '{path_contains}'")
        return ok

    @keyword("Generic Capture URL Origin")
    def generic_capture_url_origin(self):
        """Returns the current URL origin (scheme://host[:port]).

        Arguments:
        No arguments.

        Returns:
        String URL origin.

        Example:
        | ${result}= | Generic Capture URL Origin |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const loc = window.location; return String(loc.origin || (loc.protocol + '//' + loc.host)); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture URL Scheme")
    def generic_capture_url_scheme(self):
        """Returns the current URL scheme without the trailing colon.

        Arguments:
        No arguments.

        Returns:
        String scheme such as ``https`` or ``http``.

        Example:
        | ${result}= | Generic Capture URL Scheme |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.protocol || '').replace(/:$/, ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Assert URL Port Not Equals")
    def generic_assert_url_port_not_equals(self, unexpected_port, fail_on_error=True):
        """Asserts the current URL port differs from the unexpected port.

        Arguments:
        - ``unexpected_port`` (required): Port value that must not match the current URL port.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the current URL port differs from the unexpected port.

        Example:
        | ${result}= | Generic Assert URL Port Not Equals | 8080 |
        """
        actual = str(self.generic_capture_url_port())
        ok = actual != str(unexpected_port)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL port was '{actual}', expected a port other than '{unexpected_port}'")
        return ok

    @keyword("Generic Capture URL Fragment")
    def generic_capture_url_fragment(self):
        """Returns the current URL fragment without the leading hash.

        Arguments:
        No arguments.

        Returns:
        String URL fragment (for example ``section``), or an empty string when absent.

        Example:
        | ${result}= | Generic Capture URL Fragment |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.hash || '').replace(/^#/, ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Assert URL Fragment Equals")
    def generic_assert_url_fragment_equals(self, expected_fragment, ignore_case=False, fail_on_error=True):
        """Asserts the current URL fragment equals the expected fragment.

        Arguments:
        - ``expected_fragment`` (required): Expected URL fragment (with or without a leading hash).
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL fragment matches.

        Example:
        | ${result}= | Generic Assert URL Fragment Equals | section |
        """
        actual = self.generic_capture_url_fragment()
        expected = str(expected_fragment).lstrip("#")
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL fragment was '{actual}', expected '{expected}'")
        return ok

    @keyword("Generic Assert URL Fragment Contains")
    def generic_assert_url_fragment_contains(self, fragment_contains, ignore_case=False, fail_on_error=True):
        """Asserts the current URL fragment contains the expected text.

        Arguments:
        - ``fragment_contains`` (required): Substring expected inside the URL fragment.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL fragment contains the text.

        Example:
        | ${result}= | Generic Assert URL Fragment Contains | section |
        """
        actual = self.generic_capture_url_fragment()
        needle = str(fragment_contains).lstrip("#")
        ok = needle.lower() in actual.lower() if self._bool(ignore_case) else needle in actual
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL fragment was '{actual}', expected to contain '{needle}'")
        return ok

    @keyword("Generic Assert URL Host Contains")
    def generic_assert_url_host_contains(self, host_contains, ignore_case=False, fail_on_error=True):
        """Asserts the current URL host (hostname:port) contains the expected text.

        Arguments:
        - ``host_contains`` (required): Substring expected inside the current URL host.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL host contains the text.

        Example:
        | ${result}= | Generic Assert URL Host Contains | example |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.host || ''); }",
            all_elements=False,
        ) or "")
        needle = str(host_contains)
        ok = needle.lower() in actual.lower() if self._bool(ignore_case) else needle in actual
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL host was '{actual}', expected to contain '{needle}'")
        return ok

    @keyword("Generic Assert URL Host Ends With")
    def generic_assert_url_host_ends_with(self, host_suffix, ignore_case=False, fail_on_error=True):
        """Asserts the current URL host (hostname:port) ends with the expected suffix.

        Arguments:
        - ``host_suffix`` (required): Suffix expected at the end of the current URL host.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL host ends with the suffix.

        Example:
        | ${result}= | Generic Assert URL Host Ends With | example.com |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.host || ''); }",
            all_elements=False,
        ) or "")
        suffix = str(host_suffix)
        ok = actual.lower().endswith(suffix.lower()) if self._bool(ignore_case) else actual.endswith(suffix)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL host was '{actual}', expected to end with '{suffix}'")
        return ok

    @keyword("Generic Assert URL Fragment Not Contains")
    def generic_assert_url_fragment_not_contains(self, unexpected_fragment, ignore_case=False, fail_on_error=True):
        """Asserts the current URL fragment does not contain the unexpected text.

        Arguments:
        - ``unexpected_fragment`` (required): Substring that must not appear in the URL fragment.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL fragment does not contain the text.

        Example:
        | ${result}= | Generic Assert URL Fragment Not Contains | error |
        """
        actual = self.generic_capture_url_fragment()
        needle = str(unexpected_fragment).lstrip("#")
        ok = needle.lower() not in actual.lower() if self._bool(ignore_case) else needle not in actual
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL fragment was '{actual}', expected not to contain '{needle}'")
        return ok

    @keyword("Generic Assert URL Query Parameter Names Contains")
    def generic_assert_url_query_parameter_names_contains(self, parameter_name, fail_on_error=True):
        """Asserts the current URL query parameter names include the given name.

        Arguments:
        - ``parameter_name`` (required): Query parameter name expected to be present.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a query parameter with that name exists.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Names Contains | page |
        """
        names = self.generic_capture_url_query_parameter_names()
        ok = str(parameter_name) in names
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter names {names} do not include '{parameter_name}'")
        return ok

    @keyword("Generic Assert URL Query Parameter Count At Least")
    def generic_assert_url_query_parameter_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts the current URL has at least the minimum number of query parameters.

        Arguments:
        - ``minimum_count`` (required): Minimum number of query parameters required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the query parameter count is at least the minimum.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Count At Least | 1 |
        """
        actual = int(self.generic_capture_url_query_parameter_count())
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL had {actual} query parameter(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert URL Query Parameter Contains")
    def generic_assert_url_query_parameter_contains(self, parameter_name, expected_substring, ignore_case=False, fail_on_error=True):
        """Asserts a URL query parameter exists and its value contains the expected substring.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.
        - ``expected_substring`` (required): Substring expected inside the parameter value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the parameter value contains the substring.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Contains | q | shoe |
        """
        params = self.generic_capture_url_query_parameters()
        actual = params.get(str(parameter_name))
        if isinstance(actual, list):
            actual = actual[0] if actual else None
        needle = str(expected_substring)
        ok = actual is not None and (needle.lower() in str(actual).lower() if self._bool(ignore_case) else needle in str(actual))
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' was '{actual}', expected to contain '{expected_substring}'")
        return ok

    @keyword("Generic Assert URL Query Parameter Matches Regex")
    def generic_assert_url_query_parameter_matches_regex(self, parameter_name, pattern, ignore_case=False, fail_on_error=True):
        """Asserts a URL query parameter exists and its value matches a regular expression.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.
        - ``pattern`` (required): Regular expression pattern expected to match the parameter value.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the parameter value matches the regular expression.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Matches Regex | page | ^[0-9]+$ |
        """
        params = self.generic_capture_url_query_parameters()
        actual = params.get(str(parameter_name))
        if isinstance(actual, list):
            actual = actual[0] if actual else None
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = actual is not None and re.search(str(pattern), str(actual), flags) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' was '{actual}', expected to match '{pattern}'")
        return ok

    @keyword("Generic Assert URL Origin Not Equals")
    def generic_assert_url_origin_not_equals(self, unexpected_origin, ignore_case=False, fail_on_error=True):
        """Asserts the current URL origin differs from the unexpected origin.

        Arguments:
        - ``unexpected_origin`` (required): Origin value that must not match the current URL origin.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL origin differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert URL Origin Not Equals | https://staging.example.com |
        """
        actual = self.generic_capture_url_origin()
        unexpected = str(unexpected_origin)
        ok = actual.lower() != unexpected.lower() if self._bool(ignore_case) else actual != unexpected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL origin was '{actual}', expected something other than '{unexpected}'")
        return ok

    @keyword("Generic Assert URL Scheme Not Equals")
    def generic_assert_url_scheme_not_equals(self, unexpected_scheme, ignore_case=True, fail_on_error=True):
        """Asserts the current URL scheme differs from the unexpected scheme.

        Arguments:
        - ``unexpected_scheme`` (required): Scheme value (for example ``http``) that must not match.
        - ``ignore_case`` (default ``True``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL scheme differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert URL Scheme Not Equals | http |
        """
        actual = self.generic_capture_url_scheme()
        unexpected = str(unexpected_scheme)
        ok = actual.lower() != unexpected.lower() if self._bool(ignore_case) else actual != unexpected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL scheme was '{actual}', expected something other than '{unexpected}'")
        return ok

    @keyword("Generic Capture URL Query Parameter Value Length")
    def generic_capture_url_query_parameter_value_length(self, parameter_name):
        """Returns the character length of a URL query parameter value, or -1 when absent.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.

        Returns:
        Integer character length of the parameter value, or ``-1`` when absent.

        Example:
        | ${result}= | Generic Capture URL Query Parameter Value Length | q |
        """
        params = self.generic_capture_url_query_parameters()
        actual = params.get(str(parameter_name))
        if isinstance(actual, list):
            actual = actual[0] if actual else None
        return -1 if actual is None else len(str(actual))

    @keyword("Generic Assert URL Query Parameter Value Length At Least")
    def generic_assert_url_query_parameter_value_length_at_least(self, parameter_name, minimum_length, fail_on_error=True):
        """Asserts a URL query parameter exists and its value length is at least the minimum.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.
        - ``minimum_length`` (required): Minimum required value length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the parameter value length is at least the minimum.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Value Length At Least | q | 3 |
        """
        actual = self.generic_capture_url_query_parameter_value_length(parameter_name)
        ok = actual >= 0 and int(actual) >= int(minimum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' value length was {actual}, expected at least {minimum_length}")
        return ok

    @keyword("Generic Assert URL Query Parameter Value Length At Most")
    def generic_assert_url_query_parameter_value_length_at_most(self, parameter_name, maximum_length, fail_on_error=True):
        """Asserts a URL query parameter exists and its value length is at most the maximum.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.
        - ``maximum_length`` (required): Maximum allowed value length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the parameter value length is at most the maximum.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Value Length At Most | q | 20 |
        """
        actual = self.generic_capture_url_query_parameter_value_length(parameter_name)
        ok = actual >= 0 and int(actual) <= int(maximum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' value length was {actual}, expected at most {maximum_length}")
        return ok

    @keyword("Generic Assert URL Query Parameter Value Not Contains")
    def generic_assert_url_query_parameter_value_not_contains(self, parameter_name, unexpected_substring, ignore_case=False, fail_on_error=True):
        """Asserts a URL query parameter does not contain the unexpected substring.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.
        - ``unexpected_substring`` (required): Substring that must not appear in the parameter value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the parameter is absent or its value does not contain the substring.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Value Not Contains | q | error |
        """
        params = self.generic_capture_url_query_parameters()
        actual = params.get(str(parameter_name))
        if isinstance(actual, list):
            actual = actual[0] if actual else None
        needle = str(unexpected_substring)
        if actual is None:
            ok = True
        else:
            ok = needle.lower() not in str(actual).lower() if self._bool(ignore_case) else needle not in str(actual)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' was '{actual}', expected not to contain '{unexpected_substring}'")
        return ok

    @keyword("Generic Assert URL Query Parameter Value Length Equals")
    def generic_assert_url_query_parameter_value_length_equals(self, parameter_name, expected_length, fail_on_error=True):
        """Asserts a URL query parameter exists and its value length equals the expected value.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.
        - ``expected_length`` (required): Exact expected value length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the parameter value length matches the expected length.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Value Length Equals | q | 5 |
        """
        actual = self.generic_capture_url_query_parameter_value_length(parameter_name)
        ok = actual >= 0 and int(actual) == int(expected_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' value length was {actual}, expected {expected_length}")
        return ok

    @keyword("Generic Assert URL Query Parameter Value Not Matches Regex")
    def generic_assert_url_query_parameter_value_not_matches_regex(self, parameter_name, pattern, ignore_case=False, fail_on_error=True):
        """Asserts a URL query parameter is absent or its value does not match a regular expression.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.
        - ``pattern`` (required): Regular expression that must not match the parameter value.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the parameter is absent or its value does not match the regex.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Value Not Matches Regex | q | ^error |
        """
        params = self.generic_capture_url_query_parameters()
        actual = params.get(str(parameter_name))
        if isinstance(actual, list):
            actual = actual[0] if actual else None
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = actual is None or re.search(str(pattern), str(actual), flags) is None
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' was '{actual}', expected not to match '{pattern}'")
        return ok

    @keyword("Generic Assert URL Query Parameter Value Length Not Equals")
    def generic_assert_url_query_parameter_value_length_not_equals(self, parameter_name, unexpected_length, fail_on_error=True):
        """Asserts a URL query parameter exists and its value length differs from the unexpected length.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.
        - ``unexpected_length`` (required): Value length that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the parameter value length differs from the unexpected length.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Value Length Not Equals | q | 10 |
        """
        actual = self.generic_capture_url_query_parameter_value_length(parameter_name)
        ok = actual >= 0 and int(actual) != int(unexpected_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter '{parameter_name}' value length was {actual}, expected something other than {unexpected_length}")
        return ok

    @keyword("Generic Assert URL Filename Ends With")
    def generic_assert_url_filename_ends_with(self, suffix, ignore_case=False, fail_on_error=True):
        """Asserts the current URL path filename ends with the given suffix.

        Arguments:
        - ``suffix`` (required): Suffix expected at the end of the URL filename.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL filename ends with the suffix.

        Example:
        | ${result}= | Generic Assert URL Filename Ends With | .html |
        """
        actual = str(self.generic_capture_url_filename() or "")
        expected = str(suffix)
        ok = actual.lower().endswith(expected.lower()) if self._bool(ignore_case) else actual.endswith(expected)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL filename was '{actual}', expected to end with '{suffix}'")
        return ok

    @keyword("Generic Assert URL Filename Matches Regex")
    def generic_assert_url_filename_matches_regex(self, pattern, ignore_case=False, fail_on_error=True):
        """Asserts the current URL path filename matches a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression expected to match the URL filename.
        - ``ignore_case`` (default ``False``): When ``True``, match case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL filename matches the regex.

        Example:
        | ${result}= | Generic Assert URL Filename Matches Regex | .*[.]html$ |
        """
        actual = str(self.generic_capture_url_filename() or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), actual, flags) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL filename was '{actual}', expected to match '{pattern}'")
        return ok

    @keyword("Generic Assert URL Path Depth At Most")
    def generic_assert_url_path_depth_at_most(self, maximum_depth, fail_on_error=True):
        """Asserts the current URL path has at most the maximum number of non-empty segments.

        Arguments:
        - ``maximum_depth`` (required): Maximum allowed path depth.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL path depth is at most the maximum.

        Example:
        | ${result}= | Generic Assert URL Path Depth At Most | 3 |
        """
        actual = int(self.generic_capture_url_path_depth() or 0)
        ok = actual <= int(maximum_depth)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path depth was {actual}, expected at most {maximum_depth}")
        return ok

    @keyword("Generic Assert URL Query Parameter Names Not Contains")
    def generic_assert_url_query_parameter_names_not_contains(self, parameter_name, fail_on_error=True):
        """Asserts the query string does not contain a parameter with the given name.

        Arguments:
        - ``parameter_name`` (required): Query parameter name that must be absent.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the parameter name is not present in the query string.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Names Not Contains | debug |
        """
        names = [str(name) for name in (self.generic_capture_url_query_parameter_names() or [])]
        ok = str(parameter_name) not in names
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL query parameter name '{parameter_name}' was unexpectedly present: {names}")
        return ok

    @keyword("Generic Assert URL Scheme Starts With")
    def generic_assert_url_scheme_starts_with(self, prefix, ignore_case=False, fail_on_error=True):
        """Asserts the current URL scheme starts with the expected prefix.

        Arguments:
        - ``prefix`` (required): Prefix expected at the start of the URL scheme.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL scheme starts with the prefix.

        Example:
        | ${result}= | Generic Assert URL Scheme Starts With | http |
        """
        actual = str(self.generic_capture_url_scheme() or "")
        expected = str(prefix)
        ok = actual.lower().startswith(expected.lower()) if self._bool(ignore_case) else actual.startswith(expected)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL scheme was '{actual}', expected to start with '{prefix}'")
        return ok

    @keyword("Generic Assert URL Query Parameter Names Count At Least")
    def generic_assert_url_query_parameter_names_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts the current URL query string has at least the minimum number of parameters.

        Arguments:
        - ``minimum_count`` (required): Minimum number of query parameters required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the query parameter count is at least the minimum.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Names Count At Least | 1 |
        """
        names = list(self.generic_capture_url_query_parameter_names() or [])
        ok = len(names) >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL had {len(names)} query parameter name(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert URL Path Depth Not Equals")
    def generic_assert_url_path_depth_not_equals(self, unexpected_depth, fail_on_error=True):
        """Asserts the current URL path depth differs from the unexpected depth.

        Arguments:
        - ``unexpected_depth`` (required): Path depth that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL path depth differs from the unexpected depth.

        Example:
        | ${result}= | Generic Assert URL Path Depth Not Equals | 0 |
        """
        actual = int(self.generic_capture_url_path_depth() or 0)
        ok = actual != int(unexpected_depth)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path depth was {actual}, expected something other than {unexpected_depth}")
        return ok

    @keyword("Generic Assert URL Scheme Ends With")
    def generic_assert_url_scheme_ends_with(self, suffix, ignore_case=False, fail_on_error=True):
        """Asserts the current URL scheme ends with the expected suffix.

        Arguments:
        - ``suffix`` (required): Suffix expected at the end of the URL scheme.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL scheme ends with the suffix.

        Example:
        | ${result}= | Generic Assert URL Scheme Ends With | s |
        """
        actual = str(self.generic_capture_url_scheme() or "")
        expected = str(suffix)
        ok = actual.lower().endswith(expected.lower()) if self._bool(ignore_case) else actual.endswith(expected)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL scheme was '{actual}', expected to end with '{suffix}'")
        return ok

    @keyword("Generic Assert URL Query Parameter Names Count At Most")
    def generic_assert_url_query_parameter_names_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts the current URL query string has at most the maximum number of parameters.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of query parameters.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the query parameter count is at most the maximum.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Names Count At Most | 5 |
        """
        names = list(self.generic_capture_url_query_parameter_names() or [])
        ok = len(names) <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL had {len(names)} query parameter name(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert URL Path First Segment Not Equals")
    def generic_assert_url_path_first_segment_not_equals(self, segment, ignore_case=False, fail_on_error=True):
        """Asserts the first URL path segment differs from the unexpected segment.

        Arguments:
        - ``segment`` (required): Path segment that must not match.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first path segment differs from the unexpected segment.

        Example:
        | ${result}= | Generic Assert URL Path First Segment Not Equals | admin |
        """
        actual = str(self.generic_capture_url_path_first_segment() or "")
        expected = str(segment)
        ok = actual.lower() != expected.lower() if self._bool(ignore_case) else actual != expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL first path segment was unexpectedly '{actual}'")
        return ok

    @keyword("Generic Assert URL Path Last Segment Not Equals")
    def generic_assert_url_path_last_segment_not_equals(self, segment, ignore_case=False, fail_on_error=True):
        """Asserts the last URL path segment differs from the unexpected segment.

        Arguments:
        - ``segment`` (required): Last path segment that must not match.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last path segment differs from the unexpected segment.

        Example:
        | ${result}= | Generic Assert URL Path Last Segment Not Equals | login |
        """
        actual = str(self.generic_capture_url_path_last_segment() or "")
        expected = str(segment)
        ok = actual.lower() != expected.lower() if self._bool(ignore_case) else actual != expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL last path segment was unexpectedly '{actual}'")
        return ok

    @keyword("Generic Assert URL Path Depth At Least")
    def generic_assert_url_path_depth_at_least(self, minimum_depth, fail_on_error=True):
        """Asserts the current URL path has at least the minimum number of non-empty segments.

        Arguments:
        - ``minimum_depth`` (required): Minimum required URL path depth.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL path depth is at least the minimum.

        Example:
        | ${result}= | Generic Assert URL Path Depth At Least | 1 |
        """
        actual = int(self.generic_capture_url_path_depth() or 0)
        ok = actual >= int(minimum_depth)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path depth was {actual}, expected at least {minimum_depth}")
        return ok

    @keyword("Generic Assert URL Host Starts With")
    def generic_assert_url_host_starts_with(self, prefix, ignore_case=False, fail_on_error=True):
        """Asserts the current URL hostname starts with the expected prefix.

        Arguments:
        - ``prefix`` (required): Prefix expected at the start of the URL hostname.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL hostname starts with the prefix.

        Example:
        | ${result}= | Generic Assert URL Host Starts With | app |
        """
        actual = str(self.generic_capture_url_hostname() or "")
        expected = str(prefix)
        ok = actual.lower().startswith(expected.lower()) if self._bool(ignore_case) else actual.startswith(expected)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL hostname was '{actual}', expected to start with '{prefix}'")
        return ok

    @keyword("Generic Assert URL Query Parameter Count At Most")
    def generic_assert_url_query_parameter_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts the current URL has at most the maximum number of query parameters.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of query parameters.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the query parameter count is at most the maximum.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Count At Most | 3 |
        """
        actual = int(self.generic_capture_url_query_parameter_count() or 0)
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL has {actual} query parameter(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert URL Filename Not Ends With")
    def generic_assert_url_filename_not_ends_with(self, unexpected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts the current URL filename does not end with the unexpected suffix.

        Arguments:
        - ``unexpected_suffix`` (required): Suffix that must not end the URL filename.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL filename does not end with the suffix.

        Example:
        | ${result}= | Generic Assert URL Filename Not Ends With | .php |
        """
        actual = str(self.generic_capture_url_filename() or "")
        suffix = str(unexpected_suffix)
        ok = not (actual.lower().endswith(suffix.lower()) if self._bool(ignore_case) else actual.endswith(suffix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL filename was '{actual}', expected not to end with '{unexpected_suffix}'")
        return ok

    @keyword("Generic Assert URL Filename Contains")
    def generic_assert_url_filename_contains(self, expected_substring, ignore_case=False, fail_on_error=True):
        """Asserts the current URL filename contains the expected substring.

        Arguments:
        - ``expected_substring`` (required): Substring expected inside the URL filename.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL filename contains the substring.

        Example:
        | ${result}= | Generic Assert URL Filename Contains | report |
        """
        actual = str(self.generic_capture_url_filename() or "")
        needle = str(expected_substring)
        ok = needle.lower() in actual.lower() if self._bool(ignore_case) else needle in actual
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL filename was '{actual}', expected to contain '{expected_substring}'")
        return ok

    @keyword("Generic Assert URL Filename Not Contains")
    def generic_assert_url_filename_not_contains(self, unexpected_substring, ignore_case=False, fail_on_error=True):
        """Asserts the current URL filename does not contain the unexpected substring.

        Arguments:
        - ``unexpected_substring`` (required): Substring that must not appear in the URL filename.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL filename does not contain the substring.

        Example:
        | ${result}= | Generic Assert URL Filename Not Contains | login |
        """
        actual = str(self.generic_capture_url_filename() or "")
        needle = str(unexpected_substring)
        ok = not (needle.lower() in actual.lower() if self._bool(ignore_case) else needle in actual)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL filename '{actual}' unexpectedly contained '{unexpected_substring}'")
        return ok

    @keyword("Generic Assert URL Query Parameter Count Equals")
    def generic_assert_url_query_parameter_count_equals(self, expected_count, fail_on_error=True):
        """Asserts the current URL query parameter count equals the expected count.

        Arguments:
        - ``expected_count`` (required): Expected number of query parameters.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the query parameter count matches.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Count Equals | 2 |
        """
        actual = int(self.generic_capture_url_query_parameter_count() or 0)
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL has {actual} query parameter(s), expected {expected_count}")
        return ok

    @keyword("Generic Assert URL Query Parameter Names Count Equals")
    def generic_assert_url_query_parameter_names_count_equals(self, expected_count, fail_on_error=True):
        """Asserts the number of query parameter names in the current URL equals the expected count.

        Arguments:
        - ``expected_count`` (required): Expected number of query parameter names.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the query parameter name count matches.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Names Count Equals | 2 |
        """
        actual = len(self.generic_capture_url_query_parameter_names() or [])
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL has {actual} query parameter name(s), expected {expected_count}")
        return ok

    @keyword("Generic Assert URL Query Parameter Names Count Not Equals")
    def generic_assert_url_query_parameter_names_count_not_equals(self, unexpected_count, fail_on_error=True):
        """Asserts the number of query parameter names differs from the unexpected count.

        Arguments:
        - ``unexpected_count`` (required): Query parameter name count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the query parameter name count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Names Count Not Equals | 0 |
        """
        actual = len(self.generic_capture_url_query_parameter_names() or [])
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL has {actual} query parameter name(s), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert URL Port At Least")
    def generic_assert_url_port_at_least(self, minimum_port, fail_on_error=True):
        """Asserts the current URL port is at least the minimum port number.

        Arguments:
        - ``minimum_port`` (required): Minimum allowed port number.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the current URL port is at least the minimum.

        Example:
        | ${result}= | Generic Assert URL Port At Least | 80 |
        """
        raw = str(self.generic_capture_url_port() or "").strip()
        actual = int(raw) if raw.isdigit() else 0
        ok = actual >= int(minimum_port)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL port was '{raw}', expected at least {minimum_port}")
        return ok

    @keyword("Generic Assert URL Port At Most")
    def generic_assert_url_port_at_most(self, maximum_port, fail_on_error=True):
        """Asserts the current URL port is at most the maximum port number.

        Arguments:
        - ``maximum_port`` (required): Maximum allowed port number.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the current URL port is at most the maximum.

        Example:
        | ${result}= | Generic Assert URL Port At Most | 443 |
        """
        raw = str(self.generic_capture_url_port() or "").strip()
        actual = int(raw) if raw.isdigit() else 0
        ok = actual <= int(maximum_port)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL port was '{raw}', expected at most {maximum_port}")
        return ok

    @keyword("Generic Assert URL Query Parameter Count Not Equals")
    def generic_assert_url_query_parameter_count_not_equals(self, unexpected_count, fail_on_error=True):
        """Asserts the current URL query parameter count differs from the unexpected count.

        Arguments:
        - ``unexpected_count`` (required): Query parameter count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the query parameter count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert URL Query Parameter Count Not Equals | 0 |
        """
        actual = int(self.generic_capture_url_query_parameter_count() or 0)
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL has {actual} query parameter(s), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert URL Path Depth Equals")
    def generic_assert_url_path_depth_equals(self, expected_depth, fail_on_error=True):
        """Asserts the current URL path has exactly the expected number of segments.

        Arguments:
        - ``expected_depth`` (required): Expected number of non-empty URL path segments.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL path depth equals the expected depth.

        Example:
        | ${result}= | Generic Assert URL Path Depth Equals | 2 |
        """
        actual = int(self.generic_capture_url_path_depth() or 0)
        ok = actual == int(expected_depth)
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path depth was {actual}, expected {expected_depth}")
        return ok

    @keyword("Generic Assert URL Filename Not Matches Regex")
    def generic_assert_url_filename_not_matches_regex(self, pattern, ignore_case=False, fail_on_error=True):
        """Asserts the current URL filename does not match a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression pattern that must not match the URL filename.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL filename does not match the pattern.

        Example:
        | ${result}= | Generic Assert URL Filename Not Matches Regex | .*[.]php$ |
        """
        filename = str(self.generic_capture_url_filename() or "")
        flags = 0
        for attr in ("IGNORECASE",):
            if self._bool(ignore_case):
                import re
                flags = re.IGNORECASE
        try:
            matched = __import__("re").search(str(pattern), filename, flags) is not None
        except Exception as error:
            self._fail(f"Invalid regex pattern '{pattern}': {error}")
        ok = not matched
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL filename '{filename}' unexpectedly matched '{pattern}'")
        return ok

    @keyword("Generic Assert URL Path First Segment Not Empty")
    def generic_assert_url_path_first_segment_not_empty(self, fail_on_error=True):
        """Asserts the first non-empty segment of the current URL path is present.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first URL path segment is non-empty.

        Example:
        | ${result}= | Generic Assert URL Path First Segment Not Empty |
        """
        actual = str(self.generic_capture_url_path_first_segment() or "").strip()
        ok = actual != ""
        if not ok and self._bool(fail_on_error):
            self._fail("URL path first segment was empty")
        return ok

    @keyword("Generic Assert URL Path Last Segment Not Empty")
    def generic_assert_url_path_last_segment_not_empty(self, fail_on_error=True):
        """Asserts the last non-empty segment of the current URL path is present.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last URL path segment is non-empty.

        Example:
        | ${result}= | Generic Assert URL Path Last Segment Not Empty |
        """
        actual = str(self.generic_capture_url_path_last_segment() or "").strip()
        ok = actual != ""
        if not ok and self._bool(fail_on_error):
            self._fail("URL path last segment was empty")
        return ok

    @keyword("Generic Assert URL Path First Segment Equals")
    def generic_assert_url_path_first_segment_equals(self, expected_segment, ignore_case=False, fail_on_error=True):
        """Asserts the first segment of the current URL path equals the expected segment.

        Arguments:
        - ``expected_segment`` (required): Expected first URL path segment (without leading slash).
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the first path segment matches.

        Example:
        | ${result}= | Generic Assert URL Path First Segment Equals | home |
        """
        actual = str(self.generic_capture_url_path_first_segment() or "")
        expected = str(expected_segment).lstrip("/")
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path first segment was '{actual}', expected '{expected_segment}'")
        return ok

    @keyword("Generic Assert URL Path Last Segment Equals")
    def generic_assert_url_path_last_segment_equals(self, expected_segment, ignore_case=False, fail_on_error=True):
        """Asserts the last segment of the current URL path equals the expected segment.

        Arguments:
        - ``expected_segment`` (required): Expected last URL path segment (without leading slash).
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the last path segment matches.

        Example:
        | ${result}= | Generic Assert URL Path Last Segment Equals | report |
        """
        actual = str(self.generic_capture_url_path_last_segment() or "")
        expected = str(expected_segment).lstrip("/")
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path last segment was '{actual}', expected '{expected_segment}'")
        return ok

    @keyword("Generic Wait For URL Path Equals")
    def generic_wait_for_url_path_equals(self, expected_path, ignore_case=False, timeout=None):
        """Waits until the current URL pathname equals the expected path.

        Arguments:
        - ``expected_path`` (required): Expected URL path value (with or without a leading slash).
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the URL pathname equals the expected path.

        Example:
        | ${result}= | Generic Wait For URL Path Equals | /dashboard |
        """
        expected = str(expected_path)
        if not expected.startswith("/"):
            expected = "/" + expected

        def predicate():
            actual = str(self.web.evaluate_javascript(
                "html",
                "(elements,arg)=>{ return String(window.location.pathname || ''); }",
                all_elements=False,
            ) or "")
            return actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected

        self._wait_until(predicate, timeout, f"URL path did not become '{expected}'")
        return True

    @keyword("Generic Wait For URL Fragment Equals")
    def generic_wait_for_url_fragment_equals(self, expected_fragment, ignore_case=False, timeout=None):
        """Waits until the current URL fragment equals the expected fragment.

        Arguments:
        - ``expected_fragment`` (required): Expected URL fragment (with or without a leading hash).
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the URL fragment equals the expected fragment.

        Example:
        | ${result}= | Generic Wait For URL Fragment Equals | section |
        """
        expected = str(expected_fragment).lstrip("#")

        def predicate():
            actual = str(self.generic_capture_url_fragment() or "")
            return actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected

        self._wait_until(predicate, timeout, f"URL fragment did not become '{expected}'")
        return True

    @keyword("Generic Wait For URL Query Parameter Equals")
    def generic_wait_for_url_query_parameter_equals(self, parameter_name, expected_value, ignore_case=False, timeout=None):
        """Waits until a URL query parameter equals the expected value.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.
        - ``expected_value`` (required): Expected query parameter value.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the query parameter equals the expected value.

        Example:
        | ${result}= | Generic Wait For URL Query Parameter Equals | page | 2 |
        """
        expected = str(expected_value)

        def predicate():
            params = self.generic_capture_url_query_parameters() or {}
            actual = params.get(str(parameter_name))
            if isinstance(actual, list):
                actual = actual[0] if actual else None
            if actual is None:
                return False
            return str(actual).lower() == expected.lower() if self._bool(ignore_case) else str(actual) == expected

        self._wait_until(predicate, timeout, f"URL query parameter '{parameter_name}' did not become '{expected}'")
        return True

    @keyword("Generic Wait For URL Query Parameter Not Equals")
    def generic_wait_for_url_query_parameter_not_equals(self, parameter_name, unexpected_value, ignore_case=False, timeout=None):
        """Waits until a URL query parameter is absent or differs from the unexpected value.

        Arguments:
        - ``parameter_name`` (required): Name of the query parameter to inspect.
        - ``unexpected_value`` (required): Value that must not match the parameter value.
        - ``ignore_case`` (default ``False``): When ``True``, compare values case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the query parameter is absent or differs from the unexpected value.

        Example:
        | ${result}= | Generic Wait For URL Query Parameter Not Equals | loading | true |
        """
        unexpected = str(unexpected_value)

        def predicate():
            params = self.generic_capture_url_query_parameters() or {}
            actual = params.get(str(parameter_name))
            if isinstance(actual, list):
                actual = actual[0] if actual else None
            if actual is None:
                return True
            return str(actual).lower() != unexpected.lower() if self._bool(ignore_case) else str(actual) != unexpected

        self._wait_until(predicate, timeout, f"URL query parameter '{parameter_name}' still equaled '{unexpected}'")
        return True

    @keyword("Generic Wait For URL Filename Equals")
    def generic_wait_for_url_filename_equals(self, expected_filename, ignore_case=False, timeout=None):
        """Waits until the current URL filename equals the expected filename.

        Arguments:
        - ``expected_filename`` (required): Expected URL filename (for example ``report.pdf``).
        - ``ignore_case`` (default ``False``): When ``True``, compare filenames case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the URL filename equals the expected filename.

        Example:
        | ${result}= | Generic Wait For URL Filename Equals | report.pdf |
        """
        expected = str(expected_filename)

        def predicate():
            actual = str(self.generic_capture_url_filename() or "")
            return actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected

        self._wait_until(predicate, timeout, f"URL filename did not become '{expected}'")
        return True

    @keyword("Generic Wait For URL Hostname Equals")
    def generic_wait_for_url_hostname_equals(self, expected_hostname, ignore_case=False, timeout=None):
        """Waits until the current URL hostname equals the expected hostname.

        Arguments:
        - ``expected_hostname`` (required): Expected URL hostname (for example ``app.example.com``).
        - ``ignore_case`` (default ``False``): When ``True``, compare hostnames case-insensitively.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the URL hostname equals the expected hostname.

        Example:
        | ${result}= | Generic Wait For URL Hostname Equals | app.example.com |
        """
        expected = str(expected_hostname)

        def predicate():
            actual = str(self.generic_capture_url_hostname() or "")
            return actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected

        self._wait_until(predicate, timeout, f"URL hostname did not become '{expected}'")
        return True

    @keyword("Generic Assert URL Path Not Empty")
    def generic_assert_url_path_not_empty(self, fail_on_error=True):
        """Asserts the current URL pathname contains at least one non-slash segment.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL pathname is not empty and not just ``/``.

        Example:
        | ${result}= | Generic Assert URL Path Not Empty |
        """
        actual = str(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(window.location.pathname || ''); }",
            all_elements=False,
        ) or "")
        ok = actual.strip().strip("/") != ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL path was '{actual}', expected a non-empty path")
        return ok

    @keyword("Generic Wait For URL Port Equals")
    def generic_wait_for_url_port_equals(self, expected_port, timeout=None):
        """Waits until the current URL port equals the expected port.

        Arguments:
        - ``expected_port`` (required): Expected URL port number as text or integer.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean ``True`` once the URL port equals the expected port.

        Example:
        | ${result}= | Generic Wait For URL Port Equals | 443 |
        """
        expected = str(expected_port)

        def predicate():
            actual = str(self.generic_capture_url_port() or "")
            return actual == expected

        self._wait_until(predicate, timeout, f"URL port did not become '{expected}'")
        return True

    @keyword("Generic Assert URL Hostname Equals")
    def generic_assert_url_hostname_equals(self, expected_hostname, ignore_case=False, fail_on_error=True):
        """Asserts the current URL hostname equals the expected hostname.

        Arguments:
        - ``expected_hostname`` (required): Expected URL hostname (for example ``app.example.com``).
        - ``ignore_case`` (default ``False``): When ``True``, compare hostnames case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL hostname matches.

        Example:
        | ${result}= | Generic Assert URL Hostname Equals | app.example.com |
        """
        actual = str(self.generic_capture_url_hostname() or "")
        expected = str(expected_hostname)
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL hostname was '{actual}', expected '{expected_hostname}'")
        return ok

    @keyword("Generic Assert URL Hostname Not Equals")
    def generic_assert_url_hostname_not_equals(self, unexpected_hostname, ignore_case=False, fail_on_error=True):
        """Asserts the current URL hostname differs from the unexpected hostname.

        Arguments:
        - ``unexpected_hostname`` (required): URL hostname that must not match.
        - ``ignore_case`` (default ``False``): When ``True``, compare hostnames case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL hostname differs.

        Example:
        | ${result}= | Generic Assert URL Hostname Not Equals | staging.example.com |
        """
        actual = str(self.generic_capture_url_hostname() or "")
        unexpected = str(unexpected_hostname)
        ok = actual.lower() != unexpected.lower() if self._bool(ignore_case) else actual != unexpected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL hostname was '{actual}', expected something other than '{unexpected_hostname}'")
        return ok

    @keyword("Generic Assert URL Filename Not Equals")
    def generic_assert_url_filename_not_equals(self, unexpected_filename, ignore_case=False, fail_on_error=True):
        """Asserts the current URL filename differs from the unexpected filename.

        Arguments:
        - ``unexpected_filename`` (required): URL filename that must not match.
        - ``ignore_case`` (default ``False``): When ``True``, compare filenames case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL filename differs.

        Example:
        | ${result}= | Generic Assert URL Filename Not Equals | login.html |
        """
        actual = str(self.generic_capture_url_filename() or "")
        unexpected = str(unexpected_filename)
        ok = actual.lower() != unexpected.lower() if self._bool(ignore_case) else actual != unexpected
        if not ok and self._bool(fail_on_error):
            self._fail(f"URL filename was '{actual}', expected something other than '{unexpected_filename}'")
        return ok

    @keyword("Generic Assert URL Hostname Not Empty")
    def generic_assert_url_hostname_not_empty(self, fail_on_error=True):
        """Asserts the current URL hostname is not empty.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the URL hostname is non-empty.

        Example:
        | ${result}= | Generic Assert URL Hostname Not Empty |
        """
        actual = str(self.generic_capture_url_hostname() or "").strip()
        ok = actual != ""
        if not ok and self._bool(fail_on_error):
            self._fail("URL hostname was empty")
        return ok

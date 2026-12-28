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

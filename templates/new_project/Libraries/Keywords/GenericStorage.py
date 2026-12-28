import json

from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericStorage(GenericSupport):
    """Generic browser storage and cookie management keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    def _run_storage(self, script, arg=None):
        return self.web.evaluate_javascript(
            "html", script, arg=arg, all_elements=False
        )

    @keyword("Generic Set Local Storage Item")
    def generic_set_local_storage_item(self, key, value):
        """Sets local storage item.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``value`` (required): Value to use or validate.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Set Local Storage Item | session_key | 42 |
        """
        self._run_storage(
            "(elements,arg)=>{ window.localStorage.setItem(String(arg[0]), String(arg[1])); return true; }",
            arg=[key, value],
        )

    @keyword("Generic Remove Local Storage Item")
    def generic_remove_local_storage_item(self, key):
        """Removes local storage item.

        Arguments:
        - ``key`` (required): Storage key name.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Remove Local Storage Item | session_key |
        """
        self._run_storage(
            "(elements,arg)=>{ window.localStorage.removeItem(String(arg[0])); return true; }",
            arg=[key],
        )

    @keyword("Generic Clear Local Storage")
    def generic_clear_local_storage(self):
        """Clears local storage.

        Arguments:
        No arguments.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Clear Local Storage |
        """
        self._run_storage(
            "(elements,arg)=>{ window.localStorage.clear(); return true; }"
        )

    @keyword("Generic Set Session Storage Item")
    def generic_set_session_storage_item(self, key, value):
        """Sets session storage item.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``value`` (required): Value to use or validate.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Set Session Storage Item | session_key | 42 |
        """
        self._run_storage(
            "(elements,arg)=>{ window.sessionStorage.setItem(String(arg[0]), String(arg[1])); return true; }",
            arg=[key, value],
        )

    @keyword("Generic Remove Session Storage Item")
    def generic_remove_session_storage_item(self, key):
        """Removes session storage item.

        Arguments:
        - ``key`` (required): Storage key name.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Remove Session Storage Item | session_key |
        """
        self._run_storage(
            "(elements,arg)=>{ window.sessionStorage.removeItem(String(arg[0])); return true; }",
            arg=[key],
        )

    @keyword("Generic Clear Session Storage")
    def generic_clear_session_storage(self):
        """Clears session storage.

        Arguments:
        No arguments.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Clear Session Storage |
        """
        self._run_storage(
            "(elements,arg)=>{ window.sessionStorage.clear(); return true; }"
        )

    @keyword("Generic Clear All Web Storage")
    def generic_clear_all_web_storage(self):
        """Clears all web storage.

        Arguments:
        No arguments.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Clear All Web Storage |
        """
        self._run_storage(
            "(elements,arg)=>{ window.localStorage.clear(); window.sessionStorage.clear(); return true; }"
        )

    @keyword("Generic Set Cookie")
    def generic_set_cookie(self, name, value, path="/", domain=None, secure=False, http_only=False):
        """Adds a cookie to the active browser context.

        Arguments:
        - ``name`` (required): Optional display name override.
        - ``value`` (required): Value to use or validate.
        - ``path`` (default ``'/'``): Optional path value; the default or a generated value is used when omitted.
        - ``domain`` (default ``None``): Optional domain value; the default or a generated value is used when omitted.
        - ``secure`` (default ``False``): Optional secure value; the default or a generated value is used when omitted.
        - ``http_only`` (default ``False``): Optional http only value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Set Cookie | Sample | 42 |
        """
        self.web.add_cookie(
            name=name,
            value=value,
            path=path,
            domain=domain,
            secure=self._bool(secure),
            http_only=self._bool(http_only),
        )

    @keyword("Generic Delete Cookie")
    def generic_delete_cookie(self, name):
        """Deletes cookie.

        Arguments:
        - ``name`` (required): Optional display name override.

        Returns:
        Result of the cleanup action.

        Example:
        | ${result}= | Generic Delete Cookie | Sample |
        """
        return self.web.delete_cookie(name)

    @keyword("Generic Clear Cookies")
    def generic_clear_cookies(self):
        """Clears cookies.

        Arguments:
        No arguments.

        Returns:
        Result of the cleanup action.

        Example:
        | ${result}= | Generic Clear Cookies |
        """
        return self.web.clear_cookies()

    @keyword("Generic Capture Local Storage Keys")
    def generic_capture_local_storage_keys(self):
        """Captures local storage keys.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Local Storage Keys |
        """
        result = self._run_storage(
            "(elements,arg)=>{ const keys = []; for (let i = 0; i < window.localStorage.length; i++) { keys.push(window.localStorage.key(i)); } return keys; }"
        )
        return list(result or [])

    @keyword("Generic Capture Session Storage Keys")
    def generic_capture_session_storage_keys(self):
        """Captures session storage keys.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Session Storage Keys |
        """
        result = self._run_storage(
            "(elements,arg)=>{ const keys = []; for (let i = 0; i < window.sessionStorage.length; i++) { keys.push(window.sessionStorage.key(i)); } return keys; }"
        )
        return list(result or [])

    @keyword("Generic Capture Cookie Names")
    def generic_capture_cookie_names(self):
        """Captures cookie names.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Cookie Names |
        """
        return [cookie.get("name") for cookie in self.web.get_cookies() if cookie.get("name")]

    @keyword("Generic Capture Local Storage Length")
    def generic_capture_local_storage_length(self):
        """Captures local storage length.

        Arguments:
        No arguments.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Capture Local Storage Length |
        """
        return int(self._run_storage(
            "(elements,arg)=>{ return window.localStorage.length; }"
        ) or 0)

    @keyword("Generic Capture Session Storage Length")
    def generic_capture_session_storage_length(self):
        """Captures session storage length.

        Arguments:
        No arguments.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Capture Session Storage Length |
        """
        return int(self._run_storage(
            "(elements,arg)=>{ return window.sessionStorage.length; }"
        ) or 0)

    @keyword("Generic Set Multiple Local Storage Items")
    def generic_set_multiple_local_storage_items(self, items):
        """Sets multiple localStorage entries from a dictionary.

        Arguments:
        - ``items`` (required): List of item texts/values to process.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Set Multiple Local Storage Items | ${ITEMS} |
        """
        self._run_storage(
            "(elements,arg)=>{ const data = arg[0] || {}; Object.keys(data).forEach((key) => { window.localStorage.setItem(String(key), String(data[key])); }); return true; }",
            arg=[dict(items or {})],
        )

    @keyword("Generic Set Multiple Session Storage Items")
    def generic_set_multiple_session_storage_items(self, items):
        """Sets multiple sessionStorage entries from a dictionary.

        Arguments:
        - ``items`` (required): List of item texts/values to process.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Generic Set Multiple Session Storage Items | ${ITEMS} |
        """
        self._run_storage(
            "(elements,arg)=>{ const data = arg[0] || {}; Object.keys(data).forEach((key) => { window.sessionStorage.setItem(String(key), String(data[key])); }); return true; }",
            arg=[dict(items or {})],
        )

    @keyword("Generic Cookie Exists")
    def generic_cookie_exists(self, cookie_name):
        """Performs the cookie exists keyword.

        Arguments:
        - ``cookie_name`` (required): Name of the cookie.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Cookie Exists | session_id |
        """
        return self.web.get_cookie(cookie_name) is not None

    @keyword("Generic Capture Cookie Details")
    def generic_capture_cookie_details(self, cookie_name):
        """Captures cookie details.

        Arguments:
        - ``cookie_name`` (required): Name of the cookie.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Cookie Details | session_id |
        """
        return self.web.get_cookie(cookie_name)

    def _finish_assert(self, ok, message, fail_on_error=True):
        if not ok and self._bool(fail_on_error):
            self._fail(message)
        return bool(ok)

    @keyword("Generic Assert Local Storage Item")
    def generic_assert_local_storage_item(self, key, expected_value, fail_on_error=True):
        """Asserts local storage item.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Local Storage Item | session_key | annual |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        return self._finish_assert(
            str(actual) == str(expected_value),
            f"localStorage['{key}'] was '{actual}', expected '{expected_value}'",
            fail_on_error,
        )

    @keyword("Generic Assert Session Storage Item")
    def generic_assert_session_storage_item(self, key, expected_value, fail_on_error=True):
        """Asserts session storage item.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Session Storage Item | session_key | annual |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        return self._finish_assert(
            str(actual) == str(expected_value),
            f"sessionStorage['{key}'] was '{actual}', expected '{expected_value}'",
            fail_on_error,
        )

    @keyword("Generic Assert Cookie Present")
    def generic_assert_cookie_present(self, cookie_name, fail_on_error=True):
        """Asserts cookie present.

        Arguments:
        - ``cookie_name`` (required): Name of the cookie.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Cookie Present | session_id |
        """
        present = self.web.get_cookie(cookie_name) is not None
        return self._finish_assert(
            present,
            f"Cookie '{cookie_name}' is not present",
            fail_on_error,
        )

    @keyword("Generic Assert Cookie Value")
    def generic_assert_cookie_value(self, cookie_name, expected_value, fail_on_error=True):
        """Asserts cookie value.

        Arguments:
        - ``cookie_name`` (required): Name of the cookie.
        - ``expected_value`` (required): Expected selected radio button value or substring depending on the keyword.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Cookie Value | session_id | annual |
        """
        cookie = self.web.get_cookie(cookie_name)
        actual = None if cookie is None else cookie.get("value")
        return self._finish_assert(
            str(actual) == str(expected_value),
            f"Cookie '{cookie_name}' value was '{actual}', expected '{expected_value}'",
            fail_on_error,
        )


    @keyword("Generic Assert Local Storage Key Absent")
    def generic_assert_local_storage_key_absent(self, key, fail_on_error=True):
        """Asserts a key does not exist in localStorage.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Local Storage Key Absent | session_key |
        """
        present = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])) !== null; }",
            arg=[key],
            all_elements=False,
        )
        return self._finish_assert(
            not self._bool(present),
            f"localStorage key '{key}' is present but was expected to be absent",
            fail_on_error,
        )

    @keyword("Generic Assert Session Storage Key Absent")
    def generic_assert_session_storage_key_absent(self, key, fail_on_error=True):
        """Asserts a key does not exist in sessionStorage.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Session Storage Key Absent | session_key |
        """
        present = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])) !== null; }",
            arg=[key],
            all_elements=False,
        )
        return self._finish_assert(
            not self._bool(present),
            f"sessionStorage key '{key}' is present but was expected to be absent",
            fail_on_error,
        )


    @keyword("Generic Assert Cookie Absent")
    def generic_assert_cookie_absent(self, cookie_name, fail_on_error=True):
        """Asserts a cookie is not present.

        Arguments:
        - ``cookie_name`` (required): Name of the cookie.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Cookie Absent | session_id |
        """
        present = self.web.get_cookie(cookie_name) is not None
        return self._finish_assert(
            not present,
            f"Cookie '{cookie_name}' is present but was expected to be absent",
            fail_on_error,
        )

    @keyword("Generic Capture Web Storage Size")
    def generic_capture_web_storage_size(self):
        """Returns item counts and character sizes for localStorage and sessionStorage.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Web Storage Size |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const measure = (store) => { let chars = 0; for (let i = 0; i < store.length; i++) { "
            "const key = store.key(i); chars += String(key || '').length + String(store.getItem(key) || '').length; } "
            "return { items: store.length, characters: chars }; }; "
            "return { local_storage: measure(window.localStorage), session_storage: measure(window.sessionStorage) }; }",
            all_elements=False,
        )
        return dict(result or {})


    @keyword("Generic Assert Cookie Contains")
    def generic_assert_cookie_contains(self, cookie_name, expected_substring, ignore_case=False, fail_on_error=True):
        """Asserts a cookie exists and its value contains the expected substring.

        Arguments:
        - ``cookie_name`` (required): Name of the cookie.
        - ``expected_substring`` (required): Substring expected in the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Cookie Contains | session_id | Welcome |
        """
        cookie = self.web.get_cookie(cookie_name)
        actual = None if cookie is None else str(cookie.get("value") or "")
        expected = str(expected_substring)
        if actual is None:
            ok = False
        elif self._bool(ignore_case):
            ok = expected.lower() in actual.lower()
        else:
            ok = expected in actual
        return self._finish_assert(
            ok,
            f"Cookie '{cookie_name}' value was '{actual}', expected to contain '{expected}'",
            fail_on_error,
        )


    @keyword("Generic Assert Local Storage Empty")
    def generic_assert_local_storage_empty(self, fail_on_error=True):
        """Asserts localStorage contains no keys.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Local Storage Empty |
        """
        length = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.length; }",
            all_elements=False,
        )
        count = int(length or 0)
        return self._finish_assert(
            count == 0,
            f"localStorage is not empty: {count} item(s) found",
            fail_on_error,
        )

    @keyword("Generic Assert Session Storage Empty")
    def generic_assert_session_storage_empty(self, fail_on_error=True):
        """Asserts sessionStorage contains no keys.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Session Storage Empty |
        """
        length = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.length; }",
            all_elements=False,
        )
        count = int(length or 0)
        return self._finish_assert(
            count == 0,
            f"sessionStorage is not empty: {count} item(s) found",
            fail_on_error,
        )


    @keyword("Generic Assert Local Storage Item Contains")
    def generic_assert_local_storage_item_contains(self, key, expected_substring, ignore_case=False, fail_on_error=True):
        """Asserts a localStorage item exists and contains the expected substring.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``expected_substring`` (required): Substring expected in the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Local Storage Item Contains | session_key | Welcome |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        expected = str(expected_substring)
        if actual is None:
            ok = False
        elif self._bool(ignore_case):
            ok = expected.lower() in str(actual).lower()
        else:
            ok = expected in str(actual)
        return self._finish_assert(
            ok,
            f"localStorage['{key}'] was '{actual}', expected to contain '{expected}'",
            fail_on_error,
        )

    @keyword("Generic Assert Session Storage Item Contains")
    def generic_assert_session_storage_item_contains(self, key, expected_substring, ignore_case=False, fail_on_error=True):
        """Asserts a sessionStorage item exists and contains the expected substring.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``expected_substring`` (required): Substring expected in the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Session Storage Item Contains | session_key | Welcome |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        expected = str(expected_substring)
        if actual is None:
            ok = False
        elif self._bool(ignore_case):
            ok = expected.lower() in str(actual).lower()
        else:
            ok = expected in str(actual)
        return self._finish_assert(
            ok,
            f"sessionStorage['{key}'] was '{actual}', expected to contain '{expected}'",
            fail_on_error,
        )


    @keyword("Generic Capture Local Storage JSON Item")
    def generic_capture_local_storage_json_item(self, key):
        """Returns a parsed JSON object stored in localStorage under key.

        Arguments:
        - ``key`` (required): Storage key name.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Local Storage JSON Item | session_key |
        """
        raw = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        if raw is None:
            self._fail(f"localStorage key '{key}' was not found")
        try:
            return json.loads(str(raw))
        except (TypeError, ValueError) as exc:
            self._fail(f"localStorage key '{key}' does not contain valid JSON: {exc}")


    @keyword("Generic Set Local Storage JSON Item")
    def generic_set_local_storage_json_item(self, key, value):
        """Stores a JSON-serializable value in localStorage under key.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``value`` (required): Value to use or validate.

        Returns:
        Result of the state update (boolean or updated value).

        Example:
        | ${result}= | Generic Set Local Storage JSON Item | session_key | 42 |
        """
        if isinstance(value, str):
            try:
                json.loads(value)
                payload = value
            except ValueError:
                payload = json.dumps(value, ensure_ascii=False)
        else:
            payload = json.dumps(value, ensure_ascii=False)
        self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ window.localStorage.setItem(String(arg[0]), String(arg[1])); return true; }",
            arg=[key, payload],
            all_elements=False,
        )
        return json.loads(payload)


    @keyword("Generic Capture Session Storage JSON Item")
    def generic_capture_session_storage_json_item(self, key):
        """Returns a parsed JSON object stored in sessionStorage under key.

        Arguments:
        - ``key`` (required): Storage key name.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Session Storage JSON Item | session_key |
        """
        raw = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        if raw is None:
            self._fail(f"sessionStorage key '{key}' was not found")
        try:
            return json.loads(str(raw))
        except (TypeError, ValueError) as exc:
            self._fail(f"sessionStorage key '{key}' does not contain valid JSON: {exc}")

    @keyword("Generic Set Session Storage JSON Item")
    def generic_set_session_storage_json_item(self, key, value):
        """Stores a JSON-serializable value in sessionStorage under key.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``value`` (required): Value to use or validate.

        Returns:
        Result of the state update (boolean or updated value).

        Example:
        | ${result}= | Generic Set Session Storage JSON Item | session_key | 42 |
        """
        if isinstance(value, str):
            try:
                json.loads(value)
                payload = value
            except ValueError:
                payload = json.dumps(value, ensure_ascii=False)
        else:
            payload = json.dumps(value, ensure_ascii=False)
        self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ window.sessionStorage.setItem(String(arg[0]), String(arg[1])); return true; }",
            arg=[key, payload],
            all_elements=False,
        )
        return json.loads(payload)


    @keyword("Generic Assert Local Storage Key Present")
    def generic_assert_local_storage_key_present(self, key, fail_on_error=True):
        """Asserts a key exists in localStorage.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Local Storage Key Present | session_key |
        """
        present = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])) !== null; }",
            arg=[key],
            all_elements=False,
        )
        return self._finish_assert(
            self._bool(present),
            f"localStorage key '{key}' is absent",
            fail_on_error,
        )

    @keyword("Generic Assert Session Storage Key Present")
    def generic_assert_session_storage_key_present(self, key, fail_on_error=True):
        """Asserts a key exists in sessionStorage.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Session Storage Key Present | session_key |
        """
        present = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])) !== null; }",
            arg=[key],
            all_elements=False,
        )
        return self._finish_assert(
            self._bool(present),
            f"sessionStorage key '{key}' is absent",
            fail_on_error,
        )


    @keyword("Generic Assert Local Storage Item Not Contains")
    def generic_assert_local_storage_item_not_contains(self, key, unexpected_substring, ignore_case=False, fail_on_error=True):
        """Asserts a localStorage item exists and does not contain the given substring.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``unexpected_substring`` (required): Substring that must not appear.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Local Storage Item Not Contains | session_key | error |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        unexpected = str(unexpected_substring)
        if actual is None:
            ok = False
        elif self._bool(ignore_case):
            ok = unexpected.lower() not in str(actual).lower()
        else:
            ok = unexpected not in str(actual)
        return self._finish_assert(
            ok,
            f"localStorage['{key}'] was '{actual}', expected not to contain '{unexpected}'",
            fail_on_error,
        )

    @keyword("Generic Assert Session Storage Item Not Contains")
    def generic_assert_session_storage_item_not_contains(self, key, unexpected_substring, ignore_case=False, fail_on_error=True):
        """Asserts a sessionStorage item exists and does not contain the given substring.

        Arguments:
        - ``key`` (required): Storage key name.
        - ``unexpected_substring`` (required): Substring that must not appear.
        - ``ignore_case`` (default ``False``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Session Storage Item Not Contains | session_key | error |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        unexpected = str(unexpected_substring)
        if actual is None:
            ok = False
        elif self._bool(ignore_case):
            ok = unexpected.lower() not in str(actual).lower()
        else:
            ok = unexpected not in str(actual)
        return self._finish_assert(
            ok,
            f"sessionStorage['{key}'] was '{actual}', expected not to contain '{unexpected}'",
            fail_on_error,
        )


    @keyword("Generic Remove Local Storage Keys By Prefix")
    def generic_remove_local_storage_keys_by_prefix(self, prefix):
        """Removes all localStorage keys starting with the given prefix and returns removed keys.

        Arguments:
        - ``prefix`` (required): Key prefix to match.

        Returns:
        List of removed localStorage key names.

        Example:
        | ${result}= | Generic Remove Local Storage Keys By Prefix | draft_ |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const prefix = String(arg[0]); const removed = []; "
            "const keys = []; for (let i = 0; i < window.localStorage.length; i++) { keys.push(window.localStorage.key(i)); } "
            "keys.forEach((key) => { if (key !== null && key.startsWith(prefix)) { window.localStorage.removeItem(key); removed.push(key); } }); return removed; }",
            arg=[str(prefix)],
            all_elements=False,
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Remove Session Storage Keys By Prefix")
    def generic_remove_session_storage_keys_by_prefix(self, prefix):
        """Removes all sessionStorage keys starting with the given prefix and returns removed keys.

        Arguments:
        - ``prefix`` (required): Key prefix to match.

        Returns:
        List of removed sessionStorage key names.

        Example:
        | ${result}= | Generic Remove Session Storage Keys By Prefix | draft_ |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const prefix = String(arg[0]); const removed = []; "
            "const keys = []; for (let i = 0; i < window.sessionStorage.length; i++) { keys.push(window.sessionStorage.key(i)); } "
            "keys.forEach((key) => { if (key !== null && key.startsWith(prefix)) { window.sessionStorage.removeItem(key); removed.push(key); } }); return removed; }",
            arg=[str(prefix)],
            all_elements=False,
        )
        return [str(item) for item in (result or [])]


    @keyword("Generic Capture Local Storage Keys By Prefix")
    def generic_capture_local_storage_keys_by_prefix(self, prefix):
        """Returns localStorage keys starting with the given prefix.

        Arguments:
        - ``prefix`` (required): Key prefix to match.

        Returns:
        List of localStorage key names starting with the prefix.

        Example:
        | ${result}= | Generic Capture Local Storage Keys By Prefix | draft_ |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const prefix = String(arg[0]); const keys = []; "
            "for (let i = 0; i < window.localStorage.length; i++) { const key = window.localStorage.key(i); if (key !== null && key.startsWith(prefix)) { keys.push(key); } } return keys; }",
            arg=[str(prefix)],
            all_elements=False,
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Capture Session Storage Keys By Prefix")
    def generic_capture_session_storage_keys_by_prefix(self, prefix):
        """Returns sessionStorage keys starting with the given prefix.

        Arguments:
        - ``prefix`` (required): Key prefix to match.

        Returns:
        List of sessionStorage key names starting with the prefix.

        Example:
        | ${result}= | Generic Capture Session Storage Keys By Prefix | draft_ |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const prefix = String(arg[0]); const keys = []; "
            "for (let i = 0; i < window.sessionStorage.length; i++) { const key = window.sessionStorage.key(i); if (key !== null && key.startsWith(prefix)) { keys.push(key); } } return keys; }",
            arg=[str(prefix)],
            all_elements=False,
        )
        return [str(item) for item in (result or [])]

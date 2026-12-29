import json
import re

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



    @keyword("Generic Copy Local Storage Item")
    def generic_copy_local_storage_item(self, source_key, target_key):
        """Copies a localStorage value from source_key to target_key.

        Arguments:
        - ``source_key`` (required): Existing localStorage key to copy from.
        - ``target_key`` (required): localStorage key to write the value to.

        Returns:
        The copied value as a string. Fails when the source key does not exist.

        Example:
        | ${result}= | Generic Copy Local Storage Item | draft_cart | cart |
        """
        script = (
            "(elements,arg)=>{ const source = String(arg[0]); const target = String(arg[1]); "
            "const value = window.localStorage.getItem(source); if (value === null) { return null; } "
            "window.localStorage.setItem(target, value); return value; }"
        )
        value = self.web.evaluate_javascript("html", script, arg=[str(source_key), str(target_key)], all_elements=False)
        if value is None:
            self._fail(f"localStorage key '{source_key}' was not found")
        return str(value)

    @keyword("Generic Copy Session Storage Item")
    def generic_copy_session_storage_item(self, source_key, target_key):
        """Copies a sessionStorage value from source_key to target_key.

        Arguments:
        - ``source_key`` (required): Existing sessionStorage key to copy from.
        - ``target_key`` (required): sessionStorage key to write the value to.

        Returns:
        The copied value as a string. Fails when the source key does not exist.

        Example:
        | ${result}= | Generic Copy Session Storage Item | temp_token | auth_token |
        """
        script = (
            "(elements,arg)=>{ const source = String(arg[0]); const target = String(arg[1]); "
            "const value = window.sessionStorage.getItem(source); if (value === null) { return null; } "
            "window.sessionStorage.setItem(target, value); return value; }"
        )
        value = self.web.evaluate_javascript("html", script, arg=[str(source_key), str(target_key)], all_elements=False)
        if value is None:
            self._fail(f"sessionStorage key '{source_key}' was not found")
        return str(value)



    @keyword("Generic Rename Local Storage Key")
    def generic_rename_local_storage_key(self, old_key, new_key):
        """Renames a localStorage key while preserving its string value.

        Arguments:
        - ``old_key`` (required): Existing localStorage key name.
        - ``new_key`` (required): New localStorage key name.

        Returns:
        The moved value as a string.

        Example:
        | ${result}= | Generic Rename Local Storage Key | draft_cart | cart |
        """
        script = (
            "(elements,arg)=>{ const oldKey = String(arg[0]); const newKey = String(arg[1]); "
            "const value = window.localStorage.getItem(oldKey); if (value === null) { return null; } "
            "window.localStorage.setItem(newKey, value); window.localStorage.removeItem(oldKey); return value; }"
        )
        value = self.web.evaluate_javascript("html", script, arg=[str(old_key), str(new_key)], all_elements=False)
        if value is None:
            self._fail(f"localStorage key '{old_key}' was not found")
        return str(value)

    @keyword("Generic Rename Session Storage Key")
    def generic_rename_session_storage_key(self, old_key, new_key):
        """Renames a sessionStorage key while preserving its string value.

        Arguments:
        - ``old_key`` (required): Existing sessionStorage key name.
        - ``new_key`` (required): New sessionStorage key name.

        Returns:
        The moved value as a string.

        Example:
        | ${result}= | Generic Rename Session Storage Key | tmp_token | auth_token |
        """
        script = (
            "(elements,arg)=>{ const oldKey = String(arg[0]); const newKey = String(arg[1]); "
            "const value = window.sessionStorage.getItem(oldKey); if (value === null) { return null; } "
            "window.sessionStorage.setItem(newKey, value); window.sessionStorage.removeItem(oldKey); return value; }"
        )
        value = self.web.evaluate_javascript("html", script, arg=[str(old_key), str(new_key)], all_elements=False)
        if value is None:
            self._fail(f"sessionStorage key '{old_key}' was not found")
        return str(value)



    @keyword("Generic Set Local Storage Item If Absent")
    def generic_set_local_storage_item_if_absent(self, key, value):
        """Sets a localStorage item only when the key does not already exist.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``value`` (required): Value to store when the key is absent.

        Returns:
        Boolean ``True`` when the item was stored, ``False`` when the key already existed.

        Example:
        | ${result}= | Generic Set Local Storage Item If Absent | theme | dark |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const value = String(arg[1]); "
            "if (window.localStorage.getItem(key) !== null) { return false; } "
            "window.localStorage.setItem(key, value); return true; }"
        )
        return self._bool(self.web.evaluate_javascript("html", script, arg=[str(key), str(value)], all_elements=False))

    @keyword("Generic Set Session Storage Item If Absent")
    def generic_set_session_storage_item_if_absent(self, key, value):
        """Sets a sessionStorage item only when the key does not already exist.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``value`` (required): Value to store when the key is absent.

        Returns:
        Boolean ``True`` when the item was stored, ``False`` when the key already existed.

        Example:
        | ${result}= | Generic Set Session Storage Item If Absent | token | abc123 |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const value = String(arg[1]); "
            "if (window.sessionStorage.getItem(key) !== null) { return false; } "
            "window.sessionStorage.setItem(key, value); return true; }"
        )
        return self._bool(self.web.evaluate_javascript("html", script, arg=[str(key), str(value)], all_elements=False))



    @keyword("Generic Remove Local Storage Item If Exists")
    def generic_remove_local_storage_item_if_exists(self, key):
        """Removes a localStorage item if present.

        Arguments:
        - ``key`` (required): localStorage key name.

        Returns:
        Boolean ``True`` when an item existed and was removed, ``False`` otherwise.

        Example:
        | ${result}= | Generic Remove Local Storage Item If Exists | draft_cart |
        """
        script = "(elements,arg)=>{ const key = String(arg[0]); if (window.localStorage.getItem(key) === null) { return false; } window.localStorage.removeItem(key); return true; }"
        return self._bool(self.web.evaluate_javascript("html", script, arg=[str(key)], all_elements=False))

    @keyword("Generic Remove Session Storage Item If Exists")
    def generic_remove_session_storage_item_if_exists(self, key):
        """Removes a sessionStorage item if present.

        Arguments:
        - ``key`` (required): sessionStorage key name.

        Returns:
        Boolean ``True`` when an item existed and was removed, ``False`` otherwise.

        Example:
        | ${result}= | Generic Remove Session Storage Item If Exists | temp_token |
        """
        script = "(elements,arg)=>{ const key = String(arg[0]); if (window.sessionStorage.getItem(key) === null) { return false; } window.sessionStorage.removeItem(key); return true; }"
        return self._bool(self.web.evaluate_javascript("html", script, arg=[str(key)], all_elements=False))



    @keyword("Generic Assert Local Storage Item Not Empty")
    def generic_assert_local_storage_item_not_empty(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and has a non-empty value.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the item exists and is non-empty.

        Example:
        | ${result}= | Generic Assert Local Storage Item Not Empty | auth_token |
        """
        value = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])); }",
            arg=[str(key)],
            all_elements=False,
        )
        ok = value is not None and str(value) != ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"localStorage key '{key}' is missing or empty")
        return ok

    @keyword("Generic Assert Session Storage Item Not Empty")
    def generic_assert_session_storage_item_not_empty(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and has a non-empty value.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the item exists and is non-empty.

        Example:
        | ${result}= | Generic Assert Session Storage Item Not Empty | token |
        """
        value = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])); }",
            arg=[str(key)],
            all_elements=False,
        )
        ok = value is not None and str(value) != ""
        if not ok and self._bool(fail_on_error):
            self._fail(f"sessionStorage key '{key}' is missing or empty")
        return ok



    @keyword("Generic Assert Local Storage Key Count At Least")
    def generic_assert_local_storage_key_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts localStorage holds at least the minimum number of keys.

        Arguments:
        - ``minimum_count`` (required): Minimum number of localStorage keys required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the localStorage key count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Local Storage Key Count At Least | 1 |
        """
        actual = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.length; }",
            all_elements=False,
        ) or 0)
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"localStorage has {actual} key(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Session Storage Key Count At Least")
    def generic_assert_session_storage_key_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts sessionStorage holds at least the minimum number of keys.

        Arguments:
        - ``minimum_count`` (required): Minimum number of sessionStorage keys required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the sessionStorage key count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Session Storage Key Count At Least | 1 |
        """
        actual = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.length; }",
            all_elements=False,
        ) or 0)
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"sessionStorage has {actual} key(s), expected at least {minimum_count}")
        return ok



    @keyword("Generic Assert Local Storage Key Count At Most")
    def generic_assert_local_storage_key_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts localStorage holds at most the maximum number of keys.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of localStorage keys.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the localStorage key count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Local Storage Key Count At Most | 20 |
        """
        actual = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.length; }",
            all_elements=False,
        ) or 0)
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"localStorage has {actual} key(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Session Storage Key Count At Most")
    def generic_assert_session_storage_key_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts sessionStorage holds at most the maximum number of keys.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of sessionStorage keys.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the sessionStorage key count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Session Storage Key Count At Most | 20 |
        """
        actual = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.length; }",
            all_elements=False,
        ) or 0)
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"sessionStorage has {actual} key(s), expected at most {maximum_count}")
        return ok



    @keyword("Generic Assert Local Storage Not Empty")
    def generic_assert_local_storage_not_empty(self, fail_on_error=True):
        """Asserts localStorage contains at least one key.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when localStorage has at least one key.

        Example:
        | ${result}= | Generic Assert Local Storage Not Empty |
        """
        count = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.length; }",
            all_elements=False,
        ) or 0)
        ok = count > 0
        if not ok and self._bool(fail_on_error):
            self._fail("localStorage is empty")
        return ok

    @keyword("Generic Assert Session Storage Not Empty")
    def generic_assert_session_storage_not_empty(self, fail_on_error=True):
        """Asserts sessionStorage contains at least one key.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when sessionStorage has at least one key.

        Example:
        | ${result}= | Generic Assert Session Storage Not Empty |
        """
        count = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.length; }",
            all_elements=False,
        ) or 0)
        ok = count > 0
        if not ok and self._bool(fail_on_error):
            self._fail("sessionStorage is empty")
        return ok



    @keyword("Generic Assert Local Storage Key Count Equals")
    def generic_assert_local_storage_key_count_equals(self, expected_count, fail_on_error=True):
        """Asserts localStorage holds exactly the expected number of keys.

        Arguments:
        - ``expected_count`` (required): Exact expected number of localStorage keys.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the localStorage key count matches.

        Example:
        | ${result}= | Generic Assert Local Storage Key Count Equals | 3 |
        """
        actual = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.length; }",
            all_elements=False,
        ) or 0)
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"localStorage has {actual} key(s), expected {expected_count}")
        return ok

    @keyword("Generic Assert Session Storage Key Count Equals")
    def generic_assert_session_storage_key_count_equals(self, expected_count, fail_on_error=True):
        """Asserts sessionStorage holds exactly the expected number of keys.

        Arguments:
        - ``expected_count`` (required): Exact expected number of sessionStorage keys.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the sessionStorage key count matches.

        Example:
        | ${result}= | Generic Assert Session Storage Key Count Equals | 3 |
        """
        actual = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.length; }",
            all_elements=False,
        ) or 0)
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"sessionStorage has {actual} key(s), expected {expected_count}")
        return ok



    @keyword("Generic Assert Local Storage Item Equals")
    def generic_assert_local_storage_item_equals(self, key, expected_value, fail_on_error=True):
        """Asserts localStorage[key] equals the expected value.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``expected_value`` (required): Exact expected stored value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored value matches.

        Example:
        | ${result}= | Generic Assert Local Storage Item Equals | theme | dark |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        return self._finish_assert(
            actual is not None and str(actual) == str(expected_value),
            f"localStorage['{key}'] was '{actual}', expected '{expected_value}'",
            fail_on_error,
        )

    @keyword("Generic Assert Session Storage Item Equals")
    def generic_assert_session_storage_item_equals(self, key, expected_value, fail_on_error=True):
        """Asserts sessionStorage[key] equals the expected value.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``expected_value`` (required): Exact expected stored value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored value matches.

        Example:
        | ${result}= | Generic Assert Session Storage Item Equals | step | 2 |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        return self._finish_assert(
            actual is not None and str(actual) == str(expected_value),
            f"sessionStorage['{key}'] was '{actual}', expected '{expected_value}'",
            fail_on_error,
        )



    @keyword("Generic Assert Local Storage Value Matches Regex")
    def generic_assert_local_storage_value_matches_regex(self, key, pattern, fail_on_error=True):
        """Asserts localStorage[key] matches the given regular expression.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``pattern`` (required): Regular expression pattern that must match the stored value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored value matches the regex pattern.

        Example:
        | ${result}= | Generic Assert Local Storage Value Matches Regex | theme | ^d(ark|ay)$ |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        ok = actual is not None and re.search(str(pattern), str(actual)) is not None
        return self._finish_assert(
            ok,
            f"localStorage['{key}'] was '{actual}', expected to match '{pattern}'",
            fail_on_error,
        )

    @keyword("Generic Assert Session Storage Value Matches Regex")
    def generic_assert_session_storage_value_matches_regex(self, key, pattern, fail_on_error=True):
        """Asserts sessionStorage[key] matches the given regular expression.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``pattern`` (required): Regular expression pattern that must match the stored value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored value matches the regex pattern.

        Example:
        | ${result}= | Generic Assert Session Storage Value Matches Regex | step | ^[0-9]+$ |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        ok = actual is not None and re.search(str(pattern), str(actual)) is not None
        return self._finish_assert(
            ok,
            f"sessionStorage['{key}'] was '{actual}', expected to match '{pattern}'",
            fail_on_error,
        )



    @keyword("Generic Capture Local Storage Item Length")
    def generic_capture_local_storage_item_length(self, key):
        """Returns the character length of the localStorage value for a key, or -1 when absent.

        Arguments:
        - ``key`` (required): localStorage key name.

        Returns:
        Integer character length of the stored value, or ``-1`` when the key does not exist.

        Example:
        | ${result}= | Generic Capture Local Storage Item Length | token |
        """
        value = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        return -1 if value is None else len(str(value))

    @keyword("Generic Capture Session Storage Item Length")
    def generic_capture_session_storage_item_length(self, key):
        """Returns the character length of the sessionStorage value for a key, or -1 when absent.

        Arguments:
        - ``key`` (required): sessionStorage key name.

        Returns:
        Integer character length of the stored value, or ``-1`` when the key does not exist.

        Example:
        | ${result}= | Generic Capture Session Storage Item Length | token |
        """
        value = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.getItem(String(arg[0])); }",
            arg=[key],
            all_elements=False,
        )
        return -1 if value is None else len(str(value))

    @keyword("Generic Assert Local Storage Item Length At Least")
    def generic_assert_local_storage_item_length_at_least(self, key, minimum_length, fail_on_error=True):
        """Asserts a localStorage value exists and has at least the minimum character length.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``minimum_length`` (required): Minimum required number of characters in the stored value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored value length is at least the minimum.

        Example:
        | ${result}= | Generic Assert Local Storage Item Length At Least | token | 10 |
        """
        actual = self.generic_capture_local_storage_item_length(key)
        ok = int(actual) >= int(minimum_length)
        return self._finish_assert(
            ok,
            f"localStorage['{key}'] length was {actual}, expected at least {minimum_length}",
            fail_on_error,
        )

    @keyword("Generic Assert Session Storage Item Length At Least")
    def generic_assert_session_storage_item_length_at_least(self, key, minimum_length, fail_on_error=True):
        """Asserts a sessionStorage value exists and has at least the minimum character length.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``minimum_length`` (required): Minimum required number of characters in the stored value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored value length is at least the minimum.

        Example:
        | ${result}= | Generic Assert Session Storage Item Length At Least | step | 3 |
        """
        actual = self.generic_capture_session_storage_item_length(key)
        ok = int(actual) >= int(minimum_length)
        return self._finish_assert(
            ok,
            f"sessionStorage['{key}'] length was {actual}, expected at least {minimum_length}",
            fail_on_error,
        )

    @keyword("Generic Assert Local Storage Item Length At Most")
    def generic_assert_local_storage_item_length_at_most(self, key, maximum_length, fail_on_error=True):
        """Asserts a localStorage value exists and has at most the maximum character length.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``maximum_length`` (required): Maximum allowed number of characters in the stored value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored value exists and its length is at most the maximum.

        Example:
        | ${result}= | Generic Assert Local Storage Item Length At Most | token | 120 |
        """
        actual = self.generic_capture_local_storage_item_length(key)
        ok = actual >= 0 and int(actual) <= int(maximum_length)
        return self._finish_assert(
            ok,
            f"localStorage['{key}'] length was {actual}, expected present and at most {maximum_length}",
            fail_on_error,
        )

    @keyword("Generic Assert Session Storage Item Length At Most")
    def generic_assert_session_storage_item_length_at_most(self, key, maximum_length, fail_on_error=True):
        """Asserts a sessionStorage value exists and has at most the maximum character length.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``maximum_length`` (required): Maximum allowed number of characters in the stored value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored value exists and its length is at most the maximum.

        Example:
        | ${result}= | Generic Assert Session Storage Item Length At Most | step | 30 |
        """
        actual = self.generic_capture_session_storage_item_length(key)
        ok = actual >= 0 and int(actual) <= int(maximum_length)
        return self._finish_assert(
            ok,
            f"sessionStorage['{key}'] length was {actual}, expected present and at most {maximum_length}",
            fail_on_error,
        )

    @keyword("Generic Assert Local Storage Item Length Equals")
    def generic_assert_local_storage_item_length_equals(self, key, expected_length, fail_on_error=True):
        """Asserts a localStorage value exists and has exactly the expected character length.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``expected_length`` (required): Exact expected character length of the stored value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored value length equals the expected length.

        Example:
        | ${result}= | Generic Assert Local Storage Item Length Equals | token | 64 |
        """
        actual = self.generic_capture_local_storage_item_length(key)
        ok = actual >= 0 and int(actual) == int(expected_length)
        return self._finish_assert(
            ok,
            f"localStorage['{key}'] length was {actual}, expected present with length {expected_length}",
            fail_on_error,
        )

    @keyword("Generic Assert Session Storage Item Length Equals")
    def generic_assert_session_storage_item_length_equals(self, key, expected_length, fail_on_error=True):
        """Asserts a sessionStorage value exists and has exactly the expected character length.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``expected_length`` (required): Exact expected character length of the stored value.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored value length equals the expected length.

        Example:
        | ${result}= | Generic Assert Session Storage Item Length Equals | step | 12 |
        """
        actual = self.generic_capture_session_storage_item_length(key)
        ok = actual >= 0 and int(actual) == int(expected_length)
        return self._finish_assert(
            ok,
            f"sessionStorage['{key}'] length was {actual}, expected present with length {expected_length}",
            fail_on_error,
        )

    @keyword("Generic Assert Local Storage Item Is Valid JSON")
    def generic_assert_local_storage_item_is_valid_json(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and contains valid JSON text.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the item exists and parses as valid JSON.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Valid JSON | session |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { JSON.parse(raw); return true; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not valid JSON", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Valid JSON")
    def generic_assert_session_storage_item_is_valid_json(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and contains valid JSON text.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the item exists and parses as valid JSON.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Valid JSON | flow |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { JSON.parse(raw); return true; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not valid JSON", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Array")
    def generic_assert_local_storage_item_is_array(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a JSON array.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is an array.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Array | cart |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { return Array.isArray(JSON.parse(raw)); } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a JSON array", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Array")
    def generic_assert_session_storage_item_is_array(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a JSON array.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is an array.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Array | steps |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { return Array.isArray(JSON.parse(raw)); } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a JSON array", fail_on_error)

    @keyword("Generic Set Local Storage Item And Verify")
    def generic_set_local_storage_item_and_verify(self, key, value):
        """Sets a localStorage item and verifies the stored value matches.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``value`` (required): Value to store and verify.

        Returns:
        Boolean ``True`` when the stored value matches the supplied value.

        Example:
        | ${result}= | Generic Set Local Storage Item And Verify | theme | dark |
        """
        script = (
            "(elements,arg)=>{ window.localStorage.setItem(String(arg[0]), String(arg[1])); "
            "return window.localStorage.getItem(String(arg[0])) === String(arg[1]); }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key, value], all_elements=False))
        if not ok:
            self._fail(f"localStorage['{key}'] could not be verified as '{value}'")
        return True

    @keyword("Generic Set Session Storage Item And Verify")
    def generic_set_session_storage_item_and_verify(self, key, value):
        """Sets a sessionStorage item and verifies the stored value matches.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``value`` (required): Value to store and verify.

        Returns:
        Boolean ``True`` when the stored value matches the supplied value.

        Example:
        | ${result}= | Generic Set Session Storage Item And Verify | step | 2 |
        """
        script = (
            "(elements,arg)=>{ window.sessionStorage.setItem(String(arg[0]), String(arg[1])); "
            "return window.sessionStorage.getItem(String(arg[0])) === String(arg[1]); }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key, value], all_elements=False))
        if not ok:
            self._fail(f"sessionStorage['{key}'] could not be verified as '{value}'")
        return True

    @keyword("Generic Assert Local Storage Item Is Object")
    def generic_assert_local_storage_item_is_object(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a JSON object (not an array).

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a plain object.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Object | profile |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); "
            "return parsed !== null && typeof parsed === 'object' && !Array.isArray(parsed); } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a JSON object", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Object")
    def generic_assert_session_storage_item_is_object(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a JSON object (not an array).

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a plain object.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Object | checkout |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); "
            "return parsed !== null && typeof parsed === 'object' && !Array.isArray(parsed); } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a JSON object", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Boolean")
    def generic_assert_local_storage_item_is_boolean(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a JSON boolean.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a boolean.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Boolean | darkMode |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { return typeof JSON.parse(raw) === 'boolean'; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a JSON boolean", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Boolean")
    def generic_assert_session_storage_item_is_boolean(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a JSON boolean.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a boolean.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Boolean | acceptedCookies |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { return typeof JSON.parse(raw) === 'boolean'; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a JSON boolean", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Number")
    def generic_assert_local_storage_item_is_number(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a JSON number.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a number.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Number | cartCount |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { return typeof JSON.parse(raw) === 'number'; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a JSON number", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Number")
    def generic_assert_session_storage_item_is_number(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a JSON number.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a number.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Number | step |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { return typeof JSON.parse(raw) === 'number'; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a JSON number", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is String")
    def generic_assert_local_storage_item_is_string(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a JSON string.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a string.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is String | token |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { return typeof JSON.parse(raw) === 'string'; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a JSON string", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is String")
    def generic_assert_session_storage_item_is_string(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a JSON string.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a string.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is String | userName |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { return typeof JSON.parse(raw) === 'string'; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a JSON string", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Null")
    def generic_assert_local_storage_item_is_null(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as JSON null.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is null.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Null | selectedItem |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { return JSON.parse(raw) === null; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a JSON null value", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Null")
    def generic_assert_session_storage_item_is_null(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as JSON null.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is null.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Null | selectedItem |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { return JSON.parse(raw) === null; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a JSON null value", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Empty String")
    def generic_assert_local_storage_item_is_empty_string(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as an empty JSON string.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is an empty string.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Empty String | searchQuery |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { return JSON.parse(raw) === ''; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not an empty JSON string", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Empty String")
    def generic_assert_session_storage_item_is_empty_string(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as an empty JSON string.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is an empty string.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Empty String | searchQuery |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { return JSON.parse(raw) === ''; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not an empty JSON string", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Non Empty String")
    def generic_assert_local_storage_item_is_non_empty_string(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a non-empty JSON string.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a non-empty string.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Non Empty String | token |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'string' && parsed.length > 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a non-empty JSON string", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Non Empty String")
    def generic_assert_session_storage_item_is_non_empty_string(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a non-empty JSON string.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a non-empty string.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Non Empty String | userName |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'string' && parsed.length > 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a non-empty JSON string", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Positive Number")
    def generic_assert_local_storage_item_is_positive_number(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a positive JSON number.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON number is greater than zero.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Positive Number | cartCount |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && parsed > 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a positive JSON number", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Positive Number")
    def generic_assert_session_storage_item_is_positive_number(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a positive JSON number.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON number is greater than zero.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Positive Number | step |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && parsed > 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a positive JSON number", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Negative Number")
    def generic_assert_local_storage_item_is_negative_number(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a negative JSON number.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON number is less than zero.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Negative Number | balanceDelta |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && parsed < 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a negative JSON number", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Negative Number")
    def generic_assert_session_storage_item_is_negative_number(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a negative JSON number.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON number is less than zero.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Negative Number | balanceDelta |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && parsed < 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a negative JSON number", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Zero Number")
    def generic_assert_local_storage_item_is_zero_number(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as the JSON number zero.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON number equals zero.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Zero Number | cartCount |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && parsed === 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not the JSON number 0", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Zero Number")
    def generic_assert_session_storage_item_is_zero_number(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as the JSON number zero.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON number equals zero.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Zero Number | cartCount |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && parsed === 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not the JSON number 0", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Integer")
    def generic_assert_local_storage_item_is_integer(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a JSON integer.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is an integer.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Integer | cartCount |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isInteger(parsed); } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a JSON integer", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Integer")
    def generic_assert_session_storage_item_is_integer(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a JSON integer.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is an integer.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Integer | step |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isInteger(parsed); } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a JSON integer", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Float")
    def generic_assert_local_storage_item_is_float(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a finite non-integer JSON number.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a finite float.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Float | taxRate |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isFinite(parsed) && !Number.isInteger(parsed); } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a JSON float", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Float")
    def generic_assert_session_storage_item_is_float(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a finite non-integer JSON number.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a finite float.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Float | progress |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isFinite(parsed) && !Number.isInteger(parsed); } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a JSON float", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Negative Integer")
    def generic_assert_local_storage_item_is_negative_integer(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a negative JSON integer.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a negative integer.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Negative Integer | balance |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isInteger(parsed) && parsed < 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a negative integer", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Negative Integer")
    def generic_assert_session_storage_item_is_negative_integer(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a negative JSON integer.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a negative integer.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Negative Integer | delta |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isInteger(parsed) && parsed < 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a negative integer", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Positive Integer")
    def generic_assert_local_storage_item_is_positive_integer(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a positive JSON integer.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a positive integer.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Positive Integer | count |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isInteger(parsed) && parsed > 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a positive integer", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Positive Integer")
    def generic_assert_session_storage_item_is_positive_integer(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a positive JSON integer.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a positive integer.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Positive Integer | step |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isInteger(parsed) && parsed > 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a positive integer", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Non Negative Integer")
    def generic_assert_local_storage_item_is_non_negative_integer(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a non-negative JSON integer.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a non-negative integer.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Non Negative Integer | cartCount |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isInteger(parsed) && parsed >= 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a non-negative integer", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Non Negative Integer")
    def generic_assert_session_storage_item_is_non_negative_integer(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a non-negative JSON integer.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a non-negative integer.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Non Negative Integer | step |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isInteger(parsed) && parsed >= 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a non-negative integer", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Non Positive Integer")
    def generic_assert_local_storage_item_is_non_positive_integer(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a non-positive JSON integer.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a non-positive integer.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Non Positive Integer | delta |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isInteger(parsed) && parsed <= 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a non-positive integer", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Non Positive Integer")
    def generic_assert_session_storage_item_is_non_positive_integer(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a non-positive JSON integer.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a non-positive integer.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Non Positive Integer | delta |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isInteger(parsed) && parsed <= 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a non-positive integer", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Negative Float")
    def generic_assert_local_storage_item_is_negative_float(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a negative finite non-integer JSON number.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a negative float.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Negative Float | delta |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isFinite(parsed) && !Number.isInteger(parsed) && parsed < 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a negative float", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Negative Float")
    def generic_assert_session_storage_item_is_negative_float(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a negative finite non-integer JSON number.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a negative float.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Negative Float | delta |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isFinite(parsed) && !Number.isInteger(parsed) && parsed < 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a negative float", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Non Negative Float")
    def generic_assert_local_storage_item_is_non_negative_float(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a non-negative finite non-integer JSON number.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a non-negative float.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Non Negative Float | rate |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isFinite(parsed) && !Number.isInteger(parsed) && parsed >= 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a non-negative float", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Non Negative Float")
    def generic_assert_session_storage_item_is_non_negative_float(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a non-negative finite non-integer JSON number.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a non-negative float.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Non Negative Float | progress |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isFinite(parsed) && !Number.isInteger(parsed) && parsed >= 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a non-negative float", fail_on_error)

    @keyword("Generic Assert Local Storage Item Is Positive Float")
    def generic_assert_local_storage_item_is_positive_float(self, key, fail_on_error=True):
        """Asserts a localStorage item exists and parses as a positive finite non-integer JSON number.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a positive float.

        Example:
        | ${result}= | Generic Assert Local Storage Item Is Positive Float | rate |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.localStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isFinite(parsed) && !Number.isInteger(parsed) && parsed > 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"localStorage['{key}'] was missing or not a positive float", fail_on_error)

    @keyword("Generic Assert Session Storage Item Is Positive Float")
    def generic_assert_session_storage_item_is_positive_float(self, key, fail_on_error=True):
        """Asserts a sessionStorage item exists and parses as a positive finite non-integer JSON number.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the stored JSON value is a positive float.

        Example:
        | ${result}= | Generic Assert Session Storage Item Is Positive Float | progress |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); const raw = window.sessionStorage.getItem(key); "
            "if (raw === null) { return false; } try { const parsed = JSON.parse(raw); return typeof parsed === 'number' && Number.isFinite(parsed) && !Number.isInteger(parsed) && parsed > 0; } catch (error) { return false; } }"
        )
        ok = bool(self.web.evaluate_javascript("html", script, arg=[key], all_elements=False))
        return self._finish_assert(ok, f"sessionStorage['{key}'] was missing or not a positive float", fail_on_error)

    def _capture_storage_item_type(self, storage_name, key):
        script = (
            "(elements,arg)=>{ const storageName = String(arg[0]); const key = String(arg[1]); "
            "const storage = storageName === 'session' ? window.sessionStorage : window.localStorage; "
            "const raw = storage.getItem(key); if (raw === null) { return 'missing'; } "
            "try { const parsed = JSON.parse(raw); if (parsed === null) { return 'null'; } "
            "if (Array.isArray(parsed)) { return 'array'; } return typeof parsed; } "
            "catch (error) { return 'string'; } }"
        )
        result = self.web.evaluate_javascript(
            "html", script, arg=[str(storage_name), str(key)], all_elements=False
        )
        return str(result or "missing")

    @keyword("Generic Capture Local Storage Item Type")
    def generic_capture_local_storage_item_type(self, key):
        """Returns the parsed value type of a localStorage item.

        Arguments:
        - ``key`` (required): localStorage key name.

        Returns:
        Type string such as ``string``, ``number``, ``boolean``, ``object``, ``array``, ``null`` or ``missing``.

        Example:
        | ${result}= | Generic Capture Local Storage Item Type | rate |
        """
        return self._capture_storage_item_type("local", key)

    @keyword("Generic Capture Session Storage Item Type")
    def generic_capture_session_storage_item_type(self, key):
        """Returns the parsed value type of a sessionStorage item.

        Arguments:
        - ``key`` (required): sessionStorage key name.

        Returns:
        Type string such as ``string``, ``number``, ``boolean``, ``object``, ``array``, ``null`` or ``missing``.

        Example:
        | ${result}= | Generic Capture Session Storage Item Type | progress |
        """
        return self._capture_storage_item_type("session", key)

    @keyword("Generic Assert Local Storage Item Type Equals")
    def generic_assert_local_storage_item_type_equals(self, key, expected_type, ignore_case=False, fail_on_error=True):
        """Asserts a localStorage item's parsed type equals the expected type.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``expected_type`` (required): Expected type such as ``string``, ``number``, ``boolean``, ``object``, ``array``, ``null`` or ``missing``.
        - ``ignore_case`` (default ``False``): When ``True``, compare type names case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the localStorage item type matches.

        Example:
        | ${result}= | Generic Assert Local Storage Item Type Equals | rate | number |
        """
        actual = self._capture_storage_item_type("local", key)
        expected = str(expected_type)
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        return self._finish_assert(ok, f"localStorage['{key}'] type was '{actual}', expected '{expected_type}'", fail_on_error)

    @keyword("Generic Assert Session Storage Item Type Equals")
    def generic_assert_session_storage_item_type_equals(self, key, expected_type, ignore_case=False, fail_on_error=True):
        """Asserts a sessionStorage item's parsed type equals the expected type.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``expected_type`` (required): Expected type such as ``string``, ``number``, ``boolean``, ``object``, ``array``, ``null`` or ``missing``.
        - ``ignore_case`` (default ``False``): When ``True``, compare type names case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the sessionStorage item type matches.

        Example:
        | ${result}= | Generic Assert Session Storage Item Type Equals | progress | number |
        """
        actual = self._capture_storage_item_type("session", key)
        expected = str(expected_type)
        ok = actual.lower() == expected.lower() if self._bool(ignore_case) else actual == expected
        return self._finish_assert(ok, f"sessionStorage['{key}'] type was '{actual}', expected '{expected_type}'", fail_on_error)

    def _capture_storage_item_key(self, storage_name, index):
        script = (
            "(elements,arg)=>{ const storageName = String(arg[0]); const idx = Number(arg[1]); "
            "const storage = storageName === 'session' ? window.sessionStorage : window.localStorage; "
            "const keys = []; for (let i = 0; i < storage.length; i += 1) { const key = storage.key(i); if (key !== null) { keys.push(key); } } "
            "return idx >= 0 && idx < keys.length ? keys[idx] : ''; }"
        )
        result = self.web.evaluate_javascript(
            "html", script, arg=[str(storage_name), int(index)], all_elements=False
        )
        return str(result or "")

    @keyword("Generic Capture Local Storage Item Key At Index")
    def generic_capture_local_storage_item_key_at_index(self, index):
        """Returns the localStorage key at a zero-based index, or an empty string when out of range.

        Arguments:
        - ``index`` (required): Zero-based key index in localStorage.

        Returns:
        localStorage key string, or an empty string when the index is out of range.

        Example:
        | ${result}= | Generic Capture Local Storage Item Key At Index | 0 |
        """
        return self._capture_storage_item_key("local", index)

    @keyword("Generic Capture Session Storage Item Key At Index")
    def generic_capture_session_storage_item_key_at_index(self, index):
        """Returns the sessionStorage key at a zero-based index, or an empty string when out of range.

        Arguments:
        - ``index`` (required): Zero-based key index in sessionStorage.

        Returns:
        sessionStorage key string, or an empty string when the index is out of range.

        Example:
        | ${result}= | Generic Capture Session Storage Item Key At Index | 0 |
        """
        return self._capture_storage_item_key("session", index)

    def _capture_storage_item_value_at_index(self, storage_name, index):
        script = (
            "(elements,arg)=>{ const storageName = String(arg[0]); const idx = Number(arg[1]); "
            "const storage = storageName === 'session' ? window.sessionStorage : window.localStorage; "
            "const keys = []; for (let i = 0; i < storage.length; i += 1) { const key = storage.key(i); if (key !== null) { keys.push(key); } } "
            "if (idx < 0 || idx >= keys.length) { return ''; } const value = storage.getItem(keys[idx]); return value === null ? '' : String(value); }"
        )
        result = self.web.evaluate_javascript(
            "html", script, arg=[str(storage_name), int(index)], all_elements=False
        )
        return str(result or "")

    @keyword("Generic Capture Local Storage Item Value At Index")
    def generic_capture_local_storage_item_value_at_index(self, index):
        """Returns the localStorage value at a zero-based key index, or an empty string.

        Arguments:
        - ``index`` (required): Zero-based key index in localStorage.

        Returns:
        localStorage value string at the index, or an empty string when out of range.

        Example:
        | ${result}= | Generic Capture Local Storage Item Value At Index | 0 |
        """
        return self._capture_storage_item_value_at_index("local", index)

    @keyword("Generic Capture Session Storage Item Value At Index")
    def generic_capture_session_storage_item_value_at_index(self, index):
        """Returns the sessionStorage value at a zero-based key index, or an empty string.

        Arguments:
        - ``index`` (required): Zero-based key index in sessionStorage.

        Returns:
        sessionStorage value string at the index, or an empty string when out of range.

        Example:
        | ${result}= | Generic Capture Session Storage Item Value At Index | 0 |
        """
        return self._capture_storage_item_value_at_index("session", index)

    def _read_storage_item(self, storage_name, key):
        script = (
            "(elements,arg)=>{ const storageName = String(arg[0]); const key = String(arg[1]); "
            "const storage = storageName === 'session' ? window.sessionStorage : window.localStorage; "
            "const value = storage.getItem(key); return value === null ? null : String(value); }"
        )
        result = self.web.evaluate_javascript(
            "html", script, arg=[str(storage_name), str(key)], all_elements=False
        )
        return None if result is None else str(result)

    @keyword("Generic Assert Local Storage Item Starts With")
    def generic_assert_local_storage_item_starts_with(self, key, expected_prefix, ignore_case=False, fail_on_error=True):
        """Asserts a localStorage item exists and starts with the expected prefix.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``expected_prefix`` (required): Prefix expected at the start of the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the value starts with the expected prefix.

        Example:
        | ${result}= | Generic Assert Local Storage Item Starts With | token | eyJ |
        """
        actual = self._read_storage_item("local", key)
        prefix = str(expected_prefix)
        if actual is None:
            ok = False
        elif self._bool(ignore_case):
            ok = actual.lower().startswith(prefix.lower())
        else:
            ok = actual.startswith(prefix)
        return self._finish_assert(ok, f"localStorage['{key}'] was '{actual}', expected to start with '{expected_prefix}'", fail_on_error)

    @keyword("Generic Assert Session Storage Item Starts With")
    def generic_assert_session_storage_item_starts_with(self, key, expected_prefix, ignore_case=False, fail_on_error=True):
        """Asserts a sessionStorage item exists and starts with the expected prefix.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``expected_prefix`` (required): Prefix expected at the start of the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the value starts with the expected prefix.

        Example:
        | ${result}= | Generic Assert Session Storage Item Starts With | step | checkout- |
        """
        actual = self._read_storage_item("session", key)
        prefix = str(expected_prefix)
        if actual is None:
            ok = False
        elif self._bool(ignore_case):
            ok = actual.lower().startswith(prefix.lower())
        else:
            ok = actual.startswith(prefix)
        return self._finish_assert(ok, f"sessionStorage['{key}'] was '{actual}', expected to start with '{expected_prefix}'", fail_on_error)

    @keyword("Generic Assert Local Storage Item Ends With")
    def generic_assert_local_storage_item_ends_with(self, key, expected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts a localStorage item exists and ends with the expected suffix.

        Arguments:
        - ``key`` (required): localStorage key name.
        - ``expected_suffix`` (required): Suffix expected at the end of the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the value ends with the expected suffix.

        Example:
        | ${result}= | Generic Assert Local Storage Item Ends With | token | .jpg |
        """
        actual = self._read_storage_item("local", key)
        suffix = str(expected_suffix)
        if actual is None:
            ok = False
        elif self._bool(ignore_case):
            ok = actual.lower().endswith(suffix.lower())
        else:
            ok = actual.endswith(suffix)
        return self._finish_assert(ok, f"localStorage['{key}'] was '{actual}', expected to end with '{expected_suffix}'", fail_on_error)

    @keyword("Generic Assert Session Storage Item Ends With")
    def generic_assert_session_storage_item_ends_with(self, key, expected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts a sessionStorage item exists and ends with the expected suffix.

        Arguments:
        - ``key`` (required): sessionStorage key name.
        - ``expected_suffix`` (required): Suffix expected at the end of the value.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the value ends with the expected suffix.

        Example:
        | ${result}= | Generic Assert Session Storage Item Ends With | step | ready |
        """
        actual = self._read_storage_item("session", key)
        suffix = str(expected_suffix)
        if actual is None:
            ok = False
        elif self._bool(ignore_case):
            ok = actual.lower().endswith(suffix.lower())
        else:
            ok = actual.endswith(suffix)
        return self._finish_assert(ok, f"sessionStorage['{key}'] was '{actual}', expected to end with '{expected_suffix}'", fail_on_error)

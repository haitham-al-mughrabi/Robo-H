import time

from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericTabs(GenericSupport):
    """Useful tab/window management keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    def _settle(self, wait_until=None, timeout=None):
        if wait_until:
            self.web.wait_for_load_state(wait_until, self._timeout(timeout))

    @keyword("Generic Open New Tab")
    def generic_open_new_tab(self, url="", wait_until="load", timeout=None):
        """Opens a new browser tab at the given URL and makes it active."""
        result = self.web.open_new_tab(url)
        self._settle(wait_until, timeout)
        return result

    @keyword("Generic Get Tab Count")
    def generic_get_tab_count(self):
        return int(self.web.get_tab_count())

    @keyword("Generic Switch To Tab By Index")
    def generic_switch_to_tab_by_index(self, index=0, wait_until=None, timeout=None):
        """Switches to a tab by zero-based index (negative indexes count from the end)."""
        result = self.web.switch_to_tab(index)
        self._settle(wait_until, timeout)
        return result

    @keyword("Generic Switch To First Tab")
    def generic_switch_to_first_tab(self, wait_until=None, timeout=None):
        return self.generic_switch_to_tab_by_index(0, wait_until, timeout)

    @keyword("Generic Switch To Last Tab")
    def generic_switch_to_last_tab(self, wait_until=None, timeout=None):
        return self.generic_switch_to_tab_by_index(-1, wait_until, timeout)

    @keyword("Generic Switch To Tab By URL")
    def generic_switch_to_tab_by_url(self, url_contains, timeout=None, wait_until=None):
        """Switches to the first tab whose URL contains the given text."""
        raw_timeout = self._timeout(timeout)
        try:
            seconds = float(raw_timeout)
        except (TypeError, ValueError):
            from robot.utils import timestr_to_secs

            seconds = timestr_to_secs(str(raw_timeout))
        original_index = self.web.get_active_tab_index()
        deadline = time.monotonic() + seconds
        while True:
            count = int(self.web.get_tab_count())
            for index in range(count):
                self.web.switch_to_tab(index)
                current = self.web.get_location()
                if str(url_contains) in str(current):
                    self._settle(wait_until, None)
                    return {"index": index, "url": current}
            if time.monotonic() >= deadline:
                self.web.switch_to_tab(original_index)
                self._fail(f"No tab URL contains '{url_contains}'")
            time.sleep(0.2)

    @keyword("Generic Close Current Tab")
    def generic_close_current_tab(self, wait_until=None, timeout=None):
        """Closes the active tab and switches to the remaining tab if any."""
        result = self.web.close_current_tab()
        self._settle(wait_until, timeout)
        return result

    @keyword("Generic Close Other Tabs")
    def generic_close_other_tabs(self):
        """Closes every tab except the first one, then switches to the first tab."""
        count = int(self.web.get_tab_count())
        while count > 1:
            self.web.switch_to_tab(count - 1)
            self.web.close_current_tab()
            count = int(self.web.get_tab_count())
        self.web.switch_to_tab(0)
        return count

    @keyword("Generic Wait For Tab Count")
    def generic_wait_for_tab_count(self, expected_count, timeout=None):
        expected = int(expected_count)
        self._wait_until(
            lambda: int(self.web.get_tab_count()) == expected,
            timeout,
            f"Tab count did not become {expected}",
        )
        return True

    @keyword("Generic Switch To Tab By Title")
    def generic_switch_to_tab_by_title(self, title_contains, timeout=None, wait_until=None):
        """Switches to the first tab whose page title contains the given text."""
        raw_timeout = self._timeout(timeout)
        try:
            seconds = float(raw_timeout)
        except (TypeError, ValueError):
            from robot.utils import timestr_to_secs

            seconds = timestr_to_secs(str(raw_timeout))
        original_index = self.web.get_active_tab_index()
        deadline = time.monotonic() + seconds
        while True:
            count = int(self.web.get_tab_count())
            for index in range(count):
                self.web.switch_to_tab(index)
                title = self.web.get_title()
                if str(title_contains) in str(title):
                    self._settle(wait_until, None)
                    return {"index": index, "title": title}
            if time.monotonic() >= deadline:
                self.web.switch_to_tab(original_index)
                self._fail(f"No tab title contains '{title_contains}'")
            time.sleep(0.2)

    @keyword("Generic Close Tab By Index")
    def generic_close_tab_by_index(self, index=0, wait_until=None, timeout=None):
        """Closes a tab by zero-based index (negative counts from the end)."""
        original_index = self.web.get_active_tab_index()
        self.web.switch_to_tab(index)
        result = self.web.close_current_tab()
        remaining = int(self.web.get_tab_count())
        if remaining > 0:
            target = min(original_index, remaining - 1)
            self.web.switch_to_tab(target)
        self._settle(wait_until, timeout)
        return result


    @keyword("Generic Get Active Tab Index")
    def generic_get_active_tab_index(self):
        """Returns the zero-based index of the currently active browser tab."""
        return int(self.web.get_active_tab_index())

    @keyword("Generic Close Tabs Other Than Active")
    def generic_close_tabs_other_than_active(self):
        """Closes all browser tabs except the currently active one."""
        original = int(self.web.get_active_tab_index())
        count = int(self.web.get_tab_count())
        for index in range(count - 1, original, -1):
            self.web.switch_to_tab(index)
            self.web.close_current_tab()
        self.web.switch_to_tab(original)
        for _ in range(original):
            self.web.switch_to_tab(0)
            self.web.close_current_tab()
        self.web.switch_to_tab(0)
        return int(self.web.get_tab_count())


    @keyword("Generic Switch To Next Tab")
    def generic_switch_to_next_tab(self, wrap=True, wait_until=None, timeout=None):
        """Switches to the next browser tab, optionally wrapping to the first tab."""
        count = int(self.web.get_tab_count())
        if count <= 1:
            return int(self.web.get_active_tab_index())
        active = int(self.web.get_active_tab_index())
        target = active + 1
        if target >= count:
            if not self._bool(wrap):
                self._fail("Already on the last tab")
            target = 0
        self.web.switch_to_tab(target)
        self._settle(wait_until, timeout)
        return target

    @keyword("Generic Switch To Previous Tab")
    def generic_switch_to_previous_tab(self, wrap=True, wait_until=None, timeout=None):
        """Switches to the previous browser tab, optionally wrapping to the last tab."""
        count = int(self.web.get_tab_count())
        if count <= 1:
            return int(self.web.get_active_tab_index())
        active = int(self.web.get_active_tab_index())
        target = active - 1
        if target < 0:
            if not self._bool(wrap):
                self._fail("Already on the first tab")
            target = count - 1
        self.web.switch_to_tab(target)
        self._settle(wait_until, timeout)
        return target


    @keyword("Generic Assert Tab Count")
    def generic_assert_tab_count(self, expected_count, fail_on_error=True):
        """Asserts the number of open browser tabs equals expected_count."""
        actual = int(self.web.get_tab_count())
        expected = int(expected_count)
        if actual != expected and self._bool(fail_on_error):
            self._fail(f"Tab count was {actual}, expected {expected}")
        return actual == expected

    @keyword("Generic Close Tab By Title")
    def generic_close_tab_by_title(self, title_contains, timeout=None, wait_until=None):
        """Switches to the first tab whose title contains the given text, then closes it."""
        self.generic_switch_to_tab_by_title(title_contains, timeout, wait_until)
        return self.web.close_current_tab()


    @keyword("Generic Capture All Tab Info")
    def generic_capture_all_tab_info(self):
        """Returns index, title, url and active flag for every open browser tab."""
        original = int(self.web.get_active_tab_index())
        count = int(self.web.get_tab_count())
        tabs = []
        try:
            for index in range(count):
                self.web.switch_to_tab(index)
                tabs.append({
                    "index": index,
                    "title": str(self.web.get_title() or ""),
                    "url": str(self.web.get_location() or ""),
                    "active": index == original,
                })
        finally:
            if count > 0:
                self.web.switch_to_tab(original)
        return tabs


    @keyword("Generic Switch To Tab By Index If Exists")
    def generic_switch_to_tab_by_index_if_exists(self, index=0, wait_until=None, timeout=None):
        """Switches to a tab by index when it exists, otherwise returns False."""
        count = int(self.web.get_tab_count())
        target = int(index)
        if target < 0:
            target += count
        if target < 0 or target >= count:
            return False
        self.web.switch_to_tab(target)
        self._settle(wait_until, timeout)
        return True

    @keyword("Generic Capture Active Tab Info")
    def generic_capture_active_tab_info(self):
        """Returns index, title and URL of the currently active browser tab."""
        index = int(self.web.get_active_tab_index())
        return {
            "index": index,
            "title": str(self.web.get_title() or ""),
            "url": str(self.web.get_location() or ""),
            "active": True,
        }


    @keyword("Generic Capture Tab Title By Index")
    def generic_capture_tab_title_by_index(self, index=0):
        """Returns the page title of a browser tab by index without changing the final active tab."""
        count = int(self.web.get_tab_count())
        target = int(index)
        if target < 0:
            target += count
        if target < 0 or target >= count:
            self._fail(f"Tab index {index} is out of range for {count} tabs")
        original = int(self.web.get_active_tab_index())
        try:
            self.web.switch_to_tab(target)
            title = str(self.web.get_title() or "")
        finally:
            self.web.switch_to_tab(original)
        return title


    @keyword("Generic Close Tabs By URL")
    def generic_close_tabs_by_url(self, url_contains):
        """Closes all tabs whose URL contains the given text, keeping the active tab when possible."""
        needle = str(url_contains)
        original = int(self.web.get_active_tab_index())
        count = int(self.web.get_tab_count())
        matches = []
        for index in range(count):
            self.web.switch_to_tab(index)
            if needle in str(self.web.get_location() or ""):
                matches.append(index)
        if count > 0:
            self.web.switch_to_tab(original)
        closed = 0
        for index in sorted(matches, reverse=True):
            current_count = int(self.web.get_tab_count())
            if current_count <= 1:
                break
            self.web.switch_to_tab(index)
            self.web.close_current_tab()
            if index < original:
                original -= 1
            closed += 1
        remaining = int(self.web.get_tab_count())
        if remaining > 0:
            self.web.switch_to_tab(min(max(original, 0), remaining - 1))
        return closed

    @keyword("Generic Capture Tab URL By Index")
    def generic_capture_tab_url_by_index(self, index=0):
        """Returns the URL of a browser tab by index without changing the final active tab."""
        count = int(self.web.get_tab_count())
        target = int(index)
        if target < 0:
            target += count
        if target < 0 or target >= count:
            self._fail(f"Tab index {index} is out of range for {count} tabs")
        original = int(self.web.get_active_tab_index())
        try:
            self.web.switch_to_tab(target)
            url = str(self.web.get_location() or "")
        finally:
            self.web.switch_to_tab(original)
        return url

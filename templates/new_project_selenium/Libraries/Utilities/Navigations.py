import time

from robot.api.deco import keyword

from Libraries.Utilities.WebLibraryAdapter import WebLibraryAdapter


class Navigations:
    """Navigation waiting keywords using Browser or SeleniumLibrary."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_AUTO_KEYWORDS = False

    def __init__(self):
        self.web = WebLibraryAdapter()

    @keyword("Wait For Navigation")
    def wait_for_navigation(self, timeout=30, wait_until="load"):
        current_url = self.web.get_location()
        self.wait_for_navigation_to_start(current_url, timeout)
        self._wait_url_change(current_url, timeout)
        self.web.wait_for_load_state(wait_until, timeout)

    @keyword("Wait For Navigation To Start")
    def wait_for_navigation_to_start(self, original_url, timeout=30):
        deadline = time.monotonic() + float(timeout)
        while True:
            if self.web.get_location() != original_url:
                return
            if time.monotonic() >= deadline:
                raise AssertionError("Navigation did not start within timeout")
            time.sleep(0.1)

    def _wait_url_change(self, original_url, timeout=30):
        deadline = time.monotonic() + float(timeout)
        while True:
            if self.web.get_location() != original_url:
                return
            if time.monotonic() >= deadline:
                raise AssertionError("Navigation did not complete within timeout")
            time.sleep(0.1)

    @keyword("Wait For Multiple Navigations")
    def wait_for_multiple_navigations(self, count, timeout=30, wait_until="load"):
        for _ in range(int(count)):
            self.wait_for_navigation(timeout=timeout, wait_until=wait_until)

    def _wait_url_starts_with(self, prefix, timeout):
        deadline = time.monotonic() + float(timeout)
        while True:
            current = self.web.get_location()
            if current == prefix or current.startswith(prefix):
                return
            if time.monotonic() >= deadline:
                raise AssertionError(
                    f"Current URL '{current}' does not start with '{prefix}'"
                )
            time.sleep(0.2)

    @keyword("Wait For Payment Navigation Cycle")
    def wait_for_payment_navigation_cycle(
        self,
        original_url="",
        checkout_timeout=120,
        return_timeout=60,
        wait_until="networkidle",
    ):
        current_url = self.web.get_location()
        starting_url = original_url or current_url
        self._wait_url_change(current_url, checkout_timeout)
        self.web.wait_for_load_state(wait_until, checkout_timeout)
        self._wait_url_starts_with(starting_url, return_timeout)
        self.web.wait_for_load_state(wait_until, return_timeout)

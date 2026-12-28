from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericViewport(GenericSupport):
    """Viewport/window size helpers (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    @keyword("Generic Set Viewport Size")
    def generic_set_viewport_size(self, width, height):
        """Resizes the browser viewport/window to the given width and height.

        Arguments:
        - ``width`` (required): Target width in pixels or CSS units.
        - ``height`` (required): Target height in pixels or CSS units.

        Returns:
        Dictionary with keys: ``width``, ``height``.

        Example:
        | ${result}= | Generic Set Viewport Size | 800 | 600 |
        """
        self.web.set_viewport_size(int(width), int(height))
        return {"width": int(width), "height": int(height)}

    @keyword("Generic Set Window Size")
    def generic_set_window_size(self, width, height):
        """Alias for Generic Set Viewport Size for Selenium-style window sizing.

        Arguments:
        - ``width`` (required): Target width in pixels or CSS units.
        - ``height`` (required): Target height in pixels or CSS units.

        Returns:
        Result of the state update (boolean or updated value).

        Example:
        | ${result}= | Generic Set Window Size | 800 | 600 |
        """
        return self.generic_set_viewport_size(width, height)

    @keyword("Generic Maximize Window")
    def generic_maximize_window(self):
        """Maximizes the browser window/viewport.

        Arguments:
        No arguments.

        Returns:
        Result of the keyword; see the description for details.

        Example:
        | ${result}= | Generic Maximize Window |
        """
        return self.web.maximize_window()


    @keyword("Generic Set Mobile Viewport")
    def generic_set_mobile_viewport(self, width=390, height=844):
        """Sets a mobile viewport size and returns the current viewport.

        Arguments:
        - ``width`` (default ``390``): Target width in pixels or CSS units.
        - ``height`` (default ``844``): Target height in pixels or CSS units.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Set Mobile Viewport |
        """
        return self.generic_set_viewport_size(int(width), int(height))

    @keyword("Generic Set Tablet Viewport")
    def generic_set_tablet_viewport(self, width=768, height=1024):
        """Sets a tablet viewport size and returns the current viewport.

        Arguments:
        - ``width`` (default ``768``): Target width in pixels or CSS units.
        - ``height`` (default ``1024``): Target height in pixels or CSS units.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Set Tablet Viewport |
        """
        return self.generic_set_viewport_size(int(width), int(height))

    @keyword("Generic Set Desktop Viewport")
    def generic_set_desktop_viewport(self, width=1440, height=900):
        """Sets a desktop viewport size and returns the current viewport.

        Arguments:
        - ``width`` (default ``1440``): Target width in pixels or CSS units.
        - ``height`` (default ``900``): Target height in pixels or CSS units.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Set Desktop Viewport |
        """
        return self.generic_set_viewport_size(int(width), int(height))

    @keyword("Generic Capture Viewport Orientation")
    def generic_capture_viewport_orientation(self):
        """Returns 'landscape' or 'portrait' based on current viewport dimensions.

        Arguments:
        No arguments.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Viewport Orientation |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.innerWidth >= window.innerHeight ? 'landscape' : 'portrait'; }",
            all_elements=False,
        )
        return str(result or "landscape")

    @keyword("Generic Assert Viewport Orientation")
    def generic_assert_viewport_orientation(self, expected_orientation, fail_on_error=True):
        """Asserts the current viewport orientation is portrait or landscape.

        Arguments:
        - ``expected_orientation`` (required): Expected orientation value, such as ``landscape`` or ``portrait``.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Viewport Orientation | landscape |
        """
        actual = self.generic_capture_viewport_orientation()
        expected = str(expected_orientation).strip().lower()
        ok = actual == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport orientation was '{actual}', expected '{expected}'")
        return ok


    @keyword("Generic Capture Screen Dimensions")
    def generic_capture_screen_dimensions(self):
        """Returns screen, available screen, viewport and outer window dimensions.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Screen Dimensions |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const s = window.screen; return { screen_width: s ? s.width : 0, screen_height: s ? s.height : 0, "
            "avail_width: s ? s.availWidth : 0, avail_height: s ? s.availHeight : 0, color_depth: s ? s.colorDepth : 0, "
            "inner_width: window.innerWidth, inner_height: window.innerHeight, outer_width: window.outerWidth, outer_height: window.outerHeight }; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Device Pixel Ratio")
    def generic_capture_device_pixel_ratio(self):
        """Returns window.devicePixelRatio (defaults to 1.0).

        Arguments:
        No arguments.

        Returns:
        Numeric floating-point value.

        Example:
        | ${result}= | Generic Capture Device Pixel Ratio |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Number(window.devicePixelRatio || 1); }",
            all_elements=False,
        )
        return float(result or 1.0)


    @keyword("Generic Assert Viewport Width At Least")
    def generic_assert_viewport_width_at_least(self, minimum_width, fail_on_error=True):
        """Asserts the viewport width is at least minimum_width pixels.

        Arguments:
        - ``minimum_width`` (required): Minimum required width in pixels or CSS units.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Viewport Width At Least | 100 |
        """
        width = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.innerWidth || document.documentElement.clientWidth || 0; }",
            all_elements=False,
        )
        actual = float(width or 0)
        ok = actual >= float(minimum_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport width was {actual}px, expected at least {minimum_width}px")
        return ok

    @keyword("Generic Assert Viewport Height At Least")
    def generic_assert_viewport_height_at_least(self, minimum_height, fail_on_error=True):
        """Asserts the viewport height is at least minimum_height pixels.

        Arguments:
        - ``minimum_height`` (required): Minimum required height in pixels or CSS units.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Viewport Height At Least | 100 |
        """
        height = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.innerHeight || document.documentElement.clientHeight || 0; }",
            all_elements=False,
        )
        actual = float(height or 0)
        ok = actual >= float(minimum_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport height was {actual}px, expected at least {minimum_height}px")
        return ok


    @keyword("Generic Capture Window Position")
    def generic_capture_window_position(self):
        """Returns the browser window position and outer dimensions.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Window Position |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return { screen_x: Number(window.screenX || window.screenLeft || 0), "
            "screen_y: Number(window.screenY || window.screenTop || 0), outer_width: Number(window.outerWidth || 0), "
            "outer_height: Number(window.outerHeight || 0) }; }",
            all_elements=False,
        )
        return dict(result or {})


    @keyword("Generic Assert Viewport Width At Most")
    def generic_assert_viewport_width_at_most(self, maximum_width, fail_on_error=True):
        """Asserts the viewport width is at most maximum_width pixels.

        Arguments:
        - ``maximum_width`` (required): Maximum allowed width in pixels or CSS units.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Viewport Width At Most | 1920 |
        """
        width = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.innerWidth || document.documentElement.clientWidth || 0; }",
            all_elements=False,
        )
        actual = float(width or 0)
        ok = actual <= float(maximum_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport width was {actual}px, expected at most {maximum_width}px")
        return ok

    @keyword("Generic Assert Viewport Height At Most")
    def generic_assert_viewport_height_at_most(self, maximum_height, fail_on_error=True):
        """Asserts the viewport height is at most maximum_height pixels.

        Arguments:
        - ``maximum_height`` (required): Maximum allowed height in pixels or CSS units.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Viewport Height At Most | 1080 |
        """
        height = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.innerHeight || document.documentElement.clientHeight || 0; }",
            all_elements=False,
        )
        actual = float(height or 0)
        ok = actual <= float(maximum_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport height was {actual}px, expected at most {maximum_height}px")
        return ok


    @keyword("Generic Capture Viewport Aspect Ratio")
    def generic_capture_viewport_aspect_ratio(self):
        """Returns the viewport width divided by height (aspect ratio).

        Arguments:
        No arguments.

        Returns:
        Float viewport width divided by height.

        Example:
        | ${result}= | Generic Capture Viewport Aspect Ratio |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const w = window.innerWidth || document.documentElement.clientWidth || 0; const h = window.innerHeight || document.documentElement.clientHeight || 0; "
            "return h > 0 ? Math.round((w / h) * 1000) / 1000 : 0; }",
            all_elements=False,
        )
        return float(result or 0.0)


    @keyword("Generic Set Viewport Orientation")
    def generic_set_viewport_orientation(self, orientation="landscape"):
        """Swaps current viewport width/height so its orientation matches landscape or portrait.

        Arguments:
        - ``orientation`` (default ``'landscape'``): Desired viewport orientation: ``landscape`` or ``portrait``.

        Returns:
        Dictionary with the applied ``width`` and ``height`` after swapping if needed.

        Example:
        | ${result}= | Generic Set Viewport Orientation |
        """
        expected = str(orientation).strip().lower()
        if expected not in ("landscape", "portrait"):
            self._fail(f"Unsupported orientation '{orientation}'. Use landscape or portrait")
        size = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return { width: window.innerWidth || document.documentElement.clientWidth || 0, "
            "height: window.innerHeight || document.documentElement.clientHeight || 0 }; }",
            all_elements=False,
        )
        size = dict(size or {})
        width = int(size.get("width", 0))
        height = int(size.get("height", 0))
        if width <= 0 or height <= 0:
            self._fail("Could not read current viewport dimensions")
        if expected == "landscape" and width < height:
            width, height = height, width
        elif expected == "portrait" and width > height:
            width, height = height, width
        return self.generic_set_viewport_size(width, height)

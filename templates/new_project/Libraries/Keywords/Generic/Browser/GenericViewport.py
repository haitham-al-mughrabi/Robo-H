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



    @keyword("Generic Assert Viewport Size At Least")
    def generic_assert_viewport_size_at_least(self, minimum_width, minimum_height, fail_on_error=True):
        """Asserts the viewport is at least the given width and height in pixels.

        Arguments:
        - ``minimum_width`` (required): Minimum required viewport width in pixels.
        - ``minimum_height`` (required): Minimum required viewport height in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when both viewport dimensions meet the minimums.

        Example:
        | ${result}= | Generic Assert Viewport Size At Least | 1024 | 768 |
        """
        size = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return { width: window.innerWidth || document.documentElement.clientWidth || 0, "
            "height: window.innerHeight || document.documentElement.clientHeight || 0 }; }",
            all_elements=False,
        )
        size = dict(size or {})
        width = float(size.get("width", 0) or 0)
        height = float(size.get("height", 0) or 0)
        ok = width >= float(minimum_width) and height >= float(minimum_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport was {width}x{height}, expected at least {minimum_width}x{minimum_height}")
        return ok



    @keyword("Generic Capture Viewport Width")
    def generic_capture_viewport_width(self):
        """Returns the current viewport width in pixels.

        Arguments:
        No arguments.

        Returns:
        Integer viewport width in pixels.

        Example:
        | ${result}= | Generic Capture Viewport Width |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Math.round(window.innerWidth || document.documentElement.clientWidth || 0); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Capture Viewport Height")
    def generic_capture_viewport_height(self):
        """Returns the current viewport height in pixels.

        Arguments:
        No arguments.

        Returns:
        Integer viewport height in pixels.

        Example:
        | ${result}= | Generic Capture Viewport Height |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Math.round(window.innerHeight || document.documentElement.clientHeight || 0); }",
            all_elements=False,
        )
        return int(result or 0)



    @keyword("Generic Capture Viewport Area")
    def generic_capture_viewport_area(self):
        """Returns the viewport area in pixels (width multiplied by height).

        Arguments:
        No arguments.

        Returns:
        Integer viewport area in square pixels.

        Example:
        | ${result}= | Generic Capture Viewport Area |
        """
        return int(self.generic_capture_viewport_width()) * int(self.generic_capture_viewport_height())

    @keyword("Generic Assert Viewport Area At Least")
    def generic_assert_viewport_area_at_least(self, minimum_area, fail_on_error=True):
        """Asserts the viewport area is at least the minimum number of square pixels.

        Arguments:
        - ``minimum_area`` (required): Minimum viewport area in square pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport width * height is at least the minimum.

        Example:
        | ${result}= | Generic Assert Viewport Area At Least | 1024 |
        """
        area = self.generic_capture_viewport_area()
        ok = area >= int(minimum_area)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport area was {area}, expected at least {minimum_area}")
        return ok



    @keyword("Generic Assert Viewport Is Mobile")
    def generic_assert_viewport_is_mobile(self, max_width=768, fail_on_error=True):
        """Asserts the current viewport width is within the mobile breakpoint.

        Arguments:
        - ``max_width`` (default ``768``): Maximum viewport width in pixels considered mobile.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport width is at most ``max_width`` pixels.

        Example:
        | ${result}= | Generic Assert Viewport Is Mobile |
        """
        width = self.generic_capture_viewport_width()
        ok = width <= int(max_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport width was {width}px, expected at most {max_width}px for mobile")
        return ok

    @keyword("Generic Assert Viewport Is Desktop")
    def generic_assert_viewport_is_desktop(self, min_width=1024, fail_on_error=True):
        """Asserts the current viewport width meets the desktop breakpoint.

        Arguments:
        - ``min_width`` (default ``1024``): Minimum viewport width in pixels considered desktop.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport width is at least ``min_width`` pixels.

        Example:
        | ${result}= | Generic Assert Viewport Is Desktop |
        """
        width = self.generic_capture_viewport_width()
        ok = width >= int(min_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport width was {width}px, expected at least {min_width}px for desktop")
        return ok



    @keyword("Generic Assert Viewport Width Equals")
    def generic_assert_viewport_width_equals(self, expected_width, fail_on_error=True):
        """Asserts the viewport width equals the expected pixel value.

        Arguments:
        - ``expected_width`` (required): Expected viewport width in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport width matches.

        Example:
        | ${result}= | Generic Assert Viewport Width Equals | 1280 |
        """
        width = self.generic_capture_viewport_width()
        ok = width == int(expected_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport width was {width}px, expected {expected_width}px")
        return ok

    @keyword("Generic Assert Viewport Height Equals")
    def generic_assert_viewport_height_equals(self, expected_height, fail_on_error=True):
        """Asserts the viewport height equals the expected pixel value.

        Arguments:
        - ``expected_height`` (required): Expected viewport height in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport height matches.

        Example:
        | ${result}= | Generic Assert Viewport Height Equals | 720 |
        """
        height = self.generic_capture_viewport_height()
        ok = height == int(expected_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport height was {height}px, expected {expected_height}px")
        return ok



    @keyword("Generic Capture Viewport Diagonal")
    def generic_capture_viewport_diagonal(self):
        """Returns the viewport diagonal length in pixels (rounded).

        Arguments:
        No arguments.

        Returns:
        Integer rounded viewport diagonal in pixels.

        Example:
        | ${result}= | Generic Capture Viewport Diagonal |
        """
        width = float(self.generic_capture_viewport_width())
        height = float(self.generic_capture_viewport_height())
        return int(round((width * width + height * height) ** 0.5))

    @keyword("Generic Assert Viewport Diagonal At Least")
    def generic_assert_viewport_diagonal_at_least(self, minimum_diagonal, fail_on_error=True):
        """Asserts the viewport diagonal is at least the minimum number of pixels.

        Arguments:
        - ``minimum_diagonal`` (required): Minimum diagonal length in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport diagonal is at least the minimum.

        Example:
        | ${result}= | Generic Assert Viewport Diagonal At Least | 800 |
        """
        actual = self.generic_capture_viewport_diagonal()
        ok = actual >= int(minimum_diagonal)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport diagonal was {actual}px, expected at least {minimum_diagonal}px")
        return ok



    @keyword("Generic Assert Viewport Is Landscape")
    def generic_assert_viewport_is_landscape(self, fail_on_error=True):
        """Asserts the current viewport orientation is landscape (width greater than height).

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport width is greater than viewport height.

        Example:
        | ${result}= | Generic Assert Viewport Is Landscape |
        """
        width = self.generic_capture_viewport_width()
        height = self.generic_capture_viewport_height()
        ok = width > height
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport was {width}x{height}, expected landscape orientation")
        return ok

    @keyword("Generic Assert Viewport Is Portrait")
    def generic_assert_viewport_is_portrait(self, fail_on_error=True):
        """Asserts the current viewport orientation is portrait (height greater than width).

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport height is greater than viewport width.

        Example:
        | ${result}= | Generic Assert Viewport Is Portrait |
        """
        width = self.generic_capture_viewport_width()
        height = self.generic_capture_viewport_height()
        ok = height > width
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport was {width}x{height}, expected portrait orientation")
        return ok



    @keyword("Generic Capture Viewport Shortest Side")
    def generic_capture_viewport_shortest_side(self):
        """Returns the shorter side of the viewport in pixels.

        Arguments:
        No arguments.

        Returns:
        Integer shorter side length in pixels.

        Example:
        | ${result}= | Generic Capture Viewport Shortest Side |
        """
        width = int(self.generic_capture_viewport_width())
        height = int(self.generic_capture_viewport_height())
        return min(width, height)

    @keyword("Generic Capture Viewport Longest Side")
    def generic_capture_viewport_longest_side(self):
        """Returns the longer side of the viewport in pixels.

        Arguments:
        No arguments.

        Returns:
        Integer longer side length in pixels.

        Example:
        | ${result}= | Generic Capture Viewport Longest Side |
        """
        width = int(self.generic_capture_viewport_width())
        height = int(self.generic_capture_viewport_height())
        return max(width, height)



    @keyword("Generic Capture Viewport Center X")
    def generic_capture_viewport_center_x(self):
        """Returns the horizontal center of the viewport in pixels.

        Arguments:
        No arguments.

        Returns:
        Integer X coordinate of the viewport center.

        Example:
        | ${result}= | Generic Capture Viewport Center X |
        """
        return int(self.generic_capture_viewport_width()) // 2

    @keyword("Generic Capture Viewport Center Y")
    def generic_capture_viewport_center_y(self):
        """Returns the vertical center of the viewport in pixels.

        Arguments:
        No arguments.

        Returns:
        Integer Y coordinate of the viewport center.

        Example:
        | ${result}= | Generic Capture Viewport Center Y |
        """
        return int(self.generic_capture_viewport_height()) // 2

    @keyword("Generic Capture Viewport Center Point")
    def generic_capture_viewport_center_point(self):
        """Returns the viewport center as an x/y coordinate dictionary.

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``x``, ``y``.

        Example:
        | ${result}= | Generic Capture Viewport Center Point |
        """
        return {
            "x": int(self.generic_capture_viewport_center_x()),
            "y": int(self.generic_capture_viewport_center_y()),
        }

    @keyword("Generic Assert Viewport Aspect Ratio Equals")
    def generic_assert_viewport_aspect_ratio_equals(self, expected_ratio, tolerance=0.01, fail_on_error=True):
        """Asserts the viewport aspect ratio is within tolerance of the expected ratio.

        Arguments:
        - ``expected_ratio`` (required): Expected width divided by height ratio (for example ``1.777``).
        - ``tolerance`` (default ``0.01``): Maximum allowed absolute difference from the expected ratio.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the actual aspect ratio is within tolerance.

        Example:
        | ${result}= | Generic Assert Viewport Aspect Ratio Equals | 1.777 | 0.05 |
        """
        actual = float(self.generic_capture_viewport_aspect_ratio())
        expected = float(expected_ratio)
        allowed = abs(float(tolerance))
        ok = abs(actual - expected) <= allowed
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport aspect ratio was {actual}, expected {expected} +/- {allowed}")
        return ok

    @keyword("Generic Assert Viewport Area At Most")
    def generic_assert_viewport_area_at_most(self, maximum_area, fail_on_error=True):
        """Asserts the viewport area is at most the maximum number of square pixels.

        Arguments:
        - ``maximum_area`` (required): Maximum viewport area in square pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport width * height is at most the maximum.

        Example:
        | ${result}= | Generic Assert Viewport Area At Most | 1920 |
        """
        area = self.generic_capture_viewport_area()
        ok = area <= int(maximum_area)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport area was {area}, expected at most {maximum_area}")
        return ok

    @keyword("Generic Assert Viewport Diagonal At Most")
    def generic_assert_viewport_diagonal_at_most(self, maximum_diagonal, fail_on_error=True):
        """Asserts the viewport diagonal is at most the maximum number of pixels.

        Arguments:
        - ``maximum_diagonal`` (required): Maximum diagonal length in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport diagonal is at most the maximum.

        Example:
        | ${result}= | Generic Assert Viewport Diagonal At Most | 2000 |
        """
        actual = self.generic_capture_viewport_diagonal()
        ok = actual <= int(maximum_diagonal)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport diagonal was {actual}px, expected at most {maximum_diagonal}px")
        return ok

    @keyword("Generic Assert Viewport Width Not Equals")
    def generic_assert_viewport_width_not_equals(self, unexpected_width, fail_on_error=True):
        """Asserts the viewport width differs from the unexpected width.

        Arguments:
        - ``unexpected_width`` (required): Width in pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport width differs from the unexpected width.

        Example:
        | ${result}= | Generic Assert Viewport Width Not Equals | 800 |
        """
        actual = int(self.generic_capture_viewport_width())
        ok = actual != int(unexpected_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport width was {actual}px, expected something other than {unexpected_width}px")
        return ok

    @keyword("Generic Assert Viewport Height Not Equals")
    def generic_assert_viewport_height_not_equals(self, unexpected_height, fail_on_error=True):
        """Asserts the viewport height differs from the unexpected height.

        Arguments:
        - ``unexpected_height`` (required): Height in pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport height differs from the unexpected height.

        Example:
        | ${result}= | Generic Assert Viewport Height Not Equals | 600 |
        """
        actual = int(self.generic_capture_viewport_height())
        ok = actual != int(unexpected_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport height was {actual}px, expected something other than {unexpected_height}px")
        return ok

    @keyword("Generic Capture Screen Width")
    def generic_capture_screen_width(self):
        """Returns the current screen width in pixels, falling back to viewport width.

        Arguments:
        No arguments.

        Returns:
        Integer screen width in pixels.

        Example:
        | ${result}= | Generic Capture Screen Width |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Math.round((window.screen && window.screen.width) || window.innerWidth || 0); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Capture Screen Height")
    def generic_capture_screen_height(self):
        """Returns the current screen height in pixels, falling back to viewport height.

        Arguments:
        No arguments.

        Returns:
        Integer screen height in pixels.

        Example:
        | ${result}= | Generic Capture Screen Height |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Math.round((window.screen && window.screen.height) || window.innerHeight || 0); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Assert Screen Width At Least")
    def generic_assert_screen_width_at_least(self, minimum_width, fail_on_error=True):
        """Asserts the current screen width is at least the minimum pixels.

        Arguments:
        - ``minimum_width`` (required): Minimum allowed screen width in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the screen width is at least the minimum.

        Example:
        | ${result}= | Generic Assert Screen Width At Least | 1024 |
        """
        actual = self.generic_capture_screen_width()
        ok = actual >= int(minimum_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Screen width was {actual}px, expected at least {minimum_width}px")
        return ok

    @keyword("Generic Assert Screen Height At Least")
    def generic_assert_screen_height_at_least(self, minimum_height, fail_on_error=True):
        """Asserts the current screen height is at least the minimum pixels.

        Arguments:
        - ``minimum_height`` (required): Minimum allowed screen height in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the screen height is at least the minimum.

        Example:
        | ${result}= | Generic Assert Screen Height At Least | 720 |
        """
        actual = self.generic_capture_screen_height()
        ok = actual >= int(minimum_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Screen height was {actual}px, expected at least {minimum_height}px")
        return ok

    @keyword("Generic Assert Screen Width At Most")
    def generic_assert_screen_width_at_most(self, maximum_width, fail_on_error=True):
        """Asserts the current screen width is at most the maximum pixels.

        Arguments:
        - ``maximum_width`` (required): Maximum allowed screen width in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the screen width is at most the maximum.

        Example:
        | ${result}= | Generic Assert Screen Width At Most | 1920 |
        """
        actual = self.generic_capture_screen_width()
        ok = actual <= int(maximum_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Screen width was {actual}px, expected at most {maximum_width}px")
        return ok

    @keyword("Generic Assert Screen Height At Most")
    def generic_assert_screen_height_at_most(self, maximum_height, fail_on_error=True):
        """Asserts the current screen height is at most the maximum pixels.

        Arguments:
        - ``maximum_height`` (required): Maximum allowed screen height in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the screen height is at most the maximum.

        Example:
        | ${result}= | Generic Assert Screen Height At Most | 1080 |
        """
        actual = self.generic_capture_screen_height()
        ok = actual <= int(maximum_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Screen height was {actual}px, expected at most {maximum_height}px")
        return ok

    @keyword("Generic Assert Viewport Area Not Equals")
    def generic_assert_viewport_area_not_equals(self, unexpected_area, fail_on_error=True):
        """Asserts the viewport area in square pixels differs from the unexpected area.

        Arguments:
        - ``unexpected_area`` (required): Viewport area in square pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport area differs from the unexpected area.

        Example:
        | ${result}= | Generic Assert Viewport Area Not Equals | 480000 |
        """
        actual = int(self.generic_capture_viewport_area())
        ok = actual != int(unexpected_area)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport area was {actual}, expected something other than {unexpected_area}")
        return ok

    @keyword("Generic Assert Viewport Aspect Ratio Not Equals")
    def generic_assert_viewport_aspect_ratio_not_equals(self, unexpected_ratio, tolerance=0.01, fail_on_error=True):
        """Asserts the viewport aspect ratio differs from the unexpected ratio beyond tolerance.

        Arguments:
        - ``unexpected_ratio`` (required): Aspect ratio that must not match.
        - ``tolerance`` (default ``0.01``): Absolute difference treated as equal.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport aspect ratio differs from the unexpected ratio.

        Example:
        | ${result}= | Generic Assert Viewport Aspect Ratio Not Equals | 1.333 |
        """
        actual = float(self.generic_capture_viewport_aspect_ratio())
        unexpected = float(unexpected_ratio)
        ok = abs(actual - unexpected) > float(tolerance)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport aspect ratio was {actual}, expected something other than {unexpected_ratio}")
        return ok

    @keyword("Generic Assert Viewport Width Greater Than")
    def generic_assert_viewport_width_greater_than(self, minimum_width, fail_on_error=True):
        """Asserts the viewport width is strictly greater than the minimum pixels.

        Arguments:
        - ``minimum_width`` (required): Width threshold in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport width is greater than the threshold.

        Example:
        | ${result}= | Generic Assert Viewport Width Greater Than | 800 |
        """
        actual = self.generic_capture_viewport_width()
        ok = actual > int(minimum_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport width was {actual}px, expected greater than {minimum_width}px")
        return ok

    @keyword("Generic Assert Viewport Height Greater Than")
    def generic_assert_viewport_height_greater_than(self, minimum_height, fail_on_error=True):
        """Asserts the viewport height is strictly greater than the minimum pixels.

        Arguments:
        - ``minimum_height`` (required): Height threshold in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport height is greater than the threshold.

        Example:
        | ${result}= | Generic Assert Viewport Height Greater Than | 600 |
        """
        actual = self.generic_capture_viewport_height()
        ok = actual > int(minimum_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport height was {actual}px, expected greater than {minimum_height}px")
        return ok

    @keyword("Generic Assert Viewport Size At Most")
    def generic_assert_viewport_size_at_most(self, maximum_width, maximum_height, fail_on_error=True):
        """Asserts the viewport width and height are each at most the given maximums.

        Arguments:
        - ``maximum_width`` (required): Maximum allowed viewport width in pixels.
        - ``maximum_height`` (required): Maximum allowed viewport height in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport width and height are both at most their maximums.

        Example:
        | ${result}= | Generic Assert Viewport Size At Most | 1280 | 800 |
        """
        width = self.generic_capture_viewport_width()
        height = self.generic_capture_viewport_height()
        ok = width <= int(maximum_width) and height <= int(maximum_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport size was {width}x{height}px, expected at most {maximum_width}x{maximum_height}px")
        return ok

    @keyword("Generic Assert Screen Width Not Equals")
    def generic_assert_screen_width_not_equals(self, unexpected_width, tolerance=1, fail_on_error=True):
        """Asserts the current screen width differs from the unexpected width beyond tolerance.

        Arguments:
        - ``unexpected_width`` (required): Screen width in pixels that must not match.
        - ``tolerance`` (default ``1``): Absolute pixel difference treated as equal.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the screen width differs from the unexpected width.

        Example:
        | ${result}= | Generic Assert Screen Width Not Equals | 1024 |
        """
        actual = self.generic_capture_screen_width()
        ok = abs(actual - int(unexpected_width)) > int(tolerance)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Screen width was {actual}px, expected something other than {unexpected_width}px")
        return ok

    @keyword("Generic Assert Screen Height Not Equals")
    def generic_assert_screen_height_not_equals(self, unexpected_height, tolerance=1, fail_on_error=True):
        """Asserts the current screen height differs from the unexpected height beyond tolerance.

        Arguments:
        - ``unexpected_height`` (required): Screen height in pixels that must not match.
        - ``tolerance`` (default ``1``): Absolute pixel difference treated as equal.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the screen height differs from the unexpected height.

        Example:
        | ${result}= | Generic Assert Screen Height Not Equals | 768 |
        """
        actual = self.generic_capture_screen_height()
        ok = abs(actual - int(unexpected_height)) > int(tolerance)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Screen height was {actual}px, expected something other than {unexpected_height}px")
        return ok

    @keyword("Generic Assert Screen Width Less Than")
    def generic_assert_screen_width_less_than(self, maximum_width, fail_on_error=True):
        """Asserts the current screen width is strictly less than the maximum pixels.

        Arguments:
        - ``maximum_width`` (required): Width threshold in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the screen width is less than the threshold.

        Example:
        | ${result}= | Generic Assert Screen Width Less Than | 2000 |
        """
        actual = self.generic_capture_screen_width()
        ok = actual < int(maximum_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Screen width was {actual}px, expected less than {maximum_width}px")
        return ok

    @keyword("Generic Assert Screen Height Less Than")
    def generic_assert_screen_height_less_than(self, maximum_height, fail_on_error=True):
        """Asserts the current screen height is strictly less than the maximum pixels.

        Arguments:
        - ``maximum_height`` (required): Height threshold in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the screen height is less than the threshold.

        Example:
        | ${result}= | Generic Assert Screen Height Less Than | 1200 |
        """
        actual = self.generic_capture_screen_height()
        ok = actual < int(maximum_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Screen height was {actual}px, expected less than {maximum_height}px")
        return ok

    @keyword("Generic Assert Viewport Width Less Than")
    def generic_assert_viewport_width_less_than(self, maximum_width, fail_on_error=True):
        """Asserts the current viewport width is strictly less than the maximum pixels.

        Arguments:
        - ``maximum_width`` (required): Width threshold in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport width is less than the threshold.

        Example:
        | ${result}= | Generic Assert Viewport Width Less Than | 1440 |
        """
        actual = self.generic_capture_viewport_width()
        ok = actual < int(maximum_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport width was {actual}px, expected less than {maximum_width}px")
        return ok

    @keyword("Generic Assert Screen Width Greater Than")
    def generic_assert_screen_width_greater_than(self, minimum_width, fail_on_error=True):
        """Asserts the current screen width is strictly greater than the minimum pixels.

        Arguments:
        - ``minimum_width`` (required): Width threshold in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the screen width is greater than the threshold.

        Example:
        | ${result}= | Generic Assert Screen Width Greater Than | 1200 |
        """
        actual = self.generic_capture_screen_width()
        ok = actual > int(minimum_width)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Screen width was {actual}px, expected greater than {minimum_width}px")
        return ok

    @keyword("Generic Assert Screen Height Greater Than")
    def generic_assert_screen_height_greater_than(self, minimum_height, fail_on_error=True):
        """Asserts the current screen height is strictly greater than the minimum pixels.

        Arguments:
        - ``minimum_height`` (required): Height threshold in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the screen height is greater than the threshold.

        Example:
        | ${result}= | Generic Assert Screen Height Greater Than | 800 |
        """
        actual = self.generic_capture_screen_height()
        ok = actual > int(minimum_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Screen height was {actual}px, expected greater than {minimum_height}px")
        return ok

    @keyword("Generic Assert Viewport Area Greater Than")
    def generic_assert_viewport_area_greater_than(self, minimum_area, fail_on_error=True):
        """Asserts the viewport area is strictly greater than the minimum square pixels.

        Arguments:
        - ``minimum_area`` (required): Area threshold in square pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport width * height is greater than the threshold.

        Example:
        | ${result}= | Generic Assert Viewport Area Greater Than | 500000 |
        """
        area = self.generic_capture_viewport_area()
        ok = area > int(minimum_area)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport area was {area}, expected greater than {minimum_area}")
        return ok

    @keyword("Generic Assert Viewport Aspect Ratio Greater Than")
    def generic_assert_viewport_aspect_ratio_greater_than(self, minimum_ratio, fail_on_error=True):
        """Asserts the viewport aspect ratio is strictly greater than the minimum ratio.

        Arguments:
        - ``minimum_ratio`` (required): Minimum width divided by height ratio.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the actual aspect ratio is greater than the minimum.

        Example:
        | ${result}= | Generic Assert Viewport Aspect Ratio Greater Than | 1.0 |
        """
        actual = float(self.generic_capture_viewport_aspect_ratio())
        minimum = float(minimum_ratio)
        ok = actual > minimum
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport aspect ratio was {actual}, expected greater than {minimum}")
        return ok

    @keyword("Generic Assert Viewport Area Less Than")
    def generic_assert_viewport_area_less_than(self, maximum_area, fail_on_error=True):
        """Asserts the viewport area is strictly less than the maximum square pixels.

        Arguments:
        - ``maximum_area`` (required): Area threshold in square pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport width * height is less than the threshold.

        Example:
        | ${result}= | Generic Assert Viewport Area Less Than | 2000000 |
        """
        area = self.generic_capture_viewport_area()
        ok = area < int(maximum_area)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport area was {area}, expected less than {maximum_area}")
        return ok

    @keyword("Generic Assert Viewport Aspect Ratio Less Than")
    def generic_assert_viewport_aspect_ratio_less_than(self, maximum_ratio, fail_on_error=True):
        """Asserts the viewport aspect ratio is strictly less than the maximum ratio.

        Arguments:
        - ``maximum_ratio`` (required): Maximum width divided by height ratio.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the actual aspect ratio is less than the maximum.

        Example:
        | ${result}= | Generic Assert Viewport Aspect Ratio Less Than | 2.0 |
        """
        actual = float(self.generic_capture_viewport_aspect_ratio())
        maximum = float(maximum_ratio)
        ok = actual < maximum
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport aspect ratio was {actual}, expected less than {maximum}")
        return ok

    @keyword("Generic Assert Viewport Area Equals")
    def generic_assert_viewport_area_equals(self, expected_area, fail_on_error=True):
        """Asserts the viewport area equals the expected number of square pixels.

        Arguments:
        - ``expected_area`` (required): Expected viewport area in square pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when viewport width * height equals the expected area.

        Example:
        | ${result}= | Generic Assert Viewport Area Equals | 1024000 |
        """
        area = self.generic_capture_viewport_area()
        ok = area == int(expected_area)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport area was {area}, expected {expected_area}")
        return ok

    @keyword("Generic Assert Viewport Diagonal Less Than")
    def generic_assert_viewport_diagonal_less_than(self, maximum_diagonal, fail_on_error=True):
        """Asserts the viewport diagonal is strictly less than the maximum pixels.

        Arguments:
        - ``maximum_diagonal`` (required): Maximum diagonal threshold in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport diagonal is less than the threshold.

        Example:
        | ${result}= | Generic Assert Viewport Diagonal Less Than | 2000 |
        """
        actual = self.generic_capture_viewport_diagonal()
        ok = actual < int(maximum_diagonal)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport diagonal was {actual}px, expected less than {maximum_diagonal}px")
        return ok

    @keyword("Generic Assert Viewport Height Less Than")
    def generic_assert_viewport_height_less_than(self, maximum_height, fail_on_error=True):
        """Asserts the viewport height is strictly less than the maximum pixels.

        Arguments:
        - ``maximum_height`` (required): Height threshold in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport height is less than the threshold.

        Example:
        | ${result}= | Generic Assert Viewport Height Less Than | 1000 |
        """
        actual = self.generic_capture_viewport_height()
        ok = actual < int(maximum_height)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport height was {actual}px, expected less than {maximum_height}px")
        return ok

    @keyword("Generic Assert Viewport Diagonal Equals")
    def generic_assert_viewport_diagonal_equals(self, expected_diagonal, tolerance=1, fail_on_error=True):
        """Asserts the viewport diagonal equals the expected diagonal within tolerance.

        Arguments:
        - ``expected_diagonal`` (required): Expected rounded diagonal in pixels.
        - ``tolerance`` (default ``1``): Allowed absolute pixel difference.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport diagonal is within tolerance of the expected value.

        Example:
        | ${result}= | Generic Assert Viewport Diagonal Equals | 1509 | 1 |
        """
        actual = int(self.generic_capture_viewport_diagonal())
        ok = abs(actual - int(expected_diagonal)) <= int(tolerance)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport diagonal was {actual}px, expected {expected_diagonal}px +/- {tolerance}px")
        return ok

    @keyword("Generic Assert Viewport Aspect Ratio At Least")
    def generic_assert_viewport_aspect_ratio_at_least(self, minimum_ratio, fail_on_error=True):
        """Asserts the viewport aspect ratio is at least the minimum ratio.

        Arguments:
        - ``minimum_ratio`` (required): Minimum width divided by height ratio.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the actual aspect ratio is at least the minimum.

        Example:
        | ${result}= | Generic Assert Viewport Aspect Ratio At Least | 1.0 |
        """
        actual = float(self.generic_capture_viewport_aspect_ratio())
        minimum = float(minimum_ratio)
        ok = actual >= minimum
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport aspect ratio was {actual}, expected at least {minimum}")
        return ok

    @keyword("Generic Assert Viewport Aspect Ratio At Most")
    def generic_assert_viewport_aspect_ratio_at_most(self, maximum_ratio, fail_on_error=True):
        """Asserts the viewport aspect ratio is at most the maximum ratio.

        Arguments:
        - ``maximum_ratio`` (required): Maximum width divided by height ratio.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the actual aspect ratio is at most the maximum.

        Example:
        | ${result}= | Generic Assert Viewport Aspect Ratio At Most | 2.0 |
        """
        actual = float(self.generic_capture_viewport_aspect_ratio())
        maximum = float(maximum_ratio)
        ok = actual <= maximum
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport aspect ratio was {actual}, expected at most {maximum}")
        return ok

    @keyword("Generic Assert Viewport Shortest Side At Most")
    def generic_assert_viewport_shortest_side_at_most(self, maximum_pixels, fail_on_error=True):
        """Asserts the viewport shortest side is at most the maximum pixels.

        Arguments:
        - ``maximum_pixels`` (required): Maximum allowed shortest-side length in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the shortest viewport side is at most the maximum.

        Example:
        | ${result}= | Generic Assert Viewport Shortest Side At Most | 800 |
        """
        actual = self.generic_capture_viewport_shortest_side()
        ok = int(actual) <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport shortest side was {actual}px, expected at most {maximum_pixels}px")
        return ok

    @keyword("Generic Assert Viewport Longest Side At Most")
    def generic_assert_viewport_longest_side_at_most(self, maximum_pixels, fail_on_error=True):
        """Asserts the viewport longest side is at most the maximum pixels.

        Arguments:
        - ``maximum_pixels`` (required): Maximum allowed longest-side length in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the longest viewport side is at most the maximum.

        Example:
        | ${result}= | Generic Assert Viewport Longest Side At Most | 1440 |
        """
        actual = self.generic_capture_viewport_longest_side()
        ok = int(actual) <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport longest side was {actual}px, expected at most {maximum_pixels}px")
        return ok

    @keyword("Generic Assert Viewport Shortest Side At Least")
    def generic_assert_viewport_shortest_side_at_least(self, minimum_pixels, fail_on_error=True):
        """Asserts the viewport shortest side is at least the minimum pixels.

        Arguments:
        - ``minimum_pixels`` (required): Minimum allowed shortest-side length in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the shortest viewport side is at least the minimum.

        Example:
        | ${result}= | Generic Assert Viewport Shortest Side At Least | 320 |
        """
        actual = self.generic_capture_viewport_shortest_side()
        ok = int(actual) >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport shortest side was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Viewport Longest Side At Least")
    def generic_assert_viewport_longest_side_at_least(self, minimum_pixels, fail_on_error=True):
        """Asserts the viewport longest side is at least the minimum pixels.

        Arguments:
        - ``minimum_pixels`` (required): Minimum allowed longest-side length in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the longest viewport side is at least the minimum.

        Example:
        | ${result}= | Generic Assert Viewport Longest Side At Least | 640 |
        """
        actual = self.generic_capture_viewport_longest_side()
        ok = int(actual) >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport longest side was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Viewport Center X At Least")
    def generic_assert_viewport_center_x_at_least(self, minimum_x, fail_on_error=True):
        """Asserts the viewport horizontal center is at least the minimum coordinate.

        Arguments:
        - ``minimum_x`` (required): Minimum viewport center X coordinate in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport center X coordinate is at least the minimum.

        Example:
        | ${result}= | Generic Assert Viewport Center X At Least | 400 |
        """
        actual = int(self.generic_capture_viewport_center_x())
        ok = actual >= int(minimum_x)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport center X was {actual}px, expected at least {minimum_x}px")
        return ok

    @keyword("Generic Assert Viewport Center Y At Least")
    def generic_assert_viewport_center_y_at_least(self, minimum_y, fail_on_error=True):
        """Asserts the viewport vertical center is at least the minimum coordinate.

        Arguments:
        - ``minimum_y`` (required): Minimum viewport center Y coordinate in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport center Y coordinate is at least the minimum.

        Example:
        | ${result}= | Generic Assert Viewport Center Y At Least | 300 |
        """
        actual = int(self.generic_capture_viewport_center_y())
        ok = actual >= int(minimum_y)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport center Y was {actual}px, expected at least {minimum_y}px")
        return ok

    @keyword("Generic Assert Viewport Center X At Most")
    def generic_assert_viewport_center_x_at_most(self, maximum_x, fail_on_error=True):
        """Asserts the viewport horizontal center is at most the maximum coordinate.

        Arguments:
        - ``maximum_x`` (required): Maximum viewport center X coordinate in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport center X coordinate is at most the maximum.

        Example:
        | ${result}= | Generic Assert Viewport Center X At Most | 800 |
        """
        actual = int(self.generic_capture_viewport_center_x())
        ok = actual <= int(maximum_x)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport center X was {actual}px, expected at most {maximum_x}px")
        return ok

    @keyword("Generic Assert Viewport Center Y At Most")
    def generic_assert_viewport_center_y_at_most(self, maximum_y, fail_on_error=True):
        """Asserts the viewport vertical center is at most the maximum coordinate.

        Arguments:
        - ``maximum_y`` (required): Maximum viewport center Y coordinate in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport center Y coordinate is at most the maximum.

        Example:
        | ${result}= | Generic Assert Viewport Center Y At Most | 500 |
        """
        actual = int(self.generic_capture_viewport_center_y())
        ok = actual <= int(maximum_y)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport center Y was {actual}px, expected at most {maximum_y}px")
        return ok

    @keyword("Generic Assert Viewport Center X Not Equals")
    def generic_assert_viewport_center_x_not_equals(self, unexpected_x, fail_on_error=True):
        """Asserts the viewport horizontal center differs from the unexpected coordinate.

        Arguments:
        - ``unexpected_x`` (required): Viewport center X coordinate in pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport center X differs from the unexpected coordinate.

        Example:
        | ${result}= | Generic Assert Viewport Center X Not Equals | 0 |
        """
        actual = int(self.generic_capture_viewport_center_x())
        ok = actual != int(unexpected_x)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport center X was {actual}px, expected something other than {unexpected_x}px")
        return ok

    @keyword("Generic Assert Viewport Center Y Not Equals")
    def generic_assert_viewport_center_y_not_equals(self, unexpected_y, fail_on_error=True):
        """Asserts the viewport vertical center differs from the unexpected coordinate.

        Arguments:
        - ``unexpected_y`` (required): Viewport center Y coordinate in pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport center Y differs from the unexpected coordinate.

        Example:
        | ${result}= | Generic Assert Viewport Center Y Not Equals | 0 |
        """
        actual = int(self.generic_capture_viewport_center_y())
        ok = actual != int(unexpected_y)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport center Y was {actual}px, expected something other than {unexpected_y}px")
        return ok

    @keyword("Generic Assert Viewport Shortest Side Not Equals")
    def generic_assert_viewport_shortest_side_not_equals(self, unexpected_pixels, fail_on_error=True):
        """Asserts the viewport shortest side differs from the unexpected pixel value.

        Arguments:
        - ``unexpected_pixels`` (required): Shortest-side length in pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the shortest viewport side differs.

        Example:
        | ${result}= | Generic Assert Viewport Shortest Side Not Equals | 0 |
        """
        actual = int(self.generic_capture_viewport_shortest_side())
        ok = actual != int(unexpected_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport shortest side was {actual}px, expected something other than {unexpected_pixels}px")
        return ok

    @keyword("Generic Assert Viewport Longest Side Not Equals")
    def generic_assert_viewport_longest_side_not_equals(self, unexpected_pixels, fail_on_error=True):
        """Asserts the viewport longest side differs from the unexpected pixel value.

        Arguments:
        - ``unexpected_pixels`` (required): Longest-side length in pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the longest viewport side differs.

        Example:
        | ${result}= | Generic Assert Viewport Longest Side Not Equals | 0 |
        """
        actual = int(self.generic_capture_viewport_longest_side())
        ok = actual != int(unexpected_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport longest side was {actual}px, expected something other than {unexpected_pixels}px")
        return ok

    @keyword("Generic Assert Viewport Width Between")
    def generic_assert_viewport_width_between(self, minimum_pixels, maximum_pixels, fail_on_error=True):
        """Asserts the viewport width is within the inclusive pixel range.

        Arguments:
        - ``minimum_pixels`` (required): Minimum allowed viewport width in pixels.
        - ``maximum_pixels`` (required): Maximum allowed viewport width in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport width is between the minimum and maximum inclusive.

        Example:
        | ${result}= | Generic Assert Viewport Width Between | 800 | 1920 |
        """
        actual = int(self.generic_capture_viewport_width())
        ok = int(minimum_pixels) <= actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport width was {actual}px, expected between {minimum_pixels}px and {maximum_pixels}px")
        return ok

    @keyword("Generic Assert Viewport Height Between")
    def generic_assert_viewport_height_between(self, minimum_pixels, maximum_pixels, fail_on_error=True):
        """Asserts the viewport height is within the inclusive pixel range.

        Arguments:
        - ``minimum_pixels`` (required): Minimum allowed viewport height in pixels.
        - ``maximum_pixels`` (required): Maximum allowed viewport height in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the viewport height is between the minimum and maximum inclusive.

        Example:
        | ${result}= | Generic Assert Viewport Height Between | 600 | 1080 |
        """
        actual = int(self.generic_capture_viewport_height())
        ok = int(minimum_pixels) <= actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Viewport height was {actual}px, expected between {minimum_pixels}px and {maximum_pixels}px")
        return ok

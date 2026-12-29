import time

from robot.api.deco import keyword
from robot.utils import timestr_to_secs

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericScrollers(GenericSupport):
    """Useful generic scrolling keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    def _run_js(self, script, arg=None):
        return self.web.evaluate_javascript(
            "html", script, arg=arg, all_elements=False
        )

    @keyword("Generic Scroll To Top")
    def generic_scroll_to_top(self, behavior="auto"):
        """Scrolls to top.

        Arguments:
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Value returned by evaluating the page or element state.

        Example:
        | ${result}= | Generic Scroll To Top |
        """
        return self._run_js(
            "(elements,arg)=>{ window.scrollTo({top: 0, left: 0, behavior: arg[0] || 'auto'}); "
            "return window.scrollY; }",
            arg=[behavior],
        )

    @keyword("Generic Scroll To Bottom")
    def generic_scroll_to_bottom(self, behavior="auto"):
        """Scrolls to bottom.

        Arguments:
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Value returned by evaluating the page or element state.

        Example:
        | ${result}= | Generic Scroll To Bottom |
        """
        script = (
            "(elements,arg)=>{ const doc = document.scrollingElement || document.documentElement; "
            "window.scrollTo({top: doc.scrollHeight, left: 0, behavior: arg[0] || 'auto'}); "
            "return window.scrollY; }"
        )
        return self._run_js(script, arg=[behavior])

    @keyword("Generic Scroll By Pixels")
    def generic_scroll_by_pixels(self, delta_x=0, delta_y=500, behavior="auto"):
        """Scrolls by pixels.

        Arguments:
        - ``delta_x`` (default ``0``): Optional delta x value; the default or a generated value is used when omitted.
        - ``delta_y`` (default ``500``): Optional delta y value; the default or a generated value is used when omitted.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Value returned by evaluating the page or element state.

        Example:
        | ${result}= | Generic Scroll By Pixels |
        """
        script = (
            "(elements,arg)=>{ window.scrollBy({left: Number(arg[0]), top: Number(arg[1]), "
            "behavior: arg[2] || 'auto'}); return window.scrollY; }"
        )
        return self._run_js(script, arg=[delta_x, delta_y, behavior])

    @keyword("Generic Scroll To Element")
    def generic_scroll_to_element(
        self,
        element_locator,
        scroll_to_center=False,
        behavior="auto",
    ):
        """Scrolls to element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_center`` (default ``False``): Optional scroll to center value; the default or a generated value is used when omitted.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Scroll To Element | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, True)
        if self._bool(scroll_to_center):
            script = (
                "(elements,arg)=>{ if (!elements) { return false; } "
                "elements.scrollIntoView({block: 'center', inline: 'center', behavior: arg[0] || 'auto'}); "
                "return true; }"
            )
            return self._run_js_on_locator(locator, script, [behavior])
        self.web.scroll_to_element(locator)
        return True

    def _run_js_on_locator(self, locator, script, arg):
        return self.web.evaluate_javascript(
            locator, script, arg=arg, all_elements=False
        )

    @keyword("Generic Scroll To Bottom Until Stable")
    def generic_scroll_to_bottom_until_stable(
        self,
        max_scrolls=10,
        pause="0.5s",
        stable_rounds=2,
        behavior="auto",
    ):
        """Scrolls to bottom until stable.

        Arguments:
        - ``max_scrolls`` (default ``10``): Maximum allowed value for max scrolls.
        - ``pause`` (default ``'0.5s'``): Optional pause value; the default or a generated value is used when omitted.
        - ``stable_rounds`` (default ``2``): Optional stable rounds value; the default or a generated value is used when omitted.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Scroll result or boolean success flag.

        Example:
        | ${result}= | Generic Scroll To Bottom Until Stable |
        """
        max_scrolls = int(max_scrolls)
        required_stable = max(1, int(stable_rounds))
        try:
            pause_seconds = float(str(pause).replace("s", ""))
        except ValueError:
            pause_seconds = timestr_to_secs(str(pause))
        script = (
            "(elements,arg)=>{ const doc = document.scrollingElement || document.documentElement; "
            "window.scrollTo({top: doc.scrollHeight, left: 0, behavior: arg[0] || 'auto'}); "
            "return doc.scrollHeight; }"
        )
        previous_height = self._run_js(
            "(elements,arg)=>{ const doc = document.scrollingElement || document.documentElement; "
            "return doc.scrollHeight; }"
        )
        stable = 0
        scrolls = 0
        for _ in range(max_scrolls):
            self._run_js(script, arg=[behavior])
            scrolls += 1
            time.sleep(pause_seconds)
            current_height = self._run_js(
                "(elements,arg)=>{ const doc = document.scrollingElement || document.documentElement; "
                "return doc.scrollHeight; }"
            )
            if current_height == previous_height:
                stable += 1
                if stable >= required_stable:
                    break
            else:
                stable = 0
                previous_height = current_height
        return scrolls

    @keyword("Generic Scroll To Horizontal")
    def generic_scroll_to_horizontal(self, left=0, behavior="auto"):
        """Scrolls to horizontal.

        Arguments:
        - ``left`` (default ``0``): Optional left value; the default or a generated value is used when omitted.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Value returned by evaluating the page or element state.

        Example:
        | ${result}= | Generic Scroll To Horizontal |
        """
        script = (
            "(elements,arg)=>{ window.scrollTo({left: Number(arg[0]), top: window.scrollY, "
            "behavior: arg[1] || 'auto'}); return window.scrollX; }"
        )
        return self._run_js(script, arg=[left, behavior])

    @keyword("Generic Scroll Element To Top")
    def generic_scroll_element_to_top(self, element_locator, behavior="auto"):
        """Scrolls element to top.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Scroll Element To Top | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, True)
        return self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } "
            "elements.scrollTo({top: 0, left: elements.scrollLeft, behavior: arg[0] || 'auto'}); "
            "return true; }",
            arg=[behavior],
            all_elements=False,
        )

    @keyword("Generic Scroll Element To Bottom")
    def generic_scroll_element_to_bottom(self, element_locator, behavior="auto"):
        """Scrolls element to bottom.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Scroll Element To Bottom | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, True)
        return self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } "
            "elements.scrollTo({top: elements.scrollHeight, left: elements.scrollLeft, "
            "behavior: arg[0] || 'auto'}); return true; }",
            arg=[behavior],
            all_elements=False,
        )

    @keyword("Generic Scroll Page To Fraction")
    def generic_scroll_page_to_fraction(self, fraction=0.5, behavior="auto"):
        """Scrolls page to fraction.

        Arguments:
        - ``fraction`` (default ``0.5``): Optional fraction value; the default or a generated value is used when omitted.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Value returned by evaluating the page or element state.

        Example:
        | ${result}= | Generic Scroll Page To Fraction |
        """
        script = (
            "(elements,arg)=>{ const doc = document.scrollingElement || document.documentElement; "
            "const ratio = Math.max(0, Math.min(1, Number(arg[0]))); "
            "window.scrollTo({top: doc.scrollHeight * ratio, left: 0, behavior: arg[1] || 'auto'}); "
            "return window.scrollY; }"
        )
        return self._run_js(script, arg=[fraction, behavior])

    @keyword("Generic Scroll Element By Pixels")
    def generic_scroll_element_by_pixels(
        self,
        element_locator,
        delta_x=0,
        delta_y=200,
        behavior="auto",
    ):
        """Scrolls element by pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``delta_x`` (default ``0``): Optional delta x value; the default or a generated value is used when omitted.
        - ``delta_y`` (default ``200``): Optional delta y value; the default or a generated value is used when omitted.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Scroll Element By Pixels | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, True)
        return self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } "
            "elements.scrollBy({left: Number(arg[0]), top: Number(arg[1]), behavior: arg[2] || 'auto'}); "
            "return true; }",
            arg=[delta_x, delta_y, behavior],
            all_elements=False,
        )

    @keyword("Generic Scroll To Text")
    def generic_scroll_to_text(self, text, element_type=None, timeout=None):
        """Scrolls to text.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Scroll To Text | Welcome |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(text)
        locator = f"//{tag}[contains(normalize-space(.),{literal})]"
        self._wait(locator, "attached", timeout, None)
        return self.generic_scroll_to_element(locator, scroll_to_center=True)

    @keyword("Generic Scroll To Left")
    def generic_scroll_to_left(self, behavior="auto"):
        """Scrolls to left.

        Arguments:
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Value returned by evaluating the page or element state.

        Example:
        | ${result}= | Generic Scroll To Left |
        """
        script = (
            "(elements,arg)=>{ window.scrollTo({left: 0, top: window.scrollY, "
            "behavior: arg[0] || 'auto'}); return window.scrollX; }"
        )
        return self._run_js(script, arg=[behavior])

    @keyword("Generic Scroll To Right")
    def generic_scroll_to_right(self, behavior="auto"):
        """Scrolls to right.

        Arguments:
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Value returned by evaluating the page or element state.

        Example:
        | ${result}= | Generic Scroll To Right |
        """
        script = (
            "(elements,arg)=>{ const doc = document.scrollingElement || document.documentElement; "
            "window.scrollTo({left: doc.scrollWidth, top: window.scrollY, "
            "behavior: arg[0] || 'auto'}); return window.scrollX; }"
        )
        return self._run_js(script, arg=[behavior])

    @keyword("Generic Scroll To Element Centered")
    def generic_scroll_to_element_centered(self, element_locator, behavior="auto"):
        """Scrolls to element centered.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Scroll To Element Centered | //div |
        """
        return self.generic_scroll_to_element(
            element_locator, scroll_to_center=True, behavior=behavior
        )


    @keyword("Generic Capture Page Scroll Percentage")
    def generic_capture_page_scroll_percentage(self):
        """Returns how far the page is scrolled vertically as a percentage (0-100).

        Arguments:
        No arguments.

        Returns:
        Numeric floating-point value.

        Example:
        | ${result}= | Generic Capture Page Scroll Percentage |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const root = document.documentElement; const max = root.scrollHeight - window.innerHeight; "
            "if (max <= 0) { return 100.0; } const raw = (window.pageYOffset || root.scrollTop || 0) / max * 100.0; "
            "return Math.round(Math.min(100, Math.max(0, raw)) * 100) / 100; }",
            all_elements=False,
        )
        return float(result or 0.0)

    @keyword("Generic Assert Page Scrolled To Top")
    def generic_assert_page_scrolled_to_top(self, tolerance_px=5, fail_on_error=True):
        """Asserts the page is scrolled to the top within a pixel tolerance.

        Arguments:
        - ``tolerance_px`` (default ``5``): Optional tolerance px value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Scrolled To Top |
        """
        offset = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.pageYOffset || document.documentElement.scrollTop || 0; }",
            all_elements=False,
        )
        offset = float(offset or 0)
        ok = offset <= float(tolerance_px)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page is not at top: scrollY={offset}")
        return ok

    @keyword("Generic Assert Page Scrolled To Bottom")
    def generic_assert_page_scrolled_to_bottom(self, tolerance_px=5, fail_on_error=True):
        """Asserts the page is scrolled to the bottom within a pixel tolerance.

        Arguments:
        - ``tolerance_px`` (default ``5``): Optional tolerance px value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Scrolled To Bottom |
        """
        at_bottom = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const root = document.documentElement; const scrollTop = window.pageYOffset || root.scrollTop || 0; "
            "const viewport = window.innerHeight || root.clientHeight || 0; const height = Math.max(root.scrollHeight, document.body ? document.body.scrollHeight : 0); "
            "return (viewport + scrollTop) >= (height - Number(arg[0])); }",
            arg=[float(tolerance_px)],
            all_elements=False,
        )
        ok = self._bool(at_bottom)
        if not ok and self._bool(fail_on_error):
            self._fail("Page is not scrolled to bottom")
        return ok

    @keyword("Generic Scroll Element To Horizontal Fraction")
    def generic_scroll_element_to_horizontal_fraction(self, element_locator, fraction=0.5):
        """Scrolls an element horizontally to a fraction (0.0-1.0) of its width.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fraction`` (default ``0.5``): Optional fraction value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Scroll Element To Horizontal Fraction | //div |
        """
        locator = self._strip_locator(element_locator)
        value = min(1.0, max(0.0, float(fraction)))
        ok = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const el = elements; if (!el) { return false; } const max = Math.max(0, el.scrollWidth - el.clientWidth); "
            "el.scrollLeft = max * Number(arg[0]); return true; }",
            arg=[value],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Element '{locator}' was not found")
        return True


    @keyword("Generic Scroll To Element If Not In Viewport")
    def generic_scroll_to_element_if_not_in_viewport(self, element_locator, block="center", inline="nearest"):
        """Scrolls an element into view only when it is outside the viewport.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``block`` (default ``'center'``): Optional block value; the default or a generated value is used when omitted.
        - ``inline`` (default ``'nearest'``): Optional inline value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Scroll To Element If Not In Viewport | //div |
        """
        locator = self._strip_locator(element_locator)
        scrolled = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } const rect = elements.getBoundingClientRect(); "
            "const inView = rect.top >= 0 && rect.left >= 0 && rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) && "
            "rect.right <= (window.innerWidth || document.documentElement.clientWidth); "
            "if (inView) { return false; } elements.scrollIntoView({block: String(arg[0]), inline: String(arg[1])}); return true; }",
            arg=[str(block), str(inline)],
            all_elements=False,
        )
        return bool(scrolled)


    @keyword("Generic Assert Element Scrolled To Top")
    def generic_assert_element_scrolled_to_top(self, element_locator, tolerance_px=2, fail_on_error=True):
        """Asserts an element's scroll container is scrolled to the top.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``tolerance_px`` (default ``2``): Optional tolerance px value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Scrolled To Top | //div |
        """
        locator = self._strip_locator(element_locator)
        top = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } return elements.scrollTop; }",
            all_elements=False,
        )
        ok = top is not None and float(top) <= float(tolerance_px)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{locator}' is not scrolled to top: scrollTop={top}")
        return ok

    @keyword("Generic Assert Element Scrolled To Bottom")
    def generic_assert_element_scrolled_to_bottom(self, element_locator, tolerance_px=2, fail_on_error=True):
        """Asserts an element's scroll container is scrolled to the bottom.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``tolerance_px`` (default ``2``): Optional tolerance px value; the default or a generated value is used when omitted.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Scrolled To Bottom | //div |
        """
        locator = self._strip_locator(element_locator)
        at_bottom = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } return (elements.scrollTop + elements.clientHeight) >= (elements.scrollHeight - Number(arg[0])); }",
            arg=[float(tolerance_px)],
            all_elements=False,
        )
        ok = self._bool(at_bottom)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{locator}' is not scrolled to bottom")
        return ok


    @keyword("Generic Capture Page Max Scroll")
    def generic_capture_page_max_scroll(self):
        """Returns current, maximum and remaining vertical page scroll in pixels.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Page Max Scroll |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const root = document.documentElement; const body = document.body; "
            "const docHeight = Math.max(root.scrollHeight, body ? body.scrollHeight : 0); const viewportHeight = window.innerHeight || root.clientHeight || 0; "
            "const maxScroll = Math.max(0, docHeight - viewportHeight); const current = window.pageYOffset || root.scrollTop || 0; "
            "return { current_scroll_y: current, max_scroll_y: maxScroll, remaining_scroll_y: Math.max(0, maxScroll - current), "
            "viewport_height: viewportHeight, document_height: docHeight }; }",
            all_elements=False,
        )
        return dict(result or {})


    @keyword("Generic Scroll Page By Viewport Height")
    def generic_scroll_page_by_viewport_height(self, viewports=1, behavior="auto"):
        """Scrolls the page vertically by a number of viewport heights.

        Arguments:
        - ``viewports`` (default ``1``): Optional viewports value; the default or a generated value is used when omitted.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Scroll Page By Viewport Height |
        """
        amount = float(viewports)
        self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ window.scrollBy({top: (window.innerHeight || document.documentElement.clientHeight || 0) * Number(arg[0]), left: 0, behavior: String(arg[1] || 'auto')}); return true; }",
            arg=[amount, str(behavior)],
            all_elements=False,
        )
        return True


    @keyword("Generic Scroll To Element Horizontally Centered")
    def generic_scroll_to_element_horizontally_centered(self, element_locator, behavior="auto"):
        """Scrolls an element into view and centers it horizontally.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Scroll To Element Horizontally Centered | //div |
        """
        locator = self._strip_locator(element_locator)
        ok = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } elements.scrollIntoView({inline: 'center', block: 'nearest', behavior: String(arg[0] || 'auto')}); return true; }",
            arg=[str(behavior)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Element '{locator}' was not found")
        return True


    @keyword("Generic Capture Element Max Scroll")
    def generic_capture_element_max_scroll(self, element_locator):
        """Returns current, maximum and remaining vertical scroll metrics for an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Element Max Scroll | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } const maxScroll = Math.max(0, elements.scrollHeight - elements.clientHeight); "
            "const current = elements.scrollTop; return { current_scroll_top: current, max_scroll_top: maxScroll, "
            "remaining_scroll_top: Math.max(0, maxScroll - current), client_height: elements.clientHeight, scroll_height: elements.scrollHeight }; }",
            all_elements=False,
        )
        return dict(result or {})


    @keyword("Generic Scroll To Text If Exists")
    def generic_scroll_to_text_if_exists(self, text, exact=False, behavior="auto"):
        """Scrolls to the first element containing/matching text; returns False when not found.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.
        - ``behavior`` (default ``'auto'``): Scroll behavior passed to ``scrollIntoView`` (for example ``auto`` or ``smooth``).

        Returns:
        Boolean ``True`` when matching text was found and scrolled into view, otherwise ``False``.

        Example:
        | ${result}= | Generic Scroll To Text If Exists | Welcome |
        """
        script = (
            "(elements,arg)=>{ const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); const exact = Boolean(arg[1]); "
            "const selector = 'a, button, h1, h2, h3, h4, h5, h6, p, span, div, li, label, td, th'; "
            "const nodes = Array.from(document.querySelectorAll(selector)); "
            "const match = nodes.find((el) => { const style = window.getComputedStyle(el); if (style.display === 'none' || style.visibility === 'hidden') { return false; } "
            "const text = String(el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "return text !== '' && (exact ? text === wanted : text.includes(wanted)); }); "
            "if (!match) { return false; } match.scrollIntoView({block: 'center', inline: 'nearest', behavior: String(arg[2] || 'auto')}); return true; }"
        )
        return self._bool(self.web.evaluate_javascript(
            "html", script, arg=[text, self._bool(exact), str(behavior)], all_elements=False
        ))


    @keyword("Generic Scroll Element To Left")
    def generic_scroll_element_to_left(self, element_locator):
        """Scrolls an element's horizontal scroll position to the far left.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Boolean ``True`` when the element was scrolled.

        Example:
        | ${result}= | Generic Scroll Element To Left | //div |
        """
        locator = self._strip_locator(element_locator)
        ok = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } elements.scrollLeft = 0; return true; }",
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Element '{locator}' was not found")
        return True

    @keyword("Generic Scroll Element To Right")
    def generic_scroll_element_to_right(self, element_locator):
        """Scrolls an element's horizontal scroll position to the far right.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Boolean ``True`` when the element was scrolled.

        Example:
        | ${result}= | Generic Scroll Element To Right | //div |
        """
        locator = self._strip_locator(element_locator)
        ok = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } elements.scrollLeft = elements.scrollWidth; return true; }",
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Element '{locator}' was not found")
        return True



    @keyword("Generic Scroll Element Vertically To Fraction")
    def generic_scroll_element_vertically_to_fraction(self, element_locator, fraction=0.5):
        """Scrolls an element vertically to a fraction (0.0-1.0) of its scrollable height.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``fraction`` (default ``0.5``): Fraction between 0.0 (top) and 1.0 (bottom).

        Returns:
        Boolean ``True`` when the element was scrolled.

        Example:
        | ${result}= | Generic Scroll Element Vertically To Fraction | //div | 0.8 |
        """
        locator = self._strip_locator(element_locator)
        value = min(1.0, max(0.0, float(fraction)))
        ok = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const el = elements; if (!el) { return false; } const max = Math.max(0, el.scrollHeight - el.clientHeight); "
            "el.scrollTop = max * Number(arg[0]); return true; }",
            arg=[value],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Element '{locator}' was not found")
        return True

    @keyword("Generic Capture Element Scroll Top")
    def generic_capture_element_scroll_top(self, element_locator):
        """Returns the rounded vertical scrollTop position of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.

        Returns:
        Integer number of pixels scrolled from the top.

        Example:
        | ${result}= | Generic Capture Element Scroll Top | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return 0; } return Math.round(elements.scrollTop || 0); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Capture Element Scroll Left")
    def generic_capture_element_scroll_left(self, element_locator):
        """Returns the rounded horizontal scrollLeft position of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.

        Returns:
        Integer number of pixels scrolled from the left.

        Example:
        | ${result}= | Generic Capture Element Scroll Left | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return 0; } return Math.round(elements.scrollLeft || 0); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Capture Element Scroll Height")
    def generic_capture_element_scroll_height(self, element_locator):
        """Returns the total scrollable height of an element in pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.

        Returns:
        Integer scrollHeight value (0 when the element is missing).

        Example:
        | ${result}= | Generic Capture Element Scroll Height | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return 0; } return Math.round(elements.scrollHeight || 0); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Capture Element Scroll Width")
    def generic_capture_element_scroll_width(self, element_locator):
        """Returns the total scrollable width of an element in pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.

        Returns:
        Integer scrollWidth value (0 when the element is missing).

        Example:
        | ${result}= | Generic Capture Element Scroll Width | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return 0; } return Math.round(elements.scrollWidth || 0); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Assert Page Scroll Percentage At Least")
    def generic_assert_page_scroll_percentage_at_least(self, minimum_percent, fail_on_error=True):
        """Asserts the vertical page scroll percentage is at least the minimum.

        Arguments:
        - ``minimum_percent`` (required): Minimum scroll percentage (0-100).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page scroll percentage is at least the minimum.

        Example:
        | ${result}= | Generic Assert Page Scroll Percentage At Least | 50 |
        """
        actual = float(self.generic_capture_page_scroll_percentage())
        ok = actual >= float(minimum_percent)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page scroll percentage was {actual}, expected at least {minimum_percent}")
        return ok

    @keyword("Generic Assert Page Scroll Percentage At Most")
    def generic_assert_page_scroll_percentage_at_most(self, maximum_percent, fail_on_error=True):
        """Asserts the vertical page scroll percentage is at most the maximum.

        Arguments:
        - ``maximum_percent`` (required): Maximum scroll percentage (0-100).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page scroll percentage is at most the maximum.

        Example:
        | ${result}= | Generic Assert Page Scroll Percentage At Most | 100 |
        """
        actual = float(self.generic_capture_page_scroll_percentage())
        ok = actual <= float(maximum_percent)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page scroll percentage was {actual}, expected at most {maximum_percent}")
        return ok

    @keyword("Generic Capture Element Scroll Percentage")
    def generic_capture_element_scroll_percentage(self, element_locator):
        """Returns how far an element is scrolled vertically as a percentage (0-100).

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.

        Returns:
        Numeric floating-point vertical scroll percentage.

        Example:
        | ${result}= | Generic Capture Element Scroll Percentage | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return 0.0; } const max = Math.max(0, elements.scrollHeight - elements.clientHeight); "
            "if (max <= 0) { return 100.0; } const raw = (elements.scrollTop || 0) / max * 100.0; "
            "return Math.round(Math.min(100, Math.max(0, raw)) * 100) / 100; }",
            all_elements=False,
        )
        return float(result or 0.0)

    @keyword("Generic Assert Element Scroll Percentage At Least")
    def generic_assert_element_scroll_percentage_at_least(self, element_locator, minimum_percent, fail_on_error=True):
        """Asserts an element's vertical scroll percentage is at least the minimum.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``minimum_percent`` (required): Minimum scroll percentage (0-100).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll percentage is at least the minimum.

        Example:
        | ${result}= | Generic Assert Element Scroll Percentage At Least | //div | 50 |
        """
        actual = float(self.generic_capture_element_scroll_percentage(element_locator))
        ok = actual >= float(minimum_percent)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll percentage was {actual}, expected at least {minimum_percent}")
        return ok

    @keyword("Generic Assert Element Scroll Percentage At Most")
    def generic_assert_element_scroll_percentage_at_most(self, element_locator, maximum_percent, fail_on_error=True):
        """Asserts an element's vertical scroll percentage is at most the maximum.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``maximum_percent`` (required): Maximum scroll percentage (0-100).
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll percentage is at most the maximum.

        Example:
        | ${result}= | Generic Assert Element Scroll Percentage At Most | //div | 50 |
        """
        actual = float(self.generic_capture_element_scroll_percentage(element_locator))
        ok = actual <= float(maximum_percent)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll percentage was {actual}, expected at most {maximum_percent}")
        return ok

    @keyword("Generic Scroll Page To Percentage")
    def generic_scroll_page_to_percentage(self, percent):
        """Scrolls the page vertically to the given percentage of its maximum scroll position.

        Arguments:
        - ``percent`` (required): Target scroll percentage (0-100).

        Returns:
        Boolean ``True`` after the scroll position is updated.

        Example:
        | ${result}= | Generic Scroll Page To Percentage | 50 |
        """
        value = max(0.0, min(100.0, float(percent)))
        self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const root = document.documentElement; const max = Math.max(0, root.scrollHeight - window.innerHeight); "
            "const target = max * Number(arg[0]) / 100.0; window.scrollTo(0, target); return true; }",
            arg=[value],
            all_elements=False,
        )
        return True

    @keyword("Generic Scroll Element To Percentage")
    def generic_scroll_element_to_percentage(self, element_locator, percent):
        """Scrolls an element vertically to the given percentage of its maximum scroll position.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``percent`` (required): Target scroll percentage (0-100).

        Returns:
        Boolean ``True`` after the element scroll position is updated.

        Example:
        | ${result}= | Generic Scroll Element To Percentage | //div | 50 |
        """
        locator = self._strip_locator(element_locator)
        value = max(0.0, min(100.0, float(percent)))
        self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } const max = Math.max(0, elements.scrollHeight - elements.clientHeight); "
            "elements.scrollTop = max * Number(arg[0]) / 100.0; return true; }",
            arg=[value],
            all_elements=False,
        )
        return True

    @keyword("Generic Assert Element Scroll Percentage Equals")
    def generic_assert_element_scroll_percentage_equals(self, element_locator, expected_percent, tolerance=1.0, fail_on_error=True):
        """Asserts an element's vertical scroll percentage equals the expected value within tolerance.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``expected_percent`` (required): Expected scroll percentage (0-100).
        - ``tolerance`` (default ``1.0``): Allowed absolute difference in percentage points.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll percentage is within tolerance.

        Example:
        | ${result}= | Generic Assert Element Scroll Percentage Equals | //div | 50 |
        """
        actual = float(self.generic_capture_element_scroll_percentage(element_locator))
        ok = abs(actual - float(expected_percent)) <= abs(float(tolerance))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll percentage was {actual}, expected {expected_percent} (+/- {tolerance})")
        return ok

    @keyword("Generic Capture Element Scroll Remaining")
    def generic_capture_element_scroll_remaining(self, element_locator):
        """Returns the remaining vertical scroll distance of an element in pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.

        Returns:
        Integer number of pixels remaining to the bottom.

        Example:
        | ${result}= | Generic Capture Element Scroll Remaining | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return 0; } const max = Math.max(0, elements.scrollHeight - elements.clientHeight); "
            "return Math.round(Math.max(0, max - (elements.scrollTop || 0))); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Assert Element Scroll Remaining At Most")
    def generic_assert_element_scroll_remaining_at_most(self, element_locator, maximum_pixels, fail_on_error=True):
        """Asserts an element's remaining vertical scroll distance is at most the maximum pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``maximum_pixels`` (required): Maximum allowed remaining scroll distance in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when remaining scroll distance is at most the maximum.

        Example:
        | ${result}= | Generic Assert Element Scroll Remaining At Most | //div | 10 |
        """
        actual = self.generic_capture_element_scroll_remaining(element_locator)
        ok = actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' remaining scroll was {actual}px, expected at most {maximum_pixels}px")
        return ok

    @keyword("Generic Capture Page Scroll Remaining")
    def generic_capture_page_scroll_remaining(self, element_locator=None):
        """Returns the remaining vertical scroll distance of the page in pixels.

        Arguments:
        - ``element_locator`` (default ``None``): Optional ignored compatibility parameter; the document page is measured.

        Returns:
        Integer number of pixels remaining to the bottom of the page.

        Example:
        | ${result}= | Generic Capture Page Scroll Remaining |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const root = document.documentElement; const max = Math.max(0, root.scrollHeight - window.innerHeight); "
            "const current = window.pageYOffset || root.scrollTop || 0; return Math.round(Math.max(0, max - current)); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Assert Page Scroll Remaining At Most")
    def generic_assert_page_scroll_remaining_at_most(self, maximum_pixels, fail_on_error=True):
        """Asserts the page's remaining vertical scroll distance is at most the maximum pixels.

        Arguments:
        - ``maximum_pixels`` (required): Maximum allowed remaining scroll distance in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when remaining page scroll distance is at most the maximum.

        Example:
        | ${result}= | Generic Assert Page Scroll Remaining At Most | 10 |
        """
        actual = self.generic_capture_page_scroll_remaining()
        ok = actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page remaining scroll was {actual}px, expected at most {maximum_pixels}px")
        return ok

    @keyword("Generic Capture Page Horizontal Scroll Remaining")
    def generic_capture_page_horizontal_scroll_remaining(self, element_locator=None):
        """Returns the remaining horizontal scroll distance of the page in pixels.

        Arguments:
        - ``element_locator`` (default ``None``): Optional ignored compatibility parameter; the document page is measured.

        Returns:
        Integer number of pixels remaining to the right edge of the page.

        Example:
        | ${result}= | Generic Capture Page Horizontal Scroll Remaining |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const root = document.documentElement; const max = Math.max(0, root.scrollWidth - window.innerWidth); "
            "const current = window.pageXOffset || root.scrollLeft || 0; return Math.round(Math.max(0, max - current)); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Assert Page Horizontal Scroll Remaining At Most")
    def generic_assert_page_horizontal_scroll_remaining_at_most(self, maximum_pixels, fail_on_error=True):
        """Asserts the page's remaining horizontal scroll distance is at most the maximum pixels.

        Arguments:
        - ``maximum_pixels`` (required): Maximum allowed remaining horizontal scroll distance in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when remaining page horizontal scroll distance is at most the maximum.

        Example:
        | ${result}= | Generic Assert Page Horizontal Scroll Remaining At Most | 10 |
        """
        actual = self.generic_capture_page_horizontal_scroll_remaining()
        ok = actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page remaining horizontal scroll was {actual}px, expected at most {maximum_pixels}px")
        return ok

    @keyword("Generic Capture Page Scroll Left")
    def generic_capture_page_scroll_left(self, element_locator=None):
        """Returns the current horizontal scroll offset of the page in pixels.

        Arguments:
        - ``element_locator`` (default ``None``): Optional ignored compatibility parameter; the document page is measured.

        Returns:
        Integer horizontal scroll offset in pixels from the left edge.

        Example:
        | ${result}= | Generic Capture Page Scroll Left |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const root = document.documentElement; return Math.round(window.pageXOffset || root.scrollLeft || 0); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Assert Page Scroll Left At Most")
    def generic_assert_page_scroll_left_at_most(self, maximum_pixels, fail_on_error=True):
        """Asserts the page horizontal scroll offset is at most the maximum pixels.

        Arguments:
        - ``maximum_pixels`` (required): Maximum allowed horizontal scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the horizontal scroll offset is at most the maximum.

        Example:
        | ${result}= | Generic Assert Page Scroll Left At Most | 10 |
        """
        actual = self.generic_capture_page_scroll_left()
        ok = actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page horizontal scroll offset was {actual}px, expected at most {maximum_pixels}px")
        return ok

    @keyword("Generic Capture Page Scroll Top")
    def generic_capture_page_scroll_top(self, element_locator=None):
        """Returns the current vertical scroll offset of the page in pixels.

        Arguments:
        - ``element_locator`` (default ``None``): Optional ignored compatibility parameter; the document page is measured.

        Returns:
        Integer vertical scroll offset in pixels from the top edge.

        Example:
        | ${result}= | Generic Capture Page Scroll Top |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const root = document.documentElement; return Math.round(window.pageYOffset || root.scrollTop || 0); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Assert Page Scroll Top At Least")
    def generic_assert_page_scroll_top_at_least(self, minimum_pixels, fail_on_error=True):
        """Asserts the page vertical scroll offset is at least the minimum pixels.

        Arguments:
        - ``minimum_pixels`` (required): Minimum required vertical scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the vertical scroll offset is at least the minimum.

        Example:
        | ${result}= | Generic Assert Page Scroll Top At Least | 100 |
        """
        actual = self.generic_capture_page_scroll_top()
        ok = actual >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page vertical scroll offset was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Page Scroll Top At Most")
    def generic_assert_page_scroll_top_at_most(self, maximum_pixels, fail_on_error=True):
        """Asserts the page vertical scroll offset is at most the maximum pixels.

        Arguments:
        - ``maximum_pixels`` (required): Maximum allowed vertical scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the vertical scroll offset is at most the maximum.

        Example:
        | ${result}= | Generic Assert Page Scroll Top At Most | 500 |
        """
        actual = self.generic_capture_page_scroll_top()
        ok = actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page vertical scroll offset was {actual}px, expected at most {maximum_pixels}px")
        return ok

    @keyword("Generic Assert Page Scroll Left At Least")
    def generic_assert_page_scroll_left_at_least(self, minimum_pixels, fail_on_error=True):
        """Asserts the page horizontal scroll offset is at least the minimum pixels.

        Arguments:
        - ``minimum_pixels`` (required): Minimum required horizontal scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the horizontal scroll offset is at least the minimum.

        Example:
        | ${result}= | Generic Assert Page Scroll Left At Least | 10 |
        """
        actual = self.generic_capture_page_scroll_left()
        ok = actual >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page horizontal scroll offset was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Page Scroll Top Not Equals")
    def generic_assert_page_scroll_top_not_equals(self, unexpected_pixels, fail_on_error=True):
        """Asserts the page vertical scroll offset differs from the unexpected pixels.

        Arguments:
        - ``unexpected_pixels`` (required): Vertical scroll offset in pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the vertical scroll offset differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Page Scroll Top Not Equals | 0 |
        """
        actual = self.generic_capture_page_scroll_top()
        ok = actual != int(unexpected_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page vertical scroll offset was unexpectedly {actual}px")
        return ok

    @keyword("Generic Assert Page Scroll Left Not Equals")
    def generic_assert_page_scroll_left_not_equals(self, unexpected_pixels, fail_on_error=True):
        """Asserts the page horizontal scroll offset differs from the unexpected pixels.

        Arguments:
        - ``unexpected_pixels`` (required): Horizontal scroll offset in pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the horizontal scroll offset differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Page Scroll Left Not Equals | 0 |
        """
        actual = self.generic_capture_page_scroll_left()
        ok = actual != int(unexpected_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page horizontal scroll offset was unexpectedly {actual}px")
        return ok

    @keyword("Generic Assert Page Scroll Percentage Not Equals")
    def generic_assert_page_scroll_percentage_not_equals(self, unexpected_percent, tolerance=0.1, fail_on_error=True):
        """Asserts the page scroll percentage differs from the unexpected percentage.

        Arguments:
        - ``unexpected_percent`` (required): Scroll percentage that must not match.
        - ``tolerance`` (default ``0.1``): Absolute difference treated as equal.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page scroll percentage differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Page Scroll Percentage Not Equals | 50 |
        """
        actual = float(self.generic_capture_page_scroll_percentage() or 0.0)
        ok = abs(actual - float(unexpected_percent)) > float(tolerance)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page scroll percentage was {actual}, expected something other than {unexpected_percent}")
        return ok

    @keyword("Generic Assert Element Scroll Percentage Not Equals")
    def generic_assert_element_scroll_percentage_not_equals(self, element_locator, unexpected_percent, tolerance=1.0, fail_on_error=True):
        """Asserts an element's vertical scroll percentage differs from the unexpected percentage.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``unexpected_percent`` (required): Scroll percentage that must not match.
        - ``tolerance`` (default ``1.0``): Absolute difference treated as equal.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll percentage differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Element Scroll Percentage Not Equals | //div | 0 |
        """
        actual = float(self.generic_capture_element_scroll_percentage(element_locator) or 0.0)
        ok = abs(actual - float(unexpected_percent)) > float(tolerance)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll percentage was {actual}, expected something other than {unexpected_percent}")
        return ok

    @keyword("Generic Assert Page Not Scrolled To Bottom")
    def generic_assert_page_not_scrolled_to_bottom(self, fail_on_error=True):
        """Asserts the page still has remaining vertical scroll distance.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page has not reached the bottom.

        Example:
        | ${result}= | Generic Assert Page Not Scrolled To Bottom |
        """
        remaining = int(self.generic_capture_page_scroll_remaining())
        ok = remaining > 0
        if not ok and self._bool(fail_on_error):
            self._fail("Page is already scrolled to the bottom")
        return ok

    @keyword("Generic Assert Element Not Scrolled To Bottom")
    def generic_assert_element_not_scrolled_to_bottom(self, element_locator, fail_on_error=True):
        """Asserts a scrollable element still has remaining vertical scroll distance.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element has not reached the bottom.

        Example:
        | ${result}= | Generic Assert Element Not Scrolled To Bottom | //div |
        """
        remaining = int(self.generic_capture_element_scroll_remaining(element_locator) or 0)
        ok = remaining > 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' is already scrolled to the bottom")
        return ok

    @keyword("Generic Assert Page Scroll Remaining At Least")
    def generic_assert_page_scroll_remaining_at_least(self, minimum_pixels, fail_on_error=True):
        """Asserts the page's remaining vertical scroll distance is at least the minimum pixels.

        Arguments:
        - ``minimum_pixels`` (required): Minimum required remaining scroll distance in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when remaining page scroll distance is at least the minimum.

        Example:
        | ${result}= | Generic Assert Page Scroll Remaining At Least | 20 |
        """
        actual = int(self.generic_capture_page_scroll_remaining() or 0)
        ok = actual >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page remaining scroll was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Remaining At Least")
    def generic_assert_element_scroll_remaining_at_least(self, element_locator, minimum_pixels, fail_on_error=True):
        """Asserts a scrollable element's remaining vertical scroll distance is at least the minimum pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``minimum_pixels`` (required): Minimum required remaining scroll distance in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when remaining element scroll distance is at least the minimum.

        Example:
        | ${result}= | Generic Assert Element Scroll Remaining At Least | ${LOCATOR} | 20 |
        """
        actual = int(self.generic_capture_element_scroll_remaining(element_locator) or 0)
        ok = actual >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' remaining scroll was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Page Horizontal Scroll Remaining At Least")
    def generic_assert_page_horizontal_scroll_remaining_at_least(self, minimum_pixels, fail_on_error=True):
        """Asserts the page's remaining horizontal scroll distance is at least the minimum pixels.

        Arguments:
        - ``minimum_pixels`` (required): Minimum required remaining horizontal scroll distance in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when remaining page horizontal scroll distance is at least the minimum.

        Example:
        | ${result}= | Generic Assert Page Horizontal Scroll Remaining At Least | 20 |
        """
        actual = int(self.generic_capture_page_horizontal_scroll_remaining() or 0)
        ok = actual >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page remaining horizontal scroll was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Page Horizontal Scroll Remaining Not Equals")
    def generic_assert_page_horizontal_scroll_remaining_not_equals(self, unexpected_pixels, fail_on_error=True):
        """Asserts the page's remaining horizontal scroll distance differs from the unexpected pixels.

        Arguments:
        - ``unexpected_pixels`` (required): Remaining horizontal scroll distance in pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when remaining page horizontal scroll distance differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Page Horizontal Scroll Remaining Not Equals | 0 |
        """
        actual = int(self.generic_capture_page_horizontal_scroll_remaining() or 0)
        ok = actual != int(unexpected_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page remaining horizontal scroll was {actual}px, expected something other than {unexpected_pixels}px")
        return ok

    @keyword("Generic Assert Page Scroll Top Greater Than")
    def generic_assert_page_scroll_top_greater_than(self, minimum_pixels, fail_on_error=True):
        """Asserts the page's current vertical scroll offset is greater than the minimum pixels.

        Arguments:
        - ``minimum_pixels`` (required): Minimum vertical scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page vertical scroll offset is greater than the threshold.

        Example:
        | ${result}= | Generic Assert Page Scroll Top Greater Than | 100 |
        """
        actual = int(self.generic_capture_page_scroll_top() or 0)
        ok = actual > int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page scroll top was {actual}px, expected greater than {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Page Scroll Left Greater Than")
    def generic_assert_page_scroll_left_greater_than(self, minimum_pixels, fail_on_error=True):
        """Asserts the page's current horizontal scroll offset is greater than the minimum pixels.

        Arguments:
        - ``minimum_pixels`` (required): Minimum horizontal scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page horizontal scroll offset is greater than the threshold.

        Example:
        | ${result}= | Generic Assert Page Scroll Left Greater Than | 20 |
        """
        actual = int(self.generic_capture_page_scroll_left() or 0)
        ok = actual > int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page scroll left was {actual}px, expected greater than {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Top At Least")
    def generic_assert_element_scroll_top_at_least(self, element_locator, minimum_pixels, fail_on_error=True):
        """Asserts a scrollable element's vertical scroll offset is at least the minimum pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``minimum_pixels`` (required): Minimum required vertical scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll top is at least the minimum.

        Example:
        | ${result}= | Generic Assert Element Scroll Top At Least | ${LOCATOR} | 20 |
        """
        actual = int(self.generic_capture_element_scroll_top(element_locator) or 0)
        ok = actual >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll top was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Top At Most")
    def generic_assert_element_scroll_top_at_most(self, element_locator, maximum_pixels, fail_on_error=True):
        """Asserts a scrollable element's vertical scroll offset is at most the maximum pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``maximum_pixels`` (required): Maximum allowed vertical scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll top is at most the maximum.

        Example:
        | ${result}= | Generic Assert Element Scroll Top At Most | ${LOCATOR} | 100 |
        """
        actual = int(self.generic_capture_element_scroll_top(element_locator) or 0)
        ok = actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll top was {actual}px, expected at most {maximum_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Left At Least")
    def generic_assert_element_scroll_left_at_least(self, element_locator, minimum_pixels, fail_on_error=True):
        """Asserts a scrollable element's horizontal scroll offset is at least the minimum pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``minimum_pixels`` (required): Minimum required horizontal scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll left is at least the minimum.

        Example:
        | ${result}= | Generic Assert Element Scroll Left At Least | ${LOCATOR} | 20 |
        """
        actual = int(self.generic_capture_element_scroll_left(element_locator) or 0)
        ok = actual >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll left was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Left At Most")
    def generic_assert_element_scroll_left_at_most(self, element_locator, maximum_pixels, fail_on_error=True):
        """Asserts a scrollable element's horizontal scroll offset is at most the maximum pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``maximum_pixels`` (required): Maximum allowed horizontal scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll left is at most the maximum.

        Example:
        | ${result}= | Generic Assert Element Scroll Left At Most | ${LOCATOR} | 100 |
        """
        actual = int(self.generic_capture_element_scroll_left(element_locator) or 0)
        ok = actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll left was {actual}px, expected at most {maximum_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Top Not Equals")
    def generic_assert_element_scroll_top_not_equals(self, element_locator, unexpected_pixels, fail_on_error=True):
        """Asserts a scrollable element's vertical scroll offset differs from the unexpected pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``unexpected_pixels`` (required): Vertical scroll offset in pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll top differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Element Scroll Top Not Equals | ${LOCATOR} | 0 |
        """
        actual = int(self.generic_capture_element_scroll_top(element_locator) or 0)
        ok = actual != int(unexpected_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll top was {actual}px, expected something other than {unexpected_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Left Not Equals")
    def generic_assert_element_scroll_left_not_equals(self, element_locator, unexpected_pixels, fail_on_error=True):
        """Asserts a scrollable element's horizontal scroll offset differs from the unexpected pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``unexpected_pixels`` (required): Horizontal scroll offset in pixels that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll left differs from the unexpected value.

        Example:
        | ${result}= | Generic Assert Element Scroll Left Not Equals | ${LOCATOR} | 0 |
        """
        actual = int(self.generic_capture_element_scroll_left(element_locator) or 0)
        ok = actual != int(unexpected_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll left was {actual}px, expected something other than {unexpected_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Top Equals")
    def generic_assert_element_scroll_top_equals(self, element_locator, expected_pixels, fail_on_error=True):
        """Asserts a scrollable element's vertical scroll offset equals the expected pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``expected_pixels`` (required): Expected vertical scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll top matches the expected pixels.

        Example:
        | ${result}= | Generic Assert Element Scroll Top Equals | ${LOCATOR} | 120 |
        """
        actual = int(self.generic_capture_element_scroll_top(element_locator) or 0)
        ok = actual == int(expected_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll top was {actual}px, expected {expected_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Left Equals")
    def generic_assert_element_scroll_left_equals(self, element_locator, expected_pixels, fail_on_error=True):
        """Asserts a scrollable element's horizontal scroll offset equals the expected pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``expected_pixels`` (required): Expected horizontal scroll offset in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll left matches the expected pixels.

        Example:
        | ${result}= | Generic Assert Element Scroll Left Equals | ${LOCATOR} | 80 |
        """
        actual = int(self.generic_capture_element_scroll_left(element_locator) or 0)
        ok = actual == int(expected_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll left was {actual}px, expected {expected_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Height At Least")
    def generic_assert_element_scroll_height_at_least(self, element_locator, minimum_pixels, fail_on_error=True):
        """Asserts a scrollable element's scroll height is at least the minimum pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``minimum_pixels`` (required): Minimum required scroll height in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll height is at least the minimum.

        Example:
        | ${result}= | Generic Assert Element Scroll Height At Least | ${LOCATOR} | 500 |
        """
        actual = int(self.generic_capture_element_scroll_height(element_locator) or 0)
        ok = actual >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll height was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Height At Most")
    def generic_assert_element_scroll_height_at_most(self, element_locator, maximum_pixels, fail_on_error=True):
        """Asserts a scrollable element's scroll height is at most the maximum pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``maximum_pixels`` (required): Maximum allowed scroll height in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll height is at most the maximum.

        Example:
        | ${result}= | Generic Assert Element Scroll Height At Most | ${LOCATOR} | 2000 |
        """
        actual = int(self.generic_capture_element_scroll_height(element_locator) or 0)
        ok = actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll height was {actual}px, expected at most {maximum_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Width At Least")
    def generic_assert_element_scroll_width_at_least(self, element_locator, minimum_pixels, fail_on_error=True):
        """Asserts a scrollable element's scroll width is at least the minimum pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``minimum_pixels`` (required): Minimum required scroll width in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll width is at least the minimum.

        Example:
        | ${result}= | Generic Assert Element Scroll Width At Least | ${LOCATOR} | 500 |
        """
        actual = int(self.generic_capture_element_scroll_width(element_locator) or 0)
        ok = actual >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll width was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Width At Most")
    def generic_assert_element_scroll_width_at_most(self, element_locator, maximum_pixels, fail_on_error=True):
        """Asserts a scrollable element's scroll width is at most the maximum pixels.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``maximum_pixels`` (required): Maximum allowed scroll width in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll width is at most the maximum.

        Example:
        | ${result}= | Generic Assert Element Scroll Width At Most | ${LOCATOR} | 2000 |
        """
        actual = int(self.generic_capture_element_scroll_width(element_locator) or 0)
        ok = actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll width was {actual}px, expected at most {maximum_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Width Greater Than")
    def generic_assert_element_scroll_width_greater_than(self, element_locator, threshold_pixels, fail_on_error=True):
        """Asserts a scrollable element's scroll width is strictly greater than the threshold.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``threshold_pixels`` (required): Scroll width threshold in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll width is greater than the threshold.

        Example:
        | ${result}= | Generic Assert Element Scroll Width Greater Than | ${LOCATOR} | 500 |
        """
        actual = int(self.generic_capture_element_scroll_width(element_locator) or 0)
        ok = actual > int(threshold_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll width was {actual}px, expected greater than {threshold_pixels}px")
        return ok

    @keyword("Generic Assert Element Scroll Width Less Than")
    def generic_assert_element_scroll_width_less_than(self, element_locator, threshold_pixels, fail_on_error=True):
        """Asserts a scrollable element's scroll width is strictly less than the threshold.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the scrollable element.
        - ``threshold_pixels`` (required): Scroll width threshold in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the element scroll width is less than the threshold.

        Example:
        | ${result}= | Generic Assert Element Scroll Width Less Than | ${LOCATOR} | 2000 |
        """
        actual = int(self.generic_capture_element_scroll_width(element_locator) or 0)
        ok = actual < int(threshold_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{element_locator}' scroll width was {actual}px, expected less than {threshold_pixels}px")
        return ok

    def _capture_page_scroll_width(self):
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const doc = document.documentElement; const body = document.body; return Math.max(doc ? (doc.scrollWidth || 0) : 0, body ? (body.scrollWidth || 0) : 0, window.innerWidth || 0); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Assert Page Scroll Width At Least")
    def generic_assert_page_scroll_width_at_least(self, minimum_pixels, fail_on_error=True):
        """Asserts the page scroll width is at least the minimum pixels.

        Arguments:
        - ``minimum_pixels`` (required): Minimum required page scroll width in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page scroll width is at least the minimum.

        Example:
        | ${result}= | Generic Assert Page Scroll Width At Least | 1000 |
        """
        actual = self._capture_page_scroll_width()
        ok = actual >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page scroll width was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Page Scroll Width At Most")
    def generic_assert_page_scroll_width_at_most(self, maximum_pixels, fail_on_error=True):
        """Asserts the page scroll width is at most the maximum pixels.

        Arguments:
        - ``maximum_pixels`` (required): Maximum allowed page scroll width in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page scroll width is at most the maximum.

        Example:
        | ${result}= | Generic Assert Page Scroll Width At Most | 2000 |
        """
        actual = self._capture_page_scroll_width()
        ok = actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page scroll width was {actual}px, expected at most {maximum_pixels}px")
        return ok

    def _page_has_horizontal_scrollbar(self):
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const doc = document.documentElement; const body = document.body; "
            "const scrollWidth = Math.max(doc ? (doc.scrollWidth || 0) : 0, body ? (body.scrollWidth || 0) : 0); "
            "return scrollWidth > ((window.innerWidth || 0) + 1); }",
            all_elements=False,
        )
        return bool(result)

    @keyword("Generic Assert Page Has Horizontal Scrollbar")
    def generic_assert_page_has_horizontal_scrollbar(self, fail_on_error=True):
        """Asserts the page document is wider than the viewport and has horizontal overflow.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page has horizontal overflow.

        Example:
        | ${result}= | Generic Assert Page Has Horizontal Scrollbar |
        """
        ok = self._page_has_horizontal_scrollbar()
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no horizontal scrollbar/overflow")
        return ok

    @keyword("Generic Assert Page Has No Horizontal Scrollbar")
    def generic_assert_page_has_no_horizontal_scrollbar(self, fail_on_error=True):
        """Asserts the page document is not wider than the viewport and has no horizontal overflow.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page has no horizontal overflow.

        Example:
        | ${result}= | Generic Assert Page Has No Horizontal Scrollbar |
        """
        ok = not self._page_has_horizontal_scrollbar()
        if not ok and self._bool(fail_on_error):
            self._fail("Page has an unexpected horizontal scrollbar/overflow")
        return ok

    def _page_has_vertical_scrollbar(self):
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const doc = document.documentElement; const body = document.body; "
            "const scrollHeight = Math.max(doc ? (doc.scrollHeight || 0) : 0, body ? (body.scrollHeight || 0) : 0); "
            "return scrollHeight > ((window.innerHeight || 0) + 1); }",
            all_elements=False,
        )
        return bool(result)

    @keyword("Generic Assert Page Has Vertical Scrollbar")
    def generic_assert_page_has_vertical_scrollbar(self, fail_on_error=True):
        """Asserts the page document is taller than the viewport and has vertical overflow.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page has vertical overflow.

        Example:
        | ${result}= | Generic Assert Page Has Vertical Scrollbar |
        """
        ok = self._page_has_vertical_scrollbar()
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no vertical scrollbar/overflow")
        return ok

    @keyword("Generic Assert Page Has No Vertical Scrollbar")
    def generic_assert_page_has_no_vertical_scrollbar(self, fail_on_error=True):
        """Asserts the page document is not taller than the viewport and has no vertical overflow.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page has no vertical overflow.

        Example:
        | ${result}= | Generic Assert Page Has No Vertical Scrollbar |
        """
        ok = not self._page_has_vertical_scrollbar()
        if not ok and self._bool(fail_on_error):
            self._fail("Page has an unexpected vertical scrollbar/overflow")
        return ok

    def _capture_page_scroll_height(self):
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const doc = document.documentElement; const body = document.body; return Math.max(doc ? (doc.scrollHeight || 0) : 0, body ? (body.scrollHeight || 0) : 0, window.innerHeight || 0); }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Assert Page Scroll Height At Least")
    def generic_assert_page_scroll_height_at_least(self, minimum_pixels, fail_on_error=True):
        """Asserts the page scroll height is at least the minimum pixels.

        Arguments:
        - ``minimum_pixels`` (required): Minimum required page scroll height in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page scroll height is at least the minimum.

        Example:
        | ${result}= | Generic Assert Page Scroll Height At Least | 800 |
        """
        actual = self._capture_page_scroll_height()
        ok = actual >= int(minimum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page scroll height was {actual}px, expected at least {minimum_pixels}px")
        return ok

    @keyword("Generic Assert Page Scroll Height At Most")
    def generic_assert_page_scroll_height_at_most(self, maximum_pixels, fail_on_error=True):
        """Asserts the page scroll height is at most the maximum pixels.

        Arguments:
        - ``maximum_pixels`` (required): Maximum allowed page scroll height in pixels.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the page scroll height is at most the maximum.

        Example:
        | ${result}= | Generic Assert Page Scroll Height At Most | 3000 |
        """
        actual = self._capture_page_scroll_height()
        ok = actual <= int(maximum_pixels)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page scroll height was {actual}px, expected at most {maximum_pixels}px")
        return ok

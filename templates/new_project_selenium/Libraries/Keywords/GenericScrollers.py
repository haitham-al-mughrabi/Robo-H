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

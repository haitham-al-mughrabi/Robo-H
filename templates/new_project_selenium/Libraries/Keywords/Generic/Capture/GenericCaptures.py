from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericCaptures(GenericSupport):
    """Generic element text/attribute capture keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    @keyword("Generic Capture Element Text")
    def generic_capture_element_text(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        strip_text=False,
        take_screen_shot=False,
    ):
        """Captures element text.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``strip_text`` (default ``False``): Optional strip text override; generated when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        String text captured from the element.

        Example:
        | ${result}= | Generic Capture Element Text | //div |
        """
        return self._capture_text_impl(
            element_locator,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            strip_text=strip_text,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Capture Element Attribute")
    def generic_capture_element_attribute(
        self,
        element_locator,
        attribute_name,
        scroll_to_element=True,
        wait_for_element_state=True,
        strip_value=False,
        take_screen_shot=False,
    ):
        """Captures element attribute.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``strip_value`` (default ``False``): Optional strip value override; generated when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Element Attribute | //div | data-testid |
        """
        return self._capture_attribute_impl(
            element_locator,
            attribute_name,
            scroll_to_element=scroll_to_element,
            wait_for_element_state=wait_for_element_state,
            strip_value=strip_value,
            take_screen_shot=take_screen_shot,
        )

    @keyword("Generic Capture Input Value")
    def generic_capture_input_value(
        self,
        element_locator,
        scroll_to_element=True,
        wait_for_element_state=True,
        strip_value=False,
        take_screen_shot=False,
    ):
        """Captures input value.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``True``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``strip_value`` (default ``False``): Optional strip value override; generated when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Input Value | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        value = self._field_value_js(locator)
        if self._bool(strip_value):
            value = self._strip_value(value)
        return value

    @keyword("Generic Capture Element Texts")
    def generic_capture_element_texts(
        self,
        element_locator,
        scroll_to_element=False,
        wait_for_element_state=True,
        strip_text=True,
        take_screen_shot=False,
    ):
        """Captures element texts.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``False``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.
        - ``take_screen_shot`` (default ``False``): Optional take screen shot value; the default or a generated value is used when omitted.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Element Texts | //div |
        """
        locator = self._strip_locator(element_locator)
        if self._bool(wait_for_element_state):
            self._wait(
                locator,
                "attached",
                None,
                self._message(
                    "DEFAULT_ELEMENT_DOES_NOT_EXISTS_VALIDATION_MESSAGE",
                    "Element did not reach the expected state",
                ),
            )
        self._scroll_if_needed(locator, scroll_to_element)
        self._screenshot_if_needed(take_screen_shot, locator)
        texts = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!Array.isArray(elements)) { elements = [elements]; } "
            "return elements.filter(Boolean).map((el) => (el.innerText || el.textContent || ''))"
            ".map((text) => arg ? text.trim() : text); }",
            arg=self._bool(strip_text),
            all_elements=True,
        )
        return list(texts or [])

    @keyword("Generic Capture Element Count")
    def generic_capture_element_count(self, element_locator):
        """Captures element count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Capture Element Count | //div |
        """
        return int(self.web.get_element_count(self._strip_locator(element_locator)))

    @keyword("Generic Capture Checkbox State")
    def generic_capture_checkbox_state(
        self,
        element_locator,
        scroll_to_element=False,
        wait_for_element_state=True,
    ):
        """Captures checkbox state.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``False``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Checkbox State | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        return self._checked_js(locator)

    @keyword("Generic Capture Element Visibility")
    def generic_capture_element_visibility(self, element_locator):
        """Captures element visibility.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Element Visibility | //div |
        """
        return self._element_visible_js(element_locator)

    @keyword("Generic Capture Computed CSS Property")
    def generic_capture_computed_css_property(
        self,
        element_locator,
        css_property,
        scroll_to_element=False,
        wait_for_element_state=True,
    ):
        """Captures computed CSS property.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``css_property`` (required): CSS property name to read or assert.
        - ``scroll_to_element`` (default ``False``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Computed CSS Property | //div | color |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        value = self._computed_style_js(locator, css_property)
        return "" if value is None else str(value).strip()

    @keyword("Generic Capture Page Title")
    def generic_capture_page_title(self):
        """Captures page title.

        Arguments:
        No arguments.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Page Title |
        """
        return self.web.get_title()

    @keyword("Generic Capture Page URL")
    def generic_capture_page_url(self):
        """Captures page URL.

        Arguments:
        No arguments.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Page URL |
        """
        return self.web.get_location()

    @keyword("Generic Capture Element Bounding Box")
    def generic_capture_element_bounding_box(
        self,
        element_locator,
        scroll_to_element=False,
        wait_for_element_state=True,
    ):
        """Captures element bounding box.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``False``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Element Bounding Box | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } "
            "const r = elements.getBoundingClientRect(); "
            "return {x: r.x, y: r.y, width: r.width, height: r.height, "
            "top: r.top, right: r.right, bottom: r.bottom, left: r.left}; }",
            all_elements=False,
        )
        return dict(result) if result is not None else None

    @keyword("Generic Capture Element HTML")
    def generic_capture_element_html(
        self,
        element_locator,
        inner_only=False,
        scroll_to_element=False,
        wait_for_element_state=True,
    ):
        """Captures element HTML.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``inner_only`` (default ``False``): Optional inner only value; the default or a generated value is used when omitted.
        - ``scroll_to_element`` (default ``False``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Element HTML | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        return self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } "
            "return arg ? String(elements.innerHTML || '') : String(elements.outerHTML || ''); }",
            arg=self._bool(inner_only),
            all_elements=False,
        )

    @keyword("Generic Capture Attribute Map")
    def generic_capture_attribute_map(
        self,
        element_locator,
        scroll_to_element=False,
        wait_for_element_state=True,
    ):
        """Captures attribute map.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``scroll_to_element`` (default ``False``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Attribute Map | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } "
            "const result = {}; Array.from(elements.attributes || []).forEach((a) => { result[a.name] = a.value; }); "
            "return result; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Page Scroll Position")
    def generic_capture_page_scroll_position(self):
        """Captures page scroll position.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Page Scroll Position |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const doc = document.scrollingElement || document.documentElement; "
            "return {scroll_x: window.scrollX, scroll_y: window.scrollY, "
            "scroll_height: doc.scrollHeight, viewport_height: window.innerHeight}; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Element Scroll Position")
    def generic_capture_element_scroll_position(self, element_locator):
        """Captures element scroll position.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Element Scroll Position | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } "
            "return {scroll_top: elements.scrollTop, scroll_left: elements.scrollLeft, "
            "scroll_height: elements.scrollHeight, scroll_width: elements.scrollWidth, "
            "client_height: elements.clientHeight, client_width: elements.clientWidth}; }",
            all_elements=False,
        )
        return dict(result) if result is not None else None

    @keyword("Generic Capture Page Source")
    def generic_capture_page_source(self):
        """Captures page source.

        Arguments:
        No arguments.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Page Source |
        """
        return self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.documentElement ? document.documentElement.outerHTML : ''; }",
            all_elements=False,
        )

    @keyword("Generic Capture Body Text")
    def generic_capture_body_text(self, strip_text=True):
        """Captures body text.

        Arguments:
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Body Text |
        """
        text = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.body ? String(document.body.innerText || document.body.textContent || '') : ''; }",
            all_elements=False,
        )
        if self._bool(strip_text):
            return " ".join(str(text or "").split())
        return text

    @keyword("Generic Capture Active Element")
    def generic_capture_active_element(self):
        """Captures active element.

        Arguments:
        No arguments.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Active Element |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const el = document.activeElement; if (!el) { return null; } "
            "return {tag: String(el.tagName || '').toLowerCase(), id: el.id || '', name: el.getAttribute ? (el.getAttribute('name') || '') : '', "
            "type: el.getAttribute ? (el.getAttribute('type') || '') : '', value: el.value !== undefined ? el.value : '', "
            "text: String(el.innerText || el.textContent || '').trim().slice(0, 200), class_name: el.className || ''}; }",
            all_elements=False,
        )
        return dict(result) if result is not None else None

    @keyword("Generic Capture Element Tag Name")
    def generic_capture_element_tag_name(self, element_locator, wait_for_element_state=True):
        """Captures element tag name.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Element Tag Name | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        value = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ return elements ? String(elements.tagName || '').toLowerCase() : ''; }",
            all_elements=False,
        )
        return str(value or "").lower()

    @keyword("Generic Capture Element Class List")
    def generic_capture_element_class_list(self, element_locator, wait_for_element_state=True):
        """Captures element class list.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Element Class List | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return []; } "
            "return Array.from(elements.classList || []); }",
            all_elements=False,
        )
        return list(result or [])

    @keyword("Generic Capture Element Computed Styles")
    def generic_capture_element_computed_styles(
        self,
        element_locator,
        css_properties,
        scroll_to_element=False,
        wait_for_element_state=True,
    ):
        """Captures element computed styles.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``css_properties`` (required): List of CSS property names to capture.
        - ``scroll_to_element`` (default ``False``): When ``True``, scroll the element into view before acting.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Element Computed Styles | //div | color,display |
        """
        if isinstance(css_properties, str):
            properties = [item.strip() for item in css_properties.split(",") if item.strip()]
        else:
            properties = [str(item) for item in css_properties]
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        self._scroll_if_needed(locator, scroll_to_element)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } "
            "const styles = window.getComputedStyle(elements); const out = {}; "
            "arg.forEach((prop) => { out[prop] = styles.getPropertyValue(prop); }); return out; }",
            arg=[properties],
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Element Text Content")
    def generic_capture_element_text_content(
        self,
        element_locator,
        strip_text=True,
        wait_for_element_state=True,
    ):
        """Captures element text content.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.
        - ``wait_for_element_state`` (default ``True``): Optional wait for element state value; the default or a generated value is used when omitted.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Element Text Content | //div |
        """
        locator = self._strip_locator(element_locator)
        self._wait_ready(locator, wait_for_element_state)
        value = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } "
            "return String(elements.textContent || ''); }",
            all_elements=False,
        )
        return " ".join(str(value or "").split()) if self._bool(strip_text) else str(value or "")

    @keyword("Generic Capture Cookies")
    def generic_capture_cookies(self):
        """Captures cookies.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Cookies |
        """
        return self.web.get_cookies()

    @keyword("Generic Capture Cookie")
    def generic_capture_cookie(self, cookie_name):
        """Captures cookie.

        Arguments:
        - ``cookie_name`` (required): Name of the cookie.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Cookie | session_id |
        """
        cookie = self.web.get_cookie(cookie_name)
        if cookie is None:
            return None
        return cookie.get("value") if hasattr(cookie, "get") else cookie

    @keyword("Generic Capture Local Storage Item")
    def generic_capture_local_storage_item(self, key):
        """Captures local storage item.

        Arguments:
        - ``key`` (required): Storage key name.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Local Storage Item | session_key |
        """
        return self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.localStorage.getItem(arg[0]); }",
            arg=[key],
            all_elements=False,
        )

    @keyword("Generic Capture Session Storage Item")
    def generic_capture_session_storage_item(self, key):
        """Captures session storage item.

        Arguments:
        - ``key`` (required): Storage key name.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Session Storage Item | session_key |
        """
        return self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return window.sessionStorage.getItem(arg[0]); }",
            arg=[key],
            all_elements=False,
        )

    @keyword("Generic Capture All Local Storage")
    def generic_capture_all_local_storage(self):
        """Captures all local storage.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture All Local Storage |
        """
        import json

        raw = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return JSON.stringify(Object.assign({}, window.localStorage)); }",
            all_elements=False,
        )
        try:
            return json.loads(raw) if raw else {}
        except Exception:
            return {}

    @keyword("Generic Capture All Session Storage")
    def generic_capture_all_session_storage(self):
        """Captures all session storage.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture All Session Storage |
        """
        import json

        raw = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return JSON.stringify(Object.assign({}, window.sessionStorage)); }",
            all_elements=False,
        )
        try:
            return json.loads(raw) if raw else {}
        except Exception:
            return {}

    @keyword("Generic Capture Visible Element Count")
    def generic_capture_visible_element_count(self, element_locator):
        """Captures visible element count.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Capture Visible Element Count | //div |
        """
        count = self.web.evaluate_javascript(
            self._strip_locator(element_locator),
            "(elements,arg)=>{ if (!Array.isArray(elements)) { elements = [elements]; } "
            "return elements.filter((el) => { if (!el) { return false; } "
            "const s = window.getComputedStyle(el); const r = el.getBoundingClientRect(); "
            "return s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0; }).length; }",
            all_elements=True,
        )
        return int(count or 0)

    @keyword("Generic Capture Form Values")
    def generic_capture_form_values(self, form_locator=None):
        """Returns a dictionary of form field names/ids/placeholders to current values.

        Arguments:
        - ``form_locator`` (default ``None``): Optional form locator; defaults to the first form or page-level lookup.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Form Values |
        """
        locator = self._strip_locator(form_locator) if form_locator else "html"
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const root = elements && elements.querySelectorAll ? elements : document; "
            "if (root.tagName === 'FORM') { "
            "  const fields = root.querySelectorAll('input, textarea, select'); "
            "  const out = {}; fields.forEach((el) => { const key = el.name || el.id || el.getAttribute('placeholder') || el.getAttribute('data-testid'); "
            "  if (!key) { return; } if (el.type === 'checkbox' || el.type === 'radio') { out[key] = Boolean(el.checked); } "
            "  else if (el.tagName === 'SELECT' && el.multiple) { out[key] = Array.from(el.selectedOptions || []).map((o) => o.value); } "
            "  else { out[key] = el.value; } }); return out; } "
            "return {}; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Viewport Size")
    def generic_capture_viewport_size(self):
        """Captures viewport size.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Viewport Size |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return {width: window.innerWidth, height: window.innerHeight, "
            "device_pixel_ratio: window.devicePixelRatio}; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Page Dimensions")
    def generic_capture_page_dimensions(self):
        """Captures page dimensions.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Page Dimensions |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const doc = document.scrollingElement || document.documentElement; "
            "return {scroll_width: doc.scrollWidth, scroll_height: doc.scrollHeight, "
            "client_width: doc.clientWidth, client_height: doc.clientHeight}; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Document Ready State")
    def generic_capture_document_ready_state(self):
        """Captures document ready state.

        Arguments:
        No arguments.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Document Ready State |
        """
        return self.web.get_ready_state()

    @keyword("Generic Capture Performance Navigation Timing")
    def generic_capture_performance_navigation_timing(self):
        """Captures performance navigation timing.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Performance Navigation Timing |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const entries = performance.getEntriesByType ? performance.getEntriesByType('navigation') : []; "
            "const e = entries && entries.length ? entries[0] : {}; "
            "return {type: e.type || '', duration_ms: e.duration || 0, "
            "dom_content_loaded_ms: e.domContentLoadedEventEnd || 0, load_event_ms: e.loadEventEnd || 0, "
            "request_start_ms: e.requestStart || 0, response_end_ms: e.responseEnd || 0, "
            "transfer_size_bytes: e.transferSize || 0}; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Broken Image Sources")
    def generic_capture_broken_image_sources(self):
        """Captures broken image sources.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Broken Image Sources |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.images || []).filter((img) => "
            "!img.complete || img.naturalWidth === 0).map((img) => ({src: img.currentSrc || img.src || '', alt: img.alt || ''})); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture Browser Timezone")
    def generic_capture_browser_timezone(self):
        """Captures browser timezone.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Browser Timezone |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const resolved = {}; try { resolved.timezone = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) { resolved.timezone = ''; } "
            "resolved.offset_minutes = new Date().getTimezoneOffset(); "
            "resolved.local_time = new Date().toString(); return resolved; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Page Language")
    def generic_capture_page_language(self):
        """Captures page language.

        Arguments:
        No arguments.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Page Language |
        """
        value = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.documentElement ? String(document.documentElement.lang || '') : ''; }",
            all_elements=False,
        )
        return str(value or "")

    @keyword("Generic Capture Meta Content")
    def generic_capture_meta_content(self, name_or_property):
        """Returns the content of <meta name=...> or <meta property=...>.

        Arguments:
        - ``name_or_property`` (required): Name or property key to look up.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Meta Content | ${NAME_OR_PROPERTY} |
        """
        script = (
            "(elements,arg)=>{ const key = String(arg[0]); "
            "const meta = document.querySelector('meta[name="' + key + '"], meta[property="' + key + '"]'); "
            "return meta ? String(meta.getAttribute('content') || '') : null; }"
        )
        return self.web.evaluate_javascript(
            "html", script, arg=[name_or_property], all_elements=False
        )

    @keyword("Generic Capture Horizontal Overflow")
    def generic_capture_horizontal_overflow(self):
        """Captures horizontal overflow.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Horizontal Overflow |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const doc = document.scrollingElement || document.documentElement; "
            "return {scroll_width: doc.scrollWidth, client_width: doc.clientWidth, "
            "overflow_pixels: Math.max(0, doc.scrollWidth - doc.clientWidth), "
            "has_overflow: doc.scrollWidth > doc.clientWidth + 1}; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Resource Timing Summary")
    def generic_capture_resource_timing_summary(self):
        """Captures resource timing summary.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Resource Timing Summary |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const entries = performance.getEntriesByType ? performance.getEntriesByType('resource') : []; "
            "let transfer = 0; let duration = 0; const types = {}; "
            "entries.forEach((entry) => { transfer += Number(entry.transferSize || 0); duration += Number(entry.duration || 0); "
            "const type = entry.initiatorType || 'other'; types[type] = (types[type] || 0) + 1; }); "
            "return {resource_count: entries.length, total_transfer_bytes: transfer, total_duration_ms: Math.round(duration), types_by_count: types}; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Performance Paint Timing")
    def generic_capture_performance_paint_timing(self):
        """Returns first-contentful-paint / largest-contentful-paint timings when available.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Performance Paint Timing |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const entries = performance.getEntriesByType ? performance.getEntriesByType('paint') : []; "
            "const out = {}; entries.forEach((entry) => { out[entry.name] = Math.round(entry.startTime); }); "
            "const lcp = performance.getEntriesByType ? performance.getEntriesByType('largest-contentful-paint') : []; "
            "if (lcp && lcp.length) { out['largest-contentful-paint'] = Math.round(lcp[lcp.length - 1].startTime); } return out; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Element Aria Attributes")
    def generic_capture_element_aria_attributes(self, element_locator):
        """Returns a dictionary of ARIA attributes present on an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Element Aria Attributes | //div |
        """
        result = self.web.evaluate_javascript(
            self._strip_locator(element_locator),
            "(elements,arg)=>{ if (!elements) { return {}; } const out = {}; "
            "Array.from(elements.attributes || []).forEach((attr) => { if (attr.name.startsWith('aria-') || attr.name === 'role') { out[attr.name] = attr.value; } }); "
            "return out; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Page Meta Tags")
    def generic_capture_page_meta_tags(self):
        """Returns a dictionary of meta name/property to content.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Page Meta Tags |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const out = {}; "
            "Array.from(document.querySelectorAll('meta[name], meta[property]')).forEach((meta) => { "
            "const key = meta.getAttribute('name') || meta.getAttribute('property'); if (key) { out[key] = meta.getAttribute('content') || ''; } }); "
            "return out; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Links")
    def generic_capture_links(self):
        """Returns visible anchor links as {text, href, target} dictionaries.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Links |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('a[href]')).map((link) => ({ "
            "text: String(link.innerText || link.textContent || '').replace(/\\s+/g, ' ').trim(), "
            "href: link.href || link.getAttribute('href') || '', target: link.getAttribute('target') || '' })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture Image Sources")
    def generic_capture_image_sources(self):
        """Returns all page images as {src, alt, width, height} dictionaries.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Image Sources |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.images || []).map((img) => ({ "
            "src: img.currentSrc || img.src || '', alt: img.alt || '', "
            "width: img.naturalWidth || 0, height: img.naturalHeight || 0 })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture CSS Variable")
    def generic_capture_css_variable(self, variable_name, element_locator=None):
        """Returns the computed value of a CSS custom property (e.g. --accent).

        Arguments:
        - ``variable_name`` (required): CSS variable or JavaScript variable name.
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture CSS Variable | --color-primary |
        """
        name = str(variable_name)
        if not name.startswith("--"):
            name = "--" + name
        locator = self._strip_locator(element_locator) if element_locator else "html"
        script = (
            "(elements,arg)=>{ const target = elements || document.documentElement; "
            "return window.getComputedStyle(target).getPropertyValue(arg[0]).trim(); }"
        )
        value = self.web.evaluate_javascript(
            locator, script, arg=[name], all_elements=False
        )
        return str(value or "").strip()

    @keyword("Generic Capture Headings")
    def generic_capture_headings(self):
        """Returns page headings as {level, text} dictionaries.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Headings |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('h1, h2, h3, h4, h5, h6')).map((h) => ({ "
            "level: Number(String(h.tagName || '').slice(1)), "
            "text: String(h.innerText || h.textContent || '').replace(/\\s+/g, ' ').trim() })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture Element Direction")
    def generic_capture_element_direction(self, element_locator=None):
        """Returns computed text direction (ltr/rtl) for an element or the page root.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Element Direction |
        """
        locator = self._strip_locator(element_locator) if element_locator else "html"
        value = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const el = elements || document.documentElement; "
            "return window.getComputedStyle(el).direction || ''; }",
            all_elements=False,
        )
        return str(value or "")

    @keyword("Generic Capture Selection Text")
    def generic_capture_selection_text(self, strip_text=False):
        """Returns the currently selected/highlighted text on the page.

        Arguments:
        - ``strip_text`` (default ``False``): Optional strip text override; generated when omitted.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Selection Text |
        """
        value = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const sel = window.getSelection ? window.getSelection() : null; return sel ? String(sel.toString() || '') : ''; }",
            all_elements=False,
        )
        text = str(value or "")
        return text.strip() if self._bool(strip_text) else text

    @keyword("Generic Capture Page Visibility State")
    def generic_capture_page_visibility_state(self):
        """Captures page visibility state.

        Arguments:
        No arguments.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Page Visibility State |
        """
        value = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.visibilityState || ''; }",
            all_elements=False,
        )
        return str(value or "")


    @keyword("Generic Capture DOM Summary")
    def generic_capture_dom_summary(self):
        """Returns element counts on the page (total, links, buttons, images, forms, iframes, etc.).

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture DOM Summary |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const count = (sel) => document.querySelectorAll(sel).length; "
            "return { total_elements: count('*'), links: count('a'), buttons: count('button, input[type=button], input[type=submit]'), "
            "images: count('img'), inputs: count('input, textarea, select'), forms: count('form'), "
            "iframes: count('iframe'), headings: count('h1, h2, h3, h4, h5, h6'), tables: count('table'), "
            "scripts: count('script'), styles: count('style, link[rel=stylesheet]') }; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Page Text Length")
    def generic_capture_page_text_length(self, strip_text=True):
        """Returns the character length of visible page text.

        Arguments:
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Capture Page Text Length |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const text = document.body ? String(document.body.innerText || document.body.textContent || '') : ''; "
            "return arg[0] ? text.trim().length : text.length; }",
            arg=[self._bool(strip_text)],
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Capture Element Client Dimensions")
    def generic_capture_element_client_dimensions(self, element_locator):
        """Returns client/scroll dimensions and position info for an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Element Client Dimensions | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } const r = elements.getBoundingClientRect(); "
            "return { width: r.width, height: r.height, top: r.top, left: r.left, "
            "client_width: elements.clientWidth, client_height: elements.clientHeight, "
            "scroll_width: elements.scrollWidth, scroll_height: elements.scrollHeight }; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Active Element Info")
    def generic_capture_active_element_info(self):
        """Returns details about the currently focused element.

        Arguments:
        No arguments.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Active Element Info |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const el = document.activeElement; if (!el) { return {}; } "
            "return { tag: String(el.tagName || '').toLowerCase(), id: el.id || '', name: el.getAttribute('name') || '', "
            "type: el.getAttribute('type') || '', value: el.value !== undefined ? String(el.value || '') : '', "
            "class_name: el.className ? String(el.className) : '', "
            "text: String(el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim().slice(0, 200), "
            "aria_label: el.getAttribute('aria-label') || '', placeholder: el.getAttribute('placeholder') || '' }; }",
            all_elements=False,
        )
        return dict(result or {})


    @keyword("Generic Capture Page Fonts")
    def generic_capture_page_fonts(self):
        """Returns the unique font families used on visible page elements.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Page Fonts |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const fonts = new Set(); Array.from(document.querySelectorAll('body *')).forEach((el) => { "
            "const style = window.getComputedStyle(el); if (style.display !== 'none' && style.visibility !== 'hidden') { "
            "const family = String(style.fontFamily || '').trim(); if (family) { fonts.add(family); } } }); return Array.from(fonts).sort(); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Capture All CSS Custom Properties")
    def generic_capture_all_css_custom_properties(self, element_locator=None):
        """Returns all CSS custom properties (--*) computed on an element/root.

        Arguments:
        - ``element_locator`` (default ``None``): XPath or CSS selector for the target element.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture All CSS Custom Properties |
        """
        locator = self._strip_locator(element_locator) if element_locator else "html"
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const el = elements || document.documentElement; const style = window.getComputedStyle(el); "
            "const out = {}; for (let i = 0; i < style.length; i++) { const prop = style[i]; "
            "if (prop && prop.indexOf('--') === 0) { out[prop] = String(style.getPropertyValue(prop) || '').trim(); } } return out; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Element Pseudo Style")
    def generic_capture_element_pseudo_style(self, element_locator, pseudo_element="::before", property_name="content"):
        """Returns a computed CSS property from an element's ::before/::after pseudo-element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``pseudo_element`` (default ``'::before'``): Optional pseudo element value; the default or a generated value is used when omitted.
        - ``property_name`` (default ``'content'``): Computed CSS property name, for example ``display`` or ``color``.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Element Pseudo Style | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements, String(arg[0])); "
            "return String(style.getPropertyValue(String(arg[1])) || '').trim(); }",
            arg=[str(pseudo_element), str(property_name)],
            all_elements=False,
        )
        return str(result or "")


    @keyword("Generic Capture Element Overflow")
    def generic_capture_element_overflow(self, element_locator):
        """Returns overflow state and scroll/client dimensions for an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Element Overflow | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } const sw = elements.scrollWidth; const cw = elements.clientWidth; "
            "const sh = elements.scrollHeight; const ch = elements.clientHeight; "
            "return { horizontal: sw > cw, vertical: sh > ch, scroll_width: sw, client_width: cw, scroll_height: sh, client_height: ch, "
            "overflow_x: sw - cw, overflow_y: sh - ch }; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Media Elements")
    def generic_capture_media_elements(self):
        """Returns metadata and playback state for audio/video elements on the page.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Media Elements |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('audio, video')).map((media, index) => ({ "
            "index: index, tag: String(media.tagName || '').toLowerCase(), src: media.currentSrc || media.getAttribute('src') || '', "
            "paused: Boolean(media.paused), muted: Boolean(media.muted), volume: media.volume, current_time: media.currentTime, "
            "duration: Number.isFinite(media.duration) ? media.duration : null, ready_state: media.readyState, "
            "loop: Boolean(media.loop), autoplay: Boolean(media.autoplay), controls: Boolean(media.controls), "
            "poster: media.getAttribute('poster') || '' })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture Image Details")
    def generic_capture_image_details(self):
        """Returns source, alt, dimensions and load state for all images on the page.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Image Details |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('img')).map((img, index) => ({ "
            "index: index, src: img.currentSrc || img.getAttribute('src') || '', alt: img.getAttribute('alt') || '', "
            "width: img.width, height: img.height, natural_width: img.naturalWidth, natural_height: img.naturalHeight, "
            "loaded: Boolean(img.complete && img.naturalWidth > 0), loading: img.getAttribute('loading') || '', "
            "lazy: String(img.getAttribute('loading') || '').toLowerCase() === 'lazy', srcset: img.getAttribute('srcset') || '' })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Page Text Sample")
    def generic_capture_page_text_sample(self, max_chars=500, strip_text=True):
        """Returns a truncated sample of visible page text.

        Arguments:
        - ``max_chars`` (default ``500``): Maximum allowed value for max chars.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Page Text Sample |
        """
        limit = max(1, int(max_chars))
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ let text = document.body ? String(document.body.innerText || document.body.textContent || '') : ''; "
            "if (arg[1]) { text = text.trim(); } return text.slice(0, Number(arg[0])); }",
            arg=[limit, self._bool(strip_text)],
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Aria State")
    def generic_capture_element_aria_state(self, element_locator):
        """Returns ARIA state attributes for an element (expanded, pressed, checked, selected, etc.).

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Element Aria State | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } const read = (name) => elements.getAttribute(name); "
            "return { role: read('role') || '', expanded: read('aria-expanded'), pressed: read('aria-pressed'), "
            "checked: read('aria-checked'), selected: read('aria-selected'), disabled: read('aria-disabled'), "
            "hidden: read('aria-hidden'), busy: read('aria-busy'), current: read('aria-current'), "
            "required: read('aria-required'), invalid: read('aria-invalid'), label: read('aria-label') || '' }; }",
            all_elements=False,
        )
        return dict(result or {})


    @keyword("Generic Capture Heading Hierarchy")
    def generic_capture_heading_hierarchy(self):
        """Returns headings in DOM order with level, tag and text.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Heading Hierarchy |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('h1, h2, h3, h4, h5, h6')).map((heading, index) => ({ "
            "index: index, level: Number(String(heading.tagName || '').slice(1)), tag: String(heading.tagName || '').toLowerCase(), "
            "text: String(heading.innerText || heading.textContent || '').replace(/\\s+/g, ' ').trim(), id: heading.id || '', "
            "hidden: Boolean(heading.hidden) || window.getComputedStyle(heading).display === 'none' })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture Landmark Elements")
    def generic_capture_landmark_elements(self):
        """Returns ARIA/HTML landmarks (main, nav, header, footer, aside, regions).

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Landmark Elements |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const selector = 'header, nav, main, footer, aside, section[aria-label], section[aria-labelledby], "
            "[role=banner], [role=navigation], [role=main], [role=contentinfo], [role=complementary], [role=region], [role=search], [role=form]'; "
            "const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll(selector)).map((el, index) => ({ index: index, tag: String(el.tagName || '').toLowerCase(), "
            "role: el.getAttribute('role') || '', aria_label: el.getAttribute('aria-label') || '', id: el.id || '', "
            "text: clean(el.innerText || el.textContent).slice(0, 200) })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Script Sources")
    def generic_capture_script_sources(self):
        """Returns metadata for script tags (src, type, async/defer and inline size).

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Script Sources |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('script')).map((script, index) => ({ "
            "index: index, src: script.getAttribute('src') || '', type: script.getAttribute('type') || '', "
            "async: Boolean(script.async), defer: Boolean(script.defer), inline: !script.getAttribute('src'), "
            "inline_length: script.getAttribute('src') ? 0 : String(script.textContent || '').length })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture Stylesheet Links")
    def generic_capture_stylesheet_links(self):
        """Returns metadata for linked stylesheets (href, media, disabled, title).

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Stylesheet Links |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('link[rel~=stylesheet i]')).map((link, index) => ({ "
            "index: index, href: link.getAttribute('href') || '', media: link.getAttribute('media') || 'all', "
            "disabled: Boolean(link.disabled), title: link.getAttribute('title') || '', id: link.id || '' })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Element Label Text")
    def generic_capture_element_label_text(self, element_locator):
        """Returns the associated label text for a form field or aria-label fallback.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Element Label Text | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const el = elements; if (!el) { return ''; } const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "let label = ''; if (el.labels && el.labels.length) { label = clean(Array.from(el.labels).map((item) => item.innerText || item.textContent || '').join(' ')); } "
            "if (!label && el.getAttribute('aria-labelledby')) { label = clean(String(el.getAttribute('aria-labelledby')).split(/\\s+/).map((id) => { const node = document.getElementById(id); return node ? (node.innerText || node.textContent || '') : ''; }).join(' ')); } "
            "if (!label) { label = clean(el.getAttribute('aria-label')); } "
            "if (!label && el.closest) { const wrap = el.closest('label'); if (wrap) { label = clean(wrap.innerText || wrap.textContent || ''); } } "
            "return label; }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Page Color Scheme")
    def generic_capture_page_color_scheme(self):
        """Returns the active preferred color scheme: 'dark' or 'light'.

        Arguments:
        No arguments.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Page Color Scheme |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ try { return (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light'; } catch (e) { return 'light'; } }",
            all_elements=False,
        )
        return str(result or "light")


    @keyword("Generic Capture Element Visibility Ratio")
    def generic_capture_element_visibility_ratio(self, element_locator):
        """Returns the percentage (0-100) of an element's area visible in the viewport.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Numeric floating-point value.

        Example:
        | ${result}= | Generic Capture Element Visibility Ratio | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return 0; } const r = elements.getBoundingClientRect(); "
            "if (r.width <= 0 || r.height <= 0) { return 0; } const vw = window.innerWidth || document.documentElement.clientWidth || 0; "
            "const vh = window.innerHeight || document.documentElement.clientHeight || 0; "
            "const visibleWidth = Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)); "
            "const visibleHeight = Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0)); "
            "const ratio = (visibleWidth * visibleHeight) * 100.0 / (r.width * r.height); return Math.round(Math.min(100, Math.max(0, ratio)) * 100) / 100; }",
            all_elements=False,
        )
        return float(result or 0.0)

    @keyword("Generic Capture Element Accessibility Name")
    def generic_capture_element_accessibility_name(self, element_locator):
        """Returns the computed accessible name of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Element Accessibility Name | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const el = elements; if (!el) { return ''; } const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "let name = clean(el.getAttribute('aria-label')); "
            "if (!name && el.getAttribute('aria-labelledby')) { name = clean(String(el.getAttribute('aria-labelledby')).split(/\\s+/).map((id) => { const node = document.getElementById(id); return node ? (node.innerText || node.textContent || '') : ''; }).join(' ')); } "
            "if (!name) { name = clean(el.getAttribute('alt')); } "
            "if (!name && el.labels && el.labels.length) { name = clean(Array.from(el.labels).map((label) => label.innerText || label.textContent || '').join(' ')); } "
            "if (!name && ['BUTTON', 'A', 'SUMMARY'].includes(el.tagName)) { name = clean(el.innerText || el.textContent); } "
            "if (!name && el.tagName === 'INPUT' && ['submit', 'button', 'reset'].includes(String(el.type || '').toLowerCase())) { name = clean(el.value); } "
            "if (!name) { name = clean(el.getAttribute('placeholder') || el.getAttribute('title')); } return name; }",
            all_elements=False,
        )
        return str(result or "")


    @keyword("Generic Capture Element Z Index")
    def generic_capture_element_z_index(self, element_locator):
        """Returns the computed z-index of an element (typically 'auto' or a number string).

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Capture Element Z Index | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).zIndex || 'auto'); }",
            all_elements=False,
        )
        return str(result or "auto")

    @keyword("Generic Capture Element Opacity")
    def generic_capture_element_opacity(self, element_locator):
        """Returns the computed opacity of an element as a number between 0 and 1.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Numeric floating-point value.

        Example:
        | ${result}= | Generic Capture Element Opacity | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return 0; } const value = Number(window.getComputedStyle(elements).opacity); return Number.isFinite(value) ? value : 1; }",
            all_elements=False,
        )
        return float(result if result is not None else 0.0)


    @keyword("Generic Capture Element Typography")
    def generic_capture_element_typography(self, element_locator):
        """Returns computed typography styles (font, size, weight, line-height, color) for an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Element Typography | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } const s = window.getComputedStyle(elements); "
            "return { font_family: s.fontFamily || '', font_size: s.fontSize || '', font_weight: s.fontWeight || '', "
            "font_style: s.fontStyle || '', line_height: s.lineHeight || '', letter_spacing: s.letterSpacing || '', "
            "text_transform: s.textTransform || '', text_align: s.textAlign || '', color: s.color || '' }; }",
            all_elements=False,
        )
        return dict(result or {})

    @keyword("Generic Capture Element Background")
    def generic_capture_element_background(self, element_locator):
        """Returns computed background color/image/repeat/size/position for an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Element Background | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } const s = window.getComputedStyle(elements); "
            "return { color: s.backgroundColor || '', image: s.backgroundImage || '', repeat: s.backgroundRepeat || '', "
            "size: s.backgroundSize || '', position: s.backgroundPosition || '', attachment: s.backgroundAttachment || '' }; }",
            all_elements=False,
        )
        return dict(result or {})


    @keyword("Generic Capture Element Cursor")
    def generic_capture_element_cursor(self, element_locator):
        """Returns the computed CSS cursor style for an element (e.g. pointer, default).

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed CSS cursor value, such as ``pointer`` or ``default``.

        Example:
        | ${result}= | Generic Capture Element Cursor | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).cursor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border")
    def generic_capture_element_border(self, element_locator):
        """Returns computed border width, style, color and radius for an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Dictionary with ``width``, ``style``, ``color`` and ``radius`` values from computed styles.

        Example:
        | ${result}= | Generic Capture Element Border | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } const s = window.getComputedStyle(elements); "
            "return { width: s.borderTopWidth || '', style: s.borderTopStyle || '', color: s.borderTopColor || '', "
            "radius: s.borderRadius || '', left_width: s.borderLeftWidth || '', bottom_width: s.borderBottomWidth || '', right_width: s.borderRightWidth || '' }; }",
            all_elements=False,
        )
        return dict(result or {})


    @keyword("Generic Capture Element Box Shadow")
    def generic_capture_element_box_shadow(self, element_locator):
        """Returns the computed box-shadow of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed CSS box-shadow value, or an empty string when none is set.

        Example:
        | ${result}= | Generic Capture Element Box Shadow | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).boxShadow || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Outline")
    def generic_capture_element_outline(self, element_locator):
        """Returns computed outline width, style, color and offset for an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        Dictionary with ``width``, ``style``, ``color`` and ``offset`` values from computed styles.

        Example:
        | ${result}= | Generic Capture Element Outline | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } const s = window.getComputedStyle(elements); "
            "return { width: s.outlineWidth || '', style: s.outlineStyle || '', color: s.outlineColor || '', offset: s.outlineOffset || '' }; }",
            all_elements=False,
        )
        return dict(result or {})



    @keyword("Generic Capture Element Font Family")
    def generic_capture_element_font_family(self, element_locator):
        """Returns the computed CSS font-family of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``font-family`` value.

        Example:
        | ${result}= | Generic Capture Element Font Family | //h1 |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).fontFamily || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Line Height")
    def generic_capture_element_line_height(self, element_locator):
        """Returns the computed CSS line-height of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``line-height`` value (for example ``24px`` or ``normal``).

        Example:
        | ${result}= | Generic Capture Element Line Height | //p |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).lineHeight || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Text Align")
    def generic_capture_element_text_align(self, element_locator):
        """Returns the computed CSS text-align of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``text-align`` value (for example ``left``, ``center`` or ``right``).

        Example:
        | ${result}= | Generic Capture Element Text Align | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).textAlign || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Element Letter Spacing")
    def generic_capture_element_letter_spacing(self, element_locator):
        """Returns the computed CSS letter-spacing of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``letter-spacing`` value (for example ``normal`` or ``0.5px``).

        Example:
        | ${result}= | Generic Capture Element Letter Spacing | //h1 |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).letterSpacing || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Text Transform")
    def generic_capture_element_text_transform(self, element_locator):
        """Returns the computed CSS text-transform of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``text-transform`` value (``none``, ``uppercase``, ``lowercase`` or ``capitalize``).

        Example:
        | ${result}= | Generic Capture Element Text Transform | //button |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).textTransform || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Element Position")
    def generic_capture_element_position(self, element_locator):
        """Returns the computed CSS position value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``position`` value (for example ``static``, ``relative``, ``absolute`` or ``fixed``).

        Example:
        | ${result}= | Generic Capture Element Position | //header |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).position || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Text Overflow")
    def generic_capture_element_text_overflow(self, element_locator):
        """Returns the computed CSS text-overflow value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``text-overflow`` value (for example ``clip`` or ``ellipsis``).

        Example:
        | ${result}= | Generic Capture Element Text Overflow | //h1 |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).textOverflow || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Element Flex Direction")
    def generic_capture_element_flex_direction(self, element_locator):
        """Returns the computed CSS flex-direction of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``flex-direction`` value (for example ``row`` or ``column``).

        Example:
        | ${result}= | Generic Capture Element Flex Direction | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).flexDirection || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Justify Content")
    def generic_capture_element_justify_content(self, element_locator):
        """Returns the computed CSS justify-content of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``justify-content`` value (for example ``center``, ``space-between`` or ``flex-start``).

        Example:
        | ${result}= | Generic Capture Element Justify Content | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).justifyContent || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Element Align Items")
    def generic_capture_element_align_items(self, element_locator):
        """Returns the computed CSS align-items of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``align-items`` value (for example ``center``, ``flex-start`` or ``stretch``).

        Example:
        | ${result}= | Generic Capture Element Align Items | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).alignItems || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Flex Wrap")
    def generic_capture_element_flex_wrap(self, element_locator):
        """Returns the computed CSS flex-wrap of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``flex-wrap`` value (``nowrap``, ``wrap`` or ``wrap-reverse``).

        Example:
        | ${result}= | Generic Capture Element Flex Wrap | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).flexWrap || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Element Row Gap")
    def generic_capture_element_row_gap(self, element_locator):
        """Returns the computed CSS row-gap of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``row-gap`` value (for example ``normal`` or ``12px``).

        Example:
        | ${result}= | Generic Capture Element Row Gap | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const s = window.getComputedStyle(elements); return String(s.rowGap || s.gap || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Column Gap")
    def generic_capture_element_column_gap(self, element_locator):
        """Returns the computed CSS column-gap of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``column-gap`` value (for example ``normal`` or ``12px``).

        Example:
        | ${result}= | Generic Capture Element Column Gap | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const s = window.getComputedStyle(elements); return String(s.columnGap || s.gap || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Element Border Radius")
    def generic_capture_element_border_radius(self, element_locator):
        """Returns the computed CSS border-radius of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-radius value (for example ``8px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Border Radius | //button |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).borderRadius || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Transform")
    def generic_capture_element_transform(self, element_locator):
        """Returns the computed CSS transform of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed transform value (for example ``none`` or ``matrix(...)``).

        Example:
        | ${result}= | Generic Capture Element Transform | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).transform || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Element Padding")
    def generic_capture_element_padding(self, element_locator):
        """Returns the computed CSS padding shorthand of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``padding`` value (for example ``8px`` or ``8px 16px``).

        Example:
        | ${result}= | Generic Capture Element Padding | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).padding || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Margin")
    def generic_capture_element_margin(self, element_locator):
        """Returns the computed CSS margin shorthand of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``margin`` value (for example ``0px`` or ``8px 16px``).

        Example:
        | ${result}= | Generic Capture Element Margin | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).margin || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Element Border Width")
    def generic_capture_element_border_width(self, element_locator):
        """Returns the computed CSS border-width shorthand of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``border-width`` value (for example ``1px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Border Width | //button |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).borderWidth || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Font Weight")
    def generic_capture_element_font_weight(self, element_locator):
        """Returns the computed CSS font-weight of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``font-weight`` value (for example ``400``, ``700`` or ``bold``).

        Example:
        | ${result}= | Generic Capture Element Font Weight | //h1 |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).fontWeight || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Element Padding Left")
    def generic_capture_element_padding_left(self, element_locator):
        """Returns the computed CSS padding-left of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``padding-left`` value (for example ``16px``).

        Example:
        | ${result}= | Generic Capture Element Padding Left | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).paddingLeft || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Padding Top")
    def generic_capture_element_padding_top(self, element_locator):
        """Returns the computed CSS padding-top of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``padding-top`` value (for example ``8px``).

        Example:
        | ${result}= | Generic Capture Element Padding Top | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).paddingTop || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Element Padding Right")
    def generic_capture_element_padding_right(self, element_locator):
        """Returns the computed CSS padding-right of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``padding-right`` value (for example ``16px``).

        Example:
        | ${result}= | Generic Capture Element Padding Right | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).paddingRight || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Padding Bottom")
    def generic_capture_element_padding_bottom(self, element_locator):
        """Returns the computed CSS padding-bottom of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``padding-bottom`` value (for example ``8px``).

        Example:
        | ${result}= | Generic Capture Element Padding Bottom | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).paddingBottom || ''); }",
            all_elements=False,
        )
        return str(result or "")



    @keyword("Generic Capture Element Margin Left")
    def generic_capture_element_margin_left(self, element_locator):
        """Returns the computed CSS margin-left of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``margin-left`` value (for example ``8px``).

        Example:
        | ${result}= | Generic Capture Element Margin Left | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).marginLeft || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Margin Top")
    def generic_capture_element_margin_top(self, element_locator):
        """Returns the computed CSS margin-top of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``margin-top`` value (for example ``8px``).

        Example:
        | ${result}= | Generic Capture Element Margin Top | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).marginTop || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Margin Bottom")
    def generic_capture_element_margin_bottom(self, element_locator):
        """Returns the computed CSS margin-bottom of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``margin-bottom`` value (for example ``8px``).

        Example:
        | ${result}= | Generic Capture Element Margin Bottom | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).marginBottom || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Margin Right")
    def generic_capture_element_margin_right(self, element_locator):
        """Returns the computed CSS margin-right of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``margin-right`` value (for example ``8px``).

        Example:
        | ${result}= | Generic Capture Element Margin Right | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).marginRight || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Min Height")
    def generic_capture_element_min_height(self, element_locator):
        """Returns the computed CSS min-height of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``min-height`` value (for example ``120px`` or ``none``).

        Example:
        | ${result}= | Generic Capture Element Min Height | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).minHeight || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Max Width")
    def generic_capture_element_max_width(self, element_locator):
        """Returns the computed CSS max-width of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``max-width`` value (for example ``600px`` or ``none``).

        Example:
        | ${result}= | Generic Capture Element Max Width | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).maxWidth || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Padding Inline Start")
    def generic_capture_element_padding_inline_start(self, element_locator):
        """Returns the computed CSS padding-inline-start value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``padding-inline-start`` value (for example ``16px``).

        Example:
        | ${result}= | Generic Capture Element Padding Inline Start | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.paddingInlineStart || style.paddingLeft || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Margin Inline End")
    def generic_capture_element_margin_inline_end(self, element_locator):
        """Returns the computed CSS margin-inline-end value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``margin-inline-end`` value (for example ``8px``).

        Example:
        | ${result}= | Generic Capture Element Margin Inline End | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.marginInlineEnd || style.marginRight || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Padding Inline End")
    def generic_capture_element_padding_inline_end(self, element_locator):
        """Returns the computed CSS padding-inline-end value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``padding-inline-end`` value (for example ``16px``).

        Example:
        | ${result}= | Generic Capture Element Padding Inline End | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.paddingInlineEnd || style.paddingRight || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Margin Inline Start")
    def generic_capture_element_margin_inline_start(self, element_locator):
        """Returns the computed CSS margin-inline-start value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``margin-inline-start`` value (for example ``8px``).

        Example:
        | ${result}= | Generic Capture Element Margin Inline Start | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.marginInlineStart || style.marginLeft || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Top Width")
    def generic_capture_element_border_top_width(self, element_locator):
        """Returns the computed CSS border-top-width of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-top-width value (for example ``1px``).

        Example:
        | ${result}= | Generic Capture Element Border Top Width | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderTopWidth || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Left Width")
    def generic_capture_element_border_left_width(self, element_locator):
        """Returns the computed CSS border-left-width of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-left-width value (for example ``2px``).

        Example:
        | ${result}= | Generic Capture Element Border Left Width | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderLeftWidth || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Bottom Width")
    def generic_capture_element_border_bottom_width(self, element_locator):
        """Returns the computed CSS border-bottom-width of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-bottom-width value (for example ``1px``).

        Example:
        | ${result}= | Generic Capture Element Border Bottom Width | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBottomWidth || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Right Width")
    def generic_capture_element_border_right_width(self, element_locator):
        """Returns the computed CSS border-right-width of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-right-width value (for example ``2px``).

        Example:
        | ${result}= | Generic Capture Element Border Right Width | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderRightWidth || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Top Color")
    def generic_capture_element_border_top_color(self, element_locator):
        """Returns the computed CSS border-top-color of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-top-color value (for example ``rgb(0, 0, 0)``).

        Example:
        | ${result}= | Generic Capture Element Border Top Color | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderTopColor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Background Color")
    def generic_capture_element_background_color(self, element_locator):
        """Returns the computed CSS background-color of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed background-color value (for example ``rgb(255, 255, 255)``).

        Example:
        | ${result}= | Generic Capture Element Background Color | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.backgroundColor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Bottom Color")
    def generic_capture_element_border_bottom_color(self, element_locator):
        """Returns the computed CSS border-bottom-color of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-bottom-color value.

        Example:
        | ${result}= | Generic Capture Element Border Bottom Color | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBottomColor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Left Color")
    def generic_capture_element_border_left_color(self, element_locator):
        """Returns the computed CSS border-left-color of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-left-color value.

        Example:
        | ${result}= | Generic Capture Element Border Left Color | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderLeftColor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Right Color")
    def generic_capture_element_border_right_color(self, element_locator):
        """Returns the computed CSS border-right-color of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-right-color value.

        Example:
        | ${result}= | Generic Capture Element Border Right Color | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderRightColor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Outline Color")
    def generic_capture_element_outline_color(self, element_locator):
        """Returns the computed CSS outline-color of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed outline-color value.

        Example:
        | ${result}= | Generic Capture Element Outline Color | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.outlineColor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Outline Style")
    def generic_capture_element_outline_style(self, element_locator):
        """Returns the computed CSS outline-style of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed outline-style value (for example ``solid`` or ``none``).

        Example:
        | ${result}= | Generic Capture Element Outline Style | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.outlineStyle || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Outline Width")
    def generic_capture_element_outline_width(self, element_locator):
        """Returns the computed CSS outline-width of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed outline-width value (for example ``2px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Outline Width | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.outlineWidth || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Outline Offset")
    def generic_capture_element_outline_offset(self, element_locator):
        """Returns the computed CSS outline-offset of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed outline-offset value (for example ``0px`` or ``2px``).

        Example:
        | ${result}= | Generic Capture Element Outline Offset | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.outlineOffset || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Bottom Style")
    def generic_capture_element_border_bottom_style(self, element_locator):
        """Returns the computed CSS border-bottom-style of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-bottom-style value (for example ``solid`` or ``none``).

        Example:
        | ${result}= | Generic Capture Element Border Bottom Style | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBottomStyle || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Top Style")
    def generic_capture_element_border_top_style(self, element_locator):
        """Returns the computed CSS border-top-style of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-top-style value (for example ``solid`` or ``none``).

        Example:
        | ${result}= | Generic Capture Element Border Top Style | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderTopStyle || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Left Style")
    def generic_capture_element_border_left_style(self, element_locator):
        """Returns the computed CSS border-left-style of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-left-style value (for example ``solid`` or ``none``).

        Example:
        | ${result}= | Generic Capture Element Border Left Style | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderLeftStyle || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Right Style")
    def generic_capture_element_border_right_style(self, element_locator):
        """Returns the computed CSS border-right-style of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-right-style value (for example ``solid`` or ``none``).

        Example:
        | ${result}= | Generic Capture Element Border Right Style | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderRightStyle || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Box Sizing")
    def generic_capture_element_box_sizing(self, element_locator):
        """Returns the computed CSS box-sizing of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed box-sizing value (for example ``border-box`` or ``content-box``).

        Example:
        | ${result}= | Generic Capture Element Box Sizing | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.boxSizing || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Padding Block Start")
    def generic_capture_element_padding_block_start(self, element_locator):
        """Returns the computed CSS padding-block-start of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed padding-block-start value (for example ``8px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Padding Block Start | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.paddingBlockStart || style.paddingTop || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Padding Block End")
    def generic_capture_element_padding_block_end(self, element_locator):
        """Returns the computed CSS padding-block-end of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed padding-block-end value (for example ``8px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Padding Block End | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.paddingBlockEnd || style.paddingBottom || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Margin Block Start")
    def generic_capture_element_margin_block_start(self, element_locator):
        """Returns the computed CSS margin-block-start of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed margin-block-start value (for example ``16px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Margin Block Start | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.marginBlockStart || style.marginTop || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Margin Block End")
    def generic_capture_element_margin_block_end(self, element_locator):
        """Returns the computed CSS margin-block-end of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed margin-block-end value (for example ``16px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Margin Block End | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.marginBlockEnd || style.marginBottom || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Inline Start Style")
    def generic_capture_element_border_inline_start_style(self, element_locator):
        """Returns the computed CSS border-inline-start-style of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-inline-start-style value (for example ``solid`` or ``none``).

        Example:
        | ${result}= | Generic Capture Element Border Inline Start Style | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineStartStyle || style.borderLeftStyle || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Inline End Style")
    def generic_capture_element_border_inline_end_style(self, element_locator):
        """Returns the computed CSS border-inline-end-style of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-inline-end-style value (for example ``solid`` or ``none``).

        Example:
        | ${result}= | Generic Capture Element Border Inline End Style | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineEndStyle || style.borderRightStyle || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Inline Start Width")
    def generic_capture_element_border_inline_start_width(self, element_locator):
        """Returns the computed CSS border-inline-start-width of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-inline-start-width value (for example ``1px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Border Inline Start Width | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineStartWidth || style.borderLeftWidth || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Inline End Width")
    def generic_capture_element_border_inline_end_width(self, element_locator):
        """Returns the computed CSS border-inline-end-width of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-inline-end-width value (for example ``1px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Border Inline End Width | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineEndWidth || style.borderRightWidth || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Inline Start Color")
    def generic_capture_element_border_inline_start_color(self, element_locator):
        """Returns the computed CSS border-inline-start-color of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-inline-start-color value (for example ``rgb(0, 0, 0)``).

        Example:
        | ${result}= | Generic Capture Element Border Inline Start Color | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineStartColor || style.borderLeftColor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Inline End Color")
    def generic_capture_element_border_inline_end_color(self, element_locator):
        """Returns the computed CSS border-inline-end-color of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-inline-end-color value (for example ``rgb(0, 0, 0)``).

        Example:
        | ${result}= | Generic Capture Element Border Inline End Color | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderInlineEndColor || style.borderRightColor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Block Start Width")
    def generic_capture_element_border_block_start_width(self, element_locator):
        """Returns the computed CSS border-block-start-width of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-block-start-width value (for example ``1px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Border Block Start Width | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBlockStartWidth || style.borderTopWidth || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Block End Width")
    def generic_capture_element_border_block_end_width(self, element_locator):
        """Returns the computed CSS border-block-end-width of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-block-end-width value (for example ``1px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Border Block End Width | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBlockEndWidth || style.borderBottomWidth || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Block Start Color")
    def generic_capture_element_border_block_start_color(self, element_locator):
        """Returns the computed CSS border-block-start-color of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-block-start-color value (for example ``rgb(0, 0, 0)``).

        Example:
        | ${result}= | Generic Capture Element Border Block Start Color | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBlockStartColor || style.borderTopColor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Block End Color")
    def generic_capture_element_border_block_end_color(self, element_locator):
        """Returns the computed CSS border-block-end-color of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed border-block-end-color value (for example ``rgb(0, 0, 0)``).

        Example:
        | ${result}= | Generic Capture Element Border Block End Color | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.borderBlockEndColor || style.borderBottomColor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Font Style")
    def generic_capture_element_font_style(self, element_locator):
        """Returns the computed CSS font-style of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed font-style value (for example ``normal`` or ``italic``).

        Example:
        | ${result}= | Generic Capture Element Font Style | //p |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).fontStyle || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element White Space")
    def generic_capture_element_white_space(self, element_locator):
        """Returns the computed CSS white-space property of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed white-space value (for example ``normal`` or ``nowrap``).

        Example:
        | ${result}= | Generic Capture Element White Space | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).whiteSpace || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Text Indent")
    def generic_capture_element_text_indent(self, element_locator):
        """Returns the computed CSS text-indent of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed text-indent value (for example ``16px`` or ``0px``).

        Example:
        | ${result}= | Generic Capture Element Text Indent | //p |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).textIndent || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Word Break")
    def generic_capture_element_word_break(self, element_locator):
        """Returns the computed CSS word-break property of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed word-break value (for example ``normal`` or ``break-word``).

        Example:
        | ${result}= | Generic Capture Element Word Break | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).wordBreak || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Overflow X")
    def generic_capture_element_overflow_x(self, element_locator):
        """Returns the computed CSS overflow-x value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed overflow-x value (for example ``visible``, ``hidden`` or ``auto``).

        Example:
        | ${result}= | Generic Capture Element Overflow X | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).overflowX || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Overflow Y")
    def generic_capture_element_overflow_y(self, element_locator):
        """Returns the computed CSS overflow-y value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed overflow-y value (for example ``visible``, ``hidden`` or ``scroll``).

        Example:
        | ${result}= | Generic Capture Element Overflow Y | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).overflowY || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Float")
    def generic_capture_element_float(self, element_locator):
        """Returns the computed CSS float property of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed float value (for example ``none``, ``left`` or ``right``).

        Example:
        | ${result}= | Generic Capture Element Float | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).float || window.getComputedStyle(elements).cssFloat || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Clear")
    def generic_capture_element_clear(self, element_locator):
        """Returns the computed CSS clear property of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed clear value (for example ``none``, ``left`` or ``both``).

        Example:
        | ${result}= | Generic Capture Element Clear | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).clear || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Background Image")
    def generic_capture_element_background_image(self, element_locator):
        """Returns the computed CSS background-image value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed background-image value (for example ``none`` or ``url(...)``).

        Example:
        | ${result}= | Generic Capture Element Background Image | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).backgroundImage || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Text Decoration")
    def generic_capture_element_text_decoration(self, element_locator):
        """Returns the computed CSS text-decoration-line value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed text-decoration value (for example ``none`` or ``underline``).

        Example:
        | ${result}= | Generic Capture Element Text Decoration | //a |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.textDecorationLine || style.textDecoration || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Style")
    def generic_capture_element_border_style(self, element_locator):
        """Returns the computed CSS border-style shorthand of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``border-style`` value (for example ``solid`` or ``none``).

        Example:
        | ${result}= | Generic Capture Element Border Style | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).borderStyle || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Border Color")
    def generic_capture_element_border_color(self, element_locator):
        """Returns the computed CSS border-color shorthand of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``border-color`` value (for example ``rgb(0, 0, 0)``).

        Example:
        | ${result}= | Generic Capture Element Border Color | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).borderColor || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Background Size")
    def generic_capture_element_background_size(self, element_locator):
        """Returns the computed CSS background-size of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``background-size`` value (for example ``auto`` or ``cover``).

        Example:
        | ${result}= | Generic Capture Element Background Size | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).backgroundSize || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element User Select")
    def generic_capture_element_user_select(self, element_locator):
        """Returns the computed CSS user-select behavior of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed user-select value (for example ``auto``, ``none`` or ``text``).

        Example:
        | ${result}= | Generic Capture Element User Select | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } const style = window.getComputedStyle(elements); return String(style.userSelect || style.webkitUserSelect || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Object Fit")
    def generic_capture_element_object_fit(self, element_locator):
        """Returns the computed CSS object-fit value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``object-fit`` value (for example ``contain`` or ``cover``).

        Example:
        | ${result}= | Generic Capture Element Object Fit | //img |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).objectFit || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Filter")
    def generic_capture_element_filter(self, element_locator):
        """Returns the computed CSS filter value of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed CSS filter value (for example ``none`` or ``blur(2px)``).

        Example:
        | ${result}= | Generic Capture Element Filter | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).filter || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Mix Blend Mode")
    def generic_capture_element_mix_blend_mode(self, element_locator):
        """Returns the computed CSS mix-blend-mode of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed mix-blend-mode value (for example ``normal`` or ``multiply``).

        Example:
        | ${result}= | Generic Capture Element Mix Blend Mode | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).mixBlendMode || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element List Style Type")
    def generic_capture_element_list_style_type(self, element_locator):
        """Returns the computed CSS list-style-type of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed list-style-type value (for example ``disc`` or ``none``).

        Example:
        | ${result}= | Generic Capture Element List Style Type | //ul |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).listStyleType || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Background Repeat")
    def generic_capture_element_background_repeat(self, element_locator):
        """Returns the computed CSS background-repeat of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``background-repeat`` value (for example ``no-repeat`` or ``repeat``).

        Example:
        | ${result}= | Generic Capture Element Background Repeat | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).backgroundRepeat || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Word Spacing")
    def generic_capture_element_word_spacing(self, element_locator):
        """Returns the computed CSS word-spacing of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``word-spacing`` value (for example ``normal`` or ``2px``).

        Example:
        | ${result}= | Generic Capture Element Word Spacing | //p |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).wordSpacing || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Background Position")
    def generic_capture_element_background_position(self, element_locator):
        """Returns the computed CSS background-position of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``background-position`` value (for example ``50% 50%``).

        Example:
        | ${result}= | Generic Capture Element Background Position | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).backgroundPosition || ''); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Capture Element Text Shadow")
    def generic_capture_element_text_shadow(self, element_locator):
        """Returns the computed CSS text-shadow of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        String computed ``text-shadow`` value (for example ``none`` or ``rgb(0, 0, 0) 1px 1px 2px``).

        Example:
        | ${result}= | Generic Capture Element Text Shadow | //h1 |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return ''; } return String(window.getComputedStyle(elements).textShadow || ''); }",
            all_elements=False,
        )
        return str(result or "")

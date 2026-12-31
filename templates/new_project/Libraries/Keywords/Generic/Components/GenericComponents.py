from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericComponents(GenericSupport):
    """Reusable UI-component keywords: tabs, accordions, pagination, switches, breadcrumbs."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    @staticmethod
    def _norm_js():
        return "const norm = (s) => String(s || '').replace(/\\s+/g, ' ').trim();"

    @keyword("Generic Select Tab By Text")
    def generic_select_tab_by_text(self, tab_text, container_locator=None, exact=True):
        """Clicks a tab whose visible text matches.

        Arguments:
        - ``tab_text`` (required): Visible tab text used to locate the tab.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Tab By Text | Settings |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const exact = Boolean(arg[1]); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "let tabs = Array.from(root.querySelectorAll('[role=tab]')); "
            "if (!tabs.length) { tabs = Array.from(root.querySelectorAll('.tab, .nav-link, button, a')); } "
            "const tab = tabs.find((item) => exact ? normalize(item.textContent) === wanted : normalize(item.textContent).includes(wanted)); "
            "if (!tab) { return false; } tab.scrollIntoView({block: 'center'}); tab.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            locator, script, arg=[tab_text, self._bool(exact)], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Tab with text '{tab_text}' was not found")
        return True

    @keyword("Generic Get Active Tab Text")
    def generic_get_active_tab_text(self, container_locator=None):
        """Returns the text of the selected tab (aria-selected=true or active class).

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Get Active Tab Text |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const root = elements || document; "
            "let tab = root.querySelector('[role=tab][aria-selected=true], [role=tab].active, .tab.active, .nav-link.active'); "
            "return tab ? String(tab.innerText || tab.textContent || '').replace(/\\s+/g, ' ').trim() : null; }",
            all_elements=False,
        )
        return "" if result is None else str(result)

    @keyword("Generic Select Accordion By Title")
    def generic_select_accordion_by_title(self, title_text, expand=True, exact=False):
        """Expands or collapses an accordion panel by its title.

        Arguments:
        - ``title_text`` (required): Visible or expected title text.
        - ``expand`` (default ``True``): Optional expand value; the default or a generated value is used when omitted.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Accordion By Title | Home |
        """
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const target = Boolean(arg[1]); const exact = Boolean(arg[2]); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "let headers = Array.from(root.querySelectorAll('[aria-expanded], .accordion-button, .accordion-header, .collapsible-header')); "
            "const header = headers.find((item) => exact ? normalize(item.textContent) === wanted : normalize(item.textContent).includes(wanted)); "
            "if (!header) { return false; } "
            "const current = header.getAttribute('aria-expanded') === 'true' || header.classList.contains('active') || header.classList.contains('open'); "
            "if (current !== target) { header.scrollIntoView({block: 'center'}); header.click(); } return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body",
            script,
            arg=[title_text, self._bool(expand), self._bool(exact)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Accordion with title '{title_text}' was not found")
        return True

    @keyword("Generic Select Pagination Page")
    def generic_select_pagination_page(self, page_number, container_locator=None):
        """Clicks a pagination link/button by page number text.

        Arguments:
        - ``page_number`` (required): One-based or zero-based page number used by pagination keywords.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Pagination Page | 2 |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; const wanted = String(arg[0]).trim(); "
            "const selectors = ['[aria-label*=pagination i] a', '[aria-label*=pagination i] button', "
            "'.pagination a', '.pagination button', '.pager a', '.pager button', '[role=navigation] a', '[role=navigation] button']; "
            "for (const sel of selectors) { const items = Array.from(root.querySelectorAll(sel)); "
            "  const item = items.find((el) => String(el.innerText || el.textContent || '').trim() === wanted && "
            "    !el.classList.contains('disabled') && !el.hasAttribute('disabled') && el.getAttribute('aria-disabled') !== 'true'); "
            "  if (item) { item.scrollIntoView({block: 'center'}); item.click(); return true; } } return false; }"
        )
        ok = self.web.evaluate_javascript(
            locator, script, arg=[page_number], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Pagination page '{page_number}' was not found")
        return True

    @keyword("Generic Select Toggle Switch By Label")
    def generic_select_toggle_switch_by_label(self, label_text, enabled=True, exact=True):
        """Toggles a switch/checkbox rendered as role=switch or a label-wrapped control.

        Arguments:
        - ``label_text`` (required): Visible label text.
        - ``enabled`` (default ``True``): Optional enabled value; the default or a generated value is used when omitted.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Toggle Switch By Label | Email |
        """
        script = (
            "(elements,arg)=>{ const root = document; "
            "const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const target = Boolean(arg[1]); const exact = Boolean(arg[2]); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "let control = null; "
            "const switches = Array.from(root.querySelectorAll('[role=switch], input[type=checkbox].switch, .switch')); "
            "control = switches.find((item) => { const label = item.getAttribute('aria-label') || (item.id ? (root.querySelector('label[for=\"' + item.id + '\"]') || {}).textContent : '') || (item.closest('label') ? item.closest('label').textContent : '') || ''; "
            "return exact ? normalize(label) === wanted : normalize(label).includes(wanted); }); "
            "if (!control) { const labels = Array.from(root.querySelectorAll('label')); "
            "  const label = labels.find((item) => exact ? normalize(item.textContent) === wanted : normalize(item.textContent).includes(wanted)); "
            "  if (label) { if (label.htmlFor) { control = root.getElementById(label.htmlFor); } "
            "    if (!control) { control = label.querySelector('input[type=checkbox], [role=switch]'); } } } "
            "if (!control) { return false; } "
            "const current = control.getAttribute('role') === 'switch' ? control.getAttribute('aria-checked') === 'true' : Boolean(control.checked); "
            "if (current !== target) { control.scrollIntoView({block: 'center'}); control.click(); } return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body",
            script,
            arg=[label_text, self._bool(enabled), self._bool(exact)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Toggle switch with label '{label_text}' was not found")
        return True

    @keyword("Generic Select Breadcrumb Item")
    def generic_select_breadcrumb_item(self, text, exact=True):
        """Clicks a breadcrumb item by its text.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Breadcrumb Item | Welcome |
        """
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); const exact = Boolean(arg[1]); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const items = Array.from(root.querySelectorAll('[aria-label*=breadcrumb i] a, [aria-label*=breadcrumb i] button, "
            "nav.breadcrumb a, nav.breadcrumb button, .breadcrumb a, .breadcrumb button, .breadcrumbs a, .breadcrumbs button')); "
            "const item = items.find((el) => exact ? normalize(el.textContent) === wanted : normalize(el.textContent).includes(wanted)); "
            "if (!item) { return false; } item.scrollIntoView({block: 'center'}); item.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body", script, arg=[text, self._bool(exact)], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Breadcrumb item '{text}' was not found")
        return True

    @keyword("Generic Select Chip By Text")
    def generic_select_chip_by_text(self, text, exact=True):
        """Clicks a chip/tag element by its text.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Chip By Text | Welcome |
        """
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); const exact = Boolean(arg[1]); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const chips = Array.from(root.querySelectorAll('.chip, .tag, .badge, [role=option], [data-chip]')); "
            "const chip = chips.find((el) => exact ? normalize(el.textContent) === wanted : normalize(el.textContent).includes(wanted)); "
            "if (!chip) { return false; } chip.scrollIntoView({block: 'center'}); chip.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body", script, arg=[text, self._bool(exact)], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Chip with text '{text}' was not found")
        return True

    @keyword("Generic Capture Modal Title")
    def generic_capture_modal_title(self):
        """Returns the visible modal/dialog title text, or an empty string.

        Arguments:
        No arguments.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Modal Title |
        """
        result = self.web.evaluate_javascript(
            "body",
            "(elements,arg)=>{ const modal = document.querySelector('[role=dialog], dialog[open], .modal.show, .modal.in, .modal.open, .modal'); "
            "if (!modal) { return ''; } const heading = modal.querySelector('h1, h2, h3, h4, h5, h6, .modal-title, [role=heading]'); "
            "if (heading) { return String(heading.innerText || heading.textContent || '').replace(/\\s+/g, ' ').trim(); } "
            "return String(modal.innerText || modal.textContent || '').replace(/\\s+/g, ' ').trim().slice(0, 120); }",
            all_elements=False,
        )
        return "" if result is None else str(result)

    @keyword("Generic Select Modal Button By Text")
    def generic_select_modal_button_by_text(self, button_text, exact=False):
        """Clicks a button inside the active modal/dialog matching the text.

        Arguments:
        - ``button_text`` (required): Visible text of the button to locate.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Modal Button By Text | Submit |
        """
        script = (
            "(elements,arg)=>{ const modal = document.querySelector('[role=dialog], dialog[open], .modal.show, .modal.in, .modal.open, .modal'); "
            "if (!modal) { return false; } const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const exact = Boolean(arg[1]); const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const buttons = Array.from(modal.querySelectorAll('button, a, [role=button], input[type=button], input[type=submit]')); "
            "const button = buttons.find((item) => exact ? normalize(item.textContent || item.value) === wanted : normalize(item.textContent || item.value).includes(wanted)); "
            "if (!button) { return false; } button.scrollIntoView({block: 'center'}); button.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            "body", script, arg=[button_text, self._bool(exact)], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"Modal button with text '{button_text}' was not found")
        return True

    @keyword("Generic Close Modal")
    def generic_close_modal(self):
        """Clicks the close button of the active modal/dialog.

        Arguments:
        No arguments.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Close Modal |
        """
        script = (
            "(elements,arg)=>{ const modal = document.querySelector('[role=dialog], dialog[open], .modal.show, .modal.in, .modal.open, .modal'); "
            "if (!modal) { return false; } const close = modal.querySelector('[aria-label*=close i], .btn-close, .close, button[data-dismiss=dialog], button[data-dismiss=modal]'); "
            "if (close) { close.click(); return true; } "
            "const buttons = Array.from(modal.querySelectorAll('button')); "
            "const fallback = buttons.find((b) => ['x', '×', 'close', 'cancel'].includes(String(b.innerText || b.textContent || '').trim().toLowerCase())); "
            "if (fallback) { fallback.click(); return true; } return false; }"
        )
        ok = self.web.evaluate_javascript("body", script, all_elements=False)
        if not self._bool(ok):
            self._fail("No close button was found in the active modal")
        return True

    @keyword("Generic Capture Selected Radio Button")
    def generic_capture_selected_radio_button(self, name=None):
        """Returns value/label/id of the selected radio button.

        Arguments:
        - ``name`` (default ``None``): Optional display name override.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Capture Selected Radio Button |
        """
        script = (
            "(elements,arg)=>{ const name = arg[0]; "
            "let radio = null; "
            "if (name) { radio = document.querySelector('input[type=radio][name="' + name + '"]:checked'); } "
            "if (!radio) { radio = document.querySelector('input[type=radio]:checked'); } "
            "if (!radio) { return null; } "
            "let label = ''; if (radio.labels && radio.labels.length) { label = String(radio.labels[0].textContent || '').trim(); } "
            "return {value: radio.value || '', id: radio.id || '', name: radio.name || '', label: label}; }"
        )
        result = self.web.evaluate_javascript(
            "body", script, arg=[name], all_elements=False
        )
        return dict(result) if result is not None else None

    def _modal_visible_js(self):
        return (
            "(elements,arg)=>{ const modal = document.querySelector('[role=dialog], dialog[open], .modal.show, .modal.in, .modal.open, .modal'); "
            "if (!modal) { return false; } const s = window.getComputedStyle(modal); const r = modal.getBoundingClientRect(); "
            "return s.display !== 'none' && s.visibility !== 'hidden' && r.width > 0 && r.height > 0; }"
        )

    @keyword("Generic Wait For Modal Visible")
    def generic_wait_for_modal_visible(self, timeout=None):
        """Waits until a modal/dialog is visible.

        Arguments:
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Modal Visible |
        """
        self._wait_until(
            lambda: bool(self.web.evaluate_javascript("body", self._modal_visible_js(), all_elements=False)),
            timeout,
            "Modal did not become visible",
        )
        return True

    @keyword("Generic Wait For Modal Hidden")
    def generic_wait_for_modal_hidden(self, timeout=None):
        """Waits until no modal/dialog is visible.

        Arguments:
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Modal Hidden |
        """
        self._wait_until(
            lambda: not bool(self.web.evaluate_javascript("body", self._modal_visible_js(), all_elements=False)),
            timeout,
            "Modal did not become hidden",
        )
        return True

    @keyword("Generic Select List Item By Text")
    def generic_select_list_item_by_text(self, text, container_locator=None, exact=True):
        """Clicks a list item (li/role=option/data-item) matching the text.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select List Item By Text | Welcome |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); const exact = Boolean(arg[1]); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const items = Array.from(root.querySelectorAll('li, [role=listitem], [role=option], .list-item, [data-item]')); "
            "const item = items.find((el) => exact ? normalize(el.textContent) === wanted : normalize(el.textContent).includes(wanted)); "
            "if (!item) { return false; } item.scrollIntoView({block: 'center'}); item.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(
            locator, script, arg=[text, self._bool(exact)], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"List item with text '{text}' was not found")
        return True

    @keyword("Generic Capture List Item Texts")
    def generic_capture_list_item_texts(self, container_locator=None, strip_text=True):
        """Returns the text of all list items inside a container or the page.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture List Item Texts |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const root = elements || document; "
            "const items = Array.from(root.querySelectorAll('li, [role=listitem], [role=option], .list-item')); "
            "return items.map((item) => { const text = String(item.innerText || item.textContent || ''); "
            "return Boolean(arg[0]) ? text.replace(/\\s+/g, ' ').trim() : text; }); }",
            arg=[self._bool(strip_text)],
            all_elements=False,
        )
        return list(result or [])

    @keyword("Generic Capture Alert Banner Texts")
    def generic_capture_alert_banner_texts(self, strip_text=True):
        """Returns the text of visible alert/toast banners.

        Arguments:
        - ``strip_text`` (default ``True``): Optional strip text override; generated when omitted.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Alert Banner Texts |
        """
        result = self.web.evaluate_javascript(
            "body",
            "(elements,arg)=>{ const strip = Boolean(arg[0]); "
            "const items = Array.from(document.querySelectorAll('[role=alert], .alert, .toast, .toast-body, .notification, .snackbar')); "
            "return items.map((item) => { const s = window.getComputedStyle(item); if (s.display === 'none' || s.visibility === 'hidden') { return null; } "
            "const text = String(item.innerText || item.textContent || ''); return strip ? text.replace(/\\s+/g, ' ').trim() : text; })"
            ".filter((text) => text !== null && String(text).trim() !== ''); }",
            arg=[self._bool(strip_text)],
            all_elements=False,
        )
        return list(result or [])

    @keyword("Generic Dismiss Alert Banner")
    def generic_dismiss_alert_banner(self, text_contains=None):
        """Clicks the close button of a visible alert/toast banner (optionally matching text).

        Arguments:
        - ``text_contains`` (default ``None``): Optional text contains value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Dismiss Alert Banner |
        """
        script = (
            "(elements,arg)=>{ const wanted = arg[0] === null ? '' : String(arg[0]).toLowerCase(); "
            "const banners = Array.from(document.querySelectorAll('[role=alert], .alert, .toast, .notification, .snackbar')); "
            "for (const banner of banners) { const text = String(banner.innerText || banner.textContent || '').toLowerCase(); "
            "  if (wanted && !text.includes(wanted)) { continue; } "
            "  const close = banner.querySelector('[aria-label*=close i], .btn-close, .close, button'); "
            "  if (close) { close.click(); return true; } } return false; }"
        )
        ok = self.web.evaluate_javascript("body", script, arg=[text_contains], all_elements=False)
        if not self._bool(ok):
            self._fail("Alert banner or its close button was not found")
        return True

    @keyword("Generic Select Menu Item By Text")
    def generic_select_menu_item_by_text(self, text, container_locator=None, exact=True):
        """Clicks a menu item (role=menuitem/option) matching the visible text.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Menu Item By Text | Welcome |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); const exact = Boolean(arg[1]); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const items = Array.from(root.querySelectorAll('[role=menuitem], [role=option], [role=menuitemcheckbox], .menu-item, .dropdown-item')); "
            "const item = items.find((el) => exact ? normalize(el.textContent) === wanted : normalize(el.textContent).includes(wanted)); "
            "if (!item) { return false; } item.scrollIntoView({block: 'center'}); item.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[text, self._bool(exact)], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Menu item with text '{text}' was not found")
        return True

    @keyword("Generic Dispatch Event")
    def generic_dispatch_event(self, element_locator, event_name, bubbles=True, cancelable=True):
        """Dispatches a DOM Event on an element via JavaScript.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``event_name`` (required): JavaScript event name to dispatch (for example ``click``).
        - ``bubbles`` (default ``True``): Optional bubbles value; the default or a generated value is used when omitted.
        - ``cancelable`` (default ``True``): Optional cancelable value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Dispatch Event | //div | click |
        """
        locator = self._strip_locator(element_locator)
        ok = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } "
            "elements.dispatchEvent(new Event(String(arg[0]), {bubbles: Boolean(arg[1]), cancelable: Boolean(arg[2])})); return true; }",
            arg=[event_name, self._bool(bubbles), self._bool(cancelable)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Element '{locator}' was not found for event dispatch")
        return True

    @keyword("Generic Dispatch Custom Event")
    def generic_dispatch_custom_event(self, element_locator, event_name, detail=None, bubbles=True, cancelable=True):
        """Dispatches a CustomEvent with an optional detail payload.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``event_name`` (required): JavaScript event name to dispatch (for example ``click``).
        - ``detail`` (default ``None``): Optional detail value; the default or a generated value is used when omitted.
        - ``bubbles`` (default ``True``): Optional bubbles value; the default or a generated value is used when omitted.
        - ``cancelable`` (default ``True``): Optional cancelable value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Dispatch Custom Event | //div | click |
        """
        locator = self._strip_locator(element_locator)
        ok = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } "
            "elements.dispatchEvent(new CustomEvent(String(arg[0]), {detail: arg[1], bubbles: Boolean(arg[2]), cancelable: Boolean(arg[3])})); return true; }",
            arg=[event_name, detail, self._bool(bubbles), self._bool(cancelable)],
            all_elements=False,
        )
        if not self._bool(ok):
            self._fail(f"Element '{locator}' was not found for custom event dispatch")
        return True

    @keyword("Generic Capture Visible Tooltip Text")
    def generic_capture_visible_tooltip_text(self):
        """Returns the text of visible tooltip elements.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Visible Tooltip Text |
        """
        result = self.web.evaluate_javascript(
            "body",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('[role=tooltip], .tooltip, .tooltip-inner, .popover, .popover-body'))"
            ".filter((el) => { const s = window.getComputedStyle(el); const r = el.getBoundingClientRect(); "
            "return s.display !== 'none' && s.visibility !== 'hidden' && Number(s.opacity || 1) > 0 && r.width > 0 && r.height > 0; })"
            ".map((el) => String(el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim())"
            ".filter((text) => text !== ''); }",
            all_elements=False,
        )
        return list(result or [])

    @keyword("Generic Capture Breadcrumb Texts")
    def generic_capture_breadcrumb_texts(self):
        """Returns breadcrumb item texts in order, or an empty list.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Breadcrumb Texts |
        """
        result = self.web.evaluate_javascript(
            "body",
            "(elements,arg)=>{ let container = document.querySelector('[aria-label*=breadcrumb i], nav.breadcrumb, .breadcrumb, .breadcrumbs'); "
            "if (!container) { return []; } const items = container.querySelectorAll('a, button, li, span'); "
            "return Array.from(items).map((el) => String(el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim()).filter((text) => text); }",
            all_elements=False,
        )
        return list(result or [])

    @keyword("Generic Capture Stepper Steps")
    def generic_capture_stepper_steps(self, container_locator=None):
        """Returns stepper/wizard steps as {text, active} dictionaries.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Stepper Steps |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "let steps = Array.from(root.querySelectorAll('.stepper .step, .stepper-step, .wizard-step, [data-step]')); "
            "if (!steps.length) { steps = Array.from(root.querySelectorAll('.steps li, .steps .step')); } "
            "return steps.map((el, index) => ({index: index, text: String(el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim(), "
            "active: el.classList.contains('active') || el.classList.contains('current') || el.getAttribute('aria-current') === 'step' || el.getAttribute('aria-selected') === 'true'})); }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Select Stepper Step By Text")
    def generic_select_stepper_step_by_text(self, text, container_locator=None, exact=False):
        """Clicks a stepper/wizard step whose text matches.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Stepper Step By Text | Welcome |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); const exact = Boolean(arg[1]); "
            "const normalize = (s) => String(s || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "let steps = Array.from(root.querySelectorAll('.stepper .step, .stepper-step, .wizard-step, [data-step], .steps li, .steps .step')); "
            "const step = steps.find((el) => exact ? normalize(el.textContent) === wanted : normalize(el.textContent).includes(wanted)); "
            "if (!step) { return false; } step.scrollIntoView({block: 'center'}); step.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[text, self._bool(exact)], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Stepper step with text '{text}' was not found")
        return True

    @keyword("Generic Get Component Tab Count")
    def generic_get_component_tab_count(self, container_locator=None):
        """Returns the number of DOM component tabs ([role=tab] or .tab) in a container/page.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Get Component Tab Count |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        count = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const root = elements || document; "
            "let tabs = Array.from(root.querySelectorAll('[role=tab]')); "
            "if (!tabs.length) { tabs = Array.from(root.querySelectorAll('.tab, .nav-link')); } "
            "return tabs.length; }",
            all_elements=False,
        )
        return int(count or 0)

    @keyword("Generic Select Tab By Index")
    def generic_select_tab_by_index(self, index=0, container_locator=None):
        """Clicks a tab by zero-based index (negative counts from the end).

        Arguments:
        - ``index`` (default ``0``): Zero-based tab or chip index; negative values count from the end where supported.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Tab By Index |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "let tabs = Array.from(root.querySelectorAll('[role=tab]')); "
            "if (!tabs.length) { tabs = Array.from(root.querySelectorAll('.tab, .nav-link, button, a')); } "
            "if (!tabs.length) { return false; } let index = Number(arg[0]); if (index < 0) { index += tabs.length; } "
            "if (index < 0 || index >= tabs.length) { return false; } tabs[index].scrollIntoView({block: 'center'}); tabs[index].click(); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[int(index)], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Tab at index {index} was not found")
        return True


    @staticmethod
    def _toast_elements_js():
        return (
            "const toastSelector = '[role=status], [role=alert], .toast, .snackbar, .toast-message, .snackbar-message, "
            "[data-testid*=toast i], [class*=toast i], [class*=snackbar i]'; "
            "const isVisible = (el) => { if (!el) { return false; } const style = window.getComputedStyle(el); "
            "const rect = el.getBoundingClientRect(); return style.display !== 'none' && style.visibility !== 'hidden' && "
            "Number(style.opacity || 1) > 0 && rect.width > 0 && rect.height > 0; }; "
        )

    @keyword("Generic Capture Toast Messages")
    def generic_capture_toast_messages(self):
        """Returns visible toast/snackbar message texts.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Toast Messages |
        """
        script = (
            "(elements,arg)=>{ " + self._toast_elements_js() +
            "return Array.from(document.querySelectorAll(toastSelector)).filter(isVisible)"
            ".map((el) => String(el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim())"
            ".filter((text) => text !== ''); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [str(item) for item in (result or [])]

    @keyword("Generic Wait For Toast Visible")
    def generic_wait_for_toast_visible(self, toast_text=None, exact=False, timeout=None):
        """Waits until any toast is visible, or one matching toast_text is visible.

        Arguments:
        - ``toast_text`` (default ``None``): Optional toast text override; generated when omitted.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Toast Visible |
        """
        wanted = None if toast_text is None else str(toast_text)
        is_exact = self._bool(exact)

        def predicate():
            messages = self.generic_capture_toast_messages()
            if not messages:
                return False
            if wanted is None:
                return messages
            for message in messages:
                if is_exact:
                    if message.strip().lower() == wanted.strip().lower():
                        return message
                elif wanted.strip().lower() in message.strip().lower():
                    return message
            return False

        self._wait_until(
            predicate,
            timeout,
            f"Toast '{wanted}' did not become visible" if wanted else "No toast became visible",
        )
        return True

    @keyword("Generic Wait For Toast Hidden")
    def generic_wait_for_toast_hidden(self, timeout=None):
        """Waits until no toast/snackbar messages are visible.

        Arguments:
        - ``timeout`` (default ``None``): Optional Robot time string (for example ``5s``); defaults to the project wait timeout.

        Returns:
        Result of the wait once the condition is met (fails on timeout).

        Example:
        | ${result}= | Generic Wait For Toast Hidden |
        """
        self._wait_until(
            lambda: len(self.generic_capture_toast_messages()) == 0,
            timeout,
            "Toast messages did not become hidden",
        )
        return True

    @keyword("Generic Click Toast Action By Text")
    def generic_click_toast_action_by_text(self, action_text, exact=False):
        """Clicks a button/link inside a visible toast matching the given text.

        Arguments:
        - ``action_text`` (required): Visible text of the action/menu item to locate.
        - ``exact`` (default ``False``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Click Toast Action By Text | Save |
        """
        script = (
            "(elements,arg)=>{ " + self._toast_elements_js() +
            "const wanted = String(arg[0]).replace(/\\s+/g, ' ').trim().toLowerCase(); const exact = Boolean(arg[1]); "
            "const toasts = Array.from(document.querySelectorAll(toastSelector)).filter(isVisible); "
            "for (const toast of toasts) { const actions = Array.from(toast.querySelectorAll('button, a, [role=button]')); "
            "for (const action of actions) { const label = String(action.innerText || action.textContent || action.getAttribute('aria-label') || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "if ((exact && label === wanted) || (!exact && label.includes(wanted))) { action.click(); return true; } } } return false; }"
        )
        ok = self.web.evaluate_javascript(
            "html", script, arg=[action_text, self._bool(exact)], all_elements=False
        )
        if not self._bool(ok):
            self._fail(f"No toast action with text '{action_text}' was found")
        return True


    def _click_pagination_control(self, direction):
        labels = {
            "next": ["next", "next page", "التالي", "الصفحة التالية", "›", "»", ">"],
            "prev": ["prev", "previous", "previous page", "السابق", "الصفحة السابقة", "‹", "«", "<"],
        }
        script = (
            "(elements,arg)=>{ const direction = String(arg[0]); const root = document.querySelector('.pagination, .pager, .paging, [role=navigation][aria-label*=pagination i], nav[aria-label*=page i]'); "
            "let control = null; if (root) { const selector = direction === 'next' ? 'a, button, [role=button]' : 'a, button, [role=button]'; "
            "const aria = direction === 'next' ? 'next' : 'prev'; "
            "const matches = (el) => { const label = String(el.getAttribute('aria-label') || '').toLowerCase(); "
            "const rel = String(el.getAttribute('rel') || '').toLowerCase(); const text = String(el.innerText || el.textContent || el.getAttribute('title') || '').replace(/\\s+/g, ' ').trim().toLowerCase(); "
            "const relMatch = rel === 'next' || rel === 'prev'; const nextMatch = rel === 'next' || label.includes('next') || text === 'next' || text === 'next page' || text === '\u203a' || text === '\u00bb' || text === '>' || text.includes('\u0627\u0644\u062a\u0627\u0644\u064a'); "
            "const prevMatch = rel === 'prev' || label.includes('prev') || text === 'prev' || text === 'previous' || text === 'previous page' || text === '\u2039' || text === '\u00ab' || text === '<' || text.includes('\u0627\u0644\u0633\u0627\u0628\u0642'); "
            "return direction === 'next' ? (nextMatch && !label.includes('prev')) : (prevMatch && !label.includes('next')); }; "
            "control = Array.from(root.querySelectorAll(selector)).find(matches) || null; } "
            "if (!control) { const all = Array.from(document.querySelectorAll('a, button, [role=button]')); control = all.find(matches) || null; } "
            "if (!control || control.disabled || control.getAttribute('aria-disabled') === 'true') { return false; } control.scrollIntoView({block: 'center'}); control.click(); return true; }"
        )
        ok = self.web.evaluate_javascript("html", script, arg=[direction], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Pagination {direction} control was not found or is disabled")
        return True

    @keyword("Generic Click Pagination Next")
    def generic_click_pagination_next(self):
        """Clicks the next-page control in a pagination component.

        Arguments:
        No arguments.

        Returns:
        Result of the click action (clicked locator or boolean, depending on the target).

        Example:
        | ${result}= | Generic Click Pagination Next |
        """
        return self._click_pagination_control("next")

    @keyword("Generic Click Pagination Previous")
    def generic_click_pagination_previous(self):
        """Clicks the previous-page control in a pagination component.

        Arguments:
        No arguments.

        Returns:
        Result of the click action (clicked locator or boolean, depending on the target).

        Example:
        | ${result}= | Generic Click Pagination Previous |
        """
        return self._click_pagination_control("prev")


    @keyword("Generic Capture Open Dialogs")
    def generic_capture_open_dialogs(self):
        """Returns metadata for visible open dialogs/modals.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Open Dialogs |
        """
        script = (
            "(elements,arg)=>{ const selector = 'dialog[open], [role=dialog], [role=alertdialog], .modal.show, .modal.open, .modal.in, .modal[style*=\"display: block\"]'; "
            "const isVisible = (el) => { if (!el) { return false; } const style = window.getComputedStyle(el); const rect = el.getBoundingClientRect(); "
            "return style.display !== 'none' && style.visibility !== 'hidden' && Number(style.opacity || 1) > 0 && rect.width > 0 && rect.height > 0; }; "
            "const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll(selector)).filter(isVisible).map((dialog, index) => { "
            "let title = clean(dialog.getAttribute('aria-label')); "
            "if (!title && dialog.getAttribute('aria-labelledby')) { title = clean(String(dialog.getAttribute('aria-labelledby')).split(/\\s+/).map((id) => { const node = document.getElementById(id); return node ? (node.innerText || node.textContent || '') : ''; }).join(' ')); } "
            "if (!title) { const heading = dialog.querySelector('.modal-title, h1, h2, h3, [role=heading]'); if (heading) { title = clean(heading.innerText || heading.textContent); } } "
            "if (!title) { title = clean(dialog.getAttribute('title')); } "
            "return { index: index, tag: String(dialog.tagName || '').toLowerCase(), id: dialog.id || '', role: dialog.getAttribute('role') || '', "
            "title: title, text: clean(dialog.innerText || dialog.textContent).slice(0, 500), buttons_count: dialog.querySelectorAll('button, a, [role=button]').length, open: Boolean(dialog.open) }; }); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture Modal Buttons")
    def generic_capture_modal_buttons(self, modal_locator=None):
        """Returns button text/type/disabled state for a modal or the first open dialog.

        Arguments:
        - ``modal_locator`` (default ``None``): XPath or CSS selector for the modal element.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Modal Buttons |
        """
        if modal_locator:
            locator = self._strip_locator(modal_locator)
            script = (
                "(elements,arg)=>{ const root = elements; if (!root) { return []; } "
                "return Array.from(root.querySelectorAll('button, input[type=submit], input[type=button], a[role=button]')).map((el) => ({ "
                "tag: String(el.tagName || '').toLowerCase(), type: String(el.getAttribute('type') || '').toLowerCase(), "
                "text: String(el.innerText || el.textContent || el.value || el.getAttribute('aria-label') || '').replace(/\\s+/g, ' ').trim(), "
                "id: el.id || '', disabled: Boolean(el.disabled) || el.getAttribute('aria-disabled') === 'true' })); }"
            )
            result = self.web.evaluate_javascript(locator, script, all_elements=False)
            return [dict(item) for item in (result or [])]
        script = (
            "(elements,arg)=>{ const selector = 'dialog[open], [role=dialog], [role=alertdialog], .modal.show, .modal.open, .modal.in'; "
            "const isVisible = (el) => { const style = window.getComputedStyle(el); const rect = el.getBoundingClientRect(); "
            "return style.display !== 'none' && style.visibility !== 'hidden' && rect.width > 0 && rect.height > 0; }; "
            "const root = Array.from(document.querySelectorAll(selector)).find(isVisible); if (!root) { return []; } "
            "return Array.from(root.querySelectorAll('button, input[type=submit], input[type=button], a[role=button]')).map((el) => ({ "
            "tag: String(el.tagName || '').toLowerCase(), type: String(el.getAttribute('type') || '').toLowerCase(), "
            "text: String(el.innerText || el.textContent || el.value || el.getAttribute('aria-label') || '').replace(/\\s+/g, ' ').trim(), "
            "id: el.id || '', disabled: Boolean(el.disabled) || el.getAttribute('aria-disabled') === 'true' })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]


    @keyword("Generic Capture Tabs")
    def generic_capture_tabs(self, container_locator=None):
        """Returns in-page tabs with index, text, selected/disabled state and ARIA fields.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Tabs |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; let tabs = Array.from(root.querySelectorAll('[role=tab]')); "
            "if (!tabs.length) { tabs = Array.from(root.querySelectorAll('.tab, .nav-link, .tabs button, .tabs a')); } "
            "return tabs.map((tab, index) => ({ index: index, text: String(tab.innerText || tab.textContent || '').replace(/\\s+/g, ' ').trim(), "
            "selected: tab.getAttribute('aria-selected') === 'true' || tab.classList.contains('active') || tab.classList.contains('selected'), "
            "disabled: Boolean(tab.disabled) || tab.getAttribute('aria-disabled') === 'true', id: tab.id || '', "
            "controls: tab.getAttribute('aria-controls') || '', href: tab.getAttribute('href') || '' })); }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture Accordion Items")
    def generic_capture_accordion_items(self, container_locator=None):
        """Returns accordion headers/items with index, title, expanded and disabled state.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Accordion Items |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "let items = Array.from(root.querySelectorAll('.accordion-item, .accordion__item, details.accordion, [data-accordion-item]')); "
            "if (!items.length) { items = Array.from(root.querySelectorAll('.accordion-header, .accordion-button, [data-accordion-header]')); } "
            "return items.map((item, index) => { const button = item.querySelector ? (item.querySelector('button, .accordion-header, .accordion-button, summary') || item) : item; "
            "const panel = item.querySelector ? item.querySelector('.accordion-panel, .accordion-collapse, .accordion-body, [role=region]') : null; "
            "const expanded = item.hasAttribute('open') || button.getAttribute('aria-expanded') === 'true' || (panel && !panel.hidden && window.getComputedStyle(panel).display !== 'none'); "
            "return { index: index, title: String(button.innerText || button.textContent || '').replace(/\\s+/g, ' ').trim(), "
            "expanded: Boolean(expanded), disabled: Boolean(button.disabled) || button.getAttribute('aria-disabled') === 'true', id: item.id || '' }; }); }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture Pagination State")
    def generic_capture_pagination_state(self, container_locator=None):
        """Returns current page, page links and previous/next availability for pagination.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Dictionary of captured values.

        Example:
        | ${result}= | Generic Capture Pagination State |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "const container = root.matches && root.matches('.pagination, .pager, .paging, [role=navigation], nav') ? root : "
            "(root.querySelector('.pagination, .pager, .paging, [role=navigation][aria-label*=pagination i], nav[aria-label*=page i]') || root); "
            "const items = Array.from(container.querySelectorAll('a, button, [role=button], .page-item')).filter((el) => el.innerText || el.textContent); "
            "const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "const current = items.find((el) => el.getAttribute('aria-current') === 'page' || el.classList.contains('active') || el.classList.contains('current')); "
            "const prev = items.find((el) => { const label = String(el.getAttribute('aria-label') || '').toLowerCase(); const rel = String(el.getAttribute('rel') || '').toLowerCase(); const text = clean(el.innerText || el.textContent).toLowerCase(); return rel === 'prev' || label.includes('prev') || label.includes('previous') || text === 'prev' || text === 'previous' || text === '\\u2039' || text === '\\u00ab' || text.includes('\\u0627\\u0644\\u0633\\u0627\\u0628\\u0642'); }); "
            "const next = items.find((el) => { const label = String(el.getAttribute('aria-label') || '').toLowerCase(); const rel = String(el.getAttribute('rel') || '').toLowerCase(); const text = clean(el.innerText || el.textContent).toLowerCase(); return rel === 'next' || label.includes('next') || text === 'next' || text === 'next page' || text === '\\u203a' || text === '\\u00bb' || text.includes('\\u0627\\u0644\\u062a\\u0627\\u0644\\u064a'); }); "
            "const isDisabled = (el) => !el || Boolean(el.disabled) || el.getAttribute('aria-disabled') === 'true' || (el.classList && (el.classList.contains('disabled') || el.classList.contains('is-disabled'))); "
            "const pages = items.map((el) => clean(el.innerText || el.textContent)).filter((text) => text !== ''); "
            "return { current_page: current ? clean(current.innerText || current.textContent) : null, pages: pages, pages_count: pages.length, "
            "has_previous: Boolean(prev) && !isDisabled(prev), has_next: Boolean(next) && !isDisabled(next), "
            "previous_disabled: !prev || isDisabled(prev), next_disabled: !next || isDisabled(next) }; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return dict(result or {})


    @keyword("Generic Capture Chip Texts")
    def generic_capture_chip_texts(self, container_locator=None):
        """Returns visible chip/tag texts in DOM order.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Chip Texts |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "const selector = '.chip, .chips .chip, [data-chip], [class*=chip i], .tag, [data-tag]'; "
            "const seen = new Set(); const out = []; Array.from(root.querySelectorAll(selector)).forEach((el) => { "
            "const style = window.getComputedStyle(el); const rect = el.getBoundingClientRect(); if (style.display === 'none' || style.visibility === 'hidden' || rect.width === 0 || rect.height === 0) { return; } "
            "const text = String(el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim(); if (text && !seen.has(text)) { seen.add(text); out.push(text); } }); return out; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return [str(item) for item in (result or [])]


    @keyword("Generic Select Accordion By Index")
    def generic_select_accordion_by_index(self, index=0, container_locator=None):
        """Clicks an accordion header by zero-based index (negative counts from the end).

        Arguments:
        - ``index`` (default ``0``): Zero-based tab or chip index; negative values count from the end where supported.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Select Accordion By Index |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "let items = Array.from(root.querySelectorAll('.accordion-item, .accordion__item, details.accordion, [data-accordion-item]')); "
            "if (!items.length) { items = Array.from(root.querySelectorAll('.accordion-header, .accordion-button, [data-accordion-header]')); } "
            "if (!items.length) { return false; } let idx = Number(arg[0]); if (idx < 0) { idx += items.length; } if (idx < 0 || idx >= items.length) { return false; } "
            "const item = items[idx]; const header = item.querySelector ? (item.querySelector('.accordion-header, .accordion-button, button, summary') || item) : item; "
            "if (header.disabled || header.getAttribute('aria-disabled') === 'true') { return false; } "
            "header.scrollIntoView({block: 'center'}); header.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[int(index)], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Accordion item at index {index} was not found or is disabled")
        return True


    @keyword("Generic Collapse All Accordions")
    def generic_collapse_all_accordions(self, container_locator=None):
        """Collapses all expanded accordion items and returns the number collapsed.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Collapse All Accordions |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "let items = Array.from(root.querySelectorAll('.accordion-item, .accordion__item, details.accordion, [data-accordion-item], details')); "
            "if (!items.length) { items = Array.from(root.querySelectorAll('.accordion-header, .accordion-button, [data-accordion-header]')); } "
            "let collapsed = 0; items.forEach((item) => { const header = item.querySelector ? (item.querySelector('button, .accordion-header, .accordion-button, summary') || item) : item; "
            "const expanded = item.hasAttribute('open') || header.getAttribute('aria-expanded') === 'true'; if (!expanded) { return; } "
            "if (String(item.tagName || '').toLowerCase() === 'details') { item.removeAttribute('open'); } else { header.click(); } collapsed += 1; }); return collapsed; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return int(result or 0)


    @keyword("Generic Expand All Accordions")
    def generic_expand_all_accordions(self, container_locator=None):
        """Expands all collapsed accordion items and returns the number expanded.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Expand All Accordions |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "let items = Array.from(root.querySelectorAll('.accordion-item, .accordion__item, details.accordion, [data-accordion-item], details')); "
            "if (!items.length) { items = Array.from(root.querySelectorAll('.accordion-header, .accordion-button, [data-accordion-header]')); } "
            "let expanded = 0; items.forEach((item) => { const header = item.querySelector ? (item.querySelector('button, .accordion-header, .accordion-button, summary') || item) : item; "
            "const isExpanded = item.hasAttribute('open') || header.getAttribute('aria-expanded') === 'true'; if (isExpanded) { return; } "
            "if (String(item.tagName || '').toLowerCase() === 'details') { item.setAttribute('open', ''); } else { header.click(); } expanded += 1; }); return expanded; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return int(result or 0)


    @keyword("Generic Capture Selected Tab Index")
    def generic_capture_selected_tab_index(self, container_locator=None):
        """Returns the index of the selected in-page tab, or -1 when none is selected.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Integer count or index.

        Example:
        | ${result}= | Generic Capture Selected Tab Index |
        """
        tabs = self.generic_capture_tabs(container_locator)
        for tab in tabs:
            if tab.get("selected"):
                return int(tab.get("index", -1))
        return -1


    @keyword("Generic Select Chip By Index")
    def generic_select_chip_by_index(self, index=0, container_locator=None):
        """Clicks a chip/tag element by zero-based index (negative counts from the end).

        Arguments:
        - ``index`` (default ``0``): Zero-based tab or chip index; negative values count from the end where supported.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Boolean ``True`` when the chip was clicked.

        Example:
        | ${result}= | Generic Select Chip By Index |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "const selector = '.chip, .chips .chip, [data-chip], [class*=chip i], .tag, [data-tag]'; "
            "const chips = Array.from(root.querySelectorAll(selector)); if (!chips.length) { return false; } "
            "let idx = Number(arg[0]); if (idx < 0) { idx += chips.length; } if (idx < 0 || idx >= chips.length) { return false; } "
            "const chip = chips[idx]; if (chip.getAttribute('aria-disabled') === 'true') { return false; } "
            "chip.scrollIntoView({block: 'center'}); chip.click(); return true; }"
        )
        ok = self.web.evaluate_javascript(locator, script, arg=[int(index)], all_elements=False)
        if not self._bool(ok):
            self._fail(f"Chip at index {index} was not found or is disabled")
        return True


    @keyword("Generic Capture Stepper Current Step")
    def generic_capture_stepper_current_step(self, container_locator=None):
        """Returns index and text of the active stepper/wizard step, or an empty dict.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Dictionary with ``index``, ``text`` and ``total`` for the active step, or an empty dictionary when none is active.

        Example:
        | ${result}= | Generic Capture Stepper Current Step |
        """
        locator = self._strip_locator(container_locator) if container_locator else "body"
        script = (
            "(elements,arg)=>{ const root = elements || document; "
            "let steps = Array.from(root.querySelectorAll('.stepper .step, .stepper-step, .wizard-step, [data-step]')); "
            "if (!steps.length) { steps = Array.from(root.querySelectorAll('.steps li, .steps .step')); } "
            "for (let index = 0; index < steps.length; index++) { const step = steps[index]; "
            "if (step.classList.contains('active') || step.classList.contains('current') || step.getAttribute('aria-current') === 'step' || step.getAttribute('aria-selected') === 'true') { "
            "return { index: index, text: String(step.innerText || step.textContent || '').replace(/\\s+/g, ' ').trim(), total: steps.length }; } } return {}; }"
        )
        result = self.web.evaluate_javascript(locator, script, all_elements=False)
        return dict(result or {})



    @keyword("Generic Close Modal If Visible")
    def generic_close_modal_if_visible(self):
        """Closes the active visible modal/dialog if one exists, otherwise returns False.

        Arguments:
        No arguments.

        Returns:
        Boolean ``True`` when a visible modal was found and its close action clicked, otherwise ``False``.

        Example:
        | ${result}= | Generic Close Modal If Visible |
        """
        script = (
            "(elements,arg)=>{ const modal = document.querySelector('[role=dialog], dialog[open], .modal.show, .modal.in, .modal.open, .modal'); "
            "if (!modal) { return false; } const style = window.getComputedStyle(modal); const rect = modal.getBoundingClientRect(); "
            "if (style.display === 'none' || style.visibility === 'hidden' || rect.width === 0 || rect.height === 0) { return false; } "
            "const close = modal.querySelector('[aria-label*=close i], .btn-close, .close, button[data-dismiss=dialog], button[data-dismiss=modal]'); "
            "if (close) { close.click(); return true; } const buttons = Array.from(modal.querySelectorAll('button')); "
            "const fallback = buttons.find((b) => ['x', '×', 'close', 'cancel'].includes(String(b.innerText || b.textContent || '').trim().toLowerCase())); "
            "if (fallback) { fallback.click(); return true; } return false; }"
        )
        return self._bool(self.web.evaluate_javascript("body", script, all_elements=False))

    @keyword("Generic Dismiss All Alert Banners")
    def generic_dismiss_all_alert_banners(self):
        """Clicks the close button of every visible alert/toast banner on the page.

        Arguments:
        No arguments.

        Returns:
        Integer number of alert banners closed.

        Example:
        | ${result}= | Generic Dismiss All Alert Banners |
        """
        script = (
            "(elements,arg)=>{ const banners = Array.from(document.querySelectorAll('[role=alert], .alert, .toast, .notification, .snackbar')); "
            "let closed = 0; banners.forEach((banner) => { const close = banner.querySelector('[aria-label*=close i], .btn-close, .close, button'); "
            "if (close) { close.click(); closed += 1; } }); return closed; }"
        )
        result = self.web.evaluate_javascript("body", script, all_elements=False)
        return int(result or 0)



    @keyword("Generic Capture Alert Banner Count")
    def generic_capture_alert_banner_count(self):
        """Returns the number of visible alert/toast banners on the page.

        Arguments:
        No arguments.

        Returns:
        Integer count of visible alert banners.

        Example:
        | ${result}= | Generic Capture Alert Banner Count |
        """
        script = (
            "(elements,arg)=>{ const banners = Array.from(document.querySelectorAll('[role=alert], .alert, .toast, .notification, .snackbar')); "
            "return banners.filter((banner) => { const style = window.getComputedStyle(banner); const rect = banner.getBoundingClientRect(); "
            "return style.display !== 'none' && style.visibility !== 'hidden' && Number(style.opacity || 1) > 0 && rect.width > 0 && rect.height > 0; }).length; }"
        )
        result = self.web.evaluate_javascript("body", script, all_elements=False)
        return int(result or 0)



    @keyword("Generic Capture Accordion Expanded Count")
    def generic_capture_accordion_expanded_count(self, container_locator=None):
        """Returns the number of currently expanded accordion items.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.

        Returns:
        Integer count of expanded accordion items.

        Example:
        | ${result}= | Generic Capture Accordion Expanded Count |
        """
        items = self.generic_capture_accordion_items(container_locator)
        return sum(1 for item in items if item.get("expanded"))



    @keyword("Generic Capture Modal Count")
    def generic_capture_modal_count(self):
        """Returns the number of visible open modals/dialogs.

        Arguments:
        No arguments.

        Returns:
        Integer count of visible open dialogs/modals.

        Example:
        | ${result}= | Generic Capture Modal Count |
        """
        return len(self.generic_capture_open_dialogs())



    @keyword("Generic Capture Accordion Collapsed Count")
    def generic_capture_accordion_collapsed_count(self, container_locator=None):
        """Returns the number of currently collapsed accordion items.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.

        Returns:
        Integer count of collapsed accordion items.

        Example:
        | ${result}= | Generic Capture Accordion Collapsed Count |
        """
        items = self.generic_capture_accordion_items(container_locator)
        return sum(1 for item in items if not item.get("expanded"))



    @keyword("Generic Capture Accordion Titles")
    def generic_capture_accordion_titles(self, container_locator=None):
        """Returns the titles of all accordion items in DOM order.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.

        Returns:
        List of accordion title strings.

        Example:
        | ${result}= | Generic Capture Accordion Titles |
        """
        items = self.generic_capture_accordion_items(container_locator)
        return [str(item.get("title", "")) for item in items]



    @keyword("Generic Capture Expanded Accordion Titles")
    def generic_capture_expanded_accordion_titles(self, container_locator=None):
        """Returns the titles of expanded accordion items in DOM order.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.

        Returns:
        List of expanded accordion title strings.

        Example:
        | ${result}= | Generic Capture Expanded Accordion Titles |
        """
        items = self.generic_capture_accordion_items(container_locator)
        return [str(item.get("title", "")) for item in items if item.get("expanded")]

    @keyword("Generic Capture Chip Count")
    def generic_capture_chip_count(self, container_locator=None):
        """Returns the number of visible chips/tags on the page or inside a container.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Integer count of visible chips.

        Example:
        | ${result}= | Generic Capture Chip Count |
        """
        return len(self.generic_capture_chip_texts(container_locator))



    @keyword("Generic Capture Breadcrumb Count")
    def generic_capture_breadcrumb_count(self):
        """Returns the number of breadcrumb items on the page.

        Arguments:
        No arguments.

        Returns:
        Integer count of breadcrumb items.

        Example:
        | ${result}= | Generic Capture Breadcrumb Count |
        """
        return len(self.generic_capture_breadcrumb_texts())

    @keyword("Generic Capture Stepper Step Count")
    def generic_capture_stepper_step_count(self, container_locator=None):
        """Returns the number of stepper/wizard steps, optionally scoped to a container.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Integer count of stepper steps.

        Example:
        | ${result}= | Generic Capture Stepper Step Count |
        """
        return len(self.generic_capture_stepper_steps(container_locator))



    @keyword("Generic Capture Toast Count")
    def generic_capture_toast_count(self):
        """Returns the number of visible toast/snackbar messages.

        Arguments:
        No arguments.

        Returns:
        Integer count of visible toast messages.

        Example:
        | ${result}= | Generic Capture Toast Count |
        """
        return len(self.generic_capture_toast_messages())

    @keyword("Generic Capture Modal Button Count")
    def generic_capture_modal_button_count(self, modal_locator=None):
        """Returns the number of buttons in a modal or the first open dialog.

        Arguments:
        - ``modal_locator`` (default ``None``): Optional modal locator used to scope the search.

        Returns:
        Integer count of modal buttons.

        Example:
        | ${result}= | Generic Capture Modal Button Count |
        """
        return len(self.generic_capture_modal_buttons(modal_locator))



    @keyword("Generic Capture Modal Button Texts")
    def generic_capture_modal_button_texts(self, modal_locator=None):
        """Returns the text of each button in a modal or the first open dialog.

        Arguments:
        - ``modal_locator`` (default ``None``): Optional modal locator used to scope the search.

        Returns:
        List of modal button text strings.

        Example:
        | ${result}= | Generic Capture Modal Button Texts |
        """
        buttons = self.generic_capture_modal_buttons(modal_locator)
        return [str(button.get("text", "")) for button in buttons]

    @keyword("Generic Capture Active Stepper Step Text")
    def generic_capture_active_stepper_step_text(self, container_locator=None):
        """Returns the text of the active stepper/wizard step, or an empty string.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.

        Returns:
        Text of the active step, or an empty string when none is marked active.

        Example:
        | ${result}= | Generic Capture Active Stepper Step Text |
        """
        steps = self.generic_capture_stepper_steps(container_locator)
        active = next((step for step in steps if step.get("active")), None)
        return str(active.get("text", "")) if active else ""



    @keyword("Generic Capture Modal Titles")
    def generic_capture_modal_titles(self):
        """Returns the title text of all open modals/dialogs.

        Arguments:
        No arguments.

        Returns:
        List of modal title strings in DOM order.

        Example:
        | ${result}= | Generic Capture Modal Titles |
        """
        script = (
            "(elements,arg)=>{ const modals = Array.from(document.querySelectorAll('[role=dialog], dialog[open], .modal.show, .modal.in, .modal.open')); "
            "const clean = (v) => String(v || '').replace(/\\s+/g, ' ').trim(); "
            "return modals.map((modal) => { const heading = modal.querySelector('h1, h2, h3, h4, h5, h6, .modal-title, [role=heading]'); "
            "if (heading) { return clean(heading.innerText || heading.textContent || ''); } return clean(modal.innerText || modal.textContent || '').slice(0, 120); })"
            ".filter((title) => title !== ''); }"
        )
        result = self.web.evaluate_javascript("body", script, all_elements=False)
        return [str(item) for item in (result or [])]

    @keyword("Generic Capture Modal Title Count")
    def generic_capture_modal_title_count(self):
        """Returns the number of open modals/dialogs that expose title text.

        Arguments:
        No arguments.

        Returns:
        Integer count of modal titles.

        Example:
        | ${result}= | Generic Capture Modal Title Count |
        """
        return len(self.generic_capture_modal_titles())



    @keyword("Generic Capture Selected Tab Text")
    def generic_capture_selected_tab_text(self, container_locator=None):
        """Returns the text of the selected in-page tab, or an empty string when none is selected.

        Arguments:
        - ``container_locator`` (default ``None``): Optional container locator used to scope the tabs.

        Returns:
        Text of the selected tab, or an empty string.

        Example:
        | ${result}= | Generic Capture Selected Tab Text |
        """
        tabs = self.generic_capture_tabs(container_locator)
        selected = next((tab for tab in tabs if tab.get("selected")), None)
        return str(selected.get("text", "")) if selected else ""

    @keyword("Generic Capture Last Toast Message")
    def generic_capture_last_toast_message(self):
        """Returns the last visible toast/snackbar message text, or an empty string.

        Arguments:
        No arguments.

        Returns:
        Last toast message string, or an empty string when none are visible.

        Example:
        | ${result}= | Generic Capture Last Toast Message |
        """
        messages = self.generic_capture_toast_messages()
        return str(messages[-1]) if messages else ""

    @keyword("Generic Assert Accordion Expanded")
    def generic_assert_accordion_expanded(self, title_text, container_locator=None, exact=False, fail_on_error=True):
        """Asserts an accordion item with the given title is expanded.

        Arguments:
        - ``title_text`` (required): Visible accordion title text to locate.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``exact`` (default ``False``): When ``True``, require exact normalized title matching; ``False`` allows substring matching.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the matching accordion item is expanded.

        Example:
        | ${result}= | Generic Assert Accordion Expanded | Shipping details |
        """
        needle = " ".join(str(title_text).split()).lower()
        matched = None
        for item in self.generic_capture_accordion_items(container_locator):
            title = " ".join(str(item.get("title", "")).split()).lower()
            if (title == needle) if self._bool(exact) else (needle in title):
                matched = item
                break
        if matched is None:
            ok = False
            message = f"Accordion with title '{title_text}' was not found"
        else:
            ok = bool(matched.get("expanded"))
            message = f"Accordion '{matched.get('title')}' was not expanded"
        if not ok and self._bool(fail_on_error):
            self._fail(message)
        return ok

    @keyword("Generic Assert Accordion Collapsed")
    def generic_assert_accordion_collapsed(self, title_text, container_locator=None, exact=False, fail_on_error=True):
        """Asserts an accordion item with the given title is collapsed.

        Arguments:
        - ``title_text`` (required): Visible accordion title text to locate.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``exact`` (default ``False``): When ``True``, require exact normalized title matching; ``False`` allows substring matching.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the matching accordion item is collapsed.

        Example:
        | ${result}= | Generic Assert Accordion Collapsed | Returns policy |
        """
        needle = " ".join(str(title_text).split()).lower()
        matched = None
        for item in self.generic_capture_accordion_items(container_locator):
            title = " ".join(str(item.get("title", "")).split()).lower()
            if (title == needle) if self._bool(exact) else (needle in title):
                matched = item
                break
        if matched is None:
            ok = False
            message = f"Accordion with title '{title_text}' was not found"
        else:
            ok = not bool(matched.get("expanded"))
            message = f"Accordion '{matched.get('title')}' was expanded, expected collapsed"
        if not ok and self._bool(fail_on_error):
            self._fail(message)
        return ok

    @keyword("Generic Assert Modal Visible")
    def generic_assert_modal_visible(self, fail_on_error=True):
        """Asserts a modal/dialog is currently visible.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a visible modal/dialog is present.

        Example:
        | ${result}= | Generic Assert Modal Visible |
        """
        ok = self._bool(self.web.evaluate_javascript("body", self._modal_visible_js(), all_elements=False))
        if not ok and self._bool(fail_on_error):
            self._fail("No visible modal/dialog was found")
        return ok

    @keyword("Generic Assert Accordion Item Exists")
    def generic_assert_accordion_item_exists(self, title_text, container_locator=None, exact=False, fail_on_error=True):
        """Asserts an accordion item with the given title exists.

        Arguments:
        - ``title_text`` (required): Visible accordion title text to locate.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the search.
        - ``exact`` (default ``False``): When ``True``, require exact normalized title matching; ``False`` allows substring matching.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a matching accordion item exists.

        Example:
        | ${result}= | Generic Assert Accordion Item Exists | Shipping details |
        """
        needle = " ".join(str(title_text).split()).lower()
        found = False
        for item in self.generic_capture_accordion_items(container_locator):
            title = " ".join(str(item.get("title", "")).split()).lower()
            if (title == needle) if self._bool(exact) else (needle in title):
                found = True
                break
        if not found and self._bool(fail_on_error):
            self._fail(f"Accordion with title '{title_text}' was not found")
        return found

    @keyword("Generic Capture Modal By Title")
    def generic_capture_modal_by_title(self, title_text, exact=False):
        """Returns metadata for the first visible modal whose title matches the given text.

        Arguments:
        - ``title_text`` (required): Visible modal title text to locate.
        - ``exact`` (default ``False``): When ``True``, require exact normalized title matching; ``False`` allows substring matching.

        Returns:
        Dictionary with keys ``index``, ``tag``, ``id``, ``role``, ``title``, ``text``, ``buttons_count``, ``open``, or an empty dictionary when no modal matches.

        Example:
        | ${result}= | Generic Capture Modal By Title | Confirm |
        """
        needle = " ".join(str(title_text).split()).lower()
        for dialog in self.generic_capture_open_dialogs():
            title = " ".join(str(dialog.get("title", "")).split()).lower()
            if (title == needle) if self._bool(exact) else (needle in title):
                return dict(dialog)
        return {}

    @keyword("Generic Assert Modal Not Visible")
    def generic_assert_modal_not_visible(self, fail_on_error=True):
        """Asserts no modal/dialog is currently visible.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no visible modal/dialog is present.

        Example:
        | ${result}= | Generic Assert Modal Not Visible |
        """
        visible = self._bool(self.web.evaluate_javascript("body", self._modal_visible_js(), all_elements=False))
        ok = not visible
        if not ok and self._bool(fail_on_error):
            self._fail("A modal/dialog is still visible")
        return ok

    @keyword("Generic Assert Toast Visible")
    def generic_assert_toast_visible(self, toast_text=None, fail_on_error=True):
        """Asserts at least one toast/snackbar is visible, optionally containing the given text.

        Arguments:
        - ``toast_text`` (default ``None``): Optional text that must appear in a visible toast.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a matching visible toast exists.

        Example:
        | ${result}= | Generic Assert Toast Visible | Saved |
        """
        messages = self.generic_capture_toast_messages()
        if toast_text is None:
            ok = len(messages) > 0
        else:
            needle = " ".join(str(toast_text).split()).lower()
            ok = any(needle in " ".join(str(item).split()).lower() for item in messages)
        if not ok and self._bool(fail_on_error):
            self._fail(f"No visible toast matched '{toast_text}' (visible toasts: {messages})")
        return ok

    @keyword("Generic Assert Toast Not Visible")
    def generic_assert_toast_not_visible(self, fail_on_error=True):
        """Asserts no toast/snackbar is currently visible.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no visible toast is present.

        Example:
        | ${result}= | Generic Assert Toast Not Visible |
        """
        messages = self.generic_capture_toast_messages()
        ok = len(messages) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Visible toast(s) found: {messages}")
        return ok

    @keyword("Generic Assert Toast Count At Least")
    def generic_assert_toast_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts at least the minimum number of toast/snackbar messages are visible.

        Arguments:
        - ``minimum_count`` (required): Minimum number of visible toasts required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the visible toast count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Toast Count At Least | 1 |
        """
        actual = len(self.generic_capture_toast_messages())
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} visible toast(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Toast Count At Most")
    def generic_assert_toast_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts at most the maximum number of toast/snackbar messages are visible.

        Arguments:
        - ``maximum_count`` (required): Maximum number of visible toasts allowed.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the visible toast count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Toast Count At Most | 1 |
        """
        actual = len(self.generic_capture_toast_messages())
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} visible toast(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Alert Banner Visible")
    def generic_assert_alert_banner_visible(self, alert_text=None, fail_on_error=True):
        """Asserts at least one alert banner is visible, optionally containing the given text.

        Arguments:
        - ``alert_text`` (default ``None``): Optional text that must appear in a visible alert banner.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a matching visible alert banner exists.

        Example:
        | ${result}= | Generic Assert Alert Banner Visible | Saved |
        """
        banners = self.generic_capture_alert_banner_texts()
        if alert_text is None:
            ok = len(banners) > 0
        else:
            needle = " ".join(str(alert_text).split()).lower()
            ok = any(needle in " ".join(str(item).split()).lower() for item in banners)
        if not ok and self._bool(fail_on_error):
            self._fail(f"No visible alert banner matched '{alert_text}' (visible banners: {banners})")
        return ok

    @keyword("Generic Assert Alert Banner Not Visible")
    def generic_assert_alert_banner_not_visible(self, fail_on_error=True):
        """Asserts no alert banner is currently visible.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no visible alert banner is present.

        Example:
        | ${result}= | Generic Assert Alert Banner Not Visible |
        """
        banners = self.generic_capture_alert_banner_texts()
        ok = len(banners) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Visible alert banner(s) found: {banners}")
        return ok

    @keyword("Generic Capture Alert Banner By Text")
    def generic_capture_alert_banner_by_text(self, text, exact=False, ignore_case=True):
        """Returns the first visible alert banner text matching the given text, or an empty string.

        Arguments:
        - ``text`` (required): Alert banner text or fragment to find.
        - ``exact`` (default ``False``): When ``True``, require exact normalized matching; ``False`` allows substring matching.
        - ``ignore_case`` (default ``True``): When ``True``, compare case-insensitively.

        Returns:
        Matching alert banner text, or an empty string when none matches.

        Example:
        | ${result}= | Generic Capture Alert Banner By Text | Saved |
        """
        needle = " ".join(str(text).split())
        needle_key = needle.lower() if self._bool(ignore_case) else needle
        for banner in self.generic_capture_alert_banner_texts():
            candidate = " ".join(str(banner).split())
            key = candidate.lower() if self._bool(ignore_case) else candidate
            if (key == needle_key) if self._bool(exact) else (needle_key in key):
                return candidate
        return ""

    @keyword("Generic Assert Modal Title Not Empty")
    def generic_assert_modal_title_not_empty(self, fail_on_error=True):
        """Asserts a visible modal is present and has a non-empty title.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a visible modal with non-empty title exists.

        Example:
        | ${result}= | Generic Assert Modal Title Not Empty |
        """
        title = self.generic_capture_modal_title()
        ok = str(title or "").strip() != ""
        if not ok and self._bool(fail_on_error):
            self._fail("Visible modal title was empty or no modal was found")
        return ok

    @keyword("Generic Capture Toast By Text")
    def generic_capture_toast_by_text(self, toast_text, exact=False, ignore_case=True):
        """Returns the first visible toast message matching the given text, or an empty string.

        Arguments:
        - ``toast_text`` (required): Toast text or fragment to find.
        - ``exact`` (default ``False``): When ``True``, require exact normalized matching; ``False`` allows substring matching.
        - ``ignore_case`` (default ``True``): When ``True``, compare case-insensitively.

        Returns:
        Matching toast message text, or an empty string when none matches.

        Example:
        | ${result}= | Generic Capture Toast By Text | Saved |
        """
        needle = " ".join(str(toast_text).split())
        needle_key = needle.lower() if self._bool(ignore_case) else needle
        for message in self.generic_capture_toast_messages():
            candidate = " ".join(str(message).split())
            key = candidate.lower() if self._bool(ignore_case) else candidate
            if (key == needle_key) if self._bool(exact) else (needle_key in key):
                return candidate
        return ""

    @keyword("Generic Assert Modal Has Button")
    def generic_assert_modal_has_button(self, button_text, exact=False, fail_on_error=True):
        """Asserts a modal/dialog button with the given text exists.

        Arguments:
        - ``button_text`` (required): Visible button text to locate inside a modal.
        - ``exact`` (default ``False``): When ``True``, require exact normalized matching; ``False`` allows substring matching.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a matching modal button exists.

        Example:
        | ${result}= | Generic Assert Modal Has Button | Confirm |
        """
        needle = " ".join(str(button_text).split()).lower()
        found = False
        for button in self.generic_capture_modal_buttons():
            label = " ".join(str(button.get("text", "")).split()).lower()
            if (label == needle) if self._bool(exact) else (needle in label):
                found = True
                break
        if not found and self._bool(fail_on_error):
            self._fail(f"No modal button matched '{button_text}'")
        return found

    @keyword("Generic Assert Modal Button Disabled")
    def generic_assert_modal_button_disabled(self, button_text, exact=False, fail_on_error=True):
        """Asserts a modal button matching the given text exists and is disabled.

        Arguments:
        - ``button_text`` (required): Visible button text to locate inside a modal.
        - ``exact`` (default ``False``): When ``True``, require exact normalized matching; ``False`` allows substring matching.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a matching modal button exists and is disabled.

        Example:
        | ${result}= | Generic Assert Modal Button Disabled | Submit |
        """
        needle = " ".join(str(button_text).split()).lower()
        match = None
        for button in self.generic_capture_modal_buttons():
            label = " ".join(str(button.get("text", "")).split()).lower()
            if (label == needle) if self._bool(exact) else (needle in label):
                match = button
                break
        if match is None:
            if self._bool(fail_on_error):
                self._fail(f"No modal button matched '{button_text}'")
            return False
        ok = bool(match.get("disabled"))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal button '{button_text}' is enabled, expected disabled")
        return ok

    @keyword("Generic Assert Modal Button Enabled")
    def generic_assert_modal_button_enabled(self, button_text, exact=False, fail_on_error=True):
        """Asserts a modal button matching the given text exists and is enabled.

        Arguments:
        - ``button_text`` (required): Visible button text to locate inside a modal.
        - ``exact`` (default ``False``): When ``True``, require exact normalized matching; ``False`` allows substring matching.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a matching modal button exists and is enabled.

        Example:
        | ${result}= | Generic Assert Modal Button Enabled | Confirm |
        """
        needle = " ".join(str(button_text).split()).lower()
        match = None
        for button in self.generic_capture_modal_buttons():
            label = " ".join(str(button.get("text", "")).split()).lower()
            if (label == needle) if self._bool(exact) else (needle in label):
                match = button
                break
        if match is None:
            if self._bool(fail_on_error):
                self._fail(f"No modal button matched '{button_text}'")
            return False
        ok = not bool(match.get("disabled"))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal button '{button_text}' is disabled, expected enabled")
        return ok

    @keyword("Generic Assert Toast Count Equals")
    def generic_assert_toast_count_equals(self, expected_count, fail_on_error=True):
        """Asserts the number of visible toast/snackbar messages equals the expected count.

        Arguments:
        - ``expected_count`` (required): Exact expected number of visible toasts.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the visible toast count matches.

        Example:
        | ${result}= | Generic Assert Toast Count Equals | 1 |
        """
        actual = len(self.generic_capture_toast_messages())
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} visible toast(s), expected exactly {expected_count}")
        return ok

    @keyword("Generic Assert Alert Banner Count Equals")
    def generic_assert_alert_banner_count_equals(self, expected_count, fail_on_error=True):
        """Asserts the number of visible alert banners equals the expected count.

        Arguments:
        - ``expected_count`` (required): Exact expected number of visible alert banners.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the visible alert banner count matches.

        Example:
        | ${result}= | Generic Assert Alert Banner Count Equals | 1 |
        """
        actual = len(self.generic_capture_alert_banner_texts())
        ok = actual == int(expected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} visible alert banner(s), expected exactly {expected_count}")
        return ok

    @keyword("Generic Assert Toast Message Contains")
    def generic_assert_toast_message_contains(self, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts at least one visible toast/snackbar message contains the expected text.

        Arguments:
        - ``expected_text`` (required): Substring expected in a visible toast message.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a visible toast message contains the text.

        Example:
        | ${result}= | Generic Assert Toast Message Contains | Saved |
        """
        messages = self.generic_capture_toast_messages()
        needle = str(expected_text)
        if self._bool(ignore_case):
            ok = any(needle.lower() in str(message).lower() for message in messages)
        else:
            ok = any(needle in str(message) for message in messages)
        if not ok and self._bool(fail_on_error):
            self._fail(f"No visible toast message contained '{expected_text}'. Toast messages: {messages}")
        return ok

    @keyword("Generic Assert Alert Banner Text Not Contains")
    def generic_assert_alert_banner_text_not_contains(self, unexpected_text, ignore_case=False, fail_on_error=True):
        """Asserts no visible alert banner text contains the unexpected text.

        Arguments:
        - ``unexpected_text`` (required): Substring that must not appear in any visible alert banner.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no visible alert banner contains the text.

        Example:
        | ${result}= | Generic Assert Alert Banner Text Not Contains | Session expired |
        """
        texts = self.generic_capture_alert_banner_texts()
        needle = str(unexpected_text)
        if self._bool(ignore_case):
            ok = all(needle.lower() not in str(text).lower() for text in texts)
        else:
            ok = all(needle not in str(text) for text in texts)
        if not ok and self._bool(fail_on_error):
            self._fail(f"A visible alert banner contained '{unexpected_text}'. Alert banners: {texts}")
        return ok

    @keyword("Generic Assert Modal Title Contains")
    def generic_assert_modal_title_contains(self, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts the visible modal/dialog title contains the expected text.

        Arguments:
        - ``expected_text`` (required): Substring expected in the modal title.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the modal title contains the expected text.

        Example:
        | ${result}= | Generic Assert Modal Title Contains | Confirm |
        """
        title = str(self.generic_capture_modal_title() or "")
        needle = str(expected_text)
        ok = needle.lower() in title.lower() if self._bool(ignore_case) else needle in title
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal title was '{title}', expected to contain '{expected_text}'")
        return ok

    @keyword("Generic Assert Accordion Count At Least")
    def generic_assert_accordion_count_at_least(self, minimum_count, container_locator=None, fail_on_error=True):
        """Asserts the page contains at least the minimum number of accordion items.

        Arguments:
        - ``minimum_count`` (required): Minimum number of accordion items required.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the accordion item count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Accordion Count At Least | 1 |
        """
        actual = len(self.generic_capture_accordion_items(container_locator))
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} accordion item(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Modal Title Not Contains")
    def generic_assert_modal_title_not_contains(self, unexpected_text, ignore_case=False, fail_on_error=True):
        """Asserts the visible modal/dialog title does not contain the unexpected text.

        Arguments:
        - ``unexpected_text`` (required): Substring that must not appear in the modal title.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the modal title does not contain the text.

        Example:
        | ${result}= | Generic Assert Modal Title Not Contains | Error |
        """
        title = str(self.generic_capture_modal_title() or "")
        needle = str(unexpected_text)
        ok = needle.lower() not in title.lower() if self._bool(ignore_case) else needle not in title
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal title was '{title}', expected not to contain '{unexpected_text}'")
        return ok

    @keyword("Generic Assert Alert Banner Count At Least")
    def generic_assert_alert_banner_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts at least the minimum number of visible alert banners are shown.

        Arguments:
        - ``minimum_count`` (required): Minimum number of visible alert banners required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the visible alert banner count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Alert Banner Count At Least | 1 |
        """
        actual = len(self.generic_capture_alert_banner_texts())
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} visible alert banner(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Modal Title Starts With")
    def generic_assert_modal_title_starts_with(self, title_prefix, ignore_case=False, fail_on_error=True):
        """Asserts the visible modal/dialog title starts with the expected prefix.

        Arguments:
        - ``title_prefix`` (required): Prefix expected at the start of the modal title.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the modal title starts with the prefix.

        Example:
        | ${result}= | Generic Assert Modal Title Starts With | Confirm |
        """
        title = str(self.generic_capture_modal_title() or "")
        prefix = str(title_prefix)
        ok = title.lower().startswith(prefix.lower()) if self._bool(ignore_case) else title.startswith(prefix)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal title was '{title}', expected to start with '{title_prefix}'")
        return ok

    @keyword("Generic Assert Toast Count Not Equals")
    def generic_assert_toast_count_not_equals(self, unexpected_count, fail_on_error=True):
        """Asserts the number of visible toast/snackbar messages differs from the unexpected count.

        Arguments:
        - ``unexpected_count`` (required): Visible toast count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the visible toast count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Toast Count Not Equals | 0 |
        """
        actual = len(self.generic_capture_toast_messages())
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} visible toast(s), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Modal Count At Least")
    def generic_assert_modal_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts at least the minimum number of modals/dialogs are open.

        Arguments:
        - ``minimum_count`` (required): Minimum number of open modals required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the open modal count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Modal Count At Least | 1 |
        """
        actual = int(self.generic_capture_modal_count())
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} open modal(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Toast Message Not Contains")
    def generic_assert_toast_message_not_contains(self, unexpected_text, ignore_case=False, fail_on_error=True):
        """Asserts no visible toast/snackbar message contains the unexpected text.

        Arguments:
        - ``unexpected_text`` (required): Substring that must not appear in any visible toast message.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no visible toast message contains the unexpected text.

        Example:
        | ${result}= | Generic Assert Toast Message Not Contains | Error |
        """
        messages = self.generic_capture_toast_messages()
        needle = str(unexpected_text)
        if self._bool(ignore_case):
            ok = all(needle.lower() not in str(message).lower() for message in messages)
        else:
            ok = all(needle not in str(message) for message in messages)
        if not ok and self._bool(fail_on_error):
            self._fail(f"A visible toast message contained '{unexpected_text}'. Toast messages: {messages}")
        return ok

    @keyword("Generic Assert Modal Count At Most")
    def generic_assert_modal_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts at most the maximum number of modals/dialogs are open.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of open modals.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the open modal count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Modal Count At Most | 1 |
        """
        actual = int(self.generic_capture_modal_count())
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} open modal(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Accordion Collapsed Count At Least")
    def generic_assert_accordion_collapsed_count_at_least(self, minimum_count, container_locator=None, fail_on_error=True):
        """Asserts the container has at least the minimum number of collapsed accordion items.

        Arguments:
        - ``minimum_count`` (required): Minimum number of collapsed accordion items required.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the collapsed accordion item count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Accordion Collapsed Count At Least | 1 |
        """
        actual = int(self.generic_capture_accordion_collapsed_count(container_locator))
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} collapsed accordion item(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Modal Button Count At Least")
    def generic_assert_modal_button_count_at_least(self, minimum_count, modal_locator=None, fail_on_error=True):
        """Asserts the modal has at least the minimum number of buttons.

        Arguments:
        - ``minimum_count`` (required): Minimum number of modal buttons required.
        - ``modal_locator`` (default ``None``): Optional modal locator used to scope the search.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the modal button count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Modal Button Count At Least | 1 |
        """
        actual = len(self.generic_capture_modal_buttons(modal_locator))
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal has {actual} button(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Modal Button Count At Most")
    def generic_assert_modal_button_count_at_most(self, maximum_count, modal_locator=None, fail_on_error=True):
        """Asserts the modal has at most the maximum number of buttons.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of modal buttons.
        - ``modal_locator`` (default ``None``): Optional modal locator used to scope the search.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the modal button count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Modal Button Count At Most | 4 |
        """
        actual = len(self.generic_capture_modal_buttons(modal_locator))
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal has {actual} button(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Modal Button Count Not Equals")
    def generic_assert_modal_button_count_not_equals(self, unexpected_count, modal_locator=None, fail_on_error=True):
        """Asserts the modal button count differs from the unexpected count.

        Arguments:
        - ``unexpected_count`` (required): Button count that must not match.
        - ``modal_locator`` (default ``None``): Optional modal locator used to scope the search.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the modal button count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Modal Button Count Not Equals | 0 |
        """
        actual = len(self.generic_capture_modal_buttons(modal_locator))
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal has {actual} button(s), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Modal Has No Disabled Buttons")
    def generic_assert_modal_has_no_disabled_buttons(self, modal_locator=None, fail_on_error=True):
        """Asserts the modal has no disabled buttons.

        Arguments:
        - ``modal_locator`` (default ``None``): Optional modal locator used to scope the search.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every modal button is enabled.

        Example:
        | ${result}= | Generic Assert Modal Has No Disabled Buttons |
        """
        buttons = self.generic_capture_modal_buttons(modal_locator)
        disabled = [button for button in buttons if button.get("disabled")]
        ok = len(disabled) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal has {len(disabled)} disabled button(s): {disabled}")
        return ok

    @keyword("Generic Assert Modal Title Ends With")
    def generic_assert_modal_title_ends_with(self, title_suffix, ignore_case=False, fail_on_error=True):
        """Asserts the modal title ends with the expected suffix.

        Arguments:
        - ``title_suffix`` (required): Suffix expected at the end of the modal title.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the modal title ends with the suffix.

        Example:
        | ${result}= | Generic Assert Modal Title Ends With | Action |
        """
        title = str(self.generic_capture_modal_title() or "")
        suffix = str(title_suffix)
        ok = title.lower().endswith(suffix.lower()) if self._bool(ignore_case) else title.endswith(suffix)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal title was '{title}', expected to end with '{title_suffix}'")
        return ok

    @keyword("Generic Assert Modal Title Not Ends With")
    def generic_assert_modal_title_not_ends_with(self, unexpected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts the modal title does not end with the unexpected suffix.

        Arguments:
        - ``unexpected_suffix`` (required): Suffix that must not end the modal title.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the modal title does not end with the suffix.

        Example:
        | ${result}= | Generic Assert Modal Title Not Ends With | Error |
        """
        title = str(self.generic_capture_modal_title() or "")
        suffix = str(unexpected_suffix)
        ok = not (title.lower().endswith(suffix.lower()) if self._bool(ignore_case) else title.endswith(suffix))
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal title was '{title}', expected not to end with '{unexpected_suffix}'")
        return ok

    @keyword("Generic Assert Modal Count Not Equals")
    def generic_assert_modal_count_not_equals(self, unexpected_count, fail_on_error=True):
        """Asserts the number of open modals/dialogs differs from the unexpected count.

        Arguments:
        - ``unexpected_count`` (required): Modal count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the open modal count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Modal Count Not Equals | 0 |
        """
        actual = int(self.generic_capture_modal_count())
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} open modal(s), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Accordion Count At Most")
    def generic_assert_accordion_count_at_most(self, maximum_count, container_locator=None, fail_on_error=True):
        """Asserts the page contains at most the maximum number of accordion items.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of accordion items.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the accordion item count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Accordion Count At Most | 5 |
        """
        actual = len(self.generic_capture_accordion_items(container_locator))
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} accordion item(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Alert Banner Count At Most")
    def generic_assert_alert_banner_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts the visible alert banner count is at most the maximum.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of visible alert banners.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the alert banner count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Alert Banner Count At Most | 2 |
        """
        actual = int(self.generic_capture_alert_banner_count())
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} alert banner(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Accordion Collapsed Count At Most")
    def generic_assert_accordion_collapsed_count_at_most(self, maximum_count, container_locator=None, fail_on_error=True):
        """Asserts the collapsed accordion item count is at most the maximum.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of collapsed accordion items.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the collapsed accordion count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Accordion Collapsed Count At Most | 2 |
        """
        actual = int(self.generic_capture_accordion_collapsed_count(container_locator))
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} collapsed accordion item(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Alert Banner Count Not Equals")
    def generic_assert_alert_banner_count_not_equals(self, unexpected_count, fail_on_error=True):
        """Asserts the visible alert banner count differs from the unexpected count.

        Arguments:
        - ``unexpected_count`` (required): Alert banner count that must not match.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the alert banner count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Alert Banner Count Not Equals | 0 |
        """
        actual = int(self.generic_capture_alert_banner_count())
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} alert banner(s), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Accordion Count Not Equals")
    def generic_assert_accordion_count_not_equals(self, unexpected_count, container_locator=None, fail_on_error=True):
        """Asserts the accordion item count differs from the unexpected count.

        Arguments:
        - ``unexpected_count`` (required): Accordion item count that must not match.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the accordion item count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Accordion Count Not Equals | 0 |
        """
        actual = len(self.generic_capture_accordion_items(container_locator))
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} accordion item(s), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Toast Message Equals")
    def generic_assert_toast_message_equals(self, expected_text, ignore_case=False, fail_on_error=True):
        """Asserts a visible toast/snackbar message equals the expected text.

        Arguments:
        - ``expected_text`` (required): Exact expected toast message text.
        - ``ignore_case`` (default ``False``): When ``True``, compare text case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a visible toast message equals the expected text.

        Example:
        | ${result}= | Generic Assert Toast Message Equals | Saved successfully |
        """
        messages = [str(item) for item in (self.generic_capture_toast_messages() or [])]
        expected = str(expected_text)
        if self._bool(ignore_case):
            ok = any(message.lower() == expected.lower() for message in messages)
        else:
            ok = any(message == expected for message in messages)
        if not ok and self._bool(fail_on_error):
            self._fail(f"No toast message equaled '{expected_text}'; found {messages}")
        return ok

    @keyword("Generic Assert Accordion Expanded Count At Least")
    def generic_assert_accordion_expanded_count_at_least(self, minimum_count, container_locator=None, fail_on_error=True):
        """Asserts the expanded accordion item count is at least the minimum.

        Arguments:
        - ``minimum_count`` (required): Minimum required number of expanded accordion items.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the expanded accordion count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Accordion Expanded Count At Least | 1 |
        """
        actual = int(self.generic_capture_accordion_expanded_count(container_locator))
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} expanded accordion item(s), expected at least {minimum_count}")
        return ok

    @keyword("Generic Assert Accordion Expanded Count At Most")
    def generic_assert_accordion_expanded_count_at_most(self, maximum_count, container_locator=None, fail_on_error=True):
        """Asserts the expanded accordion item count is at most the maximum.

        Arguments:
        - ``maximum_count`` (required): Maximum allowed number of expanded accordion items.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the expanded accordion count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Accordion Expanded Count At Most | 2 |
        """
        actual = int(self.generic_capture_accordion_expanded_count(container_locator))
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} expanded accordion item(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Accordion Expanded Count Not Equals")
    def generic_assert_accordion_expanded_count_not_equals(self, unexpected_count, container_locator=None, fail_on_error=True):
        """Asserts the expanded accordion item count differs from the unexpected count.

        Arguments:
        - ``unexpected_count`` (required): Expanded accordion item count that must not match.
        - ``container_locator`` (default ``None``): Optional container locator used to scope the accordion items.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the expanded accordion count differs from the unexpected count.

        Example:
        | ${result}= | Generic Assert Accordion Expanded Count Not Equals | 0 |
        """
        actual = int(self.generic_capture_accordion_expanded_count(container_locator))
        ok = actual != int(unexpected_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} expanded accordion item(s), expected something other than {unexpected_count}")
        return ok

    @keyword("Generic Assert Modal Title Matches Regex")
    def generic_assert_modal_title_matches_regex(self, pattern, ignore_case=False, fail_on_error=True):
        """Asserts the visible modal/dialog title matches a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression pattern expected to match the modal title.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the modal title matches the pattern.

        Example:
        | ${result}= | Generic Assert Modal Title Matches Regex | Action$ |
        """
        import re
        title = str(self.generic_capture_modal_title() or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), title, flags) is not None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal title '{title}' did not match '{pattern}'")
        return ok

    @keyword("Generic Assert Toast Message Matches Regex")
    def generic_assert_toast_message_matches_regex(self, pattern, ignore_case=False, fail_on_error=True):
        """Asserts a visible toast/snackbar message matches a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression pattern expected to match a toast message.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a visible toast message matches the pattern.

        Example:
        | ${result}= | Generic Assert Toast Message Matches Regex | ^Saved |
        """
        import re
        messages = [str(item) for item in (self.generic_capture_toast_messages() or [])]
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = any(re.search(str(pattern), message, flags) is not None for message in messages)
        if not ok and self._bool(fail_on_error):
            self._fail(f"No toast message matched '{pattern}'; found {messages}")
        return ok

    @keyword("Generic Assert Modal Title Not Matches Regex")
    def generic_assert_modal_title_not_matches_regex(self, pattern, ignore_case=False, fail_on_error=True):
        """Asserts the visible modal/dialog title does not match a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression pattern that must not match the modal title.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the modal title does not match the pattern.

        Example:
        | ${result}= | Generic Assert Modal Title Not Matches Regex | ^Error |
        """
        import re
        title = str(self.generic_capture_modal_title() or "")
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = re.search(str(pattern), title, flags) is None
        if not ok and self._bool(fail_on_error):
            self._fail(f"Modal title '{title}' unexpectedly matched '{pattern}'")
        return ok

    @keyword("Generic Assert Toast Message Not Matches Regex")
    def generic_assert_toast_message_not_matches_regex(self, pattern, ignore_case=False, fail_on_error=True):
        """Asserts no visible toast/snackbar message matches a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression pattern that must not match any visible toast message.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no visible toast message matches the pattern.

        Example:
        | ${result}= | Generic Assert Toast Message Not Matches Regex | ^Error |
        """
        import re
        messages = [str(item) for item in (self.generic_capture_toast_messages() or [])]
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = all(re.search(str(pattern), message, flags) is None for message in messages)
        if not ok and self._bool(fail_on_error):
            self._fail(f"A toast message matched '{pattern}'; found {messages}")
        return ok

    @keyword("Generic Assert Toast Message Empty")
    def generic_assert_toast_message_empty(self, fail_on_error=True):
        """Asserts no visible toast/snackbar message is currently shown.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no visible toast message exists.

        Example:
        | ${result}= | Generic Assert Toast Message Empty |
        """
        messages = [str(item) for item in (self.generic_capture_toast_messages() or [])]
        ok = len(messages) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Expected no visible toast messages, found {messages}")
        return ok

    @keyword("Generic Assert Toast Message Not Empty")
    def generic_assert_toast_message_not_empty(self, fail_on_error=True):
        """Asserts at least one visible toast/snackbar message is currently shown.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when at least one visible toast message exists.

        Example:
        | ${result}= | Generic Assert Toast Message Not Empty |
        """
        messages = [str(item) for item in (self.generic_capture_toast_messages() or [])]
        ok = len(messages) > 0
        if not ok and self._bool(fail_on_error):
            self._fail("Expected at least one visible toast message, but none were found")
        return ok

    @keyword("Generic Assert Alert Banner Text Matches Regex")
    def generic_assert_alert_banner_text_matches_regex(self, pattern, ignore_case=False, fail_on_error=True):
        """Asserts at least one visible alert/toast banner text matches a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression pattern expected to match an alert banner text.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when any visible alert banner text matches the pattern.

        Example:
        | ${result}= | Generic Assert Alert Banner Text Matches Regex | ^Warning |
        """
        import re
        banners = [str(item) for item in (self.generic_capture_alert_banner_texts() or [])]
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = any(re.search(str(pattern), banner, flags) is not None for banner in banners)
        if not ok and self._bool(fail_on_error):
            self._fail(f"No alert banner matched '{pattern}'; found {banners}")
        return ok

    @keyword("Generic Assert Alert Banner Text Not Matches Regex")
    def generic_assert_alert_banner_text_not_matches_regex(self, pattern, ignore_case=False, fail_on_error=True):
        """Asserts no visible alert/toast banner text matches a regular expression.

        Arguments:
        - ``pattern`` (required): Regular expression pattern that must not match any alert banner text.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no visible alert banner text matches the pattern.

        Example:
        | ${result}= | Generic Assert Alert Banner Text Not Matches Regex | ^Critical |
        """
        import re
        banners = [str(item) for item in (self.generic_capture_alert_banner_texts() or [])]
        flags = re.IGNORECASE if self._bool(ignore_case) else 0
        ok = all(re.search(str(pattern), banner, flags) is None for banner in banners)
        if not ok and self._bool(fail_on_error):
            self._fail(f"An alert banner matched '{pattern}'; found {banners}")
        return ok

    @keyword("Generic Assert Toast Message Starts With")
    def generic_assert_toast_message_starts_with(self, expected_prefix, ignore_case=False, fail_on_error=True):
        """Asserts a visible toast/snackbar message starts with the expected text.

        Arguments:
        - ``expected_prefix`` (required): Prefix expected at the start of a visible toast message.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a visible toast message starts with the prefix.

        Example:
        | ${result}= | Generic Assert Toast Message Starts With | Saved |
        """
        messages = [str(item) for item in (self.generic_capture_toast_messages() or [])]
        prefix = str(expected_prefix)
        if self._bool(ignore_case):
            ok = any(message.lower().startswith(prefix.lower()) for message in messages)
        else:
            ok = any(message.startswith(prefix) for message in messages)
        if not ok and self._bool(fail_on_error):
            self._fail(f"No toast message started with '{expected_prefix}'. Toast messages: {messages}")
        return ok

    @keyword("Generic Assert Toast Message Ends With")
    def generic_assert_toast_message_ends_with(self, expected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts a visible toast/snackbar message ends with the expected text.

        Arguments:
        - ``expected_suffix`` (required): Suffix expected at the end of a visible toast message.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a visible toast message ends with the suffix.

        Example:
        | ${result}= | Generic Assert Toast Message Ends With | successfully |
        """
        messages = [str(item) for item in (self.generic_capture_toast_messages() or [])]
        suffix = str(expected_suffix)
        if self._bool(ignore_case):
            ok = any(message.lower().endswith(suffix.lower()) for message in messages)
        else:
            ok = any(message.endswith(suffix) for message in messages)
        if not ok and self._bool(fail_on_error):
            self._fail(f"No toast message ended with '{expected_suffix}'. Toast messages: {messages}")
        return ok

    @keyword("Generic Assert Toast Message Not Starts With")
    def generic_assert_toast_message_not_starts_with(self, unexpected_prefix, ignore_case=False, fail_on_error=True):
        """Asserts no visible toast/snackbar message starts with the unexpected text.

        Arguments:
        - ``unexpected_prefix`` (required): Prefix that must not start any visible toast message.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no visible toast message starts with the prefix.

        Example:
        | ${result}= | Generic Assert Toast Message Not Starts With | Error |
        """
        messages = [str(item) for item in (self.generic_capture_toast_messages() or [])]
        prefix = str(unexpected_prefix)
        if self._bool(ignore_case):
            ok = all(not message.lower().startswith(prefix.lower()) for message in messages)
        else:
            ok = all(not message.startswith(prefix) for message in messages)
        if not ok and self._bool(fail_on_error):
            self._fail(f"A toast message started with '{unexpected_prefix}'. Toast messages: {messages}")
        return ok

    @keyword("Generic Assert Toast Message Not Ends With")
    def generic_assert_toast_message_not_ends_with(self, unexpected_suffix, ignore_case=False, fail_on_error=True):
        """Asserts no visible toast/snackbar message ends with the unexpected text.

        Arguments:
        - ``unexpected_suffix`` (required): Suffix that must not end any visible toast message.
        - ``ignore_case`` (default ``False``): When ``True``, compare case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no visible toast message ends with the suffix.

        Example:
        | ${result}= | Generic Assert Toast Message Not Ends With | failed |
        """
        messages = [str(item) for item in (self.generic_capture_toast_messages() or [])]
        suffix = str(unexpected_suffix)
        if self._bool(ignore_case):
            ok = all(not message.lower().endswith(suffix.lower()) for message in messages)
        else:
            ok = all(not message.endswith(suffix) for message in messages)
        if not ok and self._bool(fail_on_error):
            self._fail(f"A toast message ended with '{unexpected_suffix}'. Toast messages: {messages}")
        return ok

    @keyword("Generic Assert Alert Banner Text Empty")
    def generic_assert_alert_banner_text_empty(self, fail_on_error=True):
        """Asserts no visible alert/toast banner text is currently shown.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no visible alert banner text exists.

        Example:
        | ${result}= | Generic Assert Alert Banner Text Empty |
        """
        banners = [str(item) for item in (self.generic_capture_alert_banner_texts() or [])]
        ok = len(banners) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Expected no visible alert banners, found {banners}")
        return ok

    @keyword("Generic Assert Alert Banner Text Not Empty")
    def generic_assert_alert_banner_text_not_empty(self, fail_on_error=True):
        """Asserts at least one visible alert/toast banner text is currently shown.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when at least one visible alert banner text exists.

        Example:
        | ${result}= | Generic Assert Alert Banner Text Not Empty |
        """
        banners = [str(item) for item in (self.generic_capture_alert_banner_texts() or [])]
        ok = len(banners) > 0
        if not ok and self._bool(fail_on_error):
            self._fail("Expected at least one visible alert banner, but none were found")
        return ok

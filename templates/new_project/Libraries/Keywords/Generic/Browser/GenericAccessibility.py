from robot.api import logger
from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericAccessibility(GenericSupport):
    """Lightweight accessibility checks for common UI issues (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    _DUPLICATE_IDS_JS = (
        "(elements,arg)=>{ const counts = {}; "
        "Array.from(document.querySelectorAll('[id]')).forEach((el) => { const id = el.id; if (!id) { return; } counts[id] = (counts[id] || 0) + 1; }); "
        "return Object.keys(counts).filter((id) => counts[id] > 1); }"
    )
    _MISSING_ALT_JS = (
        "(elements,arg)=>{ return Array.from(document.images || []).filter((img) => !img.hasAttribute('alt') || !String(img.getAttribute('alt') || '').trim())"
        ".filter((img) => { const r = img.getBoundingClientRect ? img.getBoundingClientRect() : {width: 1, height: 1}; return r.width > 0 && r.height > 0; })"
        ".map((img) => ({src: img.currentSrc || img.src || '', id: img.id || ''})); }"
    )
    _UNLABELED_INPUTS_JS = (
        "(elements,arg)=>{ return Array.from(document.querySelectorAll('input, select, textarea')).filter((el) => { "
        "const type = String(el.getAttribute('type') || '').toLowerCase(); "
        "if (['hidden', 'submit', 'button', 'reset', 'image'].includes(type)) { return false; } "
        "if (el.getAttribute('aria-hidden') === 'true') { return false; } "
        "const labelled = (el.labels && el.labels.length) || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.getAttribute('title'); "
        "return !labelled; }).map((el) => ({tag: String(el.tagName || '').toLowerCase(), id: el.id || '', name: el.name || '', type: el.getAttribute('type') || ''})); }"
    )
    _EMPTY_BUTTONS_JS = (
        "(elements,arg)=>{ return Array.from(document.querySelectorAll('button, a[href], [role=button], input[type=button], input[type=submit]')).filter((el) => { "
        "const text = String(el.innerText || el.textContent || el.value || '').replace(/\\s+/g, ' ').trim(); "
        "const label = el.getAttribute('aria-label') || el.getAttribute('title') || ''; "
        "const imgAlt = el.querySelector ? (el.querySelector('img[alt]') || {}).alt : ''; "
        "return !text && !label && !imgAlt; }).map((el) => ({tag: String(el.tagName || '').toLowerCase(), id: el.id || '', class_name: el.className || ''})); }"
    )

    def _eval(self, script):
        return self.web.evaluate_javascript("html", script, all_elements=False)

    @keyword("Generic Capture Duplicate Ids")
    def generic_capture_duplicate_ids(self):
        """Captures duplicate IDs.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Duplicate Ids |
        """
        return list(self._eval(self._DUPLICATE_IDS_JS) or [])

    @keyword("Generic Capture Images Missing Alt")
    def generic_capture_images_missing_alt(self):
        """Captures images missing alt.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Images Missing Alt |
        """
        return [dict(item) for item in (self._eval(self._MISSING_ALT_JS) or [])]

    @keyword("Generic Capture Inputs Without Labels")
    def generic_capture_inputs_without_labels(self):
        """Captures inputs without labels.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Inputs Without Labels |
        """
        return [dict(item) for item in (self._eval(self._UNLABELED_INPUTS_JS) or [])]

    @keyword("Generic Capture Empty Buttons")
    def generic_capture_empty_buttons(self):
        """Captures empty buttons.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Empty Buttons |
        """
        return [dict(item) for item in (self._eval(self._EMPTY_BUTTONS_JS) or [])]

    @keyword("Generic Capture Accessibility Summary")
    def generic_capture_accessibility_summary(self):
        """Returns counts and lists for duplicate IDs, missing alt text, unlabeled inputs and empty buttons.

        Arguments:
        No arguments.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Accessibility Summary |
        """
        summary = {
            "duplicate_ids": self.generic_capture_duplicate_ids(),
            "images_missing_alt": self.generic_capture_images_missing_alt(),
            "inputs_without_labels": self.generic_capture_inputs_without_labels(),
            "empty_buttons": self.generic_capture_empty_buttons(),
        }
        summary["issue_count"] = sum(len(value) for value in summary.values())
        return summary

    def _finish(self, issues, label, fail_on_error):
        if issues:
            message = f"Accessibility issue ({label}): {issues}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return len(issues) == 0

    @keyword("Generic Assert No Duplicate Ids")
    def generic_assert_no_duplicate_ids(self, fail_on_error=True):
        """Asserts no duplicate IDs.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert No Duplicate Ids |
        """
        return self._finish(self.generic_capture_duplicate_ids(), "duplicate ids", fail_on_error)

    @keyword("Generic Assert No Images Missing Alt")
    def generic_assert_no_images_missing_alt(self, fail_on_error=True):
        """Asserts no images missing alt.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert No Images Missing Alt |
        """
        return self._finish(self.generic_capture_images_missing_alt(), "images missing alt", fail_on_error)

    @keyword("Generic Assert No Unlabeled Inputs")
    def generic_assert_no_unlabeled_inputs(self, fail_on_error=True):
        """Asserts no unlabeled inputs.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert No Unlabeled Inputs |
        """
        return self._finish(self.generic_capture_inputs_without_labels(), "inputs without labels", fail_on_error)

    @keyword("Generic Assert No Empty Buttons")
    def generic_assert_no_empty_buttons(self, fail_on_error=True):
        """Asserts no empty buttons.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert No Empty Buttons |
        """
        return self._finish(self.generic_capture_empty_buttons(), "empty buttons/links", fail_on_error)

    @keyword("Generic Assert No Accessibility Violations")
    def generic_assert_no_accessibility_violations(self, fail_on_error=True):
        """Asserts no accessibility violations.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert No Accessibility Violations |
        """
        summary = self.generic_capture_accessibility_summary()
        if summary["issue_count"] > 0:
            message = f"Accessibility violations found: {summary}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return summary["issue_count"] == 0

    @keyword("Generic Assert Page Has Language Attribute")
    def generic_assert_page_has_language_attribute(self, fail_on_error=True):
        """Asserts page has language attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Has Language Attribute |
        """
        lang = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.documentElement ? String(document.documentElement.lang || '') : ''; }",
            all_elements=False,
        )
        ok = bool(str(lang or "").strip())
        if not ok:
            message = "HTML element is missing a non-empty lang attribute"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Assert Element Focusable")
    def generic_assert_element_focusable(self, element_locator, fail_on_error=True):
        """Asserts element focusable.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Focusable | //div |
        """
        locator = self._strip_locator(element_locator)
        focusable = bool(self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return false; } "
            "const tag = String(elements.tagName || '').toLowerCase(); "
            "if (elements.disabled || elements.tabIndex >= 0) { return !elements.disabled; } "
            "if (elements.hasAttribute('tabindex')) { return Number(elements.getAttribute('tabindex')) >= 0; } "
            "if (['a', 'button', 'input', 'select', 'textarea'].includes(tag)) { return true; } "
            "return Boolean(elements.isContentEditable); }",
            all_elements=False,
        ))
        if not focusable:
            message = f"Element '{locator}' is not keyboard focusable"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return focusable

    @keyword("Generic Capture Elements Missing Accessible Name")
    def generic_capture_elements_missing_accessible_name(self):
        """Returns interactive elements with no text, aria-label, title, alt or associated label.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Elements Missing Accessible Name |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('button, a[href], input, select, textarea, [role=button], [role=link], [role=tab]'))"
            ".filter((el) => { const type = String(el.getAttribute('type') || '').toLowerCase(); "
            "if (el.tagName === 'INPUT' && ['hidden', 'submit', 'button', 'reset'].includes(type)) { return false; } "
            "if (el.getAttribute('aria-hidden') === 'true') { return false; } "
            "const text = String(el.innerText || el.textContent || el.value || '').replace(/\\s+/g, ' ').trim(); "
            "const label = el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.getAttribute('title') || ''; "
            "const labelled = el.labels && el.labels.length; "
            "const imgAlt = el.querySelector ? ((el.querySelector('img[alt]') || {}).alt || '') : ''; "
            "return !text && !label && !labelled && !imgAlt; })"
            ".map((el) => ({tag: String(el.tagName || '').toLowerCase(), id: el.id || '', name: el.name || '', class_name: el.className || ''})); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert No Elements Missing Accessible Name")
    def generic_assert_no_elements_missing_accessible_name(self, fail_on_error=True):
        """Asserts no elements missing accessible name.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert No Elements Missing Accessible Name |
        """
        missing = self.generic_capture_elements_missing_accessible_name()
        if missing:
            message = f"Interactive elements missing accessible name: {missing}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return len(missing) == 0

    @keyword("Generic Assert Page Has Title")
    def generic_assert_page_has_title(self, fail_on_error=True):
        """Asserts page has title.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Has Title |
        """
        title = self.web.get_title()
        ok = bool(str(title or "").strip())
        if not ok:
            message = "Page title is empty"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return ok

    @keyword("Generic Assert No Empty Headings")
    def generic_assert_no_empty_headings(self, fail_on_error=True):
        """Asserts no empty headings.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert No Empty Headings |
        """
        empty = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('h1, h2, h3, h4, h5, h6'))"
            ".filter((h) => !String(h.innerText || h.textContent || '').trim()).map((h) => String(h.tagName || '').toLowerCase()); }",
            all_elements=False,
        )
        empty = list(empty or [])
        if empty:
            message = f"Empty headings found: {empty}"
            logger.error(message)
            if self._bool(fail_on_error):
                self._fail(message)
        return len(empty) == 0


    @keyword("Generic Assert Element Has Accessible Name")
    def generic_assert_element_has_accessible_name(self, element_locator, fail_on_error=True):
        """Asserts an element exposes a non-empty accessible name.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Element Has Accessible Name | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ const el = elements; if (!el) { return false; } "
            "const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "let name = clean(el.getAttribute('aria-label')); "
            "if (!name && el.getAttribute('aria-labelledby')) { name = clean(String(el.getAttribute('aria-labelledby')).split(/\\s+/).map((id) => { const node = document.getElementById(id); return node ? (node.innerText || node.textContent || '') : ''; }).join(' ')); } "
            "if (!name) { name = clean(el.getAttribute('title')); } "
            "if (!name) { name = clean(el.getAttribute('alt')); } "
            "if (!name && el.labels && el.labels.length) { name = clean(Array.from(el.labels).map((label) => label.innerText || label.textContent || '').join(' ')); } "
            "if (!name && ['BUTTON', 'A', 'SUMMARY'].includes(el.tagName)) { name = clean(el.innerText || el.textContent); } "
            "if (!name && el.tagName === 'INPUT' && ['submit', 'button', 'reset'].includes(String(el.type || '').toLowerCase())) { name = clean(el.value); } "
            "if (!name) { name = clean(el.getAttribute('placeholder')); } "
            "return name.length > 0; }",
            all_elements=False,
        )
        ok = self._bool(result)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Element '{locator}' has no accessible name")
        return ok

    @keyword("Generic Capture Images Missing Alt Text")
    def generic_capture_images_missing_alt_text(self):
        """Returns image sources/selectors that lack non-empty alt text.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Images Missing Alt Text |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('img'))"
            ".filter((img) => !String(img.getAttribute('alt') || '').trim())"
            ".map((img) => img.getAttribute('src') || img.id || String(img.outerHTML || '').slice(0, 120)); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Assert All Images Have Alt Text")
    def generic_assert_all_images_have_alt_text(self, fail_on_error=True):
        """Asserts every image on the page has non-empty alt text.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert All Images Have Alt Text |
        """
        missing = self.generic_capture_images_missing_alt_text()
        if missing and self._bool(fail_on_error):
            self._fail(f"Images missing alt text: {missing}")
        return len(missing) == 0


    @keyword("Generic Capture Focusable Elements")
    def generic_capture_focusable_elements(self):
        """Returns focusable elements in DOM order with tag, label and text metadata.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Focusable Elements |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const selector = 'a[href], button, input, select, textarea, [tabindex], [contenteditable=true]'; "
            "return Array.from(document.querySelectorAll(selector)).filter((el) => { const tabindex = el.getAttribute('tabindex'); "
            "if (el.disabled || (tabindex !== null && Number(tabindex) < 0)) { return false; } "
            "const style = window.getComputedStyle(el); const rect = el.getBoundingClientRect(); "
            "return style.display !== 'none' && style.visibility !== 'hidden' && rect.width > 0 && rect.height > 0; })"
            ".map((el) => ({ tag: String(el.tagName || '').toLowerCase(), id: el.id || '', name: el.getAttribute('name') || '', "
            "type: el.getAttribute('type') || '', role: el.getAttribute('role') || '', tabindex: el.getAttribute('tabindex') || '', "
            "aria_label: el.getAttribute('aria-label') || '', text: String(el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim().slice(0, 120) })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Capture Inputs Missing Labels")
    def generic_capture_inputs_missing_labels(self):
        """Returns form fields that have no associated label, aria-label, title or placeholder.

        Arguments:
        No arguments.

        Returns:
        List of captured values.

        Example:
        | ${result}= | Generic Capture Inputs Missing Labels |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('input, select, textarea')).filter((el) => { "
            "const type = String(el.getAttribute('type') || '').toLowerCase(); if (['hidden', 'submit', 'button', 'reset', 'image'].includes(type)) { return false; } "
            "let label = clean(el.getAttribute('aria-label')); if (!label && el.getAttribute('aria-labelledby')) { label = clean(String(el.getAttribute('aria-labelledby')).split(/\\s+/).map((id) => { const node = document.getElementById(id); return node ? (node.innerText || node.textContent || '') : ''; }).join(' ')); } "
            "if (!label && el.labels && el.labels.length) { label = clean(Array.from(el.labels).map((item) => item.innerText || item.textContent || '').join(' ')); } "
            "if (!label) { label = clean(el.getAttribute('title') || el.getAttribute('placeholder')); } return label.length === 0; })"
            ".map((el) => ({ tag: String(el.tagName || '').toLowerCase(), id: el.id || '', name: el.getAttribute('name') || '', type: el.getAttribute('type') || '', outer: String(el.outerHTML || '').slice(0, 140) })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Inputs Have Labels")
    def generic_assert_all_inputs_have_labels(self, fail_on_error=True):
        """Asserts every visible form field has an associated label or aria-label.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert All Inputs Have Labels |
        """
        missing = self.generic_capture_inputs_missing_labels()
        if missing and self._bool(fail_on_error):
            self._fail(f"Form fields missing labels: {missing}")
        return len(missing) == 0

    @keyword("Generic Assert Page Has Main Landmark")
    def generic_assert_page_has_main_landmark(self, fail_on_error=True):
        """Asserts the page exposes a main landmark (<main> or role=main).

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Has Main Landmark |
        """
        ok = self._bool(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Boolean(document.querySelector('main, [role=main]')); }",
            all_elements=False,
        ))
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no <main> element or role='main' landmark")
        return ok


    @keyword("Generic Assert Page Has Exactly One H1")
    def generic_assert_page_has_exactly_one_h1(self, fail_on_error=True):
        """Asserts the page contains exactly one h1 heading.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Has Exactly One H1 |
        """
        count = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.querySelectorAll('h1').length; }",
            all_elements=False,
        )
        count = int(count or 0)
        ok = count == 1
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page has {count} h1 headings, expected exactly 1")
        return ok


    @keyword("Generic Assert Page Language Equals")
    def generic_assert_page_language_equals(self, expected_language, ignore_case=True, fail_on_error=True):
        """Asserts the html lang attribute equals expected_language.

        Arguments:
        - ``expected_language`` (required): Expected language code or language attribute value.
        - ``ignore_case`` (default ``True``): When ``True``, compare text or style values case-insensitively.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert Page Language Equals | en |
        """
        actual = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(document.documentElement.getAttribute('lang') || '').trim(); }",
            all_elements=False,
        )
        actual_text = str(actual or "")
        expected = str(expected_language).strip()
        ok = actual_text.lower() == expected.lower() if self._bool(ignore_case) else actual_text == expected
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page language was '{actual_text}', expected '{expected}'")
        return ok


    @keyword("Generic Assert No Skipped Heading Levels")
    def generic_assert_no_skipped_heading_levels(self, fail_on_error=True):
        """Asserts visible headings do not jump down by more than one level.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean result of the assertion (``True`` when it passes; raises on failure when ``fail_on_error`` is enabled).

        Example:
        | ${result}= | Generic Assert No Skipped Heading Levels |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const headingElements = Array.from(document.querySelectorAll('h1, h2, h3, h4, h5, h6')); const skipped = []; let previous = 0; "
            "headingElements.forEach((el) => { const style = window.getComputedStyle(el); if (style.display === 'none' || style.visibility === 'hidden') { return; } "
            "const level = Number(String(el.tagName || '').slice(1)); if (previous > 0 && level > previous + 1) { skipped.push({ from: previous, to: level, "
            "text: String(el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim() }); } previous = level; }); return skipped; }",
            all_elements=False,
        )
        skipped = [dict(item) for item in (result or [])]
        if skipped and self._bool(fail_on_error):
            self._fail(f"Skipped heading levels found: {skipped}")
        return len(skipped) == 0


    @keyword("Generic Assert Page Has No Empty Links")
    def generic_assert_page_has_no_empty_links(self, fail_on_error=True):
        """Asserts all anchors have an href or an accessible name.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every anchor has an href or accessible name.

        Example:
        | ${result}= | Generic Assert Page Has No Empty Links |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('a')).filter((link) => { "
            "const href = link.getAttribute('href'); const text = clean(link.innerText || link.textContent || ''); "
            "const label = clean(link.getAttribute('aria-label') || link.getAttribute('title') || ''); "
            "const imgAlt = clean(Array.from(link.querySelectorAll('img')).map((img) => img.getAttribute('alt') || '').join(' ')); "
            "return !href && !text && !label && !imgAlt; }).map((link) => link.outerHTML ? String(link.outerHTML).slice(0, 140) : 'a'); }",
            all_elements=False,
        )
        empty_links = list(result or [])
        if empty_links and self._bool(fail_on_error):
            self._fail(f"Empty links found: {empty_links}")
        return len(empty_links) == 0

    @keyword("Generic Assert Focusable Elements Count At Least")
    def generic_assert_focusable_elements_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts the page has at least minimum_count focusable elements.

        Arguments:
        - ``minimum_count`` (required): Minimum number of focusable elements required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the focusable element count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Focusable Elements Count At Least | 1 |
        """
        focusable = self.generic_capture_focusable_elements()
        actual = len(focusable)
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} focusable elements, expected at least {minimum_count}")
        return ok


    @keyword("Generic Assert Page Has Meta Description")
    def generic_assert_page_has_meta_description(self, fail_on_error=True):
        """Asserts the page has a meta description tag with non-empty content.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a non-empty meta description exists.

        Example:
        | ${result}= | Generic Assert Page Has Meta Description |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const meta = document.querySelector('meta[name=description i], meta[property=\"og:description\" i]'); "
            "if (!meta) { return false; } return String(meta.getAttribute('content') || '').trim().length > 0; }",
            all_elements=False,
        )
        ok = self._bool(result)
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no non-empty meta description")
        return ok



    @keyword("Generic Assert Page Has Viewport Meta")
    def generic_assert_page_has_viewport_meta(self, fail_on_error=True):
        """Asserts the page has a meta viewport tag with non-empty content.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a non-empty meta viewport tag exists.

        Example:
        | ${result}= | Generic Assert Page Has Viewport Meta |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const meta = document.querySelector('meta[name=viewport i]'); "
            "if (!meta) { return false; } return String(meta.getAttribute('content') || '').trim().length > 0; }",
            all_elements=False,
        )
        ok = self._bool(result)
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no non-empty meta viewport tag")
        return ok

    @keyword("Generic Capture Empty Links")
    def generic_capture_empty_links(self):
        """Returns anchors that have no href, visible text, accessible label or image alt text.

        Arguments:
        No arguments.

        Returns:
        List of HTML snippets (truncated) for empty anchors.

        Example:
        | ${result}= | Generic Capture Empty Links |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('a')).filter((link) => { "
            "const href = link.getAttribute('href'); const text = clean(link.innerText || link.textContent || ''); "
            "const label = clean(link.getAttribute('aria-label') || link.getAttribute('title') || ''); "
            "const imgAlt = clean(Array.from(link.querySelectorAll('img')).map((img) => img.getAttribute('alt') || '').join(' ')); "
            "return !href && !text && !label && !imgAlt; }).map((link) => link.outerHTML ? String(link.outerHTML).slice(0, 140) : 'a'); }",
            all_elements=False,
        )
        return [str(item) for item in (result or [])]



    @keyword("Generic Assert Page Has Skip Link")
    def generic_assert_page_has_skip_link(self, fail_on_error=True):
        """Asserts the page has a working skip-to-content link targeting an existing element.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a skip link points to an existing target element.

        Example:
        | ${result}= | Generic Assert Page Has Skip Link |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const links = Array.from(document.querySelectorAll('a[href^=\"#\"]')); "
            "return links.some((link) => { const href = String(link.getAttribute('href') || ''); if (href.length < 2) { return false; } "
            "let target = null; try { target = document.querySelector(href); } catch (e) { return false; } if (!target) { return false; } "
            "const text = String(link.innerText || link.textContent || '').trim().toLowerCase(); "
            "const cls = String(link.className || '').toLowerCase(); return cls.includes('skip') || text.includes('skip') || text.includes('تخطي') || text.includes('تجاوز'); }); }",
            all_elements=False,
        )
        ok = self._bool(result)
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no working skip link to an existing anchor target")
        return ok

    @keyword("Generic Capture Document Direction")
    def generic_capture_document_direction(self):
        """Returns the page document direction (``ltr`` or ``rtl``).

        Arguments:
        No arguments.

        Returns:
        String direction value ``ltr`` or ``rtl``.

        Example:
        | ${result}= | Generic Capture Document Direction |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const root = document.documentElement; const body = document.body; "
            "const raw = (root && root.getAttribute('dir')) || (body && body.getAttribute('dir')) || "
            "window.getComputedStyle(root).direction || (body ? window.getComputedStyle(body).direction : '') || 'ltr'; "
            "return String(raw).toLowerCase() === 'rtl' ? 'rtl' : 'ltr'; }",
            all_elements=False,
        )
        return str(result or "ltr").lower()



    @keyword("Generic Assert Page Has No Positive Tabindex")
    def generic_assert_page_has_no_positive_tabindex(self, fail_on_error=True):
        """Asserts no element uses a positive tabindex value greater than zero.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no element has a positive tabindex.

        Example:
        | ${result}= | Generic Assert Page Has No Positive Tabindex |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('[tabindex]')).filter((el) => { "
            "const value = parseInt(el.getAttribute('tabindex'), 10); return !Number.isNaN(value) && value > 0; }).map((el) => ({ tag: String(el.tagName || '').toLowerCase(), id: el.id || '', tabindex: el.getAttribute('tabindex') })); }",
            all_elements=False,
        )
        offenders = list(result or [])
        ok = len(offenders) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Elements with positive tabindex found: {offenders}")
        return ok



    @keyword("Generic Capture Tabindex Elements")
    def generic_capture_tabindex_elements(self):
        """Returns elements that declare a tabindex attribute with tag, id, text and value.

        Arguments:
        No arguments.

        Returns:
        List of dictionaries with ``tag``, ``id``, ``text`` and ``tabindex`` keys.

        Example:
        | ${result}= | Generic Capture Tabindex Elements |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('[tabindex]')).map((el) => ({ tag: String(el.tagName || '').toLowerCase(), "
            "id: el.id || '', text: clean(el.innerText || el.textContent || el.getAttribute('aria-label') || '').slice(0, 80), "
            "tabindex: parseInt(el.getAttribute('tabindex'), 10) || 0 })); }",
            all_elements=False,
        )
        return [dict(item) for item in (result or [])]



    @keyword("Generic Capture Heading Count")
    def generic_capture_heading_count(self):
        """Returns the total number of heading elements (h1-h6) on the page.

        Arguments:
        No arguments.

        Returns:
        Integer count of heading elements.

        Example:
        | ${result}= | Generic Capture Heading Count |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.querySelectorAll('h1, h2, h3, h4, h5, h6').length; }",
            all_elements=False,
        )
        return int(result or 0)

    @keyword("Generic Assert Page Has Heading Count At Least")
    def generic_assert_page_has_heading_count_at_least(self, minimum_count, fail_on_error=True):
        """Asserts the page has at least the minimum number of heading elements.

        Arguments:
        - ``minimum_count`` (required): Minimum number of heading elements required.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the heading count is at least the minimum.

        Example:
        | ${result}= | Generic Assert Page Has Heading Count At Least | 2 |
        """
        actual = self.generic_capture_heading_count()
        ok = actual >= int(minimum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page has {actual} heading(s), expected at least {minimum_count}")
        return ok



    @keyword("Generic Assert Page Has Navigation Landmark")
    def generic_assert_page_has_navigation_landmark(self, fail_on_error=True):
        """Asserts the page exposes a navigation landmark (``<nav>`` or role=navigation).

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a navigation landmark exists.

        Example:
        | ${result}= | Generic Assert Page Has Navigation Landmark |
        """
        ok = self._bool(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Boolean(document.querySelector('nav, [role=navigation]')); }",
            all_elements=False,
        ))
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no <nav> element or role='navigation' landmark")
        return ok



    @keyword("Generic Assert Page Has Banner Landmark")
    def generic_assert_page_has_banner_landmark(self, fail_on_error=True):
        """Asserts the page exposes a banner landmark (``<header>`` or role=banner).

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a banner landmark exists.

        Example:
        | ${result}= | Generic Assert Page Has Banner Landmark |
        """
        ok = self._bool(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Boolean(document.querySelector('header, [role=banner]')); }",
            all_elements=False,
        ))
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no <header> element or role='banner' landmark")
        return ok

    @keyword("Generic Assert Page Has Contentinfo Landmark")
    def generic_assert_page_has_contentinfo_landmark(self, fail_on_error=True):
        """Asserts the page exposes a contentinfo landmark (``<footer>`` or role=contentinfo).

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a contentinfo landmark exists.

        Example:
        | ${result}= | Generic Assert Page Has Contentinfo Landmark |
        """
        ok = self._bool(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Boolean(document.querySelector('footer, [role=contentinfo]')); }",
            all_elements=False,
        ))
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no <footer> element or role='contentinfo' landmark")
        return ok



    @keyword("Generic Assert Page Has Search Landmark")
    def generic_assert_page_has_search_landmark(self, fail_on_error=True):
        """Asserts the page exposes a search landmark (``<search>`` or role=search).

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a search landmark exists.

        Example:
        | ${result}= | Generic Assert Page Has Search Landmark |
        """
        ok = self._bool(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Boolean(document.querySelector('search, [role=search]')); }",
            all_elements=False,
        ))
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no <search> element or role='search' landmark")
        return ok

    @keyword("Generic Assert Page Has Complementary Landmark")
    def generic_assert_page_has_complementary_landmark(self, fail_on_error=True):
        """Asserts the page exposes a complementary landmark (``<aside>`` or role=complementary).

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a complementary landmark exists.

        Example:
        | ${result}= | Generic Assert Page Has Complementary Landmark |
        """
        ok = self._bool(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Boolean(document.querySelector('aside, [role=complementary]')); }",
            all_elements=False,
        ))
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no <aside> element or role='complementary' landmark")
        return ok



    @keyword("Generic Assert Page Has Form Landmark")
    def generic_assert_page_has_form_landmark(self, fail_on_error=True):
        """Asserts the page exposes a form landmark (``<form>`` with accessible name or role=form).

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a form landmark exists.

        Example:
        | ${result}= | Generic Assert Page Has Form Landmark |
        """
        ok = self._bool(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Boolean(document.querySelector('form[aria-label], form[aria-labelledby], [role=form]')); }",
            all_elements=False,
        ))
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no labeled <form> element or role='form' landmark")
        return ok

    @keyword("Generic Assert Page Has Region Landmark")
    def generic_assert_page_has_region_landmark(self, fail_on_error=True):
        """Asserts the page exposes a region landmark (``section`` with accessible name or role=region).

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when a region landmark exists.

        Example:
        | ${result}= | Generic Assert Page Has Region Landmark |
        """
        ok = self._bool(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return Boolean(document.querySelector('section[aria-label], section[aria-labelledby], [role=region]')); }",
            all_elements=False,
        ))
        if not ok and self._bool(fail_on_error):
            self._fail("Page has no labeled <section> element or role='region' landmark")
        return ok



    @keyword("Generic Assert Page Has No Autoplay Media")
    def generic_assert_page_has_no_autoplay_media(self, fail_on_error=True):
        """Asserts the page has no audio or video elements with the autoplay attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no autoplay media elements exist.

        Example:
        | ${result}= | Generic Assert Page Has No Autoplay Media |
        """
        count = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.querySelectorAll('video[autoplay], audio[autoplay]').length; }",
            all_elements=False,
        ) or 0)
        ok = count == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page contains {count} autoplay media element(s)")
        return ok

    @keyword("Generic Assert All Icon Buttons Have Labels")
    def generic_assert_all_icon_buttons_have_labels(self, fail_on_error=True):
        """Asserts icon-only buttons have an accessible label via text, aria-label, aria-labelledby or title.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no icon-only buttons are missing accessible labels.

        Example:
        | ${result}= | Generic Assert All Icon Buttons Have Labels |
        """
        count = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const clean = (value) => String(value || '').replace(/\\s+/g, ' ').trim(); "
            "const buttons = Array.from(document.querySelectorAll('button, [role=button]')); "
            "return buttons.filter((button) => { const hasIcon = Boolean(button.querySelector('svg, img, i, [class*=icon i]')); "
            "if (!hasIcon) { return false; } const text = clean(button.innerText || button.textContent || ''); "
            "return text === '' && clean(button.getAttribute('aria-label')) === '' && clean(button.getAttribute('aria-labelledby')) === '' && clean(button.getAttribute('title')) === ''; }).length; }",
            all_elements=False,
        ) or 0)
        ok = count == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page has {count} icon-only button(s) without accessible labels")
        return ok



    @keyword("Generic Capture Links Without Href")
    def generic_capture_links_without_href(self):
        """Returns visible text of anchors that have no href or an empty href.

        Arguments:
        No arguments.

        Returns:
        List of link text strings for anchors missing an href.

        Example:
        | ${result}= | Generic Capture Links Without Href |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('a'))"
            ".filter((link) => !link.hasAttribute('href') || String(link.getAttribute('href') || '').trim() === '')"
            ".map((link) => String(link.innerText || link.textContent || '').replace(/\\s+/g, ' ').trim()); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [str(item) for item in (result or [])]

    @keyword("Generic Assert All Links Have Href")
    def generic_assert_all_links_have_href(self, fail_on_error=True):
        """Asserts every anchor element on the page has a non-empty href attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when all anchors have an href attribute.

        Example:
        | ${result}= | Generic Assert All Links Have Href |
        """
        missing = self.generic_capture_links_without_href()
        ok = len(missing) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {len(missing)} link(s) without href: {missing[:5]}")
        return ok



    @keyword("Generic Capture Document Title Length")
    def generic_capture_document_title_length(self):
        """Returns the character length of the document title.

        Arguments:
        No arguments.

        Returns:
        Integer length of ``document.title``.

        Example:
        | ${result}= | Generic Capture Document Title Length |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(document.title || '').length; }",
            all_elements=False,
        )
        try:
            return int(result or 0)
        except (TypeError, ValueError):
            return 0

    @keyword("Generic Assert Page Title Length At Least")
    def generic_assert_page_title_length_at_least(self, minimum_length, fail_on_error=True):
        """Asserts the document title length is at least the minimum number of characters.

        Arguments:
        - ``minimum_length`` (required): Minimum required title character length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the title length is at least the minimum.

        Example:
        | ${result}= | Generic Assert Page Title Length At Least | 3 |
        """
        actual = self.generic_capture_document_title_length()
        ok = actual >= int(minimum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Document title length was {actual}, expected at least {minimum_length}")
        return ok

    @keyword("Generic Assert Page Title Length At Most")
    def generic_assert_page_title_length_at_most(self, maximum_length, fail_on_error=True):
        """Asserts the document title length is at most the maximum number of characters.

        Arguments:
        - ``maximum_length`` (required): Maximum allowed title character length.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the title length is at most the maximum.

        Example:
        | ${result}= | Generic Assert Page Title Length At Most | 60 |
        """
        actual = self.generic_capture_document_title_length()
        ok = actual <= int(maximum_length)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Document title length was {actual}, expected at most {maximum_length}")
        return ok

    @keyword("Generic Capture Document Language")
    def generic_capture_document_language(self):
        """Returns the document language from the html lang attribute, falling back to the browser language.

        Arguments:
        No arguments.

        Returns:
        String language code such as ``en`` or ``ar``, or an empty string if unavailable.

        Example:
        | ${result}= | Generic Capture Document Language |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return String(document.documentElement.getAttribute('lang') || navigator.language || '').trim(); }",
            all_elements=False,
        )
        return str(result or "")

    @keyword("Generic Assert Page Has No Autofocus")
    def generic_assert_page_has_no_autofocus(self, fail_on_error=True):
        """Asserts the page has no elements with the autofocus attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when no autofocus elements are present.

        Example:
        | ${result}= | Generic Assert Page Has No Autofocus |
        """
        count = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.querySelectorAll('[autofocus]').length; }",
            all_elements=False,
        ) or 0)
        ok = count == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page has {count} element(s) with autofocus")
        return ok

    @keyword("Generic Capture Heading Level Counts")
    def generic_capture_heading_level_counts(self):
        """Returns a dictionary with the count of each heading level (h1-h6).

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys ``h1``, ``h2``, ``h3``, ``h4``, ``h5``, ``h6`` containing integer counts.

        Example:
        | ${result}= | Generic Capture Heading Level Counts |
        """
        script = (
            "(elements,arg)=>{ const counts = {'h1': 0, 'h2': 0, 'h3': 0, 'h4': 0, 'h5': 0, 'h6': 0}; "
            "Array.from(document.querySelectorAll('h1, h2, h3, h4, h5, h6')).forEach((el) => { "
            "const tag = String(el.tagName || '').toLowerCase(); if (tag in counts) { counts[tag] += 1; } }); return counts; }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        data = dict(result or {})
        return {key: int(data.get(key, 0) or 0) for key in ("h1", "h2", "h3", "h4", "h5", "h6")}

    @keyword("Generic Assert Page Has Heading Count At Most")
    def generic_assert_page_has_heading_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts the page has at most the maximum number of heading elements.

        Arguments:
        - ``maximum_count`` (required): Maximum number of heading elements allowed.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the heading count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Page Has Heading Count At Most | 10 |
        """
        actual = self.generic_capture_heading_count()
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page has {actual} heading(s), expected at most {maximum_count}")
        return ok

    @keyword("Generic Assert Focusable Elements Count At Most")
    def generic_assert_focusable_elements_count_at_most(self, maximum_count, fail_on_error=True):
        """Asserts the page has at most maximum_count focusable elements.

        Arguments:
        - ``maximum_count`` (required): Maximum number of focusable elements allowed.
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when the focusable element count is at most the maximum.

        Example:
        | ${result}= | Generic Assert Focusable Elements Count At Most | 50 |
        """
        focusable = self.generic_capture_focusable_elements()
        actual = len(focusable)
        ok = actual <= int(maximum_count)
        if not ok and self._bool(fail_on_error):
            self._fail(f"Found {actual} focusable elements, expected at most {maximum_count}")
        return ok

    @keyword("Generic Capture Links With Target Blank Missing Rel")
    def generic_capture_links_with_target_blank_missing_rel(self):
        """Returns links opening in a new tab without a rel attribute containing ``noopener`` or ``noreferrer``.

        Arguments:
        No arguments.

        Returns:
        List of captured link descriptors (``href``, ``text`` and ``rel``).

        Example:
        | ${result}= | Generic Capture Links With Target Blank Missing Rel |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('a[target=_blank]')).filter((link) => { "
            "const rel = String(link.getAttribute('rel') || '').toLowerCase(); "
            "return !rel.includes('noopener') && !rel.includes('noreferrer'); })"
            ".map((link) => ({ href: String(link.getAttribute('href') || ''), text: String(link.innerText || link.textContent || '').replace(/\\s+/g, ' ').trim(), "
            "rel: String(link.getAttribute('rel') || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Target Blank Links Have Rel")
    def generic_assert_all_target_blank_links_have_rel(self, fail_on_error=True):
        """Asserts every link with target=_blank has rel containing noopener or noreferrer.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when all target=_blank links include a safe rel value.

        Example:
        | ${result}= | Generic Assert All Target Blank Links Have Rel |
        """
        links = self.generic_capture_links_with_target_blank_missing_rel()
        ok = len(links) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Target=_blank links missing safe rel found: {links}")
        return ok

    @keyword("Generic Capture Buttons Without Type")
    def generic_capture_buttons_without_type(self):
        """Returns button elements that have no explicit non-empty type attribute.

        Arguments:
        No arguments.

        Returns:
        List of button descriptors (``id``, ``class`` and ``text``).

        Example:
        | ${result}= | Generic Capture Buttons Without Type |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('button')).filter((button) => { "
            "const type = button.getAttribute('type'); return !type || String(type).trim() === ''; })"
            ".map((button) => ({ id: String(button.id || ''), class: String(button.className || ''), "
            "text: String(button.innerText || button.textContent || '').replace(/\\s+/g, ' ').trim() })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Buttons Have Type")
    def generic_assert_all_buttons_have_type(self, fail_on_error=True):
        """Asserts every button element defines an explicit non-empty type attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every button has an explicit type attribute.

        Example:
        | ${result}= | Generic Assert All Buttons Have Type |
        """
        buttons = self.generic_capture_buttons_without_type()
        ok = len(buttons) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Buttons without type attribute found: {buttons}")
        return ok

    @keyword("Generic Capture Buttons Without Accessible Names")
    def generic_capture_buttons_without_accessible_names(self):
        """Returns buttons that have no visible text, aria-label or title.

        Arguments:
        No arguments.

        Returns:
        List of button descriptors (``id``, ``class`` and ``html`` snippet).

        Example:
        | ${result}= | Generic Capture Buttons Without Accessible Names |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('button')).filter((button) => { "
            "const text = String(button.innerText || button.textContent || '').replace(/\\s+/g, ' ').trim(); "
            "const label = String(button.getAttribute('aria-label') || '').trim(); "
            "const title = String(button.getAttribute('title') || '').trim(); "
            "return text === '' && label === '' && title === ''; })"
            ".map((button) => ({ id: String(button.id || ''), class: String(button.className || ''), "
            "html: String(button.outerHTML || '').slice(0, 160) })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert Page Has No Buttons Without Accessible Names")
    def generic_assert_page_has_no_buttons_without_accessible_names(self, fail_on_error=True):
        """Asserts every button has visible text, an aria-label or a title.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every button has an accessible name.

        Example:
        | ${result}= | Generic Assert Page Has No Buttons Without Accessible Names |
        """
        buttons = self.generic_capture_buttons_without_accessible_names()
        ok = len(buttons) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Buttons without accessible names found: {buttons}")
        return ok

    @keyword("Generic Capture Empty Headings")
    def generic_capture_empty_headings(self):
        """Returns heading elements whose normalized visible text is empty.

        Arguments:
        No arguments.

        Returns:
        List of empty heading descriptors (``tag``, ``id`` and ``class``).

        Example:
        | ${result}= | Generic Capture Empty Headings |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('h1, h2, h3, h4, h5, h6')).filter((heading) => { "
            "return String(heading.innerText || heading.textContent || '').replace(/\\s+/g, ' ').trim() === ''; })"
            ".map((heading) => ({ tag: String(heading.tagName || '').toLowerCase(), id: String(heading.id || ''), class: String(heading.className || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert Page Has Exactly One Main Landmark")
    def generic_assert_page_has_exactly_one_main_landmark(self, fail_on_error=True):
        """Asserts the page has exactly one main landmark (``<main>`` or role=main).

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when exactly one main landmark exists.

        Example:
        | ${result}= | Generic Assert Page Has Exactly One Main Landmark |
        """
        count = int(self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return document.querySelectorAll('main, [role=main]').length; }",
            all_elements=False,
        ) or 0)
        ok = count == 1
        if not ok and self._bool(fail_on_error):
            self._fail(f"Page has {count} main landmark(s), expected exactly 1")
        return ok

    @keyword("Generic Capture Inputs Without Autocomplete")
    def generic_capture_inputs_without_autocomplete(self):
        """Returns visible input fields that have no autocomplete attribute.

        Arguments:
        No arguments.

        Returns:
        List of input descriptors (``id``, ``name``, ``type`` and ``placeholder``).

        Example:
        | ${result}= | Generic Capture Inputs Without Autocomplete |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('input')).filter((input) => { "
            "const type = String(input.getAttribute('type') || 'text').toLowerCase(); "
            "if (['hidden', 'submit', 'button', 'reset', 'image', 'file'].includes(type)) { return false; } "
            "const style = window.getComputedStyle(input); const rect = input.getBoundingClientRect(); "
            "if (style.display === 'none' || style.visibility === 'hidden' || rect.width <= 0 || rect.height <= 0) { return false; } "
            "return !String(input.getAttribute('autocomplete') || '').trim(); })"
            ".map((input) => ({ id: String(input.id || ''), name: String(input.getAttribute('name') || ''), "
            "type: String(input.getAttribute('type') || 'text').toLowerCase(), placeholder: String(input.getAttribute('placeholder') || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Inputs Have Autocomplete")
    def generic_assert_all_inputs_have_autocomplete(self, fail_on_error=True):
        """Asserts every visible input field defines a non-empty autocomplete attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when all visible input fields define an autocomplete attribute.

        Example:
        | ${result}= | Generic Assert All Inputs Have Autocomplete |
        """
        inputs = self.generic_capture_inputs_without_autocomplete()
        ok = len(inputs) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Inputs without autocomplete attribute found: {inputs}")
        return ok

    @keyword("Generic Capture Iframes Without Title")
    def generic_capture_iframes_without_title(self):
        """Returns iframe elements that have no non-empty title attribute.

        Arguments:
        No arguments.

        Returns:
        List of iframe descriptors (``id``, ``src`` and ``name``).

        Example:
        | ${result}= | Generic Capture Iframes Without Title |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('iframe')).filter((frame) => { "
            "return String(frame.getAttribute('title') || '').trim() === ''; })"
            ".map((frame) => ({ id: String(frame.id || ''), src: String(frame.getAttribute('src') || ''), name: String(frame.getAttribute('name') || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Iframes Have Title")
    def generic_assert_all_iframes_have_title(self, fail_on_error=True):
        """Asserts every iframe element defines a non-empty title attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every iframe has a title attribute.

        Example:
        | ${result}= | Generic Assert All Iframes Have Title |
        """
        frames = self.generic_capture_iframes_without_title()
        ok = len(frames) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframes without title attribute found: {frames}")
        return ok

    @keyword("Generic Capture Tables Without Headers")
    def generic_capture_tables_without_headers(self):
        """Returns table elements that have no header cells, scope attributes or caption.

        Arguments:
        No arguments.

        Returns:
        List of table descriptors (``index``, ``id``, ``headers`` and ``rows``).

        Example:
        | ${result}= | Generic Capture Tables Without Headers |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('table')).filter((table) => { "
            "const hasTh = Array.from(table.querySelectorAll('tr')).some((row) => Array.from(row.children).some((cell) => cell.tagName === 'TH')); "
            "const hasScope = table.querySelector('[scope]') !== null; const hasCaption = table.querySelector('caption') !== null; "
            "return !hasTh && !hasScope && !hasCaption; })"
            ".map((table, index) => ({ index: index, id: String(table.id || ''), headers: table.querySelectorAll('th').length, rows: table.querySelectorAll('tr').length })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Tables Have Headers")
    def generic_assert_all_tables_have_headers(self, fail_on_error=True):
        """Asserts every table element has at least one header cell, scope attribute or caption.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every table has an accessible header.

        Example:
        | ${result}= | Generic Assert All Tables Have Headers |
        """
        tables = self.generic_capture_tables_without_headers()
        ok = len(tables) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Tables without headers found: {tables}")
        return ok

    @keyword("Generic Capture Videos Without Captions")
    def generic_capture_videos_without_captions(self):
        """Returns video elements that have no captions/subtitles track or accessible label.

        Arguments:
        No arguments.

        Returns:
        List of video descriptors (``index``, ``id`` and ``src``).

        Example:
        | ${result}= | Generic Capture Videos Without Captions |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('video')).filter((video) => { "
            "const tracks = Array.from(video.querySelectorAll('track')).some((track) => ['captions', 'subtitles'].includes(String(track.getAttribute('kind') || '').toLowerCase())); "
            "const label = String(video.getAttribute('aria-label') || video.getAttribute('title') || '').trim(); "
            "return !tracks && label === ''; })"
            ".map((video, index) => ({ index: index, id: String(video.id || ''), src: String(video.getAttribute('src') || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Videos Have Captions")
    def generic_assert_all_videos_have_captions(self, fail_on_error=True):
        """Asserts every video element has a captions/subtitles track or accessible label.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every video has captions, subtitles or a label.

        Example:
        | ${result}= | Generic Assert All Videos Have Captions |
        """
        videos = self.generic_capture_videos_without_captions()
        ok = len(videos) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Videos without captions found: {videos}")
        return ok

    @keyword("Generic Capture Images Without Dimensions")
    def generic_capture_images_without_dimensions(self):
        """Returns image elements missing positive width or height attributes.

        Arguments:
        No arguments.

        Returns:
        List of image descriptors (``index``, ``id``, ``src``, ``width`` and ``height``).

        Example:
        | ${result}= | Generic Capture Images Without Dimensions |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('img')).filter((img) => { "
            "const width = Number(img.getAttribute('width') || 0); const height = Number(img.getAttribute('height') || 0); "
            "return !(width > 0) || !(height > 0); })"
            ".map((img, index) => ({ index: index, id: String(img.id || ''), src: String(img.getAttribute('src') || ''), width: String(img.getAttribute('width') || ''), height: String(img.getAttribute('height') || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Images Have Dimensions")
    def generic_assert_all_images_have_dimensions(self, fail_on_error=True):
        """Asserts every image element defines positive width and height attributes.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every image has positive width and height attributes.

        Example:
        | ${result}= | Generic Assert All Images Have Dimensions |
        """
        images = self.generic_capture_images_without_dimensions()
        ok = len(images) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Images without dimensions found: {images}")
        return ok

    @keyword("Generic Capture Inputs Without Placeholders")
    def generic_capture_inputs_without_placeholders(self):
        """Returns visible text-like input elements that have no non-empty placeholder attribute.

        Arguments:
        No arguments.

        Returns:
        List of input descriptors (``index``, ``id``, ``name`` and ``type``).

        Example:
        | ${result}= | Generic Capture Inputs Without Placeholders |
        """
        script = (
            "(elements,arg)=>{ const skip = ['hidden', 'submit', 'button', 'reset', 'image', 'checkbox', 'radio', 'file']; "
            "return Array.from(document.querySelectorAll('input')).filter((input) => { "
            "const type = String(input.getAttribute('type') || 'text').toLowerCase(); "
            "if (skip.includes(type)) { return false; } "
            "const style = window.getComputedStyle(input); const rect = input.getBoundingClientRect(); "
            "if (style.display === 'none' || style.visibility === 'hidden' || rect.width <= 0 || rect.height <= 0) { return false; } "
            "return String(input.getAttribute('placeholder') || '').trim() === ''; })"
            ".map((input, index) => ({ index: index, id: String(input.id || ''), name: String(input.getAttribute('name') || ''), type: String(input.getAttribute('type') || 'text') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Inputs Have Placeholders")
    def generic_assert_all_inputs_have_placeholders(self, fail_on_error=True):
        """Asserts every visible text-like input defines a non-empty placeholder attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every visible text-like input has a placeholder.

        Example:
        | ${result}= | Generic Assert All Inputs Have Placeholders |
        """
        inputs = self.generic_capture_inputs_without_placeholders()
        ok = len(inputs) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Inputs without placeholders found: {inputs}")
        return ok

    @keyword("Generic Capture Iframes Without Sandbox")
    def generic_capture_iframes_without_sandbox(self):
        """Returns iframe elements that have no sandbox attribute.

        Arguments:
        No arguments.

        Returns:
        List of iframe descriptors (``index``, ``id``, ``src`` and ``name``).

        Example:
        | ${result}= | Generic Capture Iframes Without Sandbox |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('iframe')).filter((frame) => { "
            "return !frame.hasAttribute('sandbox'); })"
            ".map((frame, index) => ({ index: index, id: String(frame.id || ''), src: String(frame.getAttribute('src') || ''), name: String(frame.getAttribute('name') || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Iframes Have Sandbox")
    def generic_assert_all_iframes_have_sandbox(self, fail_on_error=True):
        """Asserts every iframe element defines a sandbox attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every iframe has a sandbox attribute.

        Example:
        | ${result}= | Generic Assert All Iframes Have Sandbox |
        """
        frames = self.generic_capture_iframes_without_sandbox()
        ok = len(frames) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Iframes without sandbox attribute found: {frames}")
        return ok

    @keyword("Generic Capture Links Without Accessible Name")
    def generic_capture_links_without_accessible_name(self):
        """Returns link elements that have no visible text and no accessible label.

        Arguments:
        No arguments.

        Returns:
        List of link descriptors (``index``, ``id``, ``href`` and ``text``).

        Example:
        | ${result}= | Generic Capture Links Without Accessible Name |
        """
        script = (
            "(elements,arg)=>{ const clean = (v) => String(v || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('a')).filter((link) => { "
            "const text = clean(link.innerText || link.textContent || link.getAttribute('aria-label') || link.getAttribute('title') || ''); "
            "const imgAlt = Array.from(link.querySelectorAll('img[alt]')).some((img) => clean(img.getAttribute('alt')) !== ''); "
            "return text === '' && !imgAlt; })"
            ".map((link, index) => ({ index: index, id: String(link.id || ''), href: String(link.getAttribute('href') || ''), text: clean(link.innerText || link.textContent || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Links Have Accessible Name")
    def generic_assert_all_links_have_accessible_name(self, fail_on_error=True):
        """Asserts every link element has visible text, an aria-label/title or a described image.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every link has an accessible name.

        Example:
        | ${result}= | Generic Assert All Links Have Accessible Name |
        """
        links = self.generic_capture_links_without_accessible_name()
        ok = len(links) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Links without accessible name found: {links}")
        return ok

    @keyword("Generic Capture Forms Without Accessible Name")
    def generic_capture_forms_without_accessible_name(self):
        """Returns form elements that have no accessible label, title, aria-labelledby or name.

        Arguments:
        No arguments.

        Returns:
        List of form descriptors (``index``, ``id``, ``action`` and ``method``).

        Example:
        | ${result}= | Generic Capture Forms Without Accessible Name |
        """
        script = (
            "(elements,arg)=>{ const clean = (v) => String(v || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('form')).filter((form) => { "
            "const label = clean(form.getAttribute('aria-label') || form.getAttribute('title') || form.getAttribute('name') || ''); "
            "return label === '' && !form.hasAttribute('aria-labelledby'); })"
            ".map((form, index) => ({ index: index, id: String(form.id || ''), action: String(form.getAttribute('action') || ''), method: String(form.getAttribute('method') || 'get') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Forms Have Accessible Name")
    def generic_assert_all_forms_have_accessible_name(self, fail_on_error=True):
        """Asserts every form element has an accessible label, title, aria-labelledby or name.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every form has an accessible name.

        Example:
        | ${result}= | Generic Assert All Forms Have Accessible Name |
        """
        forms = self.generic_capture_forms_without_accessible_name()
        ok = len(forms) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Forms without accessible name found: {forms}")
        return ok

    @keyword("Generic Capture Selects Without Accessible Name")
    def generic_capture_selects_without_accessible_name(self):
        """Returns select elements that have no accessible label, title, aria-labelledby or name.

        Arguments:
        No arguments.

        Returns:
        List of select descriptors (``index``, ``id`` and ``name``).

        Example:
        | ${result}= | Generic Capture Selects Without Accessible Name |
        """
        script = (
            "(elements,arg)=>{ const clean = (v) => String(v || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('select')).filter((select) => { "
            "let label = clean(select.getAttribute('aria-label') || select.getAttribute('title') || select.getAttribute('name') || ''); "
            "if (!label && select.labels && select.labels.length) { label = clean(Array.from(select.labels).map((l) => l.innerText || l.textContent || '').join(' ')); } "
            "if (!label && select.closest) { const wrap = select.closest('label'); if (wrap) { label = clean(wrap.innerText || wrap.textContent || ''); } } "
            "return label === '' && !select.hasAttribute('aria-labelledby'); })"
            ".map((select, index) => ({ index: index, id: String(select.id || ''), name: String(select.getAttribute('name') || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Selects Have Accessible Name")
    def generic_assert_all_selects_have_accessible_name(self, fail_on_error=True):
        """Asserts every select element has an accessible label, title, aria-labelledby or name.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every select has an accessible name.

        Example:
        | ${result}= | Generic Assert All Selects Have Accessible Name |
        """
        selects = self.generic_capture_selects_without_accessible_name()
        ok = len(selects) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Selects without accessible name found: {selects}")
        return ok

    @keyword("Generic Capture Textareas Without Accessible Name")
    def generic_capture_textareas_without_accessible_name(self):
        """Returns textarea elements that have no accessible label, title, aria-labelledby or name.

        Arguments:
        No arguments.

        Returns:
        List of textarea descriptors (``index``, ``id`` and ``name``).

        Example:
        | ${result}= | Generic Capture Textareas Without Accessible Name |
        """
        script = (
            "(elements,arg)=>{ const clean = (v) => String(v || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('textarea')).filter((field) => { "
            "let label = clean(field.getAttribute('aria-label') || field.getAttribute('title') || field.getAttribute('name') || ''); "
            "if (!label && field.labels && field.labels.length) { label = clean(Array.from(field.labels).map((l) => l.innerText || l.textContent || '').join(' ')); } "
            "if (!label && field.closest) { const wrap = field.closest('label'); if (wrap) { label = clean(wrap.innerText || wrap.textContent || ''); } } "
            "return label === '' && !field.hasAttribute('aria-labelledby'); })"
            ".map((field, index) => ({ index: index, id: String(field.id || ''), name: String(field.getAttribute('name') || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Textareas Have Accessible Name")
    def generic_assert_all_textareas_have_accessible_name(self, fail_on_error=True):
        """Asserts every textarea element has an accessible label, title, aria-labelledby or name.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every textarea has an accessible name.

        Example:
        | ${result}= | Generic Assert All Textareas Have Accessible Name |
        """
        textareas = self.generic_capture_textareas_without_accessible_name()
        ok = len(textareas) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Textareas without accessible name found: {textareas}")
        return ok

    @keyword("Generic Capture Fieldsets Without Legend")
    def generic_capture_fieldsets_without_legend(self):
        """Returns fieldset elements that have no non-empty legend.

        Arguments:
        No arguments.

        Returns:
        List of fieldset descriptors (``index``, ``id`` and ``name``).

        Example:
        | ${result}= | Generic Capture Fieldsets Without Legend |
        """
        script = (
            "(elements,arg)=>{ const clean = (v) => String(v || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('fieldset')).filter((fieldset) => { "
            "const legend = fieldset.querySelector('legend'); "
            "return !(legend && clean(legend.innerText || legend.textContent || '') !== ''); })"
            ".map((fieldset, index) => ({ index: index, id: String(fieldset.id || ''), name: String(fieldset.getAttribute('name') || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Fieldsets Have Legend")
    def generic_assert_all_fieldsets_have_legend(self, fail_on_error=True):
        """Asserts every fieldset element has a non-empty legend.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every fieldset has a non-empty legend.

        Example:
        | ${result}= | Generic Assert All Fieldsets Have Legend |
        """
        fieldsets = self.generic_capture_fieldsets_without_legend()
        ok = len(fieldsets) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Fieldsets without legend found: {fieldsets}")
        return ok

    @keyword("Generic Capture Inputs Without Name")
    def generic_capture_inputs_without_name(self):
        """Returns input elements that have no non-empty name attribute.

        Arguments:
        No arguments.

        Returns:
        List of input descriptors (``index``, ``id`` and ``type``).

        Example:
        | ${result}= | Generic Capture Inputs Without Name |
        """
        script = (
            "(elements,arg)=>{ const clean = (v) => String(v || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('input')).filter((field) => clean(field.getAttribute('name') || '') === '')"
            ".map((field, index) => ({ index: index, id: String(field.id || ''), type: String(field.getAttribute('type') || 'text') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Inputs Have Name")
    def generic_assert_all_inputs_have_name(self, fail_on_error=True):
        """Asserts every input element has a non-empty name attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every input has a non-empty name attribute.

        Example:
        | ${result}= | Generic Assert All Inputs Have Name |
        """
        inputs = self.generic_capture_inputs_without_name()
        ok = len(inputs) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Inputs without name found: {inputs}")
        return ok

    @keyword("Generic Capture Selects Without Name")
    def generic_capture_selects_without_name(self):
        """Returns select elements that have no non-empty name attribute.

        Arguments:
        No arguments.

        Returns:
        List of select descriptors (``index``, ``id`` and ``type``).

        Example:
        | ${result}= | Generic Capture Selects Without Name |
        """
        script = (
            "(elements,arg)=>{ const clean = (v) => String(v || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('select')).filter((field) => clean(field.getAttribute('name') || '') === '')"
            ".map((field, index) => ({ index: index, id: String(field.id || ''), type: 'select' })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Selects Have Name")
    def generic_assert_all_selects_have_name(self, fail_on_error=True):
        """Asserts every select element has a non-empty name attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every select has a non-empty name attribute.

        Example:
        | ${result}= | Generic Assert All Selects Have Name |
        """
        selects = self.generic_capture_selects_without_name()
        ok = len(selects) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Selects without name found: {selects}")
        return ok

    @keyword("Generic Capture Textareas Without Name")
    def generic_capture_textareas_without_name(self):
        """Returns textarea elements that have no non-empty name attribute.

        Arguments:
        No arguments.

        Returns:
        List of textarea descriptors (``index``, ``id`` and ``type``).

        Example:
        | ${result}= | Generic Capture Textareas Without Name |
        """
        script = (
            "(elements,arg)=>{ const clean = (v) => String(v || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('textarea')).filter((field) => clean(field.getAttribute('name') || '') === '')"
            ".map((field, index) => ({ index: index, id: String(field.id || ''), type: 'textarea' })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Textareas Have Name")
    def generic_assert_all_textareas_have_name(self, fail_on_error=True):
        """Asserts every textarea element has a non-empty name attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every textarea has a non-empty name attribute.

        Example:
        | ${result}= | Generic Assert All Textareas Have Name |
        """
        textareas = self.generic_capture_textareas_without_name()
        ok = len(textareas) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Textareas without name found: {textareas}")
        return ok

    @keyword("Generic Capture Buttons Without Name")
    def generic_capture_buttons_without_name(self):
        """Returns button elements that have no non-empty name attribute.

        Arguments:
        No arguments.

        Returns:
        List of button descriptors (``index``, ``id`` and ``type``).

        Example:
        | ${result}= | Generic Capture Buttons Without Name |
        """
        script = (
            "(elements,arg)=>{ const clean = (v) => String(v || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('button')).filter((field) => clean(field.getAttribute('name') || '') === '')"
            ".map((field, index) => ({ index: index, id: String(field.id || ''), type: String(field.getAttribute('type') || 'submit') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Buttons Have Name")
    def generic_assert_all_buttons_have_name(self, fail_on_error=True):
        """Asserts every button element has a non-empty name attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every button has a non-empty name attribute.

        Example:
        | ${result}= | Generic Assert All Buttons Have Name |
        """
        buttons = self.generic_capture_buttons_without_name()
        ok = len(buttons) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Buttons without name found: {buttons}")
        return ok

    @keyword("Generic Capture Links Without Text")
    def generic_capture_links_without_text(self):
        """Returns link elements that have no visible text content.

        Arguments:
        No arguments.

        Returns:
        List of link descriptors (``index``, ``id`` and ``href``).

        Example:
        | ${result}= | Generic Capture Links Without Text |
        """
        script = (
            "(elements,arg)=>{ const clean = (v) => String(v || '').replace(/\\s+/g, ' ').trim(); "
            "return Array.from(document.querySelectorAll('a')).filter((link) => clean(link.innerText || link.textContent || '') === '')"
            ".map((link, index) => ({ index: index, id: String(link.id || ''), href: String(link.getAttribute('href') || '') })); }"
        )
        result = self.web.evaluate_javascript("html", script, all_elements=False)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Links Have Text")
    def generic_assert_all_links_have_text(self, fail_on_error=True):
        """Asserts every link element has visible text content.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every link has visible text.

        Example:
        | ${result}= | Generic Assert All Links Have Text |
        """
        links = self.generic_capture_links_without_text()
        ok = len(links) == 0
        if not ok and self._bool(fail_on_error):
            self._fail(f"Links without text found: {links}")
        return ok

    @keyword("Generic Capture Audio Without Controls")
    def generic_capture_audio_without_controls(self):
        """Returns audio elements on the page that lack a controls attribute.

        Arguments:
        No arguments.

        Returns:
        List of audio source/id/HTML descriptors without playback controls.

        Example:
        | ${result}= | Generic Capture Audio Without Controls |
        """
        result = self._eval(
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('audio')).filter((audio) => !audio.hasAttribute('controls'))"
            ".map((audio) => String(audio.getAttribute('src') || audio.id || String(audio.outerHTML || '').slice(0, 120))); }"
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Assert All Audio Have Controls")
    def generic_assert_all_audio_have_controls(self, fail_on_error=True):
        """Asserts every audio element on the page exposes playback controls.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every audio element has a controls attribute.

        Example:
        | ${result}= | Generic Assert All Audio Have Controls |
        """
        return self._finish(self.generic_capture_audio_without_controls(), "audio elements without controls", fail_on_error)

    @keyword("Generic Capture Videos Without Controls")
    def generic_capture_videos_without_controls(self):
        """Returns video elements on the page that lack a controls attribute.

        Arguments:
        No arguments.

        Returns:
        List of video source/id/HTML descriptors without playback controls.

        Example:
        | ${result}= | Generic Capture Videos Without Controls |
        """
        result = self._eval(
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('video')).filter((video) => !video.hasAttribute('controls'))"
            ".map((video) => String(video.getAttribute('src') || video.id || String(video.outerHTML || '').slice(0, 120))); }"
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Assert All Videos Have Controls")
    def generic_assert_all_videos_have_controls(self, fail_on_error=True):
        """Asserts every video element on the page exposes playback controls.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every video element has a controls attribute.

        Example:
        | ${result}= | Generic Assert All Videos Have Controls |
        """
        return self._finish(self.generic_capture_videos_without_controls(), "video elements without controls", fail_on_error)

    @keyword("Generic Capture Forms Without Autocomplete")
    def generic_capture_forms_without_autocomplete(self):
        """Returns form descriptors for forms that lack a non-empty autocomplete attribute.

        Arguments:
        No arguments.

        Returns:
        List of form id/name/index descriptors without autocomplete.

        Example:
        | ${result}= | Generic Capture Forms Without Autocomplete |
        """
        result = self._eval(
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('form')).filter((form) => !String(form.getAttribute('autocomplete') || '').trim())"
            ".map((form, index) => String(form.id || form.getAttribute('name') || ('form-' + (index + 1)))); }"
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Assert All Forms Have Autocomplete")
    def generic_assert_all_forms_have_autocomplete(self, fail_on_error=True):
        """Asserts every form on the page defines a non-empty autocomplete attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every form has a non-empty autocomplete attribute.

        Example:
        | ${result}= | Generic Assert All Forms Have Autocomplete |
        """
        return self._finish(self.generic_capture_forms_without_autocomplete(), "forms without autocomplete", fail_on_error)

    @keyword("Generic Capture Links Without Title")
    def generic_capture_links_without_title(self):
        """Returns link descriptors for links that lack a non-empty title attribute.

        Arguments:
        No arguments.

        Returns:
        List of link descriptors (``index``, ``id`` and ``href``) without title.

        Example:
        | ${result}= | Generic Capture Links Without Title |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('a'))"
            ".filter((link) => !String(link.getAttribute('title') || '').trim())"
            ".map((link, index) => ({ index: index, id: String(link.id || ''), href: String(link.getAttribute('href') || '') })); }"
        )
        result = self._eval(script)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Links Have Title")
    def generic_assert_all_links_have_title(self, fail_on_error=True):
        """Asserts every link element has a non-empty title attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every link has a non-empty title attribute.

        Example:
        | ${result}= | Generic Assert All Links Have Title |
        """
        return self._finish(self.generic_capture_links_without_title(), "links without title", fail_on_error)

    @keyword("Generic Capture Links Without Aria Label")
    def generic_capture_links_without_aria_label(self):
        """Returns link descriptors for links that lack a non-empty aria-label attribute.

        Arguments:
        No arguments.

        Returns:
        List of link descriptors (``index``, ``id`` and ``href``) without aria-label.

        Example:
        | ${result}= | Generic Capture Links Without Aria Label |
        """
        script = (
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('a'))"
            ".filter((link) => !String(link.getAttribute('aria-label') || '').trim())"
            ".map((link, index) => ({ index: index, id: String(link.id || ''), href: String(link.getAttribute('href') || '') })); }"
        )
        result = self._eval(script)
        return [dict(item) for item in (result or [])]

    @keyword("Generic Assert All Links Have Aria Label")
    def generic_assert_all_links_have_aria_label(self, fail_on_error=True):
        """Asserts every link element has a non-empty aria-label attribute.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every link has a non-empty aria-label attribute.

        Example:
        | ${result}= | Generic Assert All Links Have Aria Label |
        """
        return self._finish(self.generic_capture_links_without_aria_label(), "links without aria-label", fail_on_error)

    @keyword("Generic Capture Tables Without Captions")
    def generic_capture_tables_without_captions(self):
        """Returns table descriptors for tables that lack a non-empty caption element.

        Arguments:
        No arguments.

        Returns:
        List of table id/index descriptors without captions.

        Example:
        | ${result}= | Generic Capture Tables Without Captions |
        """
        result = self._eval(
            "(elements,arg)=>{ return Array.from(document.querySelectorAll('table')).filter((table) => { "
            "const caption = table.querySelector('caption'); return !caption || !String(caption.innerText || caption.textContent || '').trim(); })"
            ".map((table, index) => String(table.id || table.getAttribute('aria-label') || ('table-' + (index + 1)))); }"
        )
        return [str(item) for item in (result or [])]

    @keyword("Generic Assert All Tables Have Captions")
    def generic_assert_all_tables_have_captions(self, fail_on_error=True):
        """Asserts every table on the page has a non-empty caption element.

        Arguments:
        - ``fail_on_error`` (default ``True``): When ``True`` (default), fail the test on assertion mismatch; when ``False``, log and return ``False``.

        Returns:
        Boolean ``True`` when every table has a non-empty caption.

        Example:
        | ${result}= | Generic Assert All Tables Have Captions |
        """
        return self._finish(self.generic_capture_tables_without_captions(), "tables without captions", fail_on_error)

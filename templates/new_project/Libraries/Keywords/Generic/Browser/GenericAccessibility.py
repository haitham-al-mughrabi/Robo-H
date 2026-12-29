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

import os

from robot.api import logger
from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericReporting(GenericSupport):
    """Generic report/log attachment keywords."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    @keyword("Add Image Source To Logs")
    def add_image_source_to_logs(self, image_path, image_width="600px"):
        """Adds image source to logs.

        Arguments:
        - ``image_path`` (required): Filesystem path of the image file.
        - ``image_width`` (default ``'600px'``): Optional image width value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Add Image Source To Logs | /tmp/image.png |
        """
        logger.info(f'<img src="{image_path}" width="{image_width}">', html=True)

    @keyword("Add Video Source To Logs")
    def add_video_source_to_logs(self, video_path, video_width=600):
        """Adds video source to logs.

        Arguments:
        - ``video_path`` (required): Filesystem path of the video file.
        - ``video_width`` (default ``600``): Optional video width value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Add Video Source To Logs | /tmp/video.mp4 |
        """
        logger.info(
            f'<video width="{video_width}" controls>'
            f'<source src="{video_path}" type="video/webm">Execution</video>',
            html=True,
        )

    @keyword("Add Multiple Video Sources To Logs")
    def add_multiple_video_sources_to_logs(self, directory_path):
        """Adds multiple video sources to logs.

        Arguments:
        - ``directory_path`` (required): Filesystem directory path.

        Returns:
        None. Performs the action and fails if it cannot complete.

        Example:
        | Add Multiple Video Sources To Logs | /tmp/output |
        """
        if not os.path.isdir(directory_path):
            raise AssertionError(f"Directory does not exist: {directory_path}")
        for name in sorted(os.listdir(directory_path)):
            path = os.path.join(directory_path, name)
            if os.path.isfile(path):
                self.add_video_source_to_logs(path)

    @keyword("Generic Log Step Message")
    def generic_log_step_message(self, message, level="INFO", highlight=False):
        """Logs step message.

        Arguments:
        - ``message`` (required): Message text to log, display or validate.
        - ``level`` (default ``'INFO'``): Optional level value; the default or a generated value is used when omitted.
        - ``highlight`` (default ``False``): Optional highlight value; the default or a generated value is used when omitted.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Log Step Message | Step completed |
        """
        text = str(message)
        if self._bool(highlight):
            text = f"<b>{text}</b>"
        level_name = str(level or "INFO").strip().upper()
        if level_name == "DEBUG":
            logger.debug(text, html=self._bool(highlight))
        elif level_name in ("WARN", "WARNING"):
            logger.warn(text, html=self._bool(highlight))
        elif level_name == "ERROR":
            logger.error(text, html=self._bool(highlight))
        else:
            logger.info(text, html=self._bool(highlight))
        return text

    @keyword("Generic Highlight Element")
    def generic_highlight_element(
        self,
        element_locator,
        color="red",
        thickness="3px",
        offset="2px",
        duration="2s",
        take_screenshot=False,
    ):
        """Performs the highlight element keyword.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.
        - ``color`` (default ``'red'``): Optional color value; the default or a generated value is used when omitted.
        - ``thickness`` (default ``'3px'``): Optional thickness value; the default or a generated value is used when omitted.
        - ``offset`` (default ``'2px'``): Optional offset value; the default or a generated value is used when omitted.
        - ``duration`` (default ``'2s'``): Optional duration value; the default or a generated value is used when omitted.
        - ``take_screenshot`` (default ``False``): Optional take screenshot value; the default or a generated value is used when omitted.

        Returns:
        Boolean result indicating whether the condition holds.

        Example:
        | ${result}= | Generic Highlight Element | //div |
        """
        from robot.utils import timestr_to_secs

        try:
            duration_ms = int(float(str(duration).replace("ms", "")) if str(duration).strip().endswith("ms") else timestr_to_secs(str(duration)) * 1000)
        except Exception:
            duration_ms = 2000
        script = (
            "(elements,arg)=>{ if (!elements) { return false; } "
            "const previousOutline = elements.style.outline; "
            "const previousOffset = elements.style.outlineOffset; "
            "elements.style.outline = arg[1] + ' solid ' + arg[0]; "
            "elements.style.outlineOffset = arg[2]; "
            "setTimeout(function () { elements.style.outline = previousOutline; "
            "elements.style.outlineOffset = previousOffset; }, arg[3]); "
            "return true; }"
        )
        ok = self.web.evaluate_javascript(
            str(element_locator).replace("\n", ""),
            script,
            arg=[color, thickness, offset, duration_ms],
            all_elements=False,
        )
        if not ok:
            raise AssertionError(f"Element '{element_locator}' was not found for highlighting")
        if self._bool(take_screenshot):
            self.web.take_screenshot(selector=str(element_locator).replace("\n", ""))
        return True

    @keyword("Generic Attach File To Logs")
    def generic_attach_file_to_logs(self, file_path, label=None):
        """Attaches file to logs.

        Arguments:
        - ``file_path`` (required): Path to the file whose content should be read or uploaded.
        - ``label`` (default ``None``): Visible label text used to locate the field.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Attach File To Logs | /tmp/data.yaml |
        """
        import os
        from pathlib import Path as _Path

        image_extensions = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".bmp"}
        if not os.path.exists(file_path):
            raise AssertionError(f"File does not exist: {file_path}")
        if _Path(file_path).suffix.lower() in image_extensions:
            self.add_image_source_to_logs(file_path)
            return file_path
        text = label or os.path.basename(file_path)
        href = _Path(file_path).absolute().as_uri()
        logger.info(f'<a href="{href}" target="_blank">{text}</a>', html=True)
        return file_path

    @keyword("Generic Capture Screenshot")
    def generic_capture_screenshot(self, selector=None, full_page=True, log_screenshot=True):
        """Captures a page or element screenshot and embeds it in the log.

        Arguments:
        - ``selector`` (default ``None``): Optional selector value; the default or a generated value is used when omitted.
        - ``full_page`` (default ``True``): Optional full page value; the default or a generated value is used when omitted.
        - ``log_screenshot`` (default ``True``): Optional log screenshot value; the default or a generated value is used when omitted.

        Returns:
        Captured value from the page or element (string, boolean or structured data depending on the target).

        Example:
        | ${result}= | Generic Capture Screenshot |
        """
        target = str(selector).replace("\n", "") if selector else None
        return self.web.take_screenshot(
            selector=target,
            full_page=full_page,
            log_screenshot=log_screenshot,
        )

    @keyword("Generic Log Page Info")
    def generic_log_page_info(self, message=""):
        """Logs the current page title and URL (with an optional prefix).

        Arguments:
        - ``message`` (default ``''``): Message text to log, display or validate.

        Returns:
        Dictionary with keys: ``title``, ``url``.

        Example:
        | ${result}= | Generic Log Page Info |
        """
        title = self.web.get_title()
        url = self.web.get_location()
        prefix = f"{message} | " if message else ""
        text = f"{prefix}title='{title}' url='{url}'"
        logger.info(text)
        return {"title": title, "url": url}

    @keyword("Generic Log Element Info")
    def generic_log_element_info(self, element_locator):
        """Logs tag, id, classes, bounding box and text of an element; returns the info dict.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Log Element Info | //div |
        """
        locator = str(element_locator).replace("\n", "")
        info = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return null; } "
            "const r = elements.getBoundingClientRect(); "
            "return {tag: String(elements.tagName || '').toLowerCase(), id: elements.id || '', "
            "classes: Array.from(elements.classList || []), "
            "bbox: {x: r.x, y: r.y, width: r.width, height: r.height}, "
            "text: String(elements.innerText || elements.textContent || '').trim().slice(0, 300)}; }",
            all_elements=False,
        )
        if info is None:
            raise AssertionError(f"Element '{locator}' was not found")
        info = dict(info)
        logger.info(f"Element info for '{locator}': {info}")
        return info

    @keyword("Generic Attach JSON To Logs")
    def generic_attach_json_to_logs(self, data, title=None):
        """Logs a Python object as formatted JSON inside the report.

        Arguments:
        - ``data`` (required): Input payload or values passed to the keyword.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Attach JSON To Logs | ${DATA} |
        """
        import json

        payload = json.dumps(data, indent=2, ensure_ascii=False, default=str)
        heading = f"<b>{title}</b>" if title else ""
        logger.info(f'{heading}<pre>{payload}</pre>', html=True)
        return payload

    @keyword("Generic Log Key Values")
    def generic_log_key_values(self, title, data):
        """Logs a dictionary as a simple HTML key/value table and returns it.

        Arguments:
        - ``title`` (required): Optional title shown for the attachment.
        - ``data`` (required): Input payload or values passed to the keyword.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Log Key Values | Sample | ${DATA} |
        """
        rows = "".join(
            f"<tr><td>{key}</td><td>{value}</td></tr>"
            for key, value in (data or {}).items()
        )
        html = (
            f"<b>{title}</b><table><tr><th>Key</th><th>Value</th></tr>{rows}</table>"
        )
        logger.info(html, html=True)
        return data

    @keyword("Generic Attach XML To Logs")
    def generic_attach_xml_to_logs(self, xml_text, title=None):
        """Logs XML text in a preformatted block inside the report.

        Arguments:
        - ``xml_text`` (required): XML text content to process.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Attach XML To Logs | <root/> |
        """
        import html as _html

        escaped = _html.escape(str(xml_text or ""))
        heading = f"<b>{title}</b>" if title else ""
        logger.info(f"{heading}<pre>{escaped}</pre>", html=True)
        return xml_text

    @keyword("Generic Attach HTML To Logs")
    def generic_attach_html_to_logs(self, html_content, title=None):
        """Logs raw HTML snippet into the report.

        Arguments:
        - ``html_content`` (required): HTML content to inject, compare or capture.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Attach HTML To Logs | <div>Hello</div> |
        """
        heading = f"<b>{title}</b>" if title else ""
        logger.info(f"{heading}{html_content}", html=True)
        return html_content

    @keyword("Generic Log Table")
    def generic_log_table(self, data, headers=None, title=None):
        """Logs a list of rows (or list of dicts) as an HTML table.

        Arguments:
        - ``data`` (required): Input payload or values passed to the keyword.
        - ``headers`` (default ``None``): Optional headers value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Log Table | ${DATA} |
        """
        import html as _html

        rows = list(data or [])
        if rows and isinstance(rows[0], dict):
            cols = list(headers or rows[0].keys())
            body_rows = ["".join(f"<td>{_html.escape(str(row.get(col, '')))}</td>" for col in cols) for row in rows]
        else:
            cols = list(headers or (range(1, max((len(row) for row in rows), default=1) + 1)))
            body_rows = ["".join(f"<td>{_html.escape(str(cell))}</td>" for cell in row) for row in rows]
        head = "".join(f"<th>{_html.escape(str(col))}</th>" for col in cols)
        title_html = f"<b>{_html.escape(str(title))}</b>" if title else ""
        table = (
            f"{title_html}<table style='border-collapse:collapse'>"
            f"<tr>{head}</tr>" + "".join(f"<tr>{row}</tr>" for row in body_rows) + "</table>"
        )
        logger.info(table, html=True)
        return rows

    @keyword("Generic Attach CSV To Logs")
    def generic_attach_csv_to_logs(self, rows, headers=None, title=None):
        """Logs rows as CSV inside a preformatted block in the report.

        Arguments:
        - ``rows`` (required): Row data or row index list.
        - ``headers`` (default ``None``): Optional headers value; the default or a generated value is used when omitted.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Attach CSV To Logs | 1 |
        """
        import csv
        import io
        import html as _html

        buffer = io.StringIO()
        writer = csv.writer(buffer)
        if headers:
            writer.writerow(list(headers))
        for row in rows or []:
            if isinstance(row, dict):
                writer.writerow([row.get(key, "") for key in (headers or row.keys())])
            else:
                writer.writerow(list(row))
        csv_text = buffer.getvalue()
        heading = f"<b>{title}</b>" if title else ""
        logger.info(f"{heading}<pre>{_html.escape(csv_text)}</pre>", html=True)
        return csv_text

    @keyword("Generic Log Browser Info")
    def generic_log_browser_info(self, message=""):
        """Logs current URL, title, readyState and viewport size; returns the info dict.

        Arguments:
        - ``message`` (default ``''``): Message text to log, display or validate.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Log Browser Info |
        """
        info = {
            "url": self.web.get_location(),
            "title": self.web.get_title(),
            "ready_state": self.web.get_ready_state(),
        }
        try:
            size = self.web.evaluate_javascript(
                "html",
                "(elements,arg)=>({width: window.innerWidth, height: window.innerHeight})",
                all_elements=False,
            )
            if size:
                info.update(dict(size))
        except Exception:
            pass
        prefix = f"{message} | " if message else ""
        logger.info(f"{prefix}{info}")
        return info


    @keyword("Generic Attach Text To Logs")
    def generic_attach_text_to_logs(self, text, title=None):
        """Attaches plain text to the Robot log, optionally with a title.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Attach Text To Logs | Welcome |
        """
        content = str(text)
        if title:
            logger.info(f"<b>{title}</b>", html=True)
        logger.info(content)
        return content

    @keyword("Generic Attach Markdown To Logs")
    def generic_attach_markdown_to_logs(self, markdown_text, expanded=True):
        """Attaches Markdown content to the Robot log inside a collapsible block.

        Arguments:
        - ``markdown_text`` (required): Markdown-formatted text.
        - ``expanded`` (default ``True``): Optional expanded value; the default or a generated value is used when omitted.

        Returns:
        String value captured from the page or element.

        Example:
        | ${result}= | Generic Attach Markdown To Logs | ${MARKDOWN_TEXT} |
        """
        import html as html_lib
        content = html_lib.escape(str(markdown_text))
        open_attr = " open" if self._bool(expanded) else ""
        logger.info(
            f"<details{open_attr}><summary>Markdown</summary><pre>{content}</pre></details>",
            html=True,
        )
        return str(markdown_text)

    @keyword("Generic Log Current URL")
    def generic_log_current_url(self):
        """Logs and returns the current page URL.

        Arguments:
        No arguments.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Log Current URL |
        """
        url = str(self.web.get_location() or "")
        logger.info(f"Current URL: {url}")
        return url

    @keyword("Generic Log Storage Snapshot")
    def generic_log_storage_snapshot(self):
        """Logs and returns current localStorage and sessionStorage contents.

        Arguments:
        No arguments.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Log Storage Snapshot |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const dump = (store) => { const out = {}; for (let i = 0; i < store.length; i++) { "
            "const key = store.key(i); out[key] = store.getItem(key); } return out; }; "
            "return { local_storage: dump(window.localStorage), session_storage: dump(window.sessionStorage) }; }",
            all_elements=False,
        )
        snapshot = dict(result or {})
        logger.info(f"Web storage snapshot: {snapshot}")
        return snapshot


    @keyword("Generic Log Performance Summary")
    def generic_log_performance_summary(self):
        """Logs and returns navigation timing metrics for the current page.

        Arguments:
        No arguments.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Log Performance Summary |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ const nav = performance.getEntriesByType ? performance.getEntriesByType('navigation')[0] : null; "
            "if (nav) { return { navigation_type: nav.type || '', duration_ms: Math.round(nav.duration || 0), "
            "dom_content_loaded_ms: Math.round(nav.domContentLoadedEventEnd || 0), load_event_ms: Math.round(nav.loadEventEnd || 0), "
            "transfer_size_bytes: nav.transferSize || 0, encoded_body_size: nav.encodedBodySize || 0 }; } "
            "if (performance.timing) { const t = performance.timing; const base = t.navigationStart || 0; "
            "return { navigation_type: t.type || '', duration_ms: Math.max(0, (t.loadEventEnd || 0) - base), "
            "dom_content_loaded_ms: Math.max(0, (t.domContentLoadedEventEnd || 0) - base), load_event_ms: Math.max(0, (t.loadEventEnd || 0) - base), "
            "transfer_size_bytes: t.transferSize || 0, encoded_body_size: t.encodedBodySize || 0 }; } return {}; }",
            all_elements=False,
        )
        metrics = dict(result or {})
        logger.info(f"Performance summary: {metrics}")
        return metrics


    @keyword("Generic Attach Text File To Logs")
    def generic_attach_text_file_to_logs(self, file_path, title=None):
        """Reads a text file and attaches its content to the Robot log.

        Arguments:
        - ``file_path`` (required): Path to the file whose content should be read or uploaded.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Attach Text File To Logs | /tmp/data.yaml |
        """
        path = str(file_path)
        if not os.path.isfile(path):
            self._fail(f"Text file does not exist: {path}")
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            content = handle.read()
        if title:
            logger.info(f"<b>{title}</b>", html=True)
        logger.info(content)
        return content

    @keyword("Generic Log Element Box")
    def generic_log_element_box(self, element_locator):
        """Logs and returns the bounding box (position and size) of an element.

        Arguments:
        - ``element_locator`` (required): XPath or CSS selector for the target element.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Log Element Box | //div |
        """
        locator = self._strip_locator(element_locator)
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ if (!elements) { return {}; } const r = elements.getBoundingClientRect(); "
            "return { x: r.x, y: r.y, top: r.top, right: r.right, bottom: r.bottom, left: r.left, width: r.width, height: r.height }; }",
            all_elements=False,
        )
        box = dict(result or {})
        logger.info(f"Element '{locator}' box: {box}")
        return box


    @keyword("Generic Attach JSON File To Logs")
    def generic_attach_json_file_to_logs(self, file_path, title=None):
        """Reads a JSON file, validates it and attaches it to the Robot log.

        Arguments:
        - ``file_path`` (required): Path to the file whose content should be read or uploaded.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Attach JSON File To Logs | /tmp/data.yaml |
        """
        import json
        path = str(file_path)
        if not os.path.isfile(path):
            self._fail(f"JSON file does not exist: {path}")
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
        if title:
            logger.info(f"<b>{title}</b>", html=True)
        logger.info(json.dumps(data, indent=2, ensure_ascii=False))
        return data


    @keyword("Generic Attach CSV File To Logs")
    def generic_attach_csv_file_to_logs(self, file_path, title=None):
        """Reads a CSV file and attaches its content to the Robot log.

        Arguments:
        - ``file_path`` (required): Path to the file whose content should be read or uploaded.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Attach CSV File To Logs | /tmp/data.yaml |
        """
        path = str(file_path)
        if not os.path.isfile(path):
            self._fail(f"CSV file does not exist: {path}")
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            content = handle.read()
        if title:
            logger.info(f"<b>{title}</b>", html=True)
        logger.info(content)
        return content

    @keyword("Generic Attach XML File To Logs")
    def generic_attach_xml_file_to_logs(self, file_path, title=None):
        """Reads and validates an XML file, then attaches it to the Robot log.

        Arguments:
        - ``file_path`` (required): Path to the file whose content should be read or uploaded.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Attach XML File To Logs | /tmp/data.yaml |
        """
        import xml.etree.ElementTree as ET
        path = str(file_path)
        if not os.path.isfile(path):
            self._fail(f"XML file does not exist: {path}")
        try:
            ET.parse(path)
        except ET.ParseError as exc:
            self._fail(f"Invalid XML file '{path}': {exc}")
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            content = handle.read()
        if title:
            logger.info(f"<b>{title}</b>", html=True)
        logger.info(content)
        return content


    @keyword("Generic Log Environment Info")
    def generic_log_environment_info(self):
        """Logs and returns browser environment details (user agent, locale, timezone, viewport).

        Arguments:
        No arguments.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Log Environment Info |
        """
        result = self.web.evaluate_javascript(
            "html",
            "(elements,arg)=>{ return { user_agent: navigator.userAgent || '', platform: navigator.platform || '', "
            "language: navigator.language || '', languages: Array.from(navigator.languages || []), "
            "timezone: (Intl.DateTimeFormat().resolvedOptions ? Intl.DateTimeFormat().resolvedOptions().timeZone : ''), "
            "online: Boolean(navigator.onLine), cookies_enabled: Boolean(navigator.cookieEnabled), "
            "screen_width: window.screen ? window.screen.width : 0, screen_height: window.screen ? window.screen.height : 0, "
            "viewport_width: window.innerWidth, viewport_height: window.innerHeight, device_pixel_ratio: Number(window.devicePixelRatio || 1), "
            "color_scheme: (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light' }; }",
            all_elements=False,
        )
        info = dict(result or {})
        logger.info(f"Environment info: {info}")
        return info


    @keyword("Generic Attach HTML File To Logs")
    def generic_attach_html_file_to_logs(self, file_path, title=None):
        """Reads an HTML file and attaches its content to the Robot log.

        Arguments:
        - ``file_path`` (required): Path to the file whose content should be read or uploaded.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        None. Performs the reporting/logging action.

        Example:
        | ${result}= | Generic Attach HTML File To Logs | /tmp/data.yaml |
        """
        path = str(file_path)
        if not os.path.isfile(path):
            self._fail(f"HTML file does not exist: {path}")
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            content = handle.read()
        if title:
            logger.info(f"<b>{title}</b>", html=True)
        logger.info(content)
        return content


    @keyword("Generic Attach YAML File To Logs")
    def generic_attach_yaml_file_to_logs(self, file_path, title=None):
        """Reads a YAML/text file and attaches its content to the Robot log.

        Arguments:
        - ``file_path`` (required): Path to the file whose content should be read or uploaded.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        The attached file content as a string.

        Example:
        | ${result}= | Generic Attach YAML File To Logs | /tmp/data.yaml |
        """
        path = str(file_path)
        if not os.path.isfile(path):
            self._fail(f"YAML file does not exist: {path}")
        with open(path, "r", encoding="utf-8", errors="replace") as handle:
            content = handle.read()
        if title:
            logger.info(f"<b>{title}</b>", html=True)
        logger.info(content)
        return content



    @keyword("Generic Attach YAML Text To Logs")
    def generic_attach_yaml_text_to_logs(self, yaml_text, title=None):
        """Logs YAML/text content directly to the Robot log.

        Arguments:
        - ``yaml_text`` (required): YAML or text content to log.
        - ``title`` (default ``None``): Optional title shown for the attachment.

        Returns:
        The logged text as a string.

        Example:
        | ${result}= | Generic Attach YAML Text To Logs | key: value | Payload |
        """
        content = str(yaml_text)
        if title:
            logger.info(f"<b>{title}</b>", html=True)
        logger.info(content)
        return content



    @keyword("Generic Log List As Bullets")
    def generic_log_list_as_bullets(self, items, title=None):
        """Logs each item in a list as a bullet line.

        Arguments:
        - ``items`` (required): List/tuple of items or newline-separated text to log.
        - ``title`` (default ``None``): Optional bold title logged before the list.

        Returns:
        List of the logged item strings.

        Example:
        | ${result}= | Generic Log List As Bullets | @{items} | Items |
        """
        if isinstance(items, (list, tuple)):
            values = [str(item) for item in items]
        else:
            values = [line.strip() for line in str(items).splitlines() if line.strip()]
        if title:
            logger.info(f"<b>{title}</b>", html=True)
        for item in values:
            logger.info(f"- {item}")
        return values



    @keyword("Generic Log Numbered List")
    def generic_log_numbered_list(self, items, title=None):
        """Logs each list item as a numbered line.

        Arguments:
        - ``items`` (required): List/tuple of items or newline-separated text.
        - ``title`` (default ``None``): Optional bold title logged before the list.

        Returns:
        List of the logged item strings.

        Example:
        | ${result}= | Generic Log Numbered List | @{items} | Steps |
        """
        if isinstance(items, (list, tuple)):
            values = [str(item) for item in items]
        else:
            values = [line.strip() for line in str(items).splitlines() if line.strip()]
        if title:
            logger.info(f"<b>{title}</b>", html=True)
        for index, item in enumerate(values, start=1):
            logger.info(f"{index}. {item}")
        return values



    @keyword("Generic Log Section Header")
    def generic_log_section_header(self, title, level=1):
        """Logs a section header line with optional heading level.

        Arguments:
        - ``title`` (required): Header text to log.
        - ``level`` (default ``1``): Heading level (1-6) used to prefix the title with ``#`` characters.

        Returns:
        The formatted header string.

        Example:
        | ${result}= | Generic Log Section Header | Checkout Flow | 2 |
        """
        lvl = min(6, max(1, int(level)))
        text = f"{'#' * lvl} {title}"
        logger.info(f"<b>{text}</b>", html=True)
        return text



    @keyword("Generic Log Bold Message")
    def generic_log_bold_message(self, message):
        """Logs a message in bold formatting in the Robot log.

        Arguments:
        - ``message`` (required): Message text to display.

        Returns:
        None. The message is written to the log in bold HTML.

        Example:
        | Generic Log Bold Message | Verify checkout totals |
        """
        logger.info(f"<b>{message}</b>", html=True)

    @keyword("Generic Log Warning Message")
    def generic_log_warning_message(self, message):
        """Logs a warning-level message in the Robot log.

        Arguments:
        - ``message`` (required): Warning text to display.

        Returns:
        None. The warning is written to the log.

        Example:
        | Generic Log Warning Message | Coupon expired before checkout |
        """
        logger.warn(str(message))



    @keyword("Generic Log Success Message")
    def generic_log_success_message(self, message):
        """Logs a success message in the Robot log.

        Arguments:
        - ``message`` (required): Success text to display.

        Returns:
        None. The message is written to the log with a success prefix.

        Example:
        | Generic Log Success Message | Login completed |
        """
        logger.info(f"SUCCESS: {message}")

    @keyword("Generic Log Error Message")
    def generic_log_error_message(self, message):
        """Logs an error-level message in the Robot log.

        Arguments:
        - ``message`` (required): Error text to display.

        Returns:
        None. The error message is written to the log.

        Example:
        | Generic Log Error Message | Payment gateway returned an error |
        """
        logger.error(str(message))



    @keyword("Generic Log Info Message")
    def generic_log_info_message(self, message):
        """Logs an info-level message in the Robot log.

        Arguments:
        - ``message`` (required): Info text to display.

        Returns:
        None. The message is written to the log at INFO level.

        Example:
        | Generic Log Info Message | Starting checkout flow |
        """
        logger.info(str(message))

    @keyword("Generic Log Debug Message")
    def generic_log_debug_message(self, message):
        """Logs a debug-level message in the Robot log.

        Arguments:
        - ``message`` (required): Debug text to display.

        Returns:
        None. The message is written to the log at DEBUG level.

        Example:
        | Generic Log Debug Message | Current cart count is 2 |
        """
        logger.debug(str(message))



    @keyword("Generic Log Divider Line")
    def generic_log_divider_line(self, character="-", length=60):
        """Logs a divider line made of repeated characters.

        Arguments:
        - ``character`` (default ``'-'``): Character or short string used to build the divider.
        - ``length`` (default ``60``): Number of characters in the divider line.

        Returns:
        None. The divider line is written to the log.

        Example:
        | Generic Log Divider Line | - | 60 |
        """
        count = max(1, int(length))
        token = str(character) or "-"
        logger.info((token * (count // len(token) + 1))[:count])

    @keyword("Generic Log Comma Separated List")
    def generic_log_comma_separated_list(self, items):
        """Logs a list of values as a single comma-separated line.

        Arguments:
        - ``items`` (required): List or iterable of values to join and log.

        Returns:
        None. The joined text is written to the log.

        Example:
        | Generic Log Comma Separated List | ${ITEMS} |
        """
        values = items if isinstance(items, (list, tuple, set)) else [items]
        logger.info(", ".join(str(item) for item in values))



    @keyword("Generic Log Uppercase Message")
    def generic_log_uppercase_message(self, message):
        """Logs a message converted to uppercase.

        Arguments:
        - ``message`` (required): Text to convert and log.

        Returns:
        None. The uppercase text is written to the log.

        Example:
        | Generic Log Uppercase Message | starting checkout |
        """
        logger.info(str(message).upper())

    @keyword("Generic Log List As Pipe Separated")
    def generic_log_list_as_pipe_separated(self, items):
        """Logs a list of values joined by pipe separators.

        Arguments:
        - ``items`` (required): List or iterable of values to join and log.

        Returns:
        None. The pipe-separated text is written to the log.

        Example:
        | Generic Log List As Pipe Separated | ${ITEMS} |
        """
        values = items if isinstance(items, (list, tuple, set)) else [items]
        logger.info(" | ".join(str(item) for item in values))



    @keyword("Generic Log Dictionary Keys")
    def generic_log_dictionary_keys(self, mapping):
        """Logs the keys of a dictionary as a comma-separated list.

        Arguments:
        - ``mapping`` (required): Dictionary whose keys should be logged.

        Returns:
        None. The key names are written to the log.

        Example:
        | Generic Log Dictionary Keys | ${DATA} |
        """
        keys = list(mapping.keys()) if hasattr(mapping, "keys") else []
        logger.info(", ".join(str(key) for key in keys))

    @keyword("Generic Log Lowercase Message")
    def generic_log_lowercase_message(self, message):
        """Logs a message converted to lowercase.

        Arguments:
        - ``message`` (required): Text to convert and log.

        Returns:
        None. The lowercase text is written to the log.

        Example:
        | Generic Log Lowercase Message | CHECKOUT COMPLETE |
        """
        logger.info(str(message).lower())

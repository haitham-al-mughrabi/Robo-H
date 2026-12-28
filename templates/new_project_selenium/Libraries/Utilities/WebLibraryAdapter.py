"""Compatibility adapter over the Browser (Playwright) and SeleniumLibrary stacks.

All template Python libraries use this adapter so one implementation works in
both Browser and Selenium projects without hard-coding either web library.
"""

import time
from datetime import timedelta

from robot.api import logger
from robot.libraries.BuiltIn import BuiltIn
from robot.utils import timestr_to_secs


class WebLibraryAdapter:
    """Small shared API over Browser and SeleniumLibrary operations."""

    def __init__(self):
        self.builtin = BuiltIn()
        self._playwright = None
        self._selenium = None
        self._resolved = False

    def _resolve(self):
        if self._resolved:
            return
        for name in ("Browser", "SeleniumLibrary"):
            try:
                instance = self.builtin.get_library_instance(name)
            except Exception:
                instance = None
            if instance is not None:
                if name == "Browser":
                    self._playwright = instance
                else:
                    self._selenium = instance
                break
        if self._playwright is None and self._selenium is None:
            raise RuntimeError(
                "WebLibraryAdapter requires either 'Browser' or 'SeleniumLibrary' to be imported."
            )
        self._resolved = True

    @property
    def backend(self):
        self._resolve()
        return "browser" if self._playwright is not None else "selenium"

    @property
    def driver(self):
        self._resolve()
        if self._selenium is not None:
            return self._selenium.driver
        return None

    @staticmethod
    def _to_timedelta(timeout):
        if timeout is None:
            return None
        if isinstance(timeout, timedelta):
            return timeout
        if isinstance(timeout, (int, float)):
            return timedelta(seconds=float(timeout))
        text = str(timeout).strip()
        try:
            return timedelta(seconds=float(text))
        except ValueError:
            return timedelta(seconds=timestr_to_secs(text))

    @staticmethod
    def _browser_state(state):
        from Browser.utils.data_types import ElementState

        name = str(state).strip().lower().replace(" ", "_")
        aliases = {
            "not_visible": "hidden",
            "selected": "checked",
            "deselected": "unchecked",
            "not_checked": "unchecked",
            "not_selected": "unchecked",
        }
        name = aliases.get(name, name)
        return getattr(ElementState, name, ElementState.visible)

    @staticmethod
    def _looks_like_function(script):
        s = script.lstrip()
        if s.startswith(("function", "async function", "async (")):
            return True
        if s.startswith("(") and "=>" in s:
            return True
        if s.startswith(("()=>", "() =>")):
            return True
        return False

    def evaluate_javascript(self, selector=None, script=None, arg=None, all_elements=False):
        """Run JS with the same calling convention as the Browser library."""
        self._resolve()
        if script is None:
            script = ""
        if self._playwright is not None:
            return self._playwright.evaluate_javascript(
                selector, script, arg=arg, all_elements=all_elements
            )

        driver = self.driver
        stripped = script.strip()
        if not stripped:
            return None

        if self._looks_like_function(stripped):
            js = (
                "var __selector = arguments[0];"
                "var __arg = arguments[1];"
                "var __all = arguments[2];"
                "var __elements;"
                "if (__selector === null || __selector === undefined || __selector === '' || "
                "__selector === 'document' || __selector === 'window' || "
                "__selector === 'html' || __selector === 'body') {"
                "  if (__selector === 'html') { __elements = document.documentElement; }"
                "  else if (__selector === 'body') { __elements = document.body; }"
                "  else if (__selector === 'window') { __elements = window; }"
                "  else { __elements = document; }"
                "} else {"
                "  var __sel = String(__selector).replace(/^xpath=/, '');"
                "  var __isXpath = String(__selector).indexOf('xpath=') === 0 || __sel.indexOf('/') === 0;"
                "  if (__isXpath) {"
                "    var __snap = document.evaluate(__sel, document, null, "
                "__all ? XPathResult.ORDERED_NODE_SNAPSHOT_TYPE : XPathResult.FIRST_ORDERED_NODE_TYPE, null);"
                "    __elements = __all ? Array.from({length: __snap.snapshotLength}, "
                "function(_, i) { return __snap.snapshotItem(i); }) : __snap.singleNodeValue;"
                "  } else {"
                "    __elements = __all ? Array.prototype.slice.call(document.querySelectorAll(__sel)) "
                ": document.querySelector(__sel);"
                "  }"
                "}"
                "var __fn = (" + stripped + ");"
                "if (typeof __fn !== 'function') { return __fn; }"
                "return __fn(__elements, __arg);"
            )
            return driver.execute_script(js, selector, arg, all_elements)

        if stripped.startswith("return ") or stripped.startswith("return;"):
            if arg is not None:
                return driver.execute_script(stripped, arg)
            return driver.execute_script(stripped)

        looks_like_statements = (
            ";" in stripped
            or "\n" in stripped
            or stripped.startswith(("var ", "let ", "const ", "function ", "if ", "for ", "while "))
        )
        if looks_like_statements:
            if arg is not None:
                return driver.execute_script(stripped, arg)
            return driver.execute_script(stripped)
        if arg is not None:
            return driver.execute_script("return (" + stripped + ");", arg)
        return driver.execute_script("return (" + stripped + ");")

    def _require_no_elements(self, selector):
        if self._selenium.get_element_count(selector) > 0:
            raise AssertionError(f"Element '{selector}' is still attached")

    def _poll(self, action, timeout=None, message=None):
        duration = self._to_timedelta(timeout) or timedelta(seconds=5)
        deadline = time.monotonic() + duration.total_seconds()
        last_error = None
        while True:
            try:
                action()
                return
            except Exception as exc:
                last_error = exc
                if time.monotonic() >= deadline:
                    raise AssertionError(message if message is not None else str(last_error))
                time.sleep(0.1)

    def wait_for_state(self, selector, state="visible", timeout=None, message=None):
        self._resolve()
        state = str(state).strip().lower()
        if self._playwright is not None:
            return self._playwright.wait_for_elements_state(
                selector,
                self._browser_state(state),
                timeout=self._to_timedelta(timeout),
                message=message,
            )

        selenium = self._selenium
        td = self._to_timedelta(timeout)
        if state == "visible":
            return selenium.wait_until_element_is_visible(selector, td, message)
        if state == "detached":
            return self._poll(
                lambda: self._require_no_elements(selector),
                td,
                message,
            )
        if state in ("hidden", "not visible", "not_visible"):
            return selenium.wait_until_element_is_not_visible(selector, td, message)
        if state == "attached":
            return selenium.wait_until_page_contains_element(selector, td, message)
        if state == "enabled":
            return selenium.wait_until_element_is_enabled(selector, td, message)
        if state == "disabled":
            return self._poll(lambda: selenium.element_should_be_disabled(selector), td, message)
        if state in ("checked", "selected"):
            return self._poll(lambda: selenium.checkbox_should_be_selected(selector), td, message)
        if state in ("unchecked", "not checked", "deselected"):
            return self._poll(
                lambda: selenium.checkbox_should_not_be_selected(selector), td, message
            )
        raise AssertionError(f"Unsupported element state '{state}' for SeleniumLibrary")

    def is_page_scrollable(self):
        return bool(
            self.evaluate_javascript(
                "html",
                "(elements,arg)=>{ const d = document.documentElement; "
                "return d.scrollHeight > d.clientHeight; }",
                all_elements=False,
            )
        )

    def scroll_to_element(self, selector):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.scroll_to_element(selector)
        return self._selenium.scroll_element_into_view(selector)

    def click(self, selector, button="left", click_count=1, modifiers=None):
        self._resolve()
        modifiers = [str(m).strip().lower() for m in (modifiers or []) if str(m).strip()]
        if self._playwright is not None:
            from Browser.utils.data_types import KeyboardModifier, MouseButton

            buttons = {
                "left": MouseButton.left,
                "middle": MouseButton.middle,
                "right": MouseButton.right,
            }
            modifier_names = {
                "ctrl": "Control",
                "control": "Control",
                "shift": "Shift",
                "alt": "Alt",
                "meta": "Meta",
                "cmd": "Meta",
                "command": "Meta",
                "controlormeta": "ControlOrMeta",
            }
            mods = [
                getattr(KeyboardModifier, modifier_names[m])
                for m in modifiers
                if m in modifier_names
            ]
            return self._playwright.click_with_options(
                selector,
                buttons.get(str(button).lower(), MouseButton.left),
                *mods,
                clickCount=int(click_count),
            )
        if modifiers or str(button).lower() == "right" or int(click_count) == 2:
            from selenium.webdriver.common.action_chains import ActionChains
            from selenium.webdriver.common.keys import Keys

            key_map = {
                "ctrl": Keys.CONTROL,
                "control": Keys.CONTROL,
                "shift": Keys.SHIFT,
                "alt": Keys.ALT,
                "meta": Keys.META,
                "cmd": Keys.META,
                "command": Keys.META,
                "controlormeta": Keys.CONTROL,
            }
            action = ActionChains(self.driver)
            element = self._selenium.find_element(selector)
            pressed = []
            for m in modifiers:
                key = key_map.get(m)
                if key:
                    action.key_down(key)
                    pressed.append(key)
            if str(button).lower() == "right":
                action.context_click(element)
            elif int(click_count) == 2:
                action.double_click(element)
            else:
                action.click(element)
            for key in reversed(pressed):
                action.key_up(key)
            action.perform()
            return None
        return self._selenium.click_element(selector)

    def drag_and_drop(self, source_selector, target_selector):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.drag_and_drop(source_selector, target_selector)
        return self._selenium.drag_and_drop(source_selector, target_selector)

    def hover(self, selector):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.hover(selector)
        return self._selenium.mouse_over(selector)

    def fill_text(self, selector, text, clear=True, secret=False, delay=None):
        self._resolve()
        text = "" if text is None else str(text)
        if self._playwright is not None:
            td = self._to_timedelta(delay) or timedelta(0)
            if secret:
                return self._playwright.type_secret(
                    selector, secret=text, delay=td, clear=bool(clear)
                )
            return self._playwright.type_text(selector, txt=text, delay=td, clear=bool(clear))
        if secret:
            return self._selenium.input_password(selector, text, clear=bool(clear))
        return self._selenium.input_text(selector, text, clear=bool(clear))

    def clear_text(self, selector):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.clear_text(selector)
        return self._selenium.clear_element_text(selector)

    def press_keys(self, selector, *keys):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.press_keys(selector or "body", *keys)
        if selector is None:
            return self._selenium.press_keys(None, *keys)
        return self._selenium.press_keys(selector, *keys)

    def upload_file(self, selector, file_path):
        self._resolve()
        if isinstance(file_path, (list, tuple)):
            paths = [str(path) for path in file_path]
        else:
            paths = [line.strip() for line in str(file_path).splitlines() if line.strip()]
        if not paths:
            raise AssertionError("No file path provided for upload")
        if self._playwright is not None:
            return self._playwright.upload_file_by_selector(selector, *paths)
        return self._selenium.choose_file(selector, "\n".join(paths))

    def check(self, selector):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.check_checkbox(selector)
        return self._selenium.select_checkbox(selector)

    def uncheck(self, selector):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.uncheck_checkbox(selector)
        return self._selenium.unselect_checkbox(selector)

    def get_text(self, selector):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.get_text(selector)
        return self._selenium.get_text(selector)

    def get_attribute(self, selector, attribute):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.get_attribute(selector, attribute)
        return self._selenium.get_element_attribute(selector, attribute)

    def get_element_count(self, selector):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.get_element_count(selector)
        return self._selenium.get_element_count(selector)

    def get_element_states(self, selector):
        self._resolve()
        if self._playwright is not None:
            return list(self._playwright.get_element_states(selector))
        return self.driver.execute_script(
            "var selector = arguments[0]; var el;"
            "if (selector.indexOf('xpath=') === 0 || selector.indexOf('/') === 0) {"
            "  var xp = selector.replace(/^xpath=/, '');"
            "  el = document.evaluate(xp, document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;"
            "} else { el = document.querySelector(selector); }"
            "if (!el) { return []; }"
            "var states = ['attached'];"
            "var style = window.getComputedStyle(el);"
            "var rect = el.getBoundingClientRect();"
            "var visible = style.display !== 'none' && style.visibility !== 'hidden' && rect.width > 0 && rect.height > 0;"
            "states.push(visible ? 'visible' : 'hidden');"
            "states.push(el.disabled ? 'disabled' : 'enabled');"
            "states.push(el.readOnly ? 'readonly' : 'editable');"
            "if (el.type === 'checkbox' || el.type === 'radio') { states.push(el.checked ? 'checked' : 'unchecked'); }"
            "states.push(document.activeElement === el ? 'focused' : 'defocused');"
            "return states;",
            selector,
        )

    def take_screenshot(self, selector=None, full_page=False, log_screenshot=True, element_locator=None):
        self._resolve()
        target = selector or element_locator
        if self._playwright is not None:
            return self._playwright.take_screenshot(
                selector=target,
                fullPage=bool(full_page),
                log_screenshot=bool(log_screenshot),
            )
        if target:
            return self._selenium.capture_element_screenshot(target)
        return self._selenium.capture_page_screenshot()

    def wait_for_load_state(self, state="load", timeout=None):
        self._resolve()
        if self._playwright is not None:
            from Browser.utils.data_types import PageLoadStates

            wanted = str(state).strip().lower()
            state_enum = getattr(PageLoadStates, wanted, PageLoadStates.load)
            return self._playwright.wait_for_load_state(
                state_enum, timeout=self._to_timedelta(timeout)
            )
        wanted = str(state).strip().lower()
        if wanted in ("domcontentloaded", "interactive"):
            acceptable = ("interactive", "complete")
        else:
            acceptable = ("complete",)
        self._poll(
            lambda: self._require_ready_state(acceptable),
            timeout,
            f"Page did not reach load state '{state}'",
        )

    def _require_ready_state(self, acceptable):
        current = self.get_ready_state()
        if current not in acceptable:
            raise AssertionError(f"Document readyState is '{current}'")

    def reload(self):
        self._resolve()
        if self._playwright is not None:
            if hasattr(self._playwright, "reload"):
                return self._playwright.reload()
            return self._playwright.go_to(self.get_location())
        return self.driver.refresh()

    def get_location(self):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.get_url()
        return self._selenium.get_location()

    def go_to(self, url):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.go_to(url)
        return self._selenium.go_to(url)

    def get_ready_state(self):
        return self.evaluate_javascript(
            "html", "(elements,arg)=>document.readyState", all_elements=False
        )

    def get_cookies(self):
        self._resolve()
        if self._playwright is not None:
            return list(self._playwright.get_cookies())
        return list(self.driver.get_cookies())

    def get_cookie(self, name):
        for cookie in self.get_cookies():
            try:
                if cookie.get("name") == name:
                    return dict(cookie)
            except Exception:
                continue
        return None

    def wait_for_alert(self, action="accept", prompt_input="", timeout=None):
        self._resolve()
        action = str(action).strip().lower()
        if self._playwright is not None:
            from Browser.utils.data_types import DialogAction

            dialog_action = (
                DialogAction.dismiss if action.startswith("dismiss") else DialogAction.accept
            )
            return self._playwright.wait_for_alert(
                dialog_action,
                prompt_input=str(prompt_input or ""),
                timeout=self._to_timedelta(timeout),
            )

        td = self._to_timedelta(timeout) or timedelta(seconds=5)
        deadline = time.monotonic() + td.total_seconds()
        last_error = None
        while time.monotonic() < deadline:
            try:
                alert = self.driver.switch_to.alert
                text = alert.text
                if prompt_input:
                    alert.send_keys(str(prompt_input))
                if action.startswith("dismiss"):
                    alert.dismiss()
                else:
                    alert.accept()
                return text
            except Exception as exc:
                last_error = exc
                time.sleep(0.1)
        raise AssertionError(f"No browser alert appeared within timeout: {last_error}")

    def get_title(self):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.get_title()
        return self._selenium.get_title()

    def go_back(self):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.go_back()
        return self.driver.back()

    def go_forward(self):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.go_forward()
        return self.driver.forward()

    # ---- Cookies -------------------------------------------------------

    def add_cookie(self, name, value, path="/", domain=None, secure=False, http_only=False):
        self._resolve()
        if self._playwright is not None:
            kwargs = {"name": str(name), "value": str(value), "secure": bool(secure), "httpOnly": bool(http_only)}
            if domain:
                kwargs["domain"] = str(domain)
                kwargs["path"] = str(path or "/")
            else:
                kwargs["url"] = self.get_location()
            return self._playwright.add_cookie(**kwargs)
        cookie = {"name": str(name), "value": str(value), "path": str(path or "/")}
        if domain:
            cookie["domain"] = str(domain)
        if secure:
            cookie["secure"] = True
        if http_only:
            cookie["httpOnly"] = True
        self.driver.add_cookie(cookie)

    def delete_cookie(self, name):
        self._resolve()
        if self._playwright is not None:
            return self.evaluate_javascript(
                "html",
                "(elements,arg)=>{ document.cookie = String(arg[0]) + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/'; "
                "return true; }",
                arg=[name],
                all_elements=False,
            )
        self.driver.delete_cookie(str(name))
        return True

    def clear_cookies(self):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.delete_all_cookies()
        self.driver.delete_all_cookies()
        return True

    # ---- Tabs / pages --------------------------------------------------

    def open_new_tab(self, url=""):
        self._resolve()
        target = str(url or "about:blank")
        if self._playwright is not None:
            return self._playwright.new_page(target)
        self.driver.switch_to.new_window("tab")
        if url:
            self.driver.get(target)
        return self.driver.current_window_handle

    def get_tab_count(self):
        self._resolve()
        if self._playwright is not None:
            from Browser.utils.data_types import SelectionType

            ids = self._playwright.get_page_ids(page=SelectionType.ALL)
            return len(ids) if isinstance(ids, (list, tuple)) else 1
        return len(self.driver.window_handles)

    def switch_to_tab(self, index):
        self._resolve()
        idx = int(index)
        if self._playwright is not None:
            from Browser.utils.data_types import SelectionType

            ids = self._playwright.get_page_ids(page=SelectionType.ALL)
            if not isinstance(ids, (list, tuple)):
                ids = [ids]
            if idx < 0:
                idx += len(ids)
            if idx < 0 or idx >= len(ids):
                raise AssertionError(f"Tab index {index} is out of range for {len(ids)} tabs")
            return self._playwright.switch_page(ids[idx])
        handles = list(self.driver.window_handles)
        if idx < 0:
            idx += len(handles)
        if idx < 0 or idx >= len(handles):
            raise AssertionError(f"Tab index {index} is out of range for {len(handles)} tabs")
        self.driver.switch_to.window(handles[idx])
        return handles[idx]

    def close_current_tab(self):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.close_page()
        self.driver.close()
        remaining = list(self.driver.window_handles)
        if remaining:
            self.driver.switch_to.window(remaining[-1])
        return remaining

    def get_active_tab_index(self):
        self._resolve()
        if self._playwright is not None:
            from Browser.utils.data_types import SelectionType

            ids = self._playwright.get_page_ids(page=SelectionType.ALL)
            if not isinstance(ids, (list, tuple)):
                ids = [ids]
            active = self._playwright.get_page_ids(page=SelectionType.CURRENT)
            if isinstance(active, (list, tuple)):
                active = active[0] if active else None
            return list(ids).index(active) if active in list(ids) else 0
        handles = list(self.driver.window_handles)
        try:
            return handles.index(self.driver.current_window_handle)
        except ValueError:
            return 0

    def drag_and_drop_by_offset(self, selector, x=0, y=0):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.drag_and_drop_relative_to(selector, float(x), float(y))
        return self._selenium.drag_and_drop_by_offset(selector, float(x), float(y))

    def set_viewport_size(self, width, height):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.set_viewport_size(int(width), int(height))
        self.driver.set_window_size(int(width), int(height))
        return True

    def maximize_window(self):
        self._resolve()
        if self._playwright is not None:
            size = self.evaluate_javascript(
                "html",
                "(elements,arg)=>({width: window.screen.availWidth, height: window.screen.availHeight})",
                all_elements=False,
            )
            width = int((size or {}).get("width", 1280))
            height = int((size or {}).get("height", 720))
            self._playwright.set_viewport_size(width, height)
            return {"width": width, "height": height}
        self.driver.maximize_window()
        return {"maximized": True}

    def click_at_position(self, selector, x_offset, y_offset):
        self._resolve()
        if self._playwright is not None:
            return self._playwright.click_with_options(
                selector,
                position_x=float(x_offset),
                position_y=float(y_offset),
            )
        from selenium.webdriver.common.action_chains import ActionChains

        element = self._selenium.find_element(selector)
        ActionChains(self.driver).move_to_element_with_offset(element, int(x_offset), int(y_offset)).click().perform()
        return None

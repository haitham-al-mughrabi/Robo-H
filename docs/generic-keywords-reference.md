# Generic UI Keywords Reference

Reference for the recently added shared Generic UI keywords. Each library lives under `Libraries/Keywords/` and is available in both the Browser (`templates/new_project`) and Selenium (`templates/new_project_selenium`) templates with the same keyword names and behaviour.

## Usage

Import only the libraries you need in the `*** Settings ***` section:

```robot
*** Settings ***
Library    Libraries/Keywords/GenericTabs.py
Library    Libraries/Keywords/GenericTogglers.py
Library    Libraries/Keywords/GenericTables.py
```

All assertion keywords return a boolean and raise an assertion failure when `fail_on_error=True` (the default). Pass `fail_on_error=False` to log and return `False` instead.

Common arguments:

| Argument | Meaning |
| --- | --- |
| `element_locator` / `table_locator` / `form_locator` | XPath or CSS selector accepted by the shared web adapter. |
| `timeout` | Optional Robot time string (for example `5s`, `1 minute`); defaults to the project wait timeout. |
| `ignore_case` | Case-insensitive text/style comparison when `True`. |
| `fail_on_error` | Fail immediately (`True`) or return `False` on assertion mismatch. |

## Keywords by library

### Tabs

`Library    Libraries/Keywords/GenericTabs.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Tab Title By Index** | `index=0` | Returns the page title of a browser tab by index without changing the final active tab. |
| **Generic Close Tabs By URL** | `url_contains` | Closes all tabs whose URL contains the given text, keeping the active tab when possible. |
| **Generic Capture Tab URL By Index** | `index=0` | Returns the URL of a browser tab by index without changing the final active tab. |

### Togglers

`Library    Libraries/Keywords/GenericTogglers.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Assert Checkbox By Name Checked** | `field_name, expected=True, fail_on_error=True` | Asserts a checkbox matched by its name attribute has the expected checked state. |
| **Generic Capture Unchecked Checkboxes** | — | Returns checkboxes that are not checked with name, id, value and label. |
| **Generic Capture Disabled Checkboxes** | — | Returns disabled checkboxes with name, id, value and label. |
| **Generic Set Checkbox By Name Checked** | `field_name, checked=True` | Sets a page-level checkbox matched by name to the requested checked state. |

### Getters / Locator creators

`Library    Libraries/Keywords/GenericGetters.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Locator Creator By Class Not Contains** | `class_fragment, element_type=None` | Creates an XPath locator for elements with class present but not containing the fragment. |
| **Generic Locator Creator By Tag And Class** | `tag_name, class_fragment` | Creates an XPath locator for a specific tag whose class contains the given fragment. |
| **Generic Locator Creator By Href Ends With** | `href_suffix, element_type='a'` | Creates an XPath locator for a link whose href ends with the given suffix. |
| **Generic Locator Creator By Aria Label Contains** | `label_fragment, element_type=None` | Creates an XPath locator for an element whose aria-label contains the fragment. |

### Captures

`Library    Libraries/Keywords/GenericCaptures.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Element Cursor** | `element_locator` | Returns the computed CSS cursor style for an element (e.g. pointer, default). |
| **Generic Capture Element Border** | `element_locator` | Returns computed border width, style, color and radius for an element. |
| **Generic Capture Element Box Shadow** | `element_locator` | Returns the computed box-shadow of an element. |
| **Generic Capture Element Outline** | `element_locator` | Returns computed outline width, style, color and offset for an element. |

### Assertors

`Library    Libraries/Keywords/GenericAssertors.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Assert Element Has Cursor Pointer** | `element_locator, fail_on_error=True` | Asserts an element's computed cursor is 'pointer'. |
| **Generic Assert Element Placeholder Equals** | `element_locator, expected_placeholder, fail_on_error=True` | Asserts an element's placeholder attribute equals the expected value. |
| **Generic Assert Element Text Overflows** | `element_locator, fail_on_error=True` | Asserts an element's content overflows its box horizontally or vertically. |
| **Generic Assert Element Has Outline** | `element_locator, fail_on_error=True` | Asserts an element has a visible CSS outline. |

### Waiters

`Library    Libraries/Keywords/GenericWaiters.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Wait For Local Storage Item Absent** | `key, timeout=None` | Waits until a localStorage key is absent. |
| **Generic Wait For Session Storage Item Absent** | `key, timeout=None` | Waits until a sessionStorage key is absent. |
| **Generic Wait For Selected Radio Button** | `group_name, expected_value, timeout=None` | Waits until a radio group has the expected value selected. |
| **Generic Wait For Element Style Contains** | `element_locator, property_name, expected_value, ignore_case=False, timeout=None` | Waits until a computed CSS property contains the expected substring. |

### Storage

`Library    Libraries/Keywords/GenericStorage.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Remove Local Storage Keys By Prefix** | `prefix` | Removes all localStorage keys starting with the given prefix and returns removed keys. |
| **Generic Remove Session Storage Keys By Prefix** | `prefix` | Removes all sessionStorage keys starting with the given prefix and returns removed keys. |
| **Generic Capture Local Storage Keys By Prefix** | `prefix` | Returns localStorage keys starting with the given prefix. |
| **Generic Capture Session Storage Keys By Prefix** | `prefix` | Returns sessionStorage keys starting with the given prefix. |

### Forms

`Library    Libraries/Keywords/GenericForms.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Form Field Value By Name** | `form_locator, field_name` | Returns the value of a form field matched by name or id. |
| **Generic Assert Form Field Empty** | `field_name, form_locator=None, fail_on_error=True` | Asserts a form field exists and is empty/unchecked. |
| **Generic Assert Form Has Submit Button** | `form_locator=None, fail_on_error=True` | Asserts a form contains a submit button. |

### Pickers

`Library    Libraries/Keywords/GenericPickers.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Dropdown Selected Option Index** | `select_locator` | Returns the selectedIndex of a dropdown (-1 when nothing is selected). |
| **Generic Select Dropdown Option By Value Contains** | `select_locator, value_fragment, ignore_case=True` | Selects the first dropdown option whose value contains the given fragment. |
| **Generic Capture Dropdown Selected Option Values** | `select_locator` | Returns the values of all currently selected options in a dropdown. |

### Components

`Library    Libraries/Keywords/GenericComponents.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Select Chip By Index** | `index=0, container_locator=None` | Clicks a chip/tag element by zero-based index (negative counts from the end). |
| **Generic Capture Stepper Current Step** | `container_locator=None` | Returns index and text of the active stepper/wizard step, or an empty dict. |

### Tables

`Library    Libraries/Keywords/GenericTables.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Assert Table Column Has No Duplicates** | `table_locator, column_index, include_header=False, fail_on_error=True` | Asserts a table column has no duplicate non-empty values. |
| **Generic Capture Table Cell Link Href** | `table_locator, row_index, column_index, include_header=True` | Returns the href of a link inside a table cell, or empty string when none exists. |
| **Generic Assert Table Cell Empty** | `table_locator, row_index, column_index, include_header=True, fail_on_error=True` | Asserts a table cell exists and is empty. |

### Scrollers

`Library    Libraries/Keywords/GenericScrollers.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Scroll To Text If Exists** | `text, exact=False, behavior='auto'` | Scrolls to the first element containing/matching text; returns False when not found. |
| **Generic Scroll Element To Left** | `element_locator` | Scrolls an element's horizontal scroll position to the far left. |
| **Generic Scroll Element To Right** | `element_locator` | Scrolls an element's horizontal scroll position to the far right. |

### Iframes

`Library    Libraries/Keywords/GenericIframes.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Iframe Assert Text Contains** | `frame_selector, expected_text, ignore_case=False, fail_on_error=True` | Asserts the body text of a same-origin iframe contains expected_text. |
| **Generic Iframe Assert Element Hidden** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an element inside a same-origin iframe is missing or hidden. |
| **Generic Iframe Assert Element Text Contains** | `frame_selector, inner_selector, expected_text, ignore_case=False, fail_on_error=True` | Asserts an iframe element's text contains the expected value. |
| **Generic Iframe Click If Exists** | `frame_selector, inner_selector, scroll_to_element=True` | Clicks an iframe element if it exists and returns True, otherwise returns False. |

### Shadow DOM

`Library    Libraries/Keywords/GenericShadowDom.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Shadow Assert Element Not Exists** | `css_selector, fail_on_error=True` | Asserts a Shadow DOM element does not exist. |
| **Generic Shadow Scroll To Top** | `css_selector` | Scrolls a Shadow DOM element to its top scroll position. |

### Uploaders

`Library    Libraries/Keywords/GenericUploaders.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Upload Field Accept Types** | `element_locator` | Returns the parsed list of accepted file types for a file input. |
| **Generic Upload File And Verify** | `element_locator, file_path, expected_file_name=None, fail_on_error=True` | Uploads a single file and verifies that the expected file name is selected. |

### Viewport

`Library    Libraries/Keywords/GenericViewport.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Viewport Aspect Ratio** | — | Returns the viewport width divided by height (aspect ratio). |
| **Generic Set Viewport Orientation** | `orientation='landscape'` | Swaps current viewport width/height so its orientation matches landscape or portrait. |

### Navigations

`Library    Libraries/Keywords/GenericNavigations.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture URL Filename** | — | Returns the last path segment (filename) of the current URL pathname. |

### Reporting

`Library    Libraries/Keywords/GenericReporting.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Attach YAML File To Logs** | `file_path, title=None` | Reads a YAML/text file and attaches its content to the Robot log. |

### Keyboard

`Library    Libraries/Keywords/GenericKeyboard.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Press Shift Enter** | `element_locator=None` | Presses Shift+Enter on an element or the active page. |

### Accessibility

`Library    Libraries/Keywords/GenericAccessibility.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Assert Page Has No Empty Links** | `fail_on_error=True` | Asserts all anchors have an href or an accessible name. |
| **Generic Assert Focusable Elements Count At Least** | `minimum_count, fail_on_error=True` | Asserts the page has at least minimum_count focusable elements. |
| **Generic Assert Page Has Meta Description** | `fail_on_error=True` | Asserts the page has a meta description tag with non-empty content. |

## Examples

```robot
*** Test Cases ***
Check Checkout Form
    Generic Set Checkbox By Name Checked    agree_terms    True
    Generic Assert Checkbox By Name Checked    agree_terms
    Generic Assert Form Field Empty    coupon_code
    Generic Assert Form Has Submit Button
    Generic Assert Element Has Cursor Pointer    //button[@type='submit']
    Generic Assert Table Column Has No Duplicates    //table[@id='cart']    0
```

```robot
*** Test Cases ***
Workspace Tabs And Storage
    Generic Capture Tab Title By Index    0
    Generic Capture Tab URL By Index    1
    Generic Close Tabs By URL    /logout
    Generic Remove Local Storage Keys By Prefix    draft_
    Generic Wait For Local Storage Item Absent    draft_cart
    Generic Wait For Selected Radio Button    plan    annual
```

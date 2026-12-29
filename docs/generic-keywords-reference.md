# Generic UI Keywords Reference

Reference for the recently added shared Generic UI keywords. Each library lives under `Libraries/Keywords/Generic/<Category>/` and is available in both the Browser (`templates/new_project`) and Selenium (`templates/new_project_selenium`) templates with the same keyword names and behaviour.

## Usage

Import only the libraries you need in the `*** Settings ***` section:

```robot
*** Settings ***
Library    Libraries/Keywords/Generic/Navigation/GenericTabs.py
Library    Libraries/Keywords/Generic/Interaction/GenericTogglers.py
Library    Libraries/Keywords/Generic/Capture/GenericTables.py
```

All assertion keywords return a boolean and raise an assertion failure when `fail_on_error=True` (the default). Pass `fail_on_error=False` to log and return `False` instead.

Common arguments:

| Argument | Meaning |
| --- | --- |
| `element_locator` / `table_locator` / `form_locator` | XPath or CSS selector accepted by the shared web adapter. |
| `timeout` | Optional Robot time string (for example `5s`, `1 minute`); defaults to the project wait timeout. |
| `ignore_case` | Case-insensitive text/style comparison when `True`. |
| `fail_on_error` | Fail immediately (`True`) or return `False` on assertion mismatch. |

## Categories

| Category | Folder | Libraries |
| --- | --- | --- |
| Assertions | `Libraries/Keywords/Generic/Assertions/` | `GenericAssertors`, `GenericWaiters` |
| Browser & Accessibility | `Libraries/Keywords/Generic/Browser/` | `GenericAccessibility`, `GenericViewport` |
| Capture & Inspect | `Libraries/Keywords/Generic/Capture/` | `GenericCaptures`, `GenericGetters`, `GenericStorage`, `GenericTables` |
| Components | `Libraries/Keywords/Generic/Components/` | `GenericComponents`, `GenericShadowDom` |
| Diagnostics & Reporting | `Libraries/Keywords/Generic/Diagnostics/` | `GenericAlertion`, `GenericReporting` |
| Interaction | `Libraries/Keywords/Generic/Interaction/` | `GenericClickables`, `GenericFillers`, `GenericForms`, `GenericKeyboard`, `GenericPickers`, `GenericTogglers`, `GenericUploaders` |
| Navigation | `Libraries/Keywords/Generic/Navigation/` | `GenericIframes`, `GenericNavigations`, `GenericScrollers`, `GenericTabs` |

## Keywords by library

### Tabs

`Library    Libraries/Keywords/Generic/Navigation/GenericTabs.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Tab Title By Index** | `index=0` | Returns the page title of a browser tab by index without changing the final active tab. |
| **Generic Close Tabs By URL** | `url_contains` | Closes all tabs whose URL contains the given text, keeping the active tab when possible. |
| **Generic Capture Tab URL By Index** | `index=0` | Returns the URL of a browser tab by index without changing the final active tab. |
| **Generic Close Tabs By Title** | `title_contains` | Closes all tabs whose title contains the given text, keeping the active tab when possible. |
| **Generic Capture Tab URLs** | — | Returns the URLs of all open browser tabs in index order. |
| **Generic Assert Tab Title By Index Contains** | `index, expected_text, ignore_case=False, fail_on_error=True` | Asserts the title of the tab at index contains the expected text. |
| **Generic Switch To Tab By Title If Exists** | `title_contains, ignore_case=False` | Switches to the first tab whose title contains the text, or returns False when no match exists. |
| **Generic Capture Active Tab URL** | — | Returns the URL of the currently active browser tab. |
| **Generic Capture Active Tab Title** | — | Returns the title of the currently active browser tab. |
| **Generic Assert Tab Exists By URL** | `url_contains, fail_on_error=True` | Asserts at least one open tab URL contains the given text. |
| **Generic Assert Active Tab Title Contains** | `expected_text, ignore_case=False, fail_on_error=True` | Asserts the currently active tab title contains the expected text. |
| **Generic Switch To Next Tab If Exists** | — | Switches to the next tab when one exists, otherwise keeps the current tab. |
| **Generic Assert Active Tab URL Contains** | `url_contains, fail_on_error=True` | Asserts the currently active tab URL contains the given text. |
| **Generic Switch To Previous Tab If Exists** | — | Switches to the previous tab when one exists, otherwise keeps the current tab. |
| **Generic Close Current Tab If Multiple** | — | Closes the active tab only when more than one tab is open. |
| **Generic Assert Active Tab URL Equals** | `expected_url, fail_on_error=True` | Asserts the active tab URL equals the expected URL. |
| **Generic Assert Active Tab URL Not Contains** | `url_contains, fail_on_error=True` | Asserts the active tab URL does not contain the given text. |
| **Generic Assert Tab URL By Index Contains** | `index, url_contains, fail_on_error=True` | Asserts the URL of a tab at a zero-based index contains the expected text. |
| **Generic Assert Active Tab Index Equals** | `expected_index, fail_on_error=True` | Asserts the active tab index equals the expected zero-based index. |
| **Generic Assert Tab Title By Index Equals** | `index, expected_title, ignore_case=False, fail_on_error=True` | Asserts the title of the tab at a zero-based index equals the expected title. |
| **Generic Assert Tab Exists By Title** | `title_contains, ignore_case=False, fail_on_error=True` | Asserts at least one open tab title contains the expected text. |
| **Generic Close Tab By Index If Exists** | `index` | Closes the tab at a zero-based index when it exists, otherwise returns False. |
| **Generic Assert Tab Count At Least** | `minimum_count, fail_on_error=True` | Asserts the number of open browser tabs is at least the minimum. |
| **Generic Assert Active Tab Title Equals** | `expected_title, ignore_case=False, fail_on_error=True` | Asserts the active tab title equals the expected title. |
| **Generic Assert Active Tab Title Not Contains** | `title_contains, ignore_case=False, fail_on_error=True` | Asserts the active tab title does not contain the given text. |

### Togglers

`Library    Libraries/Keywords/Generic/Interaction/GenericTogglers.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Assert Checkbox By Name Checked** | `field_name, expected=True, fail_on_error=True` | Asserts a checkbox matched by its name attribute has the expected checked state. |
| **Generic Capture Unchecked Checkboxes** | — | Returns checkboxes that are not checked with name, id, value and label. |
| **Generic Capture Disabled Checkboxes** | — | Returns disabled checkboxes with name, id, value and label. |
| **Generic Set Checkbox By Name Checked** | `field_name, checked=True` | Sets a page-level checkbox matched by name to the requested checked state. |
| **Generic Assert Radio Button Group Selected** | `group_name, expected_value, fail_on_error=True` | Asserts a radio button group has the expected value selected. |
| **Generic Toggle Checkbox By Name** | `field_name` | Toggles a page-level checkbox matched by name and returns its new checked state. |
| **Generic Set Radio Button Group Value** | `group_name, value` | Selects the radio button in a named group matching the given value. |
| **Generic Capture Radio Button Group Value** | `group_name` | Returns the selected value of a named radio button group, or None. |
| **Generic Uncheck Checkbox By Name** | `field_name` | Unchecks a page-level checkbox matched by its name attribute. |
| **Generic Assert Any Radio Button Selected** | `group_name, fail_on_error=True` | Asserts at least one radio button in a named group is selected. |
| **Generic Check Checkbox By Name** | `field_name` | Checks a page-level checkbox matched by its name attribute. |
| **Generic Capture Radio Button Group Count** | `group_name` | Returns the number of radio buttons in a named group. |
| **Generic Capture Checkbox State By Name** | `field_name` | Returns the checked state of a page-level checkbox matched by name. |
| **Generic Capture Radio Button Group Labels** | `group_name` | Returns visible labels (or values when no label) for radio buttons in a named group. |
| **Generic Assert Checkbox By Name Unchecked** | `field_name, fail_on_error=True` | Asserts a page-level checkbox matched by name exists and is unchecked. |
| **Generic Capture Radio Button Group Selected Label** | `group_name` | Returns the visible label (or value) of the selected radio in a named group. |
| **Generic Capture Checked Checkbox Count** | `container_locator=None` | Returns the number of checked checkboxes, optionally scoped to a container. |
| **Generic Capture Indeterminate Checkbox Count** | — | Returns the number of checkboxes currently in the indeterminate state. |
| **Generic Capture Checkbox Names** | — | Returns the name (or id fallback) of every checkbox on the page. |
| **Generic Capture Selected Radio Button Count** | — | Returns the number of currently selected radio buttons on the page. |
| **Generic Capture Disabled Checkboxes Count** | — | Returns the number of disabled checkboxes on the page. |
| **Generic Capture Unchecked Checkboxes Count** | — | Returns the number of unchecked checkboxes on the page. |
| **Generic Capture Checkbox Ids** | — | Returns the id attribute of every checkbox on the page that has one. |
| **Generic Capture Radio Button Group Option Values** | `group_name` | Returns the option values of all radio buttons in a named group. |
| **Generic Assert Radio Button Group Has Option Value** | `group_name, option_value, fail_on_error=True` | Asserts a named radio button group contains an option with the given value. |
| **Generic Capture Checkbox Label By Name** | `field_name` | Returns the resolved visible label of a checkbox matched by name, or an empty string. |
| **Generic Assert Checkbox By Label Unchecked** | `label_text, fail_on_error=True` | Asserts a checkbox matched by label/aria-label exists and is unchecked. |
| **Generic Assert Radio Button Group Option Count At Least** | `group_name, minimum_count, fail_on_error=True` | Asserts a radio button group has at least the minimum number of options. |

### Getters / Locator creators

`Library    Libraries/Keywords/Generic/Capture/GenericGetters.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Locator Creator By Class Not Contains** | `class_fragment, element_type=None` | Creates an XPath locator for elements with class present but not containing the fragment. |
| **Generic Locator Creator By Tag And Class** | `tag_name, class_fragment` | Creates an XPath locator for a specific tag whose class contains the given fragment. |
| **Generic Locator Creator By Href Ends With** | `href_suffix, element_type='a'` | Creates an XPath locator for a link whose href ends with the given suffix. |
| **Generic Locator Creator By Aria Label Contains** | `label_fragment, element_type=None` | Creates an XPath locator for an element whose aria-label contains the fragment. |
| **Generic Locator Creator By Role And Name** | `role, accessible_name` | Creates an XPath locator for an element with the given ARIA role and accessible name. |
| **Generic Locator Creator By Aria Label Exact** | `label, element_type=None` | Creates an XPath locator for an element whose aria-label equals the given text. |
| **Generic Locator Creator By Placeholder Exact** | `placeholder, element_type=None` | Creates an XPath locator for an element whose placeholder attribute exactly matches the text. |
| **Generic Locator Creator By Aria Labelledby Contains** | `id_fragment, element_type=None` | Creates an XPath locator for an element whose aria-labelledby contains the given id fragment. |
| **Generic Locator Creator By Tag And Text Contains** | `tag_name, text` | Creates an XPath locator for a tag whose normalized text contains the given text. |
| **Generic Locator Creator By Aria Label Starts With** | `label_prefix, element_type=None` | Creates an XPath locator for an element whose aria-label starts with the prefix. |
| **Generic Locator Creator By Title Starts With** | `title_prefix, element_type=None` | Creates an XPath locator for an element whose title attribute starts with the prefix. |
| **Generic Locator Creator By Placeholder Starts With** | `placeholder_prefix, element_type=None` | Creates an XPath locator for an element whose placeholder starts with the prefix. |
| **Generic Locator Creator By Name Starts With** | `name_prefix, element_type=None` | Creates an XPath locator for an element whose name attribute starts with the prefix. |
| **Generic Locator Creator By Aria Label Ends With** | `label_suffix, element_type=None` | Creates an XPath locator for an element whose aria-label ends with the suffix. |
| **Generic Locator Creator By Name Ends With** | `name_suffix, element_type=None` | Creates an XPath locator for an element whose name attribute ends with the suffix. |
| **Generic Locator Creator By Class Starts With** | `class_prefix, element_type=None` | Creates an XPath locator for an element whose class attribute starts with the prefix. |
| **Generic Locator Creator By Id Ends With** | `id_suffix, element_type=None` | Creates an XPath locator for an element whose id attribute ends with the suffix. |
| **Generic Locator Creator By Href Starts With** | `href_prefix, element_type='a'` | Creates an XPath locator for a link whose href starts with the given prefix. |
| **Generic Locator Creator By Test Id Starts With** | `test_id_prefix, element_type=None` | Creates an XPath locator for an element whose data-testid starts with the prefix. |
| **Generic Locator Creator By Title Ends With** | `title_suffix, element_type=None` | Creates an XPath locator for an element whose title attribute ends with the suffix. |
| **Generic Locator Creator By Image Alt Starts With** | `alt_prefix, element_type='img'` | Creates an XPath locator for an image whose alt attribute starts with the prefix. |
| **Generic Locator Creator By Placeholder Ends With** | `placeholder_suffix, element_type=None` | Creates an XPath locator for an element whose placeholder ends with the suffix. |
| **Generic Locator Creator By Id Starts With** | `id_prefix, element_type=None` | Creates an XPath locator for an element whose id attribute starts with the prefix. |
| **Generic Locator Creator By Class Ends With** | `class_suffix, element_type=None` | Creates an XPath locator for an element whose class attribute ends with the suffix. |
| **Generic Locator Creator By Placeholder Not Contains** | `placeholder_fragment, element_type=None` | Creates an XPath locator for an element whose placeholder does not contain the fragment. |
| **Generic Locator Creator By Test Id Ends With** | `test_id_suffix, element_type=None` | Creates an XPath locator for an element whose data-testid ends with the suffix. |
| **Generic Locator Creator By Href Not Contains** | `href_fragment, element_type='a'` | Creates an XPath locator for a link whose href does not contain the fragment. |
| **Generic Locator Creator By Name Not Contains** | `name_fragment, element_type=None` | Creates an XPath locator for an element whose name does not contain the fragment. |

### Captures

`Library    Libraries/Keywords/Generic/Capture/GenericCaptures.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Element Cursor** | `element_locator` | Returns the computed CSS cursor style for an element (e.g. pointer, default). |
| **Generic Capture Element Border** | `element_locator` | Returns computed border width, style, color and radius for an element. |
| **Generic Capture Element Box Shadow** | `element_locator` | Returns the computed box-shadow of an element. |
| **Generic Capture Element Outline** | `element_locator` | Returns computed outline width, style, color and offset for an element. |
| **Generic Capture Element Font Family** | `element_locator` | Returns the computed CSS font-family of an element. |
| **Generic Capture Element Line Height** | `element_locator` | Returns the computed CSS line-height of an element. |
| **Generic Capture Element Text Align** | `element_locator` | Returns the computed CSS text-align of an element. |
| **Generic Capture Element Letter Spacing** | `element_locator` | Returns the computed CSS letter-spacing of an element. |
| **Generic Capture Element Text Transform** | `element_locator` | Returns the computed CSS text-transform of an element. |
| **Generic Capture Element Position** | `element_locator` | Returns the computed CSS position value of an element. |
| **Generic Capture Element Text Overflow** | `element_locator` | Returns the computed CSS text-overflow value of an element. |
| **Generic Capture Element Flex Direction** | `element_locator` | Returns the computed CSS flex-direction of an element. |
| **Generic Capture Element Justify Content** | `element_locator` | Returns the computed CSS justify-content of an element. |
| **Generic Capture Element Align Items** | `element_locator` | Returns the computed CSS align-items of an element. |
| **Generic Capture Element Flex Wrap** | `element_locator` | Returns the computed CSS flex-wrap of an element. |
| **Generic Capture Element Row Gap** | `element_locator` | Returns the computed CSS row-gap of an element. |
| **Generic Capture Element Column Gap** | `element_locator` | Returns the computed CSS column-gap of an element. |
| **Generic Capture Element Border Radius** | `element_locator` | Returns the computed CSS border-radius of an element. |
| **Generic Capture Element Transform** | `element_locator` | Returns the computed CSS transform of an element. |
| **Generic Capture Element Padding** | `element_locator` | Returns the computed CSS padding shorthand of an element. |
| **Generic Capture Element Margin** | `element_locator` | Returns the computed CSS margin shorthand of an element. |
| **Generic Capture Element Border Width** | `element_locator` | Returns the computed CSS border-width shorthand of an element. |
| **Generic Capture Element Font Weight** | `element_locator` | Returns the computed CSS font-weight of an element. |
| **Generic Capture Element Padding Left** | `element_locator` | Returns the computed CSS padding-left of an element. |
| **Generic Capture Element Padding Top** | `element_locator` | Returns the computed CSS padding-top of an element. |
| **Generic Capture Element Padding Right** | `element_locator` | Returns the computed CSS padding-right of an element. |
| **Generic Capture Element Padding Bottom** | `element_locator` | Returns the computed CSS padding-bottom of an element. |
| **Generic Capture Element Margin Left** | `element_locator` | Returns the computed CSS margin-left of an element. |
| **Generic Capture Element Margin Top** | `element_locator` | Returns the computed CSS margin-top of an element. |

### Assertors

`Library    Libraries/Keywords/Generic/Assertions/GenericAssertors.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Assert Element Has Cursor Pointer** | `element_locator, fail_on_error=True` | Asserts an element's computed cursor is 'pointer'. |
| **Generic Assert Element Placeholder Equals** | `element_locator, expected_placeholder, fail_on_error=True` | Asserts an element's placeholder attribute equals the expected value. |
| **Generic Assert Element Text Overflows** | `element_locator, fail_on_error=True` | Asserts an element's content overflows its box horizontally or vertically. |
| **Generic Assert Element Has Outline** | `element_locator, fail_on_error=True` | Asserts an element has a visible CSS outline. |
| **Generic Assert Element Has Text Align** | `element_locator, expected_align, fail_on_error=True` | Asserts an element's computed text-align equals the expected value. |
| **Generic Assert Element Opacity At Least** | `element_locator, minimum_opacity, fail_on_error=True` | Asserts an element's computed opacity is at least the minimum value. |
| **Generic Assert Element Has Box Shadow** | `element_locator, fail_on_error=True` | Asserts an element has a visible CSS box-shadow. |
| **Generic Assert Element Width At Least** | `element_locator, minimum_width, fail_on_error=True` | Asserts an element's rendered width is at least the minimum number of pixels. |
| **Generic Assert Element Height At Most** | `element_locator, maximum_height, fail_on_error=True` | Asserts an element's rendered height is at most the maximum number of pixels. |
| **Generic Assert Element Has Text Transform** | `element_locator, expected_transform, fail_on_error=True` | Asserts an element's computed text-transform equals the expected value. |
| **Generic Assert Element Has Display** | `element_locator, expected_display, fail_on_error=True` | Asserts an element's computed `display` value equals the expected value. |
| **Generic Assert Element Has Position** | `element_locator, expected_position, fail_on_error=True` | Asserts an element's computed CSS position equals the expected value. |
| **Generic Assert Element Has Flex Direction** | `element_locator, expected_direction, fail_on_error=True` | Asserts an element's computed flex-direction equals the expected value. |
| **Generic Assert Element Has Justify Content** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed justify-content equals the expected value. |
| **Generic Assert Element Has Align Items** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed align-items equals the expected value. |
| **Generic Assert Element Has Flex Wrap** | `element_locator, expected_wrap, fail_on_error=True` | Asserts an element's computed flex-wrap equals the expected value. |
| **Generic Assert Element Has Row Gap** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed row-gap equals the expected value. |
| **Generic Assert Element Has Column Gap** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed column-gap equals the expected value. |
| **Generic Assert Element Has Border Radius** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed border-radius equals the expected value. |
| **Generic Assert Element Has Transform** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed transform equals the expected value. |
| **Generic Assert Element Has Padding** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS padding shorthand equals the expected value. |
| **Generic Assert Element Has Margin** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS margin shorthand equals the expected value. |
| **Generic Assert Element Has Border Width** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS border-width shorthand equals the expected value. |
| **Generic Assert Element Has Font Weight** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS font-weight equals the expected value. |
| **Generic Assert Element Has Padding Left** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS padding-left equals the expected value. |
| **Generic Assert Element Has Padding Top** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS padding-top equals the expected value. |
| **Generic Assert Element Has Padding Right** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS padding-right equals the expected value. |
| **Generic Assert Element Has Padding Bottom** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS padding-bottom equals the expected value. |
| **Generic Assert Element Has Margin Left** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS margin-left equals the expected value. |
| **Generic Assert Element Has Margin Top** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS margin-top equals the expected value. |

### Waiters

`Library    Libraries/Keywords/Generic/Assertions/GenericWaiters.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Wait For Local Storage Item Absent** | `key, timeout=None` | Waits until a localStorage key is absent. |
| **Generic Wait For Session Storage Item Absent** | `key, timeout=None` | Waits until a sessionStorage key is absent. |
| **Generic Wait For Selected Radio Button** | `group_name, expected_value, timeout=None` | Waits until a radio group has the expected value selected. |
| **Generic Wait For Element Style Contains** | `element_locator, property_name, expected_value, ignore_case=False, timeout=None` | Waits until a computed CSS property contains the expected substring. |
| **Generic Wait For URL Not Contains** | `fragment, ignore_case=False, timeout=None` | Waits until the current URL no longer contains the given fragment. |
| **Generic Wait For Checkbox Unchecked** | `element_locator, timeout=None` | Waits until a checkbox becomes unchecked. |
| **Generic Wait For Element Attribute Not Contains** | `element_locator, attribute_name, unexpected_substring, ignore_case=False, timeout=None` | Waits until an element's attribute no longer contains the given text. |
| **Generic Wait For Element Text Not Contains** | `element_locator, unexpected_text, ignore_case=False, timeout=None` | Waits until an element's visible text no longer contains the given text. |
| **Generic Wait For Element Attribute Equals** | `element_locator, attribute_name, expected_value, timeout=None` | Waits until an element's HTML attribute equals the expected value. |
| **Generic Wait For Page Not Contains Text** | `unexpected_text, ignore_case=False, timeout=None` | Waits until the page body text no longer contains the given text. |
| **Generic Wait For Element Text Length At Most** | `element_locator, maximum_length, timeout=None` | Waits until an element's visible text length is at most the maximum. |
| **Generic Wait For URL Starts With** | `expected_prefix, ignore_case=False, timeout=None` | Waits until the current URL starts with the expected prefix. |
| **Generic Wait For Element Attribute Starts With** | `element_locator, attribute_name, expected_prefix, timeout=None` | Waits until an element's HTML attribute starts with the expected prefix. |
| **Generic Wait For URL Ends With** | `expected_suffix, ignore_case=False, timeout=None` | Waits until the current URL ends with the expected suffix. |
| **Generic Wait For Element Attribute Not Equals** | `element_locator, attribute_name, unexpected_value, timeout=None` | Waits until an element's attribute is present and does not equal the unexpected value. |
| **Generic Wait For Element Text Starts With** | `element_locator, expected_prefix, ignore_case=False, timeout=None` | Waits until an element's trimmed visible text starts with the expected prefix. |
| **Generic Wait For Element Attribute Ends With** | `element_locator, attribute_name, expected_suffix, timeout=None` | Waits until an element's attribute value ends with the expected suffix. |
| **Generic Wait For Element Text Ends With** | `element_locator, expected_suffix, ignore_case=False, timeout=None` | Waits until an element's trimmed visible text ends with the expected suffix. |
| **Generic Wait For Element Attribute Contains** | `element_locator, attribute_name, expected_substring, timeout=None` | Waits until an element's attribute contains the expected substring. |
| **Generic Wait For Title To Equal** | `expected_title, ignore_case=False, timeout=None` | Waits until the page title equals the expected title. |
| **Generic Wait For Element Value Equals** | `element_locator, expected_value, timeout=None` | Waits until an element's value property equals the expected value. |
| **Generic Wait For Element Value Contains** | `element_locator, expected_substring, timeout=None` | Waits until an element's value property contains the expected substring. |
| **Generic Wait For Element Value Empty** | `element_locator, timeout=None` | Waits until an element's value property is empty or whitespace-only. |
| **Generic Wait For Element Value Not Empty** | `element_locator, timeout=None` | Waits until an element's value property contains non-whitespace text. |
| **Generic Wait For Element Attribute Not Starts With** | `element_locator, attribute_name, unexpected_prefix, timeout=None` | Waits until an element's attribute no longer starts with the unexpected prefix. |
| **Generic Wait For Element Text Not Starts With** | `element_locator, unexpected_prefix, ignore_case=False, timeout=None` | Waits until an element's trimmed text no longer starts with the unexpected prefix. |
| **Generic Wait For Element Attribute Not Ends With** | `element_locator, attribute_name, unexpected_suffix, timeout=None` | Waits until an element's attribute no longer ends with the unexpected suffix. |
| **Generic Wait For Element Text Not Ends With** | `element_locator, unexpected_suffix, ignore_case=False, timeout=None` | Waits until an element's trimmed text no longer ends with the unexpected suffix. |

### Storage

`Library    Libraries/Keywords/Generic/Capture/GenericStorage.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Remove Local Storage Keys By Prefix** | `prefix` | Removes all localStorage keys starting with the given prefix and returns removed keys. |
| **Generic Remove Session Storage Keys By Prefix** | `prefix` | Removes all sessionStorage keys starting with the given prefix and returns removed keys. |
| **Generic Capture Local Storage Keys By Prefix** | `prefix` | Returns localStorage keys starting with the given prefix. |
| **Generic Capture Session Storage Keys By Prefix** | `prefix` | Returns sessionStorage keys starting with the given prefix. |
| **Generic Copy Local Storage Item** | `source_key, target_key` | Copies a localStorage value from source_key to target_key. |
| **Generic Copy Session Storage Item** | `source_key, target_key` | Copies a sessionStorage value from source_key to target_key. |
| **Generic Rename Local Storage Key** | `old_key, new_key` | Renames a localStorage key while preserving its string value. |
| **Generic Rename Session Storage Key** | `old_key, new_key` | Renames a sessionStorage key while preserving its string value. |
| **Generic Set Local Storage Item If Absent** | `key, value` | Sets a localStorage item only when the key does not already exist. |
| **Generic Set Session Storage Item If Absent** | `key, value` | Sets a sessionStorage item only when the key does not already exist. |
| **Generic Remove Local Storage Item If Exists** | `key` | Removes a localStorage item if present. |
| **Generic Remove Session Storage Item If Exists** | `key` | Removes a sessionStorage item if present. |
| **Generic Assert Local Storage Item Not Empty** | `key, fail_on_error=True` | Asserts a localStorage item exists and has a non-empty value. |
| **Generic Assert Session Storage Item Not Empty** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and has a non-empty value. |
| **Generic Assert Local Storage Key Count At Least** | `minimum_count, fail_on_error=True` | Asserts localStorage holds at least the minimum number of keys. |
| **Generic Assert Session Storage Key Count At Least** | `minimum_count, fail_on_error=True` | Asserts sessionStorage holds at least the minimum number of keys. |
| **Generic Assert Local Storage Key Count At Most** | `maximum_count, fail_on_error=True` | Asserts localStorage holds at most the maximum number of keys. |
| **Generic Assert Session Storage Key Count At Most** | `maximum_count, fail_on_error=True` | Asserts sessionStorage holds at most the maximum number of keys. |
| **Generic Assert Local Storage Not Empty** | `fail_on_error=True` | Asserts localStorage contains at least one key. |
| **Generic Assert Session Storage Not Empty** | `fail_on_error=True` | Asserts sessionStorage contains at least one key. |
| **Generic Assert Local Storage Key Count Equals** | `expected_count, fail_on_error=True` | Asserts localStorage holds exactly the expected number of keys. |
| **Generic Assert Session Storage Key Count Equals** | `expected_count, fail_on_error=True` | Asserts sessionStorage holds exactly the expected number of keys. |
| **Generic Assert Local Storage Item Equals** | `key, expected_value, fail_on_error=True` | Asserts localStorage[key] equals the expected value. |
| **Generic Assert Session Storage Item Equals** | `key, expected_value, fail_on_error=True` | Asserts sessionStorage[key] equals the expected value. |
| **Generic Assert Local Storage Value Matches Regex** | `key, pattern, fail_on_error=True` | Asserts localStorage[key] matches the given regular expression. |
| **Generic Assert Session Storage Value Matches Regex** | `key, pattern, fail_on_error=True` | Asserts sessionStorage[key] matches the given regular expression. |
| **Generic Capture Local Storage Item Length** | `key` | Returns the character length of the localStorage value for a key, or -1 when absent. |
| **Generic Capture Session Storage Item Length** | `key` | Returns the character length of the sessionStorage value for a key, or -1 when absent. |

### Forms

`Library    Libraries/Keywords/Generic/Interaction/GenericForms.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Form Field Value By Name** | `form_locator, field_name` | Returns the value of a form field matched by name or id. |
| **Generic Assert Form Field Empty** | `field_name, form_locator=None, fail_on_error=True` | Asserts a form field exists and is empty/unchecked. |
| **Generic Assert Form Has Submit Button** | `form_locator=None, fail_on_error=True` | Asserts a form contains a submit button. |
| **Generic Assert Form Field Not Empty** | `field_name, form_locator=None, fail_on_error=True` | Asserts a form field exists and has a non-empty value / is checked. |
| **Generic Capture Form Field Max Length** | `form_locator, field_name` | Returns the maxlength attribute of a form field as an integer, or None when absent. |
| **Generic Capture Form Field Min Length** | `form_locator, field_name` | Returns the minlength attribute of a form field as an integer, or None when absent. |
| **Generic Assert Form Field Readonly** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and is read-only. |
| **Generic Assert Form Field Has Value** | `field_name, expected_value, form_locator=None, fail_on_error=True` | Asserts a form field exists and has the expected value. |
| **Generic Capture Form Field Autocomplete** | `form_locator, field_name` | Returns the autocomplete attribute of a form field, or an empty string when absent. |
| **Generic Capture Form Field Pattern** | `form_locator, field_name` | Returns the pattern attribute of a form field, or an empty string when absent. |
| **Generic Assert Form Field Not Readonly** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and is editable (not read-only). |
| **Generic Capture Form Field Step** | `form_locator, field_name` | Returns the step attribute of a form field, or an empty string when absent. |
| **Generic Assert Form Field Optional** | `field_name, form_locator=None, fail_on_error=True` | Asserts a form field exists and is not required. |
| **Generic Capture Form Field Input Mode** | `form_locator, field_name` | Returns the inputmode attribute/property of a form field, or an empty string. |
| **Generic Assert Form Field Has Pattern** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and defines a non-empty pattern attribute. |
| **Generic Capture Form Field Placeholder** | `form_locator, field_name` | Returns the placeholder attribute of a form field, or an empty string. |
| **Generic Assert Form Field Has Placeholder** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and defines a non-empty placeholder. |
| **Generic Capture Form Field Size** | `form_locator, field_name` | Returns the integer size attribute of a form field, or 0 when unset. |
| **Generic Assert Form Field Has Autocomplete** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and defines a non-empty autocomplete attribute. |
| **Generic Capture Form Field Type** | `form_locator, field_name` | Returns the HTML type of a form field, or an empty string when unavailable. |
| **Generic Assert Form Field Has Min Length** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and defines a non-empty minlength attribute. |
| **Generic Assert Form Field Has Max Length** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and defines a non-empty maxlength attribute. |
| **Generic Assert Form Field Has Size** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and defines a positive size attribute. |
| **Generic Assert Form Field Has Type** | `form_locator, field_name, expected_type, fail_on_error=True` | Asserts a form field exists and its HTML type equals the expected type. |
| **Generic Assert Form Field Has Step** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and defines a non-empty step attribute. |
| **Generic Capture Form Field Validation Message** | `form_locator, field_name` | Returns the browser validation message for a form field, or an empty string. |
| **Generic Assert Form Field Is Valid** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and passes browser constraint validation. |

### Pickers

`Library    Libraries/Keywords/Generic/Interaction/GenericPickers.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Dropdown Selected Option Index** | `select_locator` | Returns the selectedIndex of a dropdown (-1 when nothing is selected). |
| **Generic Select Dropdown Option By Value Contains** | `select_locator, value_fragment, ignore_case=True` | Selects the first dropdown option whose value contains the given fragment. |
| **Generic Capture Dropdown Selected Option Values** | `select_locator` | Returns the values of all currently selected options in a dropdown. |
| **Generic Select Dropdown Option By Value Exact** | `select_locator, value` | Selects the dropdown option whose value exactly matches the given value. |
| **Generic Capture Dropdown Option Labels** | `select_locator` | Returns the visible labels of all options in a dropdown. |
| **Generic Capture Dropdown Selected Option Text** | `select_locator` | Returns the visible text of the currently selected dropdown option. |
| **Generic Capture Dropdown Option Values** | `select_locator` | Returns the value attributes of all options in a dropdown. |
| **Generic Assert Dropdown Option Count At Least** | `select_locator, minimum_count, fail_on_error=True` | Asserts a dropdown contains at least the minimum number of options. |
| **Generic Select First Dropdown Option** | `select_locator` | Selects the first option (index 0) in a dropdown. |
| **Generic Assert Dropdown Has No Options** | `select_locator, fail_on_error=True` | Asserts a dropdown contains zero options. |
| **Generic Select Last Dropdown Option** | `select_locator` | Selects the last option in a dropdown. |
| **Generic Capture Dropdown Selected Option Count** | `select_locator` | Returns the number of selected options in a dropdown. |
| **Generic Assert Dropdown Selected Option Index** | `select_locator, expected_index, fail_on_error=True` | Asserts the selectedIndex of a dropdown equals the expected index. |
| **Generic Capture Dropdown Option By Index** | `select_locator, index` | Returns value, text and index for the dropdown option at the given zero-based index. |
| **Generic Capture Dropdown First Option Text** | `select_locator` | Returns the visible text of the first option in a dropdown, or empty string. |
| **Generic Capture Dropdown Last Option Text** | `select_locator` | Returns the visible text of the last option in a dropdown, or empty string. |
| **Generic Capture Dropdown First Option Value** | `select_locator` | Returns the value of the first option in a dropdown, or an empty string. |
| **Generic Capture Dropdown Last Option Value** | `select_locator` | Returns the value of the last option in a dropdown, or an empty string. |
| **Generic Assert Dropdown First Option Text Equals** | `select_locator, expected_text, ignore_case=False, fail_on_error=True` | Asserts the first dropdown option's text equals the expected text. |
| **Generic Assert Dropdown Last Option Text Equals** | `select_locator, expected_text, ignore_case=False, fail_on_error=True` | Asserts the last dropdown option's text equals the expected text. |
| **Generic Assert Dropdown First Option Value Equals** | `select_locator, expected_value, fail_on_error=True` | Asserts the first dropdown option's value equals the expected value. |
| **Generic Assert Dropdown Last Option Value Equals** | `select_locator, expected_value, fail_on_error=True` | Asserts the last dropdown option's value equals the expected value. |
| **Generic Assert Dropdown First Option Text Contains** | `select_locator, expected_text, ignore_case=False, fail_on_error=True` | Asserts the first dropdown option's text contains the expected text. |
| **Generic Assert Dropdown Last Option Text Contains** | `select_locator, expected_text, ignore_case=False, fail_on_error=True` | Asserts the last dropdown option's text contains the expected text. |
| **Generic Assert Dropdown Has Option By Text** | `select_locator, option_text, ignore_case=False, fail_on_error=True` | Asserts a dropdown contains an option whose visible text matches. |
| **Generic Assert Dropdown Has Option By Value** | `select_locator, option_value, fail_on_error=True` | Asserts a dropdown contains an option whose value attribute matches. |
| **Generic Assert Dropdown Selected Option Text Equals** | `select_locator, expected_text, ignore_case=False, fail_on_error=True` | Asserts the selected dropdown option's visible text equals the expected text. |
| **Generic Assert Dropdown Selected Option Value Equals** | `select_locator, expected_value, fail_on_error=True` | Asserts the selected dropdown option's value equals the expected value. |

### Components

`Library    Libraries/Keywords/Generic/Components/GenericComponents.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Select Chip By Index** | `index=0, container_locator=None` | Clicks a chip/tag element by zero-based index (negative counts from the end). |
| **Generic Capture Stepper Current Step** | `container_locator=None` | Returns index and text of the active stepper/wizard step, or an empty dict. |
| **Generic Close Modal If Visible** | — | Closes the active visible modal/dialog if one exists, otherwise returns False. |
| **Generic Dismiss All Alert Banners** | — | Clicks the close button of every visible alert/toast banner on the page. |
| **Generic Capture Alert Banner Count** | — | Returns the number of visible alert/toast banners on the page. |
| **Generic Capture Accordion Expanded Count** | `container_locator=None` | Returns the number of currently expanded accordion items. |
| **Generic Capture Modal Count** | — | Returns the number of visible open modals/dialogs. |
| **Generic Capture Accordion Collapsed Count** | `container_locator=None` | Returns the number of currently collapsed accordion items. |
| **Generic Capture Accordion Titles** | `container_locator=None` | Returns the titles of all accordion items in DOM order. |
| **Generic Capture Expanded Accordion Titles** | `container_locator=None` | Returns the titles of expanded accordion items in DOM order. |
| **Generic Capture Chip Count** | `container_locator=None` | Returns the number of visible chips/tags on the page or inside a container. |
| **Generic Capture Breadcrumb Count** | — | Returns the number of breadcrumb items on the page. |
| **Generic Capture Stepper Step Count** | `container_locator=None` | Returns the number of stepper/wizard steps, optionally scoped to a container. |
| **Generic Capture Toast Count** | — | Returns the number of visible toast/snackbar messages. |
| **Generic Capture Modal Button Count** | `modal_locator=None` | Returns the number of buttons in a modal or the first open dialog. |
| **Generic Capture Modal Button Texts** | `modal_locator=None` | Returns the text of each button in a modal or the first open dialog. |
| **Generic Capture Active Stepper Step Text** | `container_locator=None` | Returns the text of the active stepper/wizard step, or an empty string. |
| **Generic Capture Modal Titles** | — | Returns the title text of all open modals/dialogs. |
| **Generic Capture Modal Title Count** | — | Returns the number of open modals/dialogs that expose title text. |
| **Generic Capture Selected Tab Text** | `container_locator=None` | Returns the text of the selected in-page tab, or an empty string when none is selected. |
| **Generic Capture Last Toast Message** | — | Returns the last visible toast/snackbar message text, or an empty string. |

### Tables

`Library    Libraries/Keywords/Generic/Capture/GenericTables.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Assert Table Column Has No Duplicates** | `table_locator, column_index, include_header=False, fail_on_error=True` | Asserts a table column has no duplicate non-empty values. |
| **Generic Capture Table Cell Link Href** | `table_locator, row_index, column_index, include_header=True` | Returns the href of a link inside a table cell, or empty string when none exists. |
| **Generic Assert Table Cell Empty** | `table_locator, row_index, column_index, include_header=True, fail_on_error=True` | Asserts a table cell exists and is empty. |
| **Generic Capture Table Cell Attribute** | `table_locator, row_index, column_index, attribute_name, include_header=True` | Returns the value of an HTML attribute on a table cell. |
| **Generic Assert Table Cell Has Link** | `table_locator, row_index, column_index, include_header=True, fail_on_error=True` | Asserts a table cell within range contains a link with an href. |
| **Generic Capture Table Cell Text Length** | `table_locator, row_index, column_index, include_header=True` | Returns the character length of a table cell's stripped text. |
| **Generic Assert Table Has Footer** | `table_locator, fail_on_error=True` | Asserts a table has a footer row (``<tfoot>`` or a final header-style footer row). |
| **Generic Capture Table Column Average** | `table_locator, column_index, include_header=False` | Returns the average of numeric values in a table column, or None when no numbers exist. |
| **Generic Assert Table Cell Less Than Or Equal** | `table_locator, row_index, column_index, expected_value, include_header=True, fail_on_error=True` | Asserts a numeric table cell is less than or equal to expected_value. |
| **Generic Capture Table Column Median** | `table_locator, column_index, include_header=False` | Returns the median of numeric values in a table column, or None when no numbers exist. |
| **Generic Assert Table Has Header** | `table_locator, fail_on_error=True` | Asserts a table has a header row (``<thead>`` or first row containing ``<th>``). |
| **Generic Capture Table Column Standard Deviation** | `table_locator, column_index, include_header=False` | Returns the population standard deviation of numeric values in a table column. |
| **Generic Capture Table Row Cell Count** | `table_locator, row_index, include_header=True` | Returns the number of cells in a table row. |
| **Generic Capture Table Column Min Value** | `table_locator, column_index, include_header=False` | Returns the minimum numeric value in a table column, or None when none exist. |
| **Generic Capture Table Column Max Value** | `table_locator, column_index, include_header=False` | Returns the maximum numeric value in a table column, or None when none exist. |
| **Generic Capture Table Column Range** | `table_locator, column_index, include_header=False` | Returns the numeric range (max minus min) of a table column, or None when unavailable. |
| **Generic Capture Table Column Numeric Count** | `table_locator, column_index, include_header=False` | Returns the count of numeric values in a table column. |
| **Generic Assert Table Column Has Duplicates** | `table_locator, column_index, include_header=False, fail_on_error=True` | Asserts a table column contains at least one duplicate non-empty value. |
| **Generic Assert Table Cell Not Empty** | `table_locator, row_index, column_index, include_header=True, fail_on_error=True` | Asserts a table cell exists and contains non-empty text. |
| **Generic Assert Table Column All Empty** | `table_locator, column_index, include_header=False, fail_on_error=True` | Asserts a table column has no non-empty values. |
| **Generic Assert Table Column Numeric Count At Least** | `table_locator, column_index, minimum_count, include_header=False, fail_on_error=True` | Asserts a table column contains at least the minimum count of numeric values. |
| **Generic Capture Table Column Unique Count** | `table_locator, column_index, include_header=False` | Returns the count of unique values in a table column. |
| **Generic Capture Table Column Non Empty Count** | `table_locator, column_index, include_header=False` | Returns the count of non-empty values in a table column. |
| **Generic Assert Table Column Unique Count At Least** | `table_locator, column_index, minimum_count, include_header=False, fail_on_error=True` | Asserts a table column has at least the minimum number of unique values. |
| **Generic Assert Table Column Non Empty Count At Least** | `table_locator, column_index, minimum_count, include_header=False, fail_on_error=True` | Asserts a table column has at least the minimum number of non-empty values. |
| **Generic Assert Table Column Empty Count At Most** | `table_locator, column_index, maximum_count, include_header=False, fail_on_error=True` | Asserts a table column has at most the maximum number of empty values. |
| **Generic Assert Table Row Count At Most** | `table_locator, maximum_count, include_header=True, fail_on_error=True` | Asserts a table has at most the maximum number of rows. |

### Scrollers

`Library    Libraries/Keywords/Generic/Navigation/GenericScrollers.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Scroll To Text If Exists** | `text, exact=False, behavior='auto'` | Scrolls to the first element containing/matching text; returns False when not found. |
| **Generic Scroll Element To Left** | `element_locator` | Scrolls an element's horizontal scroll position to the far left. |
| **Generic Scroll Element To Right** | `element_locator` | Scrolls an element's horizontal scroll position to the far right. |
| **Generic Scroll Element Vertically To Fraction** | `element_locator, fraction=0.5` | Scrolls an element vertically to a fraction (0.0-1.0) of its scrollable height. |

### Iframes

`Library    Libraries/Keywords/Generic/Navigation/GenericIframes.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Iframe Assert Text Contains** | `frame_selector, expected_text, ignore_case=False, fail_on_error=True` | Asserts the body text of a same-origin iframe contains expected_text. |
| **Generic Iframe Assert Element Hidden** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an element inside a same-origin iframe is missing or hidden. |
| **Generic Iframe Assert Element Text Contains** | `frame_selector, inner_selector, expected_text, ignore_case=False, fail_on_error=True` | Asserts an iframe element's text contains the expected value. |
| **Generic Iframe Click If Exists** | `frame_selector, inner_selector, scroll_to_element=True` | Clicks an iframe element if it exists and returns True, otherwise returns False. |
| **Generic Iframe Assert Text Not Contains** | `frame_selector, unexpected_text, ignore_case=False, fail_on_error=True` | Asserts the body text of a same-origin iframe does not contain the given text. |
| **Generic Iframe Assert Element Enabled** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an element inside a same-origin iframe exists and is enabled. |
| **Generic Iframe Assert Element Disabled** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an element inside a same-origin iframe exists and is disabled. |
| **Generic Iframe Assert Element Text Not Contains** | `frame_selector, inner_selector, unexpected_text, ignore_case=False, fail_on_error=True` | Asserts an iframe element's text does not contain the given text. |
| **Generic Iframe Assert Element Readonly** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an element inside a same-origin iframe exists and is read-only. |
| **Generic Iframe Assert Text Equals** | `frame_selector, expected_text, ignore_case=False, fail_on_error=True` | Asserts the body text of a same-origin iframe equals the expected text. |
| **Generic Iframe Assert Element Text Equals** | `frame_selector, inner_selector, expected_text, ignore_case=False, fail_on_error=True` | Asserts an iframe element's text equals the expected text. |
| **Generic Iframe Capture Element Text Length** | `frame_selector, inner_selector` | Returns the character length of an iframe element's stripped visible text. |
| **Generic Iframe Assert Element Text Empty** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an iframe element exists and has empty visible text. |
| **Generic Iframe Assert Element Text Starts With** | `frame_selector, inner_selector, expected_prefix, ignore_case=False, fail_on_error=True` | Asserts an iframe element's text starts with the expected prefix. |
| **Generic Iframe Assert Element Value Equals** | `frame_selector, inner_selector, expected_value, fail_on_error=True` | Asserts an iframe input/textarea/select element's value equals the expected value. |
| **Generic Iframe Capture Element Value** | `frame_selector, inner_selector` | Returns the current value of an input/textarea/select inside an iframe. |
| **Generic Iframe Assert Element Text Ends With** | `frame_selector, inner_selector, expected_suffix, ignore_case=False, fail_on_error=True` | Asserts an iframe element's text ends with the expected suffix. |
| **Generic Iframe Assert Element Text Not Equals** | `frame_selector, inner_selector, unexpected_text, ignore_case=False, fail_on_error=True` | Asserts an iframe element's text does not equal the unexpected text. |
| **Generic Iframe Assert Element Value Not Equals** | `frame_selector, inner_selector, unexpected_value, fail_on_error=True` | Asserts an iframe input/textarea/select element's value differs from the unexpected value. |
| **Generic Iframe Assert Element Attribute Equals** | `frame_selector, inner_selector, attribute_name, expected_value, fail_on_error=True` | Asserts an iframe element's attribute equals the expected value. |
| **Generic Iframe Assert Element Has Attribute** | `frame_selector, inner_selector, attribute_name, fail_on_error=True` | Asserts an iframe element exists and has the given attribute. |
| **Generic Iframe Assert Element Attribute Not Equals** | `frame_selector, inner_selector, attribute_name, unexpected_value, fail_on_error=True` | Asserts an iframe element's attribute is absent or differs from the unexpected value. |
| **Generic Iframe Assert Element Attribute Contains** | `frame_selector, inner_selector, attribute_name, expected_substring, fail_on_error=True` | Asserts an iframe element's attribute contains the expected substring. |
| **Generic Iframe Assert Element Attribute Starts With** | `frame_selector, inner_selector, attribute_name, expected_prefix, fail_on_error=True` | Asserts an iframe element's attribute starts with the expected prefix. |
| **Generic Iframe Assert Element Attribute Ends With** | `frame_selector, inner_selector, attribute_name, expected_suffix, fail_on_error=True` | Asserts an iframe element's attribute ends with the expected suffix. |
| **Generic Iframe Assert Element Attribute Matches Regex** | `frame_selector, inner_selector, attribute_name, pattern, fail_on_error=True` | Asserts an iframe element's attribute matches the given regular expression. |
| **Generic Iframe Assert Element Text Matches Regex** | `frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True` | Asserts an iframe element's text matches the given regular expression. |

### Shadow DOM

`Library    Libraries/Keywords/Generic/Components/GenericShadowDom.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Shadow Assert Element Not Exists** | `css_selector, fail_on_error=True` | Asserts a Shadow DOM element does not exist. |
| **Generic Shadow Scroll To Top** | `css_selector` | Scrolls a Shadow DOM element to its top scroll position. |
| **Generic Shadow Assert Element Enabled** | `css_selector, fail_on_error=True` | Asserts a Shadow DOM element exists and is enabled. |
| **Generic Shadow Assert Text Not Contains** | `css_selector, unexpected_text, ignore_case=True, fail_on_error=True` | Asserts a Shadow DOM element's text does not contain the given text. |
| **Generic Shadow Assert Element Disabled** | `css_selector, fail_on_error=True` | Asserts a Shadow DOM element exists and is disabled. |
| **Generic Shadow Capture Checkbox State** | `css_selector` | Returns the checked state of a checkbox inside a Shadow DOM root, or None. |
| **Generic Shadow Assert Element Readonly** | `css_selector, fail_on_error=True` | Asserts a Shadow DOM element exists and is read-only. |
| **Generic Shadow Assert Element Not Readonly** | `css_selector, fail_on_error=True` | Asserts a Shadow DOM element exists and is not read-only. |
| **Generic Shadow Capture Element Text Content** | `css_selector` | Returns the raw textContent of a Shadow DOM element. |
| **Generic Shadow Assert Attribute Equals** | `css_selector, attribute_name, expected_value, fail_on_error=True` | Asserts a Shadow DOM element exists and its HTML attribute equals the expected value. |
| **Generic Shadow Assert Attribute Not Equals** | `css_selector, attribute_name, unexpected_value, fail_on_error=True` | Asserts a Shadow DOM element exists and its attribute does not equal the unexpected value. |
| **Generic Shadow Assert Text Equals** | `css_selector, expected_text, ignore_case=True, fail_on_error=True` | Asserts a Shadow DOM element exists and its normalized text equals the expected text. |
| **Generic Shadow Assert Text Starts With** | `css_selector, expected_prefix, ignore_case=True, fail_on_error=True` | Asserts a Shadow DOM element exists and its text starts with the expected prefix. |
| **Generic Shadow Assert Attribute Present** | `css_selector, attribute_name, fail_on_error=True` | Asserts a Shadow DOM element exists and has the given attribute. |
| **Generic Shadow Capture Text Length** | `css_selector, strip_text=True` | Returns the character length of a Shadow DOM element's text. |
| **Generic Shadow Assert Text Ends With** | `css_selector, expected_suffix, ignore_case=True, fail_on_error=True` | Asserts a Shadow DOM element exists and its text ends with the expected suffix. |
| **Generic Shadow Assert Text Not Equals** | `css_selector, unexpected_text, ignore_case=True, fail_on_error=True` | Asserts a Shadow DOM element exists and its text differs from the unexpected text. |
| **Generic Shadow Assert Input Value Equals** | `css_selector, expected_value, fail_on_error=True` | Asserts an input/textarea/select inside a Shadow DOM equals the expected value. |
| **Generic Shadow Assert Attribute Not Present** | `css_selector, attribute_name, fail_on_error=True` | Asserts a Shadow DOM element exists and does not have the given attribute. |
| **Generic Shadow Assert Text Empty** | `css_selector, fail_on_error=True` | Asserts a Shadow DOM element exists and its stripped text is empty. |
| **Generic Shadow Capture Attribute** | `css_selector, attribute_name` | Returns the value of an attribute on a Shadow DOM element, or None when absent. |
| **Generic Shadow Assert Attribute Contains** | `css_selector, attribute_name, expected_substring, fail_on_error=True` | Asserts a Shadow DOM element's attribute contains the expected substring. |
| **Generic Shadow Assert Attribute Starts With** | `css_selector, attribute_name, expected_prefix, fail_on_error=True` | Asserts a Shadow DOM element's attribute starts with the expected prefix. |
| **Generic Shadow Assert Attribute Ends With** | `css_selector, attribute_name, expected_suffix, fail_on_error=True` | Asserts a Shadow DOM element's attribute ends with the expected suffix. |
| **Generic Shadow Assert Attribute Matches Regex** | `css_selector, attribute_name, pattern, fail_on_error=True` | Asserts a Shadow DOM element's attribute matches the given regular expression. |
| **Generic Shadow Assert Text Matches Regex** | `css_selector, pattern, ignore_case=True, fail_on_error=True` | Asserts a Shadow DOM element's text matches the given regular expression. |

### Uploaders

`Library    Libraries/Keywords/Generic/Interaction/GenericUploaders.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Upload Field Accept Types** | `element_locator` | Returns the parsed list of accepted file types for a file input. |
| **Generic Upload File And Verify** | `element_locator, file_path, expected_file_name=None, fail_on_error=True` | Uploads a single file and verifies that the expected file name is selected. |
| **Generic Capture Upload Field File Count** | `element_locator` | Returns the number of files currently selected in a file input. |
| **Generic Assert Upload Field Accept Types Contains** | `element_locator, expected_type, fail_on_error=True` | Asserts a file input's accept attribute allows the expected type/token. |
| **Generic Capture Upload Field First File Name** | `element_locator` | Returns the file name of the first selected file in a file input, or an empty string. |
| **Generic Assert Upload Field Accept Types Not Empty** | `element_locator, fail_on_error=True` | Asserts a file input defines at least one accepted file type in its accept attribute. |
| **Generic Capture Upload Field File Names** | `element_locator` | Returns the list of selected file names in a file input. |
| **Generic Capture Upload Field Total Size Bytes** | `element_locator` | Returns the total size in bytes of selected files in a file input. |
| **Generic Assert Upload Field File Count At Least** | `element_locator, minimum_count, fail_on_error=True` | Asserts a file input has at least the minimum number of selected files. |
| **Generic Assert Upload Field Has File** | `element_locator, fail_on_error=True` | Asserts a file input has at least one selected file. |
| **Generic Assert Upload Field First File Name Equals** | `element_locator, expected_file_name, fail_on_error=True` | Asserts the first selected file name in a file input equals the expected name. |
| **Generic Capture Upload Field Accept Types Count** | `element_locator` | Returns the number of accepted file type tokens declared by a file input. |
| **Generic Capture Upload Field Accept Attribute** | `element_locator` | Returns the raw accept attribute value of a file input, or an empty string. |
| **Generic Assert Upload Field Accepts Image** | `element_locator, fail_on_error=True` | Asserts a file input accepts image files based on its accept attribute. |
| **Generic Assert Upload Field Accepts Pdf** | `element_locator, fail_on_error=True` | Asserts a file input accepts PDF files based on its accept attribute. |
| **Generic Capture Upload Field First File Size Bytes** | `element_locator` | Returns the size in bytes of the first selected file, or -1 when no file is selected. |
| **Generic Capture Upload Field Last File Name** | `element_locator` | Returns the file name of the last selected file, or an empty string when none is selected. |
| **Generic Assert Upload Field File Count At Most** | `element_locator, maximum_count, fail_on_error=True` | Asserts a file input has selected at most the maximum number of files. |
| **Generic Assert Upload Field Accepts Video** | `element_locator, fail_on_error=True` | Asserts a file input accepts video files based on its accept attribute. |
| **Generic Capture Upload Field Last File Size Bytes** | `element_locator` | Returns the size in bytes of the last selected file, or -1 when no file is selected. |
| **Generic Assert Upload Field Accepts Audio** | `element_locator, fail_on_error=True` | Asserts a file input accepts audio files based on its accept attribute. |
| **Generic Capture Upload Field File Extensions** | `element_locator` | Returns lowercase file extensions (with leading dot) for selected upload files. |
| **Generic Assert Upload Field First File Name Ends With** | `element_locator, expected_suffix, ignore_case=False, fail_on_error=True` | Asserts the first selected file name ends with the expected suffix. |
| **Generic Capture Upload Field Last File Extension** | `element_locator` | Returns the lowercase extension (with leading dot) of the last selected file, or an empty string. |

### Viewport

`Library    Libraries/Keywords/Generic/Browser/GenericViewport.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture Viewport Aspect Ratio** | — | Returns the viewport width divided by height (aspect ratio). |
| **Generic Set Viewport Orientation** | `orientation='landscape'` | Swaps current viewport width/height so its orientation matches landscape or portrait. |
| **Generic Assert Viewport Size At Least** | `minimum_width, minimum_height, fail_on_error=True` | Asserts the viewport is at least the given width and height in pixels. |
| **Generic Capture Viewport Width** | — | Returns the current viewport width in pixels. |
| **Generic Capture Viewport Height** | — | Returns the current viewport height in pixels. |
| **Generic Capture Viewport Area** | — | Returns the viewport area in pixels (width multiplied by height). |
| **Generic Assert Viewport Area At Least** | `minimum_area, fail_on_error=True` | Asserts the viewport area is at least the minimum number of square pixels. |
| **Generic Assert Viewport Is Mobile** | `max_width=768, fail_on_error=True` | Asserts the current viewport width is within the mobile breakpoint. |
| **Generic Assert Viewport Is Desktop** | `min_width=1024, fail_on_error=True` | Asserts the current viewport width meets the desktop breakpoint. |
| **Generic Assert Viewport Width Equals** | `expected_width, fail_on_error=True` | Asserts the viewport width equals the expected pixel value. |
| **Generic Assert Viewport Height Equals** | `expected_height, fail_on_error=True` | Asserts the viewport height equals the expected pixel value. |
| **Generic Capture Viewport Diagonal** | — | Returns the viewport diagonal length in pixels (rounded). |
| **Generic Assert Viewport Diagonal At Least** | `minimum_diagonal, fail_on_error=True` | Asserts the viewport diagonal is at least the minimum number of pixels. |
| **Generic Assert Viewport Is Landscape** | `fail_on_error=True` | Asserts the current viewport orientation is landscape (width greater than height). |
| **Generic Assert Viewport Is Portrait** | `fail_on_error=True` | Asserts the current viewport orientation is portrait (height greater than width). |
| **Generic Capture Viewport Shortest Side** | — | Returns the shorter side of the viewport in pixels. |
| **Generic Capture Viewport Longest Side** | — | Returns the longer side of the viewport in pixels. |
| **Generic Capture Viewport Center X** | — | Returns the horizontal center of the viewport in pixels. |
| **Generic Capture Viewport Center Y** | — | Returns the vertical center of the viewport in pixels. |

### Navigations

`Library    Libraries/Keywords/Generic/Navigation/GenericNavigations.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Capture URL Filename** | — | Returns the last path segment (filename) of the current URL pathname. |
| **Generic Capture URL Hostname** | — | Returns the current page hostname (without scheme or port). |
| **Generic Assert URL Query Parameter Equals** | `parameter_name, expected_value, fail_on_error=True` | Asserts a URL query parameter exists and equals the expected value. |
| **Generic Capture URL Port** | — | Returns the current URL port, using the protocol default (80/443) when omitted. |
| **Generic Assert URL Hash Equals** | `expected_hash, fail_on_error=True` | Asserts the current URL hash fragment equals the expected value. |
| **Generic Assert URL Path Not Contains** | `unexpected_fragment, fail_on_error=True` | Asserts the current URL pathname does not contain the given fragment. |
| **Generic Assert URL Query Parameter Present** | `parameter_name, fail_on_error=True` | Asserts a URL query parameter is present (with any value). |
| **Generic Capture URL Without Query** | — | Returns the current URL without query string or hash fragment. |
| **Generic Assert URL Query Parameter Absent** | `parameter_name, fail_on_error=True` | Asserts a URL query parameter is not present. |
| **Generic Assert URL Path Ends With** | `expected_suffix, fail_on_error=True` | Asserts the current URL pathname ends with the expected suffix. |
| **Generic Capture URL Path Depth** | — | Returns the number of non-empty path segments in the current URL path. |
| **Generic Capture URL Query Parameter Count** | — | Returns the number of query parameters present in the current URL. |
| **Generic Assert URL Hash Present** | `fail_on_error=True` | Asserts the current URL has a non-empty hash fragment. |
| **Generic Capture URL Path Last Segment** | — | Returns the last non-empty segment of the current URL path, or an empty string. |
| **Generic Assert URL Has Query String** | `fail_on_error=True` | Asserts the current URL contains at least one query parameter. |
| **Generic Assert URL Path Not Equals** | `expected_path, ignore_case=False, fail_on_error=True` | Asserts the current URL pathname does not equal the given path. |
| **Generic Capture URL Query Parameter Names** | — | Returns the names of query parameters in the current URL. |
| **Generic Assert URL Port Equals** | `expected_port, fail_on_error=True` | Asserts the current URL port equals the expected port (defaults 80/443 applied). |
| **Generic Capture URL Path First Segment** | — | Returns the first non-empty segment of the current URL path, or an empty string. |
| **Generic Assert URL Host Not Equals** | `unexpected_host, ignore_case=False, fail_on_error=True` | Asserts the current URL host (hostname:port) differs from the given host. |
| **Generic Assert URL Query Parameter Not Equals** | `parameter_name, unexpected_value, fail_on_error=True` | Asserts a URL query parameter is absent or differs from the given value. |
| **Generic Assert URL Path Contains** | `path_contains, ignore_case=False, fail_on_error=True` | Asserts the current URL pathname contains the given text. |
| **Generic Capture URL Origin** | — | Returns the current URL origin (scheme://host[:port]). |
| **Generic Capture URL Scheme** | — | Returns the current URL scheme without the trailing colon. |
| **Generic Assert URL Port Not Equals** | `unexpected_port, fail_on_error=True` | Asserts the current URL port differs from the unexpected port. |

### Reporting

`Library    Libraries/Keywords/Generic/Diagnostics/GenericReporting.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Attach YAML File To Logs** | `file_path, title=None` | Reads a YAML/text file and attaches its content to the Robot log. |
| **Generic Attach YAML Text To Logs** | `yaml_text, title=None` | Logs YAML/text content directly to the Robot log. |
| **Generic Log List As Bullets** | `items, title=None` | Logs each item in a list as a bullet line. |
| **Generic Log Numbered List** | `items, title=None` | Logs each list item as a numbered line. |
| **Generic Log Section Header** | `title, level=1` | Logs a section header line with optional heading level. |
| **Generic Log Bold Message** | `message` | Logs a message in bold formatting in the Robot log. |
| **Generic Log Warning Message** | `message` | Logs a warning-level message in the Robot log. |
| **Generic Log Success Message** | `message` | Logs a success message in the Robot log. |
| **Generic Log Error Message** | `message` | Logs an error-level message in the Robot log. |
| **Generic Log Info Message** | `message` | Logs an info-level message in the Robot log. |
| **Generic Log Debug Message** | `message` | Logs a debug-level message in the Robot log. |
| **Generic Log Divider Line** | `character='-', length=60` | Logs a divider line made of repeated characters. |
| **Generic Log Comma Separated List** | `items` | Logs a list of values as a single comma-separated line. |
| **Generic Log Uppercase Message** | `message` | Logs a message converted to uppercase. |
| **Generic Log List As Pipe Separated** | `items` | Logs a list of values joined by pipe separators. |
| **Generic Log Dictionary Keys** | `mapping` | Logs the keys of a dictionary as a comma-separated list. |
| **Generic Log Lowercase Message** | `message` | Logs a message converted to lowercase. |

### Keyboard

`Library    Libraries/Keywords/Generic/Interaction/GenericKeyboard.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Press Shift Enter** | `element_locator=None` | Presses Shift+Enter on an element or the active page. |
| **Generic Press Control Enter** | `element_locator=None` | Presses Control+Enter on an element or the active page. |
| **Generic Press Tab Multiple Times** | `count=1, element_locator=None` | Presses Tab the specified number of times to move keyboard focus. |
| **Generic Press Shift End** | `element_locator=None` | Presses Shift+End on an element or the active page. |

### Accessibility

`Library    Libraries/Keywords/Generic/Browser/GenericAccessibility.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Assert Page Has No Empty Links** | `fail_on_error=True` | Asserts all anchors have an href or an accessible name. |
| **Generic Assert Focusable Elements Count At Least** | `minimum_count, fail_on_error=True` | Asserts the page has at least minimum_count focusable elements. |
| **Generic Assert Page Has Meta Description** | `fail_on_error=True` | Asserts the page has a meta description tag with non-empty content. |
| **Generic Assert Page Has Viewport Meta** | `fail_on_error=True` | Asserts the page has a meta viewport tag with non-empty content. |
| **Generic Capture Empty Links** | — | Returns anchors that have no href, visible text, accessible label or image alt text. |
| **Generic Assert Page Has Skip Link** | `fail_on_error=True` | Asserts the page has a working skip-to-content link targeting an existing element. |
| **Generic Capture Document Direction** | — | Returns the page document direction (``ltr`` or ``rtl``). |
| **Generic Assert Page Has No Positive Tabindex** | `fail_on_error=True` | Asserts no element uses a positive tabindex value greater than zero. |
| **Generic Capture Tabindex Elements** | — | Returns elements that declare a tabindex attribute with tag, id, text and value. |
| **Generic Capture Heading Count** | — | Returns the total number of heading elements (h1-h6) on the page. |
| **Generic Assert Page Has Heading Count At Least** | `minimum_count, fail_on_error=True` | Asserts the page has at least the minimum number of heading elements. |
| **Generic Assert Page Has Navigation Landmark** | `fail_on_error=True` | Asserts the page exposes a navigation landmark (``<nav>`` or role=navigation). |
| **Generic Assert Page Has Banner Landmark** | `fail_on_error=True` | Asserts the page exposes a banner landmark (``<header>`` or role=banner). |
| **Generic Assert Page Has Contentinfo Landmark** | `fail_on_error=True` | Asserts the page exposes a contentinfo landmark (``<footer>`` or role=contentinfo). |
| **Generic Assert Page Has Search Landmark** | `fail_on_error=True` | Asserts the page exposes a search landmark (``<search>`` or role=search). |
| **Generic Assert Page Has Complementary Landmark** | `fail_on_error=True` | Asserts the page exposes a complementary landmark (``<aside>`` or role=complementary). |
| **Generic Assert Page Has Form Landmark** | `fail_on_error=True` | Asserts the page exposes a form landmark (``<form>`` with accessible name or role=form). |
| **Generic Assert Page Has Region Landmark** | `fail_on_error=True` | Asserts the page exposes a region landmark (``section`` with accessible name or role=region). |
| **Generic Assert Page Has No Autoplay Media** | `fail_on_error=True` | Asserts the page has no audio or video elements with the autoplay attribute. |
| **Generic Assert All Icon Buttons Have Labels** | `fail_on_error=True` | Asserts icon-only buttons have an accessible label via text, aria-label, aria-labelledby or title. |
| **Generic Capture Links Without Href** | — | Returns visible text of anchors that have no href or an empty href. |
| **Generic Assert All Links Have Href** | `fail_on_error=True` | Asserts every anchor element on the page has a non-empty href attribute. |
| **Generic Capture Document Title Length** | — | Returns the character length of the document title. |
| **Generic Assert Page Title Length At Least** | `minimum_length, fail_on_error=True` | Asserts the document title length is at least the minimum number of characters. |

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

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

Most assertion keywords return a boolean and raise an assertion failure when `fail_on_error=True` (the default). Pass `fail_on_error=False` to log and return `False` instead. `Assert Element State` is an exception: it has no `fail_on_error` parameter and always fails on a mismatch.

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
| **Generic Assert Tab Count At Most** | `maximum_count, fail_on_error=True` | Asserts the number of open browser tabs is at most the maximum count. |
| **Generic Capture Last Tab Title** | — | Returns the page title of the last browser tab without changing the final active tab. |
| **Generic Assert Last Tab Title Not Empty** | `fail_on_error=True` | Asserts the last browser tab has a non-empty page title. |
| **Generic Capture Last Tab URL** | — | Returns the URL of the last browser tab without changing the final active tab. |
| **Generic Capture First Tab Title** | — | Returns the page title of the first browser tab without changing the final active tab. |
| **Generic Capture First Tab URL** | — | Returns the URL of the first browser tab without changing the final active tab. |
| **Generic Assert Active Tab Index At Least** | `minimum_index, fail_on_error=True` | Asserts the active browser tab index is at least the minimum index. |
| **Generic Assert Active Tab Index At Most** | `maximum_index, fail_on_error=True` | Asserts the active browser tab index is at most the maximum index. |
| **Generic Assert Tab URL By Index Equals** | `index, expected_url, fail_on_error=True` | Asserts the URL of a tab at a zero-based index equals the expected URL. |
| **Generic Assert Tab URL By Index Not Contains** | `index, url_contains, fail_on_error=True` | Asserts the URL of a tab at a zero-based index does not contain the given text. |
| **Generic Assert Last Tab URL Not Empty** | `fail_on_error=True` | Asserts the last browser tab has a non-empty URL. |
| **Generic Assert First Tab Title Not Empty** | `fail_on_error=True` | Asserts the first browser tab has a non-empty page title. |
| **Generic Assert Tab Count Not Equals** | `unexpected_count, fail_on_error=True` | Asserts the number of open browser tabs differs from the unexpected count. |
| **Generic Assert Active Tab URL Starts With** | `url_prefix, fail_on_error=True` | Asserts the active browser tab URL starts with the expected prefix. |
| **Generic Assert Tab Title By Index Not Contains** | `index, title_contains, fail_on_error=True` | Asserts the title of a tab at a zero-based index does not contain the given text. |
| **Generic Assert Last Tab Title Contains** | `title_contains, ignore_case=False, fail_on_error=True` | Asserts the last browser tab title contains the expected text. |
| **Generic Assert First Tab URL Not Empty** | `fail_on_error=True` | Asserts the first browser tab has a non-empty URL. |
| **Generic Assert Active Tab Title Not Empty** | `fail_on_error=True` | Asserts the active browser tab has a non-empty page title. |
| **Generic Assert Tab Title By Index Starts With** | `index, expected_prefix, ignore_case=False, fail_on_error=True` | Asserts the title of a tab at a zero-based index starts with the expected prefix. |
| **Generic Assert Tab URL By Index Starts With** | `index, expected_prefix, fail_on_error=True` | Asserts the URL of a tab at a zero-based index starts with the expected prefix. |
| **Generic Assert First Tab Title Contains** | `title_contains, ignore_case=False, fail_on_error=True` | Asserts the first browser tab title contains the expected text. |
| **Generic Assert Last Tab URL Ends With** | `url_suffix, fail_on_error=True` | Asserts the last browser tab URL ends with the expected suffix. |
| **Generic Assert First Tab URL Contains** | `url_contains, ignore_case=False, fail_on_error=True` | Asserts the first browser tab URL contains the expected text. |
| **Generic Assert Last Tab Title Starts With** | `title_prefix, ignore_case=False, fail_on_error=True` | Asserts the last browser tab title starts with the expected prefix. |
| **Generic Assert First Tab URL Ends With** | `url_suffix, fail_on_error=True` | Asserts the first browser tab URL ends with the expected suffix. |
| **Generic Assert Last Tab Title Equals** | `expected_title, ignore_case=False, fail_on_error=True` | Asserts the last browser tab title equals the expected title. |
| **Generic Assert First Tab Title Ends With** | `title_suffix, ignore_case=False, fail_on_error=True` | Asserts the first browser tab title ends with the expected suffix. |
| **Generic Assert Last Tab Title Not Equals** | `unexpected_title, ignore_case=False, fail_on_error=True` | Asserts the last browser tab title differs from the unexpected title. |
| **Generic Assert First Tab Title Not Contains** | `title_contains, fail_on_error=True` | Asserts the first browser tab title does not contain the given text. |
| **Generic Assert Active Tab Title Starts With** | `title_prefix, ignore_case=False, fail_on_error=True` | Asserts the active browser tab title starts with the expected prefix. |
| **Generic Assert Tab Title By Index Ends With** | `index, expected_suffix, ignore_case=False, fail_on_error=True` | Asserts the title of a tab at a zero-based index ends with the expected suffix. |
| **Generic Assert Active Tab URL Ends With** | `url_suffix, fail_on_error=True` | Asserts the active browser tab URL ends with the expected suffix. |
| **Generic Assert Active Tab Title Not Ends With** | `unexpected_suffix, ignore_case=False, fail_on_error=True` | Asserts the active browser tab title does not end with the unexpected suffix. |
| **Generic Assert Tab URL By Index Ends With** | `index, url_suffix, fail_on_error=True` | Asserts the URL of a tab at a zero-based index ends with the expected suffix. |
| **Generic Assert First Tab Title Not Ends With** | `unexpected_suffix, ignore_case=False, fail_on_error=True` | Asserts the first browser tab title does not end with the unexpected suffix. |
| **Generic Assert Last Tab Title Not Ends With** | `unexpected_suffix, ignore_case=False, fail_on_error=True` | Asserts the last browser tab title does not end with the unexpected suffix. |
| **Generic Assert First Tab URL Not Ends With** | `unexpected_suffix, fail_on_error=True` | Asserts the first browser tab URL does not end with the unexpected suffix. |
| **Generic Assert Last Tab URL Not Ends With** | `unexpected_suffix, fail_on_error=True` | Asserts the last browser tab URL does not end with the unexpected suffix. |
| **Generic Assert Tab Count Equals** | `expected_count, fail_on_error=True` | Asserts the number of open browser tabs equals the expected count. |
| **Generic Assert First Tab Title Equals** | `expected_title, ignore_case=False, fail_on_error=True` | Asserts the first browser tab title equals the expected title. |
| **Generic Assert First Tab URL Equals** | `expected_url, fail_on_error=True` | Asserts the first browser tab URL equals the expected URL. |
| **Generic Assert Last Tab URL Equals** | `expected_url, fail_on_error=True` | Asserts the last browser tab URL equals the expected URL. |
| **Generic Assert First Tab URL Starts With** | `url_prefix, fail_on_error=True` | Asserts the first browser tab URL starts with the expected prefix. |
| **Generic Assert Last Tab URL Starts With** | `url_prefix, fail_on_error=True` | Asserts the last browser tab URL starts with the expected prefix. |
| **Generic Assert First Tab Title Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts the first browser tab title matches a regular expression. |
| **Generic Assert Last Tab Title Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts the last browser tab title matches a regular expression. |
| **Generic Assert First Tab Title Not Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts the first browser tab title does not match a regular expression. |
| **Generic Assert Last Tab Title Not Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts the last browser tab title does not match a regular expression. |
| **Generic Wait For Active Tab Title Matches Regex** | `pattern, ignore_case=False, timeout=None` | Waits until the active browser tab title matches a regular expression. |
| **Generic Wait For Active Tab Title Not Matches Regex** | `pattern, ignore_case=False, timeout=None` | Waits until the active browser tab title does not match a regular expression. |
| **Generic Wait For Active Tab URL Matches Regex** | `pattern, ignore_case=False, timeout=None` | Waits until the active browser tab URL matches a regular expression. |
| **Generic Wait For Active Tab URL Not Matches Regex** | `pattern, ignore_case=False, timeout=None` | Waits until the active browser tab URL does not match a regular expression. |
| **Generic Wait For Active Tab Title Equals** | `expected_title, ignore_case=False, timeout=None` | Waits until the active browser tab title equals the expected title. |
| **Generic Wait For Active Tab URL Equals** | `expected_url, ignore_case=False, timeout=None` | Waits until the active browser tab URL equals the expected URL. |
| **Generic Assert Tab Title By Index Not Matches Regex** | `index, pattern, ignore_case=False, fail_on_error=True` | Asserts the title of the tab at a zero-based index does not match a regular expression. |
| **Generic Assert Tab URL By Index Not Matches Regex** | `index, pattern, ignore_case=False, fail_on_error=True` | Asserts the URL of the tab at a zero-based index does not match a regular expression. |
| **Generic Wait For Tab Count At Least** | `minimum_count, timeout=None` | Waits until the open browser tab count is at least the minimum. |
| **Generic Wait For Tab Count At Most** | `maximum_count, timeout=None` | Waits until the open browser tab count is at most the maximum. |
| **Generic Wait For Tab Count Not Equals** | `unexpected_count, timeout=None` | Waits until the open browser tab count differs from the unexpected count. |
| **Generic Wait For Active Tab Title Not Equals** | `unexpected_title, ignore_case=False, timeout=None` | Waits until the active browser tab title differs from the unexpected title. |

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
| **Generic Check Checkbox By Label** | `label_text, exact=True` | Checks a checkbox located by its visible label. |
| **Generic Uncheck Checkbox By Label** | `label_text, exact=True` | Unchecks a checkbox located by its visible label. |
| **Generic Capture Checkbox State By Label** | `label_text, exact=True` | Returns the checked state of a checkbox located by its visible label. |
| **Generic Assert Radio Button Group Option Count Equals** | `group_name, expected_count, fail_on_error=True` | Asserts a radio button group has exactly the expected number of options. |
| **Generic Capture Radio Button Group Selected Index** | `group_name` | Returns the zero-based index of the selected radio in a named group, or -1 when none is selected. |
| **Generic Assert Radio Button Group Option Count At Most** | `group_name, maximum_count, fail_on_error=True` | Asserts a radio button group has at most the maximum number of options. |
| **Generic Capture Radio Button Group Disabled Count** | `group_name` | Returns the number of disabled radio buttons in a named group. |
| **Generic Assert Radio Button Group Disabled Count Equals** | `group_name, expected_count, fail_on_error=True` | Asserts a radio button group has exactly the expected number of disabled options. |
| **Generic Capture Radio Button Group Enabled Count** | `group_name` | Returns the number of enabled radio buttons in a named group. |
| **Generic Assert Radio Button Group Enabled Count At Least** | `group_name, minimum_count, fail_on_error=True` | Asserts a radio button group has at least the minimum number of enabled options. |
| **Generic Assert Radio Button Group Selected Index Equals** | `group_name, expected_index, fail_on_error=True` | Asserts a radio button group's selected option index equals the expected index. |
| **Generic Assert Radio Button Group Enabled Count Equals** | `group_name, expected_count, fail_on_error=True` | Asserts a radio button group has exactly the expected number of enabled options. |
| **Generic Assert Radio Button Group Selected Label Equals** | `group_name, expected_label, ignore_case=False, fail_on_error=True` | Asserts a radio button group's selected option label equals the expected label. |
| **Generic Assert Radio Button Group Disabled Count At Most** | `group_name, maximum_count, fail_on_error=True` | Asserts a radio button group has at most the maximum number of disabled options. |
| **Generic Assert Radio Button Group Selected Index At Least** | `group_name, minimum_index, fail_on_error=True` | Asserts a radio button group's selected option index is at least the minimum. |
| **Generic Assert Radio Button Group Selected Index At Most** | `group_name, maximum_index, fail_on_error=True` | Asserts a radio button group's selected option index is at most the maximum. |
| **Generic Assert Radio Button Group Selected Label Contains** | `group_name, expected_fragment, ignore_case=False, fail_on_error=True` | Asserts a radio button group's selected option label contains the expected fragment. |
| **Generic Assert Radio Button Group Disabled Count At Least** | `group_name, minimum_count, fail_on_error=True` | Asserts a radio button group has at least the minimum number of disabled options. |
| **Generic Assert Radio Button Group Selected Label Not Contains** | `group_name, unexpected_fragment, ignore_case=False, fail_on_error=True` | Asserts a radio button group's selected option label does not contain the fragment. |
| **Generic Assert Radio Button Group Enabled Count At Most** | `group_name, maximum_count, fail_on_error=True` | Asserts a radio button group has at most the maximum number of enabled options. |
| **Generic Assert Checkbox Count At Most** | `maximum_count, fail_on_error=True` | Asserts the page contains at most the given number of checkboxes. |
| **Generic Assert Radio Button Group Option Count Not Equals** | `group_name, unexpected_count, fail_on_error=True` | Asserts a radio button group does not have the unexpected number of options. |
| **Generic Assert Checkbox Count Equals** | `expected_count, container_locator=None, fail_on_error=True` | Asserts the page or container contains exactly the expected number of checkboxes. |
| **Generic Assert Checkbox Count Not Equals** | `unexpected_count, container_locator=None, fail_on_error=True` | Asserts the page or container does not contain the unexpected number of checkboxes. |
| **Generic Assert Checkbox Count By Name Equals** | `group_name, expected_count, fail_on_error=True` | Asserts a checkbox name group contains exactly the expected number of checkboxes. |
| **Generic Assert Checkbox Count By Name At Least** | `group_name, minimum_count, fail_on_error=True` | Asserts a checkbox name group contains at least the minimum number of checkboxes. |
| **Generic Assert Radio Button Group Selected Index Not Equals** | `group_name, unexpected_index, fail_on_error=True` | Asserts a radio button group's selected option index differs from the unexpected index. |
| **Generic Assert Radio Button Group Disabled Count Not Equals** | `group_name, unexpected_count, fail_on_error=True` | Asserts a radio button group's disabled option count differs from the unexpected count. |
| **Generic Assert Checked Checkbox Count At Least** | `minimum_count, container_locator=None, fail_on_error=True` | Asserts at least the minimum number of checkboxes are checked. |
| **Generic Assert Checked Checkbox Count At Most** | `maximum_count, container_locator=None, fail_on_error=True` | Asserts at most the maximum number of checkboxes are checked. |
| **Generic Assert Unchecked Checkbox Count At Least** | `minimum_count, fail_on_error=True` | Asserts at least the minimum number of checkboxes are unchecked. |
| **Generic Assert Unchecked Checkbox Count At Most** | `maximum_count, fail_on_error=True` | Asserts at most the maximum number of checkboxes are unchecked. |
| **Generic Assert Checked Checkbox Count Not Equals** | `unexpected_count, fail_on_error=True` | Asserts the checked checkbox count differs from the unexpected count. |
| **Generic Assert Unchecked Checkbox Count Not Equals** | `unexpected_count, fail_on_error=True` | Asserts the unchecked checkbox count differs from the unexpected count. |
| **Generic Assert Checked Checkbox Count Equals** | `expected_count, fail_on_error=True` | Asserts the checked checkbox count equals the expected count. |
| **Generic Assert Unchecked Checkbox Count Equals** | `expected_count, fail_on_error=True` | Asserts the unchecked checkbox count equals the expected count. |
| **Generic Assert Disabled Checkboxes Count Equals** | `expected_count, fail_on_error=True` | Asserts the disabled checkbox count equals the expected count. |
| **Generic Assert Disabled Checkboxes Count Not Equals** | `unexpected_count, fail_on_error=True` | Asserts the disabled checkbox count differs from the unexpected count. |
| **Generic Assert Disabled Checkboxes Count At Least** | `minimum_count, fail_on_error=True` | Asserts the disabled checkbox count is at least the minimum. |
| **Generic Assert Disabled Checkboxes Count At Most** | `maximum_count, fail_on_error=True` | Asserts the disabled checkbox count is at most the maximum. |
| **Generic Assert Checkbox Count By Name Not Equals** | `group_name, unexpected_count, fail_on_error=True` | Asserts a checkbox name group count differs from the unexpected count. |
| **Generic Assert Checkbox Count By Name At Most** | `group_name, maximum_count, fail_on_error=True` | Asserts a checkbox name group contains at most the maximum number of checkboxes. |
| **Generic Assert Radio Button Group Selected Label Not Equals** | `group_name, unexpected_label, ignore_case=False, fail_on_error=True` | Asserts the selected radio button label differs from the unexpected label. |
| **Generic Assert Radio Button Group Selected Label Empty** | `group_name, fail_on_error=True` | Asserts the radio button group has no selected label. |
| **Generic Assert Radio Button Group Selected Label Not Empty** | `group_name, fail_on_error=True` | Asserts the radio button group has a non-empty selected label. |
| **Generic Assert Radio Button Group Selected Label Matches Regex** | `group_name, pattern, ignore_case=False, fail_on_error=True` | Asserts the selected radio button label matches a regular expression. |
| **Generic Assert Radio Button Group Selected Label Not Matches Regex** | `group_name, pattern, ignore_case=False, fail_on_error=True` | Asserts the selected radio button label does not match a regular expression. |
| **Generic Assert Radio Button Group Has Option Label** | `group_name, expected_label, ignore_case=False, fail_on_error=True` | Asserts a radio button group contains an option with the expected label. |
| **Generic Assert Checked Checkbox Count By Name Equals** | `group_name, expected_count, fail_on_error=True` | Asserts the number of checked checkboxes in a name group equals the expected count. |
| **Generic Assert Unchecked Checkbox Count By Name Equals** | `group_name, expected_count, fail_on_error=True` | Asserts the number of unchecked checkboxes in a name group equals the expected count. |
| **Generic Assert Checked Checkbox Count By Name At Least** | `group_name, minimum_count, fail_on_error=True` | Asserts the number of checked checkboxes in a name group is at least the minimum. |
| **Generic Assert Checked Checkbox Count By Name At Most** | `group_name, maximum_count, fail_on_error=True` | Asserts the number of checked checkboxes in a name group is at most the maximum. |
| **Generic Assert Unchecked Checkbox Count By Name At Least** | `group_name, minimum_count, fail_on_error=True` | Asserts the number of unchecked checkboxes in a name group is at least the minimum. |
| **Generic Assert Unchecked Checkbox Count By Name At Most** | `group_name, maximum_count, fail_on_error=True` | Asserts the number of unchecked checkboxes in a name group is at most the maximum. |
| **Generic Assert Radio Button Group Value Equals** | `group_name, expected_value, ignore_case=False, fail_on_error=True` | Asserts the selected value of a named radio button group equals the expected value. |
| **Generic Assert Radio Button Group Value Not Equals** | `group_name, unexpected_value, ignore_case=False, fail_on_error=True` | Asserts the selected value of a named radio button group differs from the unexpected value. |
| **Generic Capture Checkbox Indeterminate Count By Name** | `group_name=None` | Returns the indeterminate checkbox count for a name group. |
| **Generic Assert Checkbox Indeterminate Count By Name Equals** | `group_name, expected_count, fail_on_error=True` | Asserts the indeterminate checkbox count for a name group equals the expected count. |
| **Generic Assert Checkbox Indeterminate Count By Name At Least** | `group_name, minimum_count, fail_on_error=True` | Asserts the indeterminate checkbox count for a name group is at least the minimum. |
| **Generic Assert Checkbox Indeterminate Count By Name At Most** | `group_name, maximum_count, fail_on_error=True` | Asserts the indeterminate checkbox count for a name group is at most the maximum. |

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
| **Generic Locator Creator By Data Attribute** | `attribute_name, value, element_type=None, exact=True` | Creates an XPath locator for a data-* attribute value. |
| **Generic Locator Creator By Id Not Contains** | `id_fragment, element_type=None` | Creates an XPath locator for elements whose id does not contain a fragment. |
| **Generic Locator Creator By Data Attribute Contains** | `attribute_name, value, element_type=None` | Creates an XPath locator for a data-* attribute containing a value. |
| **Generic Locator Creator By Id Prefix** | `id_prefix, element_type=None` | Creates an XPath locator for elements whose id starts with a prefix. |
| **Generic Locator Creator By Data Attribute Prefix** | `attribute_name, prefix, element_type=None` | Creates an XPath locator for a data-* attribute whose value starts with a prefix. |
| **Generic Locator Creator For Button** | `text, index=0` | Creates an XPath locator for a button whose visible text matches exactly. |
| **Generic Locator Creator By Test Id Not Contains** | `test_id_fragment, element_type=None` | Creates an XPath locator for elements with data-testid present but not containing a fragment. |
| **Generic Locator Creator By Aria Label Not Contains** | `label_fragment, element_type=None` | Creates an XPath locator for elements with aria-label present but not containing a fragment. |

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
| **Generic Capture Element Margin Bottom** | `element_locator` | Returns the computed CSS margin-bottom of an element. |
| **Generic Capture Element Margin Right** | `element_locator` | Returns the computed CSS margin-right of an element. |
| **Generic Capture Element Min Height** | `element_locator` | Returns the computed CSS min-height of an element. |
| **Generic Capture Element Max Width** | `element_locator` | Returns the computed CSS max-width of an element. |
| **Generic Capture Element Padding Inline Start** | `element_locator` | Returns the computed CSS padding-inline-start value of an element. |
| **Generic Capture Element Margin Inline End** | `element_locator` | Returns the computed CSS margin-inline-end value of an element. |
| **Generic Capture Element Padding Inline End** | `element_locator` | Returns the computed CSS padding-inline-end value of an element. |
| **Generic Capture Element Margin Inline Start** | `element_locator` | Returns the computed CSS margin-inline-start value of an element. |
| **Generic Capture Element Border Top Width** | `element_locator` | Returns the computed CSS border-top-width of an element. |
| **Generic Capture Element Border Left Width** | `element_locator` | Returns the computed CSS border-left-width of an element. |
| **Generic Capture Element Border Bottom Width** | `element_locator` | Returns the computed CSS border-bottom-width of an element. |
| **Generic Capture Element Border Right Width** | `element_locator` | Returns the computed CSS border-right-width of an element. |
| **Generic Capture Element Border Top Color** | `element_locator` | Returns the computed CSS border-top-color of an element. |
| **Generic Capture Element Background Color** | `element_locator` | Returns the computed CSS background-color of an element. |
| **Generic Capture Element Border Bottom Color** | `element_locator` | Returns the computed CSS border-bottom-color of an element. |
| **Generic Capture Element Border Left Color** | `element_locator` | Returns the computed CSS border-left-color of an element. |
| **Generic Capture Element Border Right Color** | `element_locator` | Returns the computed CSS border-right-color of an element. |
| **Generic Capture Element Outline Color** | `element_locator` | Returns the computed CSS outline-color of an element. |
| **Generic Capture Element Outline Style** | `element_locator` | Returns the computed CSS outline-style of an element. |
| **Generic Capture Element Outline Width** | `element_locator` | Returns the computed CSS outline-width of an element. |
| **Generic Capture Element Outline Offset** | `element_locator` | Returns the computed CSS outline-offset of an element. |
| **Generic Capture Element Border Bottom Style** | `element_locator` | Returns the computed CSS border-bottom-style of an element. |
| **Generic Capture Element Border Top Style** | `element_locator` | Returns the computed CSS border-top-style of an element. |
| **Generic Capture Element Border Left Style** | `element_locator` | Returns the computed CSS border-left-style of an element. |
| **Generic Capture Element Border Right Style** | `element_locator` | Returns the computed CSS border-right-style of an element. |
| **Generic Capture Element Box Sizing** | `element_locator` | Returns the computed CSS box-sizing of an element. |
| **Generic Capture Element Padding Block Start** | `element_locator` | Returns the computed CSS padding-block-start of an element. |
| **Generic Capture Element Padding Block End** | `element_locator` | Returns the computed CSS padding-block-end of an element. |
| **Generic Capture Element Margin Block Start** | `element_locator` | Returns the computed CSS margin-block-start of an element. |
| **Generic Capture Element Margin Block End** | `element_locator` | Returns the computed CSS margin-block-end of an element. |
| **Generic Capture Element Border Inline Start Style** | `element_locator` | Returns the computed CSS border-inline-start-style of an element. |
| **Generic Capture Element Border Inline End Style** | `element_locator` | Returns the computed CSS border-inline-end-style of an element. |
| **Generic Capture Element Border Inline Start Width** | `element_locator` | Returns the computed CSS border-inline-start-width of an element. |
| **Generic Capture Element Border Inline End Width** | `element_locator` | Returns the computed CSS border-inline-end-width of an element. |
| **Generic Capture Element Border Inline Start Color** | `element_locator` | Returns the computed CSS border-inline-start-color of an element. |
| **Generic Capture Element Border Inline End Color** | `element_locator` | Returns the computed CSS border-inline-end-color of an element. |
| **Generic Capture Element Border Block Start Width** | `element_locator` | Returns the computed CSS border-block-start-width of an element. |
| **Generic Capture Element Border Block End Width** | `element_locator` | Returns the computed CSS border-block-end-width of an element. |
| **Generic Capture Element Border Block Start Color** | `element_locator` | Returns the computed CSS border-block-start-color of an element. |
| **Generic Capture Element Border Block End Color** | `element_locator` | Returns the computed CSS border-block-end-color of an element. |
| **Generic Capture Element Font Style** | `element_locator` | Returns the computed CSS font-style of an element. |
| **Generic Capture Element White Space** | `element_locator` | Returns the computed CSS white-space property of an element. |
| **Generic Capture Element Text Indent** | `element_locator` | Returns the computed CSS text-indent of an element. |
| **Generic Capture Element Word Break** | `element_locator` | Returns the computed CSS word-break property of an element. |
| **Generic Capture Element Overflow X** | `element_locator` | Returns the computed CSS overflow-x value of an element. |
| **Generic Capture Element Overflow Y** | `element_locator` | Returns the computed CSS overflow-y value of an element. |
| **Generic Capture Element Float** | `element_locator` | Returns the computed CSS float property of an element. |
| **Generic Capture Element Clear** | `element_locator` | Returns the computed CSS clear property of an element. |
| **Generic Capture Element Background Image** | `element_locator` | Returns the computed CSS background-image value of an element. |
| **Generic Capture Element Text Decoration** | `element_locator` | Returns the computed CSS text-decoration-line value of an element. |
| **Generic Capture Element Border Style** | `element_locator` | Returns the computed CSS border-style shorthand of an element. |
| **Generic Capture Element Border Color** | `element_locator` | Returns the computed CSS border-color shorthand of an element. |
| **Generic Capture Element Background Size** | `element_locator` | Returns the computed CSS background-size of an element. |
| **Generic Capture Element User Select** | `element_locator` | Returns the computed CSS user-select behavior of an element. |
| **Generic Capture Element Object Fit** | `element_locator` | Returns the computed CSS object-fit value of an element. |
| **Generic Capture Element Filter** | `element_locator` | Returns the computed CSS filter value of an element. |
| **Generic Capture Element Mix Blend Mode** | `element_locator` | Returns the computed CSS mix-blend-mode of an element. |
| **Generic Capture Element List Style Type** | `element_locator` | Returns the computed CSS list-style-type of an element. |
| **Generic Capture Element Background Repeat** | `element_locator` | Returns the computed CSS background-repeat of an element. |
| **Generic Capture Element Word Spacing** | `element_locator` | Returns the computed CSS word-spacing of an element. |
| **Generic Capture Element Background Position** | `element_locator` | Returns the computed CSS background-position of an element. |
| **Generic Capture Element Text Shadow** | `element_locator` | Returns the computed CSS text-shadow of an element. |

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
| **Generic Assert Element Has Margin Bottom** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS margin-bottom equals the expected value. |
| **Generic Assert Element Has Margin Right** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS margin-right equals the expected value. |
| **Generic Assert Element Has Min Height** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS min-height equals the expected value. |
| **Generic Assert Element Has Max Width** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS max-width equals the expected value. |
| **Generic Assert Element Has Padding Inline Start** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS padding-inline-start equals the expected value. |
| **Generic Assert Element Has Margin Inline End** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS margin-inline-end equals the expected value. |
| **Generic Assert Element Has Padding Inline End** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS padding-inline-end equals the expected value. |
| **Generic Assert Element Has Margin Inline Start** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS margin-inline-start equals the expected value. |
| **Generic Assert Element Has Border Top Width** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS border-top-width equals the expected value. |
| **Generic Assert Element Has Border Left Width** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS border-left-width equals the expected value. |
| **Generic Assert Element Has Border Bottom Width** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS border-bottom-width equals the expected value. |
| **Generic Assert Element Has Border Right Width** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS border-right-width equals the expected value. |
| **Generic Assert Element Has Border Top Color** | `element_locator, expected_color, fail_on_error=True` | Asserts an element's computed CSS border-top-color equals the expected color. |
| **Generic Assert Element Has Background Color** | `element_locator, expected_color, fail_on_error=True` | Asserts an element's computed CSS background-color equals the expected color. |
| **Generic Assert Element Has Border Bottom Color** | `element_locator, expected_color, fail_on_error=True` | Asserts an element's computed CSS border-bottom-color equals the expected color. |
| **Generic Assert Element Has Border Left Color** | `element_locator, expected_color, fail_on_error=True` | Asserts an element's computed CSS border-left-color equals the expected color. |
| **Generic Assert Element Has Border Right Color** | `element_locator, expected_color, fail_on_error=True` | Asserts an element's computed CSS border-right-color equals the expected color. |
| **Generic Assert Element Has Outline Color** | `element_locator, expected_color, fail_on_error=True` | Asserts an element's computed CSS outline-color equals the expected color. |
| **Generic Assert Element Has Outline Style** | `element_locator, expected_style, fail_on_error=True` | Asserts an element's computed CSS outline-style equals the expected style. |
| **Generic Assert Element Has Outline Width** | `element_locator, expected_width, fail_on_error=True` | Asserts an element's computed CSS outline-width equals the expected width. |
| **Generic Assert Element Has Outline Offset** | `element_locator, expected_offset, fail_on_error=True` | Asserts an element's computed CSS outline-offset equals the expected offset. |
| **Generic Assert Element Has Border Bottom Style** | `element_locator, expected_style, fail_on_error=True` | Asserts an element's computed CSS border-bottom-style equals the expected style. |
| **Generic Assert Element Has Border Top Style** | `element_locator, expected_style, fail_on_error=True` | Asserts an element's computed CSS border-top-style equals the expected style. |
| **Generic Assert Element Has Border Left Style** | `element_locator, expected_style, fail_on_error=True` | Asserts an element's computed CSS border-left-style equals the expected style. |
| **Generic Assert Element Has Border Right Style** | `element_locator, expected_style, fail_on_error=True` | Asserts an element's computed CSS border-right-style equals the expected style. |
| **Generic Assert Element Has Box Sizing** | `element_locator, expected_sizing, fail_on_error=True` | Asserts an element's computed CSS box-sizing equals the expected value. |
| **Generic Assert Element Has Padding Block Start** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS padding-block-start equals the expected value. |
| **Generic Assert Element Has Padding Block End** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS padding-block-end equals the expected value. |
| **Generic Assert Element Has Margin Block Start** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS margin-block-start equals the expected value. |
| **Generic Assert Element Has Margin Block End** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS margin-block-end equals the expected value. |
| **Generic Assert Element Has Border Inline Start Style** | `element_locator, expected_style, fail_on_error=True` | Asserts an element's computed CSS border-inline-start-style equals the expected style. |
| **Generic Assert Element Has Border Inline End Style** | `element_locator, expected_style, fail_on_error=True` | Asserts an element's computed CSS border-inline-end-style equals the expected style. |
| **Generic Assert Element Has Border Inline Start Width** | `element_locator, expected_width, fail_on_error=True` | Asserts an element's computed CSS border-inline-start-width equals the expected width. |
| **Generic Assert Element Has Border Inline End Width** | `element_locator, expected_width, fail_on_error=True` | Asserts an element's computed CSS border-inline-end-width equals the expected width. |
| **Generic Assert Element Has Border Inline Start Color** | `element_locator, expected_color, fail_on_error=True` | Asserts an element's computed CSS border-inline-start-color equals the expected color. |
| **Generic Assert Element Has Border Inline End Color** | `element_locator, expected_color, fail_on_error=True` | Asserts an element's computed CSS border-inline-end-color equals the expected color. |
| **Generic Assert Element Has Border Block Start Width** | `element_locator, expected_width, fail_on_error=True` | Asserts an element's computed CSS border-block-start-width equals the expected width. |
| **Generic Assert Element Has Border Block End Width** | `element_locator, expected_width, fail_on_error=True` | Asserts an element's computed CSS border-block-end-width equals the expected width. |
| **Generic Assert Element Has Border Block Start Color** | `element_locator, expected_color, fail_on_error=True` | Asserts an element's computed CSS border-block-start-color equals the expected color. |
| **Generic Assert Element Has Border Block End Color** | `element_locator, expected_color, fail_on_error=True` | Asserts an element's computed CSS border-block-end-color equals the expected color. |
| **Generic Assert Element Has Font Style** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS font-style equals the expected value. |
| **Generic Assert Element Has White Space** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS white-space property equals the expected value. |
| **Generic Assert Element Has Text Indent** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS text-indent equals the expected value. |
| **Generic Assert Element Has Word Break** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS word-break property equals the expected value. |
| **Generic Assert Element Has Overflow X** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS overflow-x equals the expected value. |
| **Generic Assert Element Has Overflow Y** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS overflow-y equals the expected value. |
| **Generic Assert Element Has Float** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS float property equals the expected value. |
| **Generic Assert Element Has Clear** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS clear property equals the expected value. |
| **Generic Assert Element Has Background Image** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS background-image equals the expected value. |
| **Generic Assert Element Has Text Decoration** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS text-decoration equals the expected value. |
| **Generic Assert Element Has Border Style** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS border-style shorthand equals the expected value. |
| **Generic Assert Element Has Border Color** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS border-color shorthand equals the expected value. |
| **Generic Assert Element Has Background Size** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS background-size equals the expected value. |
| **Generic Assert Element Has User Select** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS user-select value equals the expected value. |
| **Generic Assert Element Has Object Fit** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS object-fit equals the expected value. |
| **Generic Assert Element Has Filter** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS filter equals the expected value. |
| **Generic Assert Element Has Mix Blend Mode** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS mix-blend-mode equals the expected value. |
| **Generic Assert Element Has List Style Type** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS list-style-type equals the expected value. |
| **Generic Assert Element Has Background Repeat** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS background-repeat equals the expected value. |
| **Generic Assert Element Has Word Spacing** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS word-spacing equals the expected value. |
| **Generic Assert Element Has Background Position** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS background-position equals the expected value. |
| **Generic Assert Element Has Text Shadow** | `element_locator, expected_value, fail_on_error=True` | Asserts an element's computed CSS text-shadow equals the expected value. |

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
| **Generic Wait For Element Attribute Matches Regex** | `element_locator, attribute_name, pattern, timeout=None` | Waits until an element's attribute value matches a regular expression. |
| **Generic Wait For Element Text Matches Regex** | `element_locator, pattern, ignore_case=False, timeout=None` | Waits until an element's trimmed text matches a regular expression. |
| **Generic Wait For Element Value Matches Regex** | `element_locator, pattern, ignore_case=False, timeout=None` | Waits until an element's value matches a regular expression. |
| **Generic Wait For Element Value Not Equals** | `element_locator, unexpected_value, timeout=None` | Waits until an element's value differs from the unexpected value. |
| **Generic Wait For Element Text Not Empty** | `element_locator, timeout=None` | Waits until an element's trimmed visible text is non-empty. |
| **Generic Wait For Element Value Length At Least** | `element_locator, minimum_length, timeout=None` | Waits until an element's value length is at least the minimum number of characters. |
| **Generic Wait For Element Value Length At Most** | `element_locator, maximum_length, timeout=None` | Waits until an element's value length is at most the maximum number of characters. |
| **Generic Wait For Element Attribute Length At Least** | `element_locator, attribute_name, minimum_length, timeout=None` | Waits until an element's attribute value length is at least the minimum. |
| **Generic Wait For Element Attribute Length At Most** | `element_locator, attribute_name, maximum_length, timeout=None` | Waits until an element's attribute value length is at most the maximum. |
| **Generic Wait For Element Value Length Equals** | `element_locator, expected_length, timeout=None` | Waits until an element's value length equals the expected number of characters. |
| **Generic Wait For Element Attribute Length Equals** | `element_locator, attribute_name, expected_length, timeout=None` | Waits until an element's attribute value length equals the expected number of characters. |
| **Generic Wait For Element Text Length Equals** | `element_locator, expected_length, timeout=None` | Waits until an element's trimmed visible text length equals the expected value. |
| **Generic Wait For Element Attribute Length Not Equals** | `element_locator, attribute_name, unexpected_length, timeout=None` | Waits until an element's attribute value length differs from the unexpected length. |
| **Generic Wait For Element Text Length Not Equals** | `element_locator, unexpected_length, timeout=None` | Waits until an element's trimmed visible text length differs from the unexpected length. |
| **Generic Wait For Element Value Length Not Equals** | `element_locator, unexpected_length, timeout=None` | Waits until an element's value length differs from the unexpected length. |
| **Generic Wait For Element Class Count At Least** | `element_locator, minimum_count, timeout=None` | Waits until an element has at least the minimum number of CSS classes. |
| **Generic Wait For Element Class Count At Most** | `element_locator, maximum_count, timeout=None` | Waits until an element has at most the maximum number of CSS classes. |
| **Generic Wait For Element Class Name Contains** | `element_locator, class_fragment, timeout=None` | Waits until the element's full class name string contains the given fragment. |
| **Generic Wait For Element Count Not Equals** | `element_locator, unexpected_count, timeout=None` | Waits until the matching element count differs from the unexpected count. |
| **Generic Wait For Element Value Not Matches Regex** | `element_locator, pattern, ignore_case=False, timeout=None` | Waits until an element's value does not match a regular expression. |
| **Generic Wait For Element Class Name Not Contains** | `element_locator, class_fragment, timeout=None` | Waits until the element's full class name string does not contain the given fragment. |
| **Generic Wait For Element Class Name Matches Regex** | `element_locator, pattern, ignore_case=False, timeout=None` | Waits until the element's full class name string matches a regular expression. |
| **Generic Wait For Element Value Not Contains** | `element_locator, unexpected_substring, ignore_case=False, timeout=None` | Waits until an element's value does not contain the unexpected substring. |
| **Generic Wait For Element Class Count Equals** | `element_locator, expected_count, timeout=None` | Waits until an element has exactly the expected number of CSS classes. |
| **Generic Wait For Element Text Length Not Empty** | `element_locator, timeout=None` | Waits until an element's stripped visible text is non-empty. |
| **Generic Wait For Element Text Equals** | `element_locator, expected_text, ignore_case=False, timeout=None` | Waits until an element's normalized visible text equals the expected text. |
| **Generic Wait For Element Class Count Not Equals** | `element_locator, unexpected_count, timeout=None` | Waits until an element's CSS class count differs from the unexpected count. |
| **Generic Wait For Element Class Name Not Matches Regex** | `element_locator, pattern, ignore_case=False, timeout=None` | Waits until the element's full class name string does not match a regular expression. |
| **Generic Wait For Element Value Contains Ignore Case** | `element_locator, expected_substring, timeout=None` | Waits until an element's value contains the expected substring ignoring case. |
| **Generic Wait For Element Class Name Starts With** | `element_locator, class_prefix, timeout=None` | Waits until the element's full class name string starts with the expected prefix. |
| **Generic Wait For Element Text Not Equals** | `element_locator, unexpected_text, ignore_case=False, timeout=None` | Waits until an element's normalized visible text differs from the unexpected text. |
| **Generic Wait For Element Class Name Ends With** | `element_locator, class_suffix, timeout=None` | Waits until the element's full class name string ends with the expected suffix. |
| **Generic Wait For Element Value Starts With** | `element_locator, expected_prefix, ignore_case=False, timeout=None` | Waits until an element's value starts with the expected prefix. |
| **Generic Wait For Element Class Name Not Ends With** | `element_locator, class_suffix, timeout=None` | Waits until the element's full class name string does not end with the suffix. |
| **Generic Wait For Element Value Ends With** | `element_locator, expected_suffix, ignore_case=False, timeout=None` | Waits until an element's value ends with the expected suffix. |
| **Generic Wait For Element Value Not Starts With** | `element_locator, unexpected_prefix, ignore_case=False, timeout=None` | Waits until an element's value does not start with the unexpected prefix. |
| **Generic Wait For Element Class Name Not Starts With** | `element_locator, class_prefix, timeout=None` | Waits until the element's full class name string does not start with the prefix. |
| **Generic Wait For Element Attribute Exists** | `element_locator, attribute_name, timeout=None` | Waits until an element exists and has the specified HTML attribute. |
| **Generic Wait For Element Attribute Empty** | `element_locator, attribute_name, timeout=None` | Waits until an element's HTML attribute exists and is empty or whitespace-only. |
| **Generic Wait For Element Attribute Not Empty** | `element_locator, attribute_name, timeout=None` | Waits until an element's HTML attribute exists and is non-empty. |
| **Generic Wait For Element Style Not Contains** | `element_locator, property_name, unexpected_value, ignore_case=False, timeout=None` | Waits until a computed CSS property no longer contains the unexpected substring. |
| **Generic Wait For Element Value Not Ends With** | `element_locator, unexpected_suffix, ignore_case=False, timeout=None` | Waits until an element's value does not end with the unexpected suffix. |
| **Generic Wait For Element Style Equals** | `element_locator, property_name, expected_value, ignore_case=False, timeout=None` | Waits until a computed CSS property equals the expected value. |
| **Generic Wait For Element Attribute One Of** | `element_locator, attribute_name, expected_values, ignore_case=False, timeout=None` | Waits until an element's HTML attribute equals one of the expected values. |
| **Generic Wait For Element Class Name One Of** | `element_locator, expected_classes, ignore_case=False, timeout=None` | Waits until an element's full class name string equals one of the expected values. |
| **Generic Wait For Element Value One Of** | `element_locator, expected_values, ignore_case=False, timeout=None` | Waits until an element's value equals one of the expected values. |
| **Generic Wait For Element Attribute Not One Of** | `element_locator, attribute_name, unexpected_values, ignore_case=False, timeout=None` | Waits until an element's HTML attribute exists and is not one of the unexpected values. |
| **Generic Wait For Element Value Not One Of** | `element_locator, unexpected_values, ignore_case=False, timeout=None` | Waits until an element's value is not one of the unexpected values. |
| **Generic Wait For Element Class Name Not One Of** | `element_locator, unexpected_classes, ignore_case=False, timeout=None` | Waits until an element's full class name string is not one of the unexpected values. |
| **Generic Wait For Element Text Not One Of** | `element_locator, unexpected_values, ignore_case=False, timeout=None` | Waits until an element's trimmed text is not one of the unexpected values. |
| **Generic Wait For Element Attribute Not Matches Regex** | `element_locator, attribute_name, pattern, timeout=None` | Waits until an element's attribute value does not match a regular expression. |
| **Generic Wait For Element Aria Label Matches Regex** | `element_locator, pattern, ignore_case=False, timeout=None` | Waits until an element's aria-label attribute matches a regular expression. |
| **Generic Wait For Element Aria Label Not Matches Regex** | `element_locator, pattern, ignore_case=False, timeout=None` | Waits until an element's aria-label exists and does not match a regular expression. |
| **Generic Wait For Element Class Name Count Equals** | `element_locator, expected_count, timeout=None` | Waits until the number of CSS class tokens on an element equals the expected count. |
| **Generic Wait For Element Attribute Length Not Empty** | `element_locator, attribute_name, timeout=None` | Waits until an element's attribute exists and has a non-empty trimmed value. |
| **Generic Wait For Element Aria Selected Equals** | `element_locator, expected='true', timeout=None` | Waits until an element's aria-selected attribute equals the expected value. |
| **Generic Wait For Element Aria Checked Equals** | `element_locator, expected='true', timeout=None` | Waits until an element's aria-checked attribute equals the expected value. |
| **Generic Wait For Element Aria Hidden Equals** | `element_locator, expected='true', timeout=None` | Waits until an element's aria-hidden attribute equals the expected value. |
| **Generic Wait For Element Aria Disabled Equals** | `element_locator, expected='true', timeout=None` | Waits until an element's aria-disabled attribute equals the expected value. |
| **Generic Wait For Element Aria Pressed Equals** | `element_locator, expected='true', timeout=None` | Waits until an element's aria-pressed attribute equals the expected value. |
| **Generic Wait For Element Aria Current Equals** | `element_locator, expected='page', timeout=None` | Waits until an element's aria-current attribute equals the expected value. |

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
| **Generic Assert Local Storage Item Length At Least** | `key, minimum_length, fail_on_error=True` | Asserts a localStorage value exists and has at least the minimum character length. |
| **Generic Assert Session Storage Item Length At Least** | `key, minimum_length, fail_on_error=True` | Asserts a sessionStorage value exists and has at least the minimum character length. |
| **Generic Assert Local Storage Item Length At Most** | `key, maximum_length, fail_on_error=True` | Asserts a localStorage value exists and has at most the maximum character length. |
| **Generic Assert Session Storage Item Length At Most** | `key, maximum_length, fail_on_error=True` | Asserts a sessionStorage value exists and has at most the maximum character length. |
| **Generic Assert Local Storage Item Length Equals** | `key, expected_length, fail_on_error=True` | Asserts a localStorage value exists and has exactly the expected character length. |
| **Generic Assert Session Storage Item Length Equals** | `key, expected_length, fail_on_error=True` | Asserts a sessionStorage value exists and has exactly the expected character length. |
| **Generic Assert Local Storage Item Is Valid JSON** | `key, fail_on_error=True` | Asserts a localStorage item exists and contains valid JSON text. |
| **Generic Assert Session Storage Item Is Valid JSON** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and contains valid JSON text. |
| **Generic Assert Local Storage Item Is Array** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a JSON array. |
| **Generic Assert Session Storage Item Is Array** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a JSON array. |
| **Generic Set Local Storage Item And Verify** | `key, value` | Sets a localStorage item and verifies the stored value matches. |
| **Generic Set Session Storage Item And Verify** | `key, value` | Sets a sessionStorage item and verifies the stored value matches. |
| **Generic Assert Local Storage Item Is Object** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a JSON object (not an array). |
| **Generic Assert Session Storage Item Is Object** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a JSON object (not an array). |
| **Generic Assert Local Storage Item Is Boolean** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a JSON boolean. |
| **Generic Assert Session Storage Item Is Boolean** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a JSON boolean. |
| **Generic Assert Local Storage Item Is Number** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a JSON number. |
| **Generic Assert Session Storage Item Is Number** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a JSON number. |
| **Generic Assert Local Storage Item Is String** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a JSON string. |
| **Generic Assert Session Storage Item Is String** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a JSON string. |
| **Generic Assert Local Storage Item Is Null** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as JSON null. |
| **Generic Assert Session Storage Item Is Null** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as JSON null. |
| **Generic Assert Local Storage Item Is Empty String** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as an empty JSON string. |
| **Generic Assert Session Storage Item Is Empty String** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as an empty JSON string. |
| **Generic Assert Local Storage Item Is Non Empty String** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a non-empty JSON string. |
| **Generic Assert Session Storage Item Is Non Empty String** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a non-empty JSON string. |
| **Generic Assert Local Storage Item Is Positive Number** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a positive JSON number. |
| **Generic Assert Session Storage Item Is Positive Number** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a positive JSON number. |
| **Generic Assert Local Storage Item Is Negative Number** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a negative JSON number. |
| **Generic Assert Session Storage Item Is Negative Number** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a negative JSON number. |
| **Generic Assert Local Storage Item Is Zero Number** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as the JSON number zero. |
| **Generic Assert Session Storage Item Is Zero Number** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as the JSON number zero. |
| **Generic Assert Local Storage Item Is Integer** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a JSON integer. |
| **Generic Assert Session Storage Item Is Integer** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a JSON integer. |
| **Generic Assert Local Storage Item Is Float** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a finite non-integer JSON number. |
| **Generic Assert Session Storage Item Is Float** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a finite non-integer JSON number. |
| **Generic Assert Local Storage Item Is Negative Integer** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a negative JSON integer. |
| **Generic Assert Session Storage Item Is Negative Integer** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a negative JSON integer. |
| **Generic Assert Local Storage Item Is Positive Integer** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a positive JSON integer. |
| **Generic Assert Session Storage Item Is Positive Integer** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a positive JSON integer. |
| **Generic Assert Local Storage Item Is Non Negative Integer** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a non-negative JSON integer. |
| **Generic Assert Session Storage Item Is Non Negative Integer** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a non-negative JSON integer. |
| **Generic Assert Local Storage Item Is Non Positive Integer** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a non-positive JSON integer. |
| **Generic Assert Session Storage Item Is Non Positive Integer** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a non-positive JSON integer. |
| **Generic Assert Local Storage Item Is Negative Float** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a negative finite non-integer JSON number. |
| **Generic Assert Session Storage Item Is Negative Float** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a negative finite non-integer JSON number. |
| **Generic Assert Local Storage Item Is Non Negative Float** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a non-negative finite non-integer JSON number. |
| **Generic Assert Session Storage Item Is Non Negative Float** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a non-negative finite non-integer JSON number. |
| **Generic Assert Local Storage Item Is Positive Float** | `key, fail_on_error=True` | Asserts a localStorage item exists and parses as a positive finite non-integer JSON number. |
| **Generic Assert Session Storage Item Is Positive Float** | `key, fail_on_error=True` | Asserts a sessionStorage item exists and parses as a positive finite non-integer JSON number. |
| **Generic Capture Local Storage Item Type** | `key` | Returns the parsed value type of a localStorage item. |
| **Generic Capture Session Storage Item Type** | `key` | Returns the parsed value type of a sessionStorage item. |
| **Generic Assert Local Storage Item Type Equals** | `key, expected_type, ignore_case=False, fail_on_error=True` | Asserts a localStorage item's parsed type equals the expected type. |
| **Generic Assert Session Storage Item Type Equals** | `key, expected_type, ignore_case=False, fail_on_error=True` | Asserts a sessionStorage item's parsed type equals the expected type. |
| **Generic Capture Local Storage Item Key At Index** | `index` | Returns the localStorage key at a zero-based index, or an empty string when out of range. |
| **Generic Capture Session Storage Item Key At Index** | `index` | Returns the sessionStorage key at a zero-based index, or an empty string when out of range. |
| **Generic Capture Local Storage Item Value At Index** | `index` | Returns the localStorage value at a zero-based key index, or an empty string. |
| **Generic Capture Session Storage Item Value At Index** | `index` | Returns the sessionStorage value at a zero-based key index, or an empty string. |
| **Generic Assert Local Storage Item Starts With** | `key, expected_prefix, ignore_case=False, fail_on_error=True` | Asserts a localStorage item exists and starts with the expected prefix. |
| **Generic Assert Session Storage Item Starts With** | `key, expected_prefix, ignore_case=False, fail_on_error=True` | Asserts a sessionStorage item exists and starts with the expected prefix. |
| **Generic Assert Local Storage Item Ends With** | `key, expected_suffix, ignore_case=False, fail_on_error=True` | Asserts a localStorage item exists and ends with the expected suffix. |
| **Generic Assert Session Storage Item Ends With** | `key, expected_suffix, ignore_case=False, fail_on_error=True` | Asserts a sessionStorage item exists and ends with the expected suffix. |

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
| **Generic Capture Invalid Form Field Names** | `form_locator=None` | Returns names or ids of invalid form fields in DOM order. |
| **Generic Assert Form Field Validation Message Contains** | `form_locator, field_name, expected_text, ignore_case=False, fail_on_error=True` | Asserts a form field's browser validation message contains expected text. |
| **Generic Assert Form Field Validation Message Not Empty** | `form_locator, field_name, fail_on_error=True` | Asserts a form field reports a non-empty browser validation message. |
| **Generic Capture Form Field Validity State** | `form_locator, field_name` | Returns the HTML5 Constraint Validation validity state of a form field. |
| **Generic Capture Form Field Error Count** | `form_locator=None` | Returns the number of form fields currently failing HTML5 validation. |
| **Generic Assert Form Field Is Invalid** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and fails browser constraint validation. |
| **Generic Capture Form Field Min Value** | `form_locator, field_name` | Returns the min attribute of a form field as a string, or None when absent. |
| **Generic Capture Form Field Max Value** | `form_locator, field_name` | Returns the max attribute of a form field as a string, or None when absent. |
| **Generic Assert Form Field Has Min Value** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and defines a non-empty min attribute. |
| **Generic Assert Form Field Has Max Value** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and defines a non-empty max attribute. |
| **Generic Capture Form Field Multiple** | `form_locator, field_name` | Returns whether a form field allows multiple values (multiple attribute). |
| **Generic Assert Form Field Multiple** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and allows multiple values. |
| **Generic Capture Form Field Tab Index** | `form_locator, field_name` | Returns the tabindex of a form field as an integer, or None when the field is missing. |
| **Generic Assert Form Field Tab Index Equals** | `form_locator, field_name, expected_tab_index, fail_on_error=True` | Asserts a form field exists and its tabindex equals the expected integer. |
| **Generic Assert Form Field Autocomplete Equals** | `form_locator, field_name, expected_value, fail_on_error=True` | Asserts a form field exists and its autocomplete attribute equals the expected value. |
| **Generic Assert Form Field Size Equals** | `form_locator, field_name, expected_size, fail_on_error=True` | Asserts a form field exists and its size attribute equals the expected integer. |
| **Generic Assert Form Field Min Length Equals** | `form_locator, field_name, expected_length, fail_on_error=True` | Asserts a form field exists and its minlength attribute equals the expected integer. |
| **Generic Assert Form Field Max Length Equals** | `form_locator, field_name, expected_length, fail_on_error=True` | Asserts a form field exists and its maxlength attribute equals the expected integer. |
| **Generic Assert Form Field Step Equals** | `form_locator, field_name, expected_step, fail_on_error=True` | Asserts a form field exists and its step attribute equals the expected value. |
| **Generic Assert Form Field Min Value Equals** | `form_locator, field_name, expected_value, fail_on_error=True` | Asserts a form field exists and its min attribute equals the expected value. |
| **Generic Assert Form Field Max Value Equals** | `form_locator, field_name, expected_value, fail_on_error=True` | Asserts a form field exists and its max attribute equals the expected value. |
| **Generic Assert Form Field Min Value Not Equals** | `form_locator, field_name, unexpected_value, fail_on_error=True` | Asserts a form field exists and its min attribute differs from the unexpected value. |
| **Generic Assert Form Field Max Value Not Equals** | `form_locator, field_name, unexpected_value, fail_on_error=True` | Asserts a form field exists and its max attribute differs from the unexpected value. |
| **Generic Assert Form Field Size Not Equals** | `form_locator, field_name, unexpected_size, fail_on_error=True` | Asserts a form field size attribute differs from the unexpected size. |
| **Generic Assert Form Field Min Length Not Equals** | `form_locator, field_name, unexpected_length, fail_on_error=True` | Asserts a form field minlength attribute differs from the unexpected length. |
| **Generic Assert Form Field Pattern Not Empty** | `form_locator, field_name, fail_on_error=True` | Asserts a form field exists and its pattern attribute is non-empty. |
| **Generic Assert Form Field Placeholder Not Equals** | `form_locator, field_name, unexpected_placeholder, fail_on_error=True` | Asserts a form field placeholder attribute differs from the unexpected text. |
| **Generic Assert Form Field Size At Least** | `form_locator, field_name, minimum_size, fail_on_error=True` | Asserts a form field size attribute is at least the minimum. |
| **Generic Assert Form Field Size At Most** | `form_locator, field_name, maximum_size, fail_on_error=True` | Asserts a form field size attribute is at most the maximum. |
| **Generic Assert Form Field Min Length At Least** | `form_locator, field_name, minimum_length, fail_on_error=True` | Asserts a form field minlength attribute is at least the minimum. |
| **Generic Assert Form Field Max Length Not Equals** | `form_locator, field_name, unexpected_length, fail_on_error=True` | Asserts a form field maxlength attribute differs from the unexpected length. |
| **Generic Assert Form Field Max Length At Least** | `form_locator, field_name, minimum_length, fail_on_error=True` | Asserts a form field maxlength attribute is at least the minimum. |
| **Generic Assert Form Field Min Length At Most** | `form_locator, field_name, maximum_length, fail_on_error=True` | Asserts a form field minlength attribute is at most the maximum. |
| **Generic Assert Form Field Max Length At Most** | `form_locator, field_name, maximum_length, fail_on_error=True` | Asserts a form field maxlength attribute is at most the maximum. |
| **Generic Assert Form Field Step Not Equals** | `form_locator, field_name, unexpected_step, fail_on_error=True` | Asserts a form field step attribute differs from the unexpected value. |
| **Generic Assert Form Field Placeholder Empty** | `form_locator, field_name, fail_on_error=True` | Asserts a form field placeholder attribute is empty or absent. |
| **Generic Assert Form Field Input Mode Equals** | `form_locator, field_name, expected_input_mode, fail_on_error=True` | Asserts a form field inputmode attribute equals the expected mode. |
| **Generic Assert Form Field Placeholder Not Empty** | `form_locator, field_name, fail_on_error=True` | Asserts a form field placeholder attribute is non-empty. |
| **Generic Assert Form Field Input Mode Not Equals** | `form_locator, field_name, unexpected_input_mode, fail_on_error=True` | Asserts a form field inputmode attribute differs from the unexpected mode. |
| **Generic Assert Form Field Placeholder Equals** | `form_locator, field_name, expected_placeholder, ignore_case=False, fail_on_error=True` | Asserts a form field placeholder attribute equals the expected text. |
| **Generic Assert Form Field Input Mode Empty** | `form_locator, field_name, fail_on_error=True` | Asserts a form field inputmode attribute is empty or absent. |
| **Generic Assert Form Field Pattern Equals** | `form_locator, field_name, expected_pattern, fail_on_error=True` | Asserts a form field pattern attribute equals the expected regular expression text. |
| **Generic Assert Form Field Autocomplete Not Equals** | `form_locator, field_name, unexpected_autocomplete, fail_on_error=True` | Asserts a form field autocomplete attribute differs from the unexpected value. |
| **Generic Assert Form Field Pattern Empty** | `form_locator, field_name, fail_on_error=True` | Asserts a form field pattern attribute is empty or absent. |
| **Generic Assert Form Field Input Mode Not Empty** | `form_locator, field_name, fail_on_error=True` | Asserts a form field inputmode attribute is non-empty. |
| **Generic Assert Form Field Autocomplete Not Empty** | `form_locator, field_name, fail_on_error=True` | Asserts a form field autocomplete attribute is non-empty. |
| **Generic Assert Form Field Pattern Not Matches Regex** | `form_locator, field_name, pattern, fail_on_error=True` | Asserts a form field pattern attribute does not match a regular expression. |
| **Generic Assert Form Field Autocomplete Not Matches Regex** | `form_locator, field_name, pattern, fail_on_error=True` | Asserts a form field autocomplete attribute does not match a regular expression. |
| **Generic Assert Form Field Placeholder Not Matches Regex** | `form_locator, field_name, pattern, fail_on_error=True` | Asserts a form field placeholder attribute does not match a regular expression. |
| **Generic Assert Form Field Placeholder Matches Regex** | `form_locator, field_name, pattern, fail_on_error=True` | Asserts a form field placeholder attribute matches a regular expression. |
| **Generic Assert Form Field Autocomplete Matches Regex** | `form_locator, field_name, pattern, fail_on_error=True` | Asserts a form field autocomplete attribute matches a regular expression. |
| **Generic Assert Form Field Pattern Matches Regex** | `form_locator, field_name, pattern, fail_on_error=True` | Asserts a form field pattern attribute matches a regular expression. |
| **Generic Assert Form Field Type Equals** | `form_locator, field_name, expected_type, ignore_case=False, fail_on_error=True` | Asserts a form field's HTML type equals the expected type. |
| **Generic Assert Form Field Value Matches Regex** | `form_locator, field_name, pattern, ignore_case=False, fail_on_error=True` | Asserts a form field value matches a regular expression. |
| **Generic Assert Form Field Value Not Matches Regex** | `form_locator, field_name, pattern, ignore_case=False, fail_on_error=True` | Asserts a form field value does not match a regular expression. |
| **Generic Assert Form Field Value Length At Least** | `form_locator, field_name, minimum_length, fail_on_error=True` | Asserts a form field's trimmed value length is at least the minimum. |
| **Generic Assert Form Field Value Length At Most** | `form_locator, field_name, maximum_length, fail_on_error=True` | Asserts a form field's trimmed value length is at most the maximum. |
| **Generic Capture Form Field Value Trimmed** | `form_locator, field_name` | Returns a form field's trimmed value, or an empty string when missing. |
| **Generic Assert Form Field Value Trimmed Equals** | `form_locator, field_name, expected_value, ignore_case=False, fail_on_error=True` | Asserts a form field's trimmed value equals the expected value. |
| **Generic Assert Form Field Value Starts With** | `form_locator, field_name, expected_prefix, ignore_case=False, fail_on_error=True` | Asserts a form field's trimmed value starts with the expected prefix. |
| **Generic Assert Form Field Value Ends With** | `form_locator, field_name, expected_suffix, ignore_case=False, fail_on_error=True` | Asserts a form field's trimmed value ends with the expected suffix. |
| **Generic Assert Form Field Value Contains** | `form_locator, field_name, expected_substring, ignore_case=False, fail_on_error=True` | Asserts a form field's trimmed value contains the expected substring. |
| **Generic Assert Form Field Value Not Contains** | `form_locator, field_name, unexpected_substring, ignore_case=False, fail_on_error=True` | Asserts a form field's trimmed value does not contain the unexpected substring. |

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
| **Generic Assert Dropdown Selected Option Text Contains** | `select_locator, expected_text, ignore_case=False, fail_on_error=True` | Asserts the selected dropdown option's visible text contains expected text. |
| **Generic Assert Dropdown Selected Option Value Contains** | `select_locator, expected_value, ignore_case=False, fail_on_error=True` | Asserts the selected dropdown option's value contains expected text. |
| **Generic Assert Dropdown Selected Option Text Not Contains** | `select_locator, unexpected_text, ignore_case=False, fail_on_error=True` | Asserts the selected dropdown option's visible text does not contain unexpected text. |
| **Generic Assert Dropdown Selected Option Value Not Contains** | `select_locator, unexpected_value, ignore_case=False, fail_on_error=True` | Asserts the selected dropdown option's value does not contain unexpected text. |
| **Generic Capture Dropdown Option By Text** | `select_locator, option_text, exact=False, ignore_case=True` | Returns the first dropdown option matching the given text. |
| **Generic Assert Dropdown First Option Disabled** | `select_locator, fail_on_error=True` | Asserts the first option of a dropdown is disabled. |
| **Generic Capture Dropdown Option By Value** | `select_locator, option_value, exact=True, ignore_case=False` | Returns the first dropdown option matching the given value. |
| **Generic Assert Dropdown Last Option Disabled** | `select_locator, fail_on_error=True` | Asserts the last option of a dropdown is disabled. |
| **Generic Assert Dropdown Option Count At Most** | `select_locator, maximum_count, fail_on_error=True` | Asserts a dropdown has at most the maximum number of options. |
| **Generic Assert Dropdown Enabled Option Count At Least** | `select_locator, minimum_count, fail_on_error=True` | Asserts a dropdown has at least the minimum number of enabled options. |
| **Generic Assert Dropdown Disabled Option Count At Least** | `select_locator, minimum_count, fail_on_error=True` | Asserts a dropdown has at least the minimum number of disabled options. |
| **Generic Assert Dropdown Disabled Option Count At Most** | `select_locator, maximum_count, fail_on_error=True` | Asserts a dropdown has at most the maximum number of disabled options. |
| **Generic Assert Dropdown Has Disabled Options** | `select_locator, fail_on_error=True` | Asserts a dropdown contains at least one disabled option. |
| **Generic Assert Dropdown Has No Disabled Options** | `select_locator, fail_on_error=True` | Asserts a dropdown contains no disabled options. |
| **Generic Assert Dropdown Selected Option Disabled** | `select_locator, fail_on_error=True` | Asserts the currently selected option of a dropdown is disabled. |
| **Generic Assert Dropdown Selected Option Index At Least** | `select_locator, minimum_index, fail_on_error=True` | Asserts the selected dropdown option index is at least the minimum index. |
| **Generic Assert Dropdown Selected Option Index At Most** | `select_locator, maximum_index, fail_on_error=True` | Asserts the selected dropdown option index is at most the maximum index. |
| **Generic Assert Dropdown Enabled Option Count At Most** | `select_locator, maximum_count, fail_on_error=True` | Asserts a dropdown has at most the maximum number of enabled options. |
| **Generic Assert Dropdown Selected Option Text Matches Regex** | `select_locator, pattern, ignore_case=False, fail_on_error=True` | Asserts the selected dropdown option text matches a regular expression. |
| **Generic Assert Dropdown Selected Option Value Matches Regex** | `select_locator, pattern, ignore_case=False, fail_on_error=True` | Asserts the selected dropdown option value matches a regular expression. |
| **Generic Assert Dropdown Selected Option Text Not Matches Regex** | `select_locator, pattern, ignore_case=False, fail_on_error=True` | Asserts the selected dropdown option text does not match a regular expression. |
| **Generic Assert Dropdown Selected Option Value Not Matches Regex** | `select_locator, pattern, ignore_case=False, fail_on_error=True` | Asserts the selected dropdown option value does not match a regular expression. |
| **Generic Assert Dropdown First Option Text Not Empty** | `select_locator, fail_on_error=True` | Asserts the first option of a dropdown has non-empty visible text. |
| **Generic Assert Dropdown Last Option Value Not Empty** | `select_locator, fail_on_error=True` | Asserts the last option of a dropdown has a non-empty value. |
| **Generic Assert Dropdown First Option Value Not Empty** | `select_locator, fail_on_error=True` | Asserts the first option of a dropdown has a non-empty value. |
| **Generic Assert Dropdown Last Option Text Not Empty** | `select_locator, fail_on_error=True` | Asserts the last option of a dropdown has non-empty visible text. |
| **Generic Assert Dropdown Selected Option Index Not Equals** | `select_locator, unexpected_index, fail_on_error=True` | Asserts the selected dropdown option index differs from the unexpected index. |
| **Generic Assert Dropdown Option Count Not Equals** | `select_locator, unexpected_count, fail_on_error=True` | Asserts a dropdown does not have the unexpected number of options. |
| **Generic Assert Dropdown Selected Option Count At Least** | `select_locator, minimum_count, fail_on_error=True` | Asserts a dropdown has at least the minimum number of selected options. |
| **Generic Assert Dropdown Selected Option Count At Most** | `select_locator, maximum_count, fail_on_error=True` | Asserts a dropdown has at most the maximum number of selected options. |
| **Generic Assert Dropdown Disabled Option Count Not Equals** | `select_locator, unexpected_count, fail_on_error=True` | Asserts a dropdown does not have the unexpected number of disabled options. |
| **Generic Assert Dropdown Enabled Option Count Not Equals** | `select_locator, unexpected_count, fail_on_error=True` | Asserts a dropdown does not have the unexpected number of enabled options. |
| **Generic Assert Dropdown Option Label Count At Least** | `select_locator, minimum_count, fail_on_error=True` | Asserts a dropdown has at least the minimum number of option labels. |
| **Generic Assert Dropdown Option Label Count At Most** | `select_locator, maximum_count, fail_on_error=True` | Asserts a dropdown has at most the maximum number of option labels. |
| **Generic Assert Dropdown First Option Label Equals** | `select_locator, expected_label, ignore_case=False, fail_on_error=True` | Asserts the first option label of a dropdown equals the expected label. |
| **Generic Assert Dropdown Last Option Label Equals** | `select_locator, expected_label, ignore_case=False, fail_on_error=True` | Asserts the last option label of a dropdown equals the expected label. |
| **Generic Assert Dropdown First Option Label Not Equals** | `select_locator, unexpected_label, ignore_case=False, fail_on_error=True` | Asserts the first option label of a dropdown differs from the unexpected label. |
| **Generic Assert Dropdown Last Option Label Not Equals** | `select_locator, unexpected_label, ignore_case=False, fail_on_error=True` | Asserts the last option label of a dropdown differs from the unexpected label. |
| **Generic Assert Dropdown Selected Option Text Not Empty** | `select_locator, fail_on_error=True` | Asserts the selected dropdown option has a non-empty visible text. |
| **Generic Assert Dropdown Selected Option Value Not Empty** | `select_locator, fail_on_error=True` | Asserts the selected dropdown option has a non-empty value attribute. |
| **Generic Assert Dropdown Option Count Equals** | `select_locator, expected_count, fail_on_error=True` | Asserts a dropdown contains exactly the expected number of options. |
| **Generic Assert Dropdown Selected Option Index Equals** | `select_locator, expected_index, fail_on_error=True` | Asserts the selected dropdown option index equals the expected index. |
| **Generic Assert Dropdown Option Label Count Equals** | `select_locator, expected_count, fail_on_error=True` | Asserts a dropdown has exactly the expected number of option labels. |
| **Generic Assert Dropdown Option Value Count Equals** | `select_locator, expected_count, fail_on_error=True` | Asserts a dropdown has exactly the expected number of option values. |
| **Generic Assert Dropdown Option Value Count Not Equals** | `select_locator, unexpected_count, fail_on_error=True` | Asserts a dropdown option value count differs from the unexpected count. |
| **Generic Assert Dropdown Selected Option Count Not Equals** | `select_locator, unexpected_count, fail_on_error=True` | Asserts the selected option count differs from the unexpected count. |
| **Generic Assert Dropdown First Option Label Empty** | `select_locator, fail_on_error=True` | Asserts the first option label of a dropdown is empty. |
| **Generic Assert Dropdown Last Option Label Empty** | `select_locator, fail_on_error=True` | Asserts the last option label of a dropdown is empty. |
| **Generic Assert Dropdown First Option Value Empty** | `select_locator, fail_on_error=True` | Asserts the first option value of a dropdown is empty. |
| **Generic Assert Dropdown Last Option Value Empty** | `select_locator, fail_on_error=True` | Asserts the last option value of a dropdown is empty. |
| **Generic Assert Dropdown Option Value At Index Equals** | `select_locator, index, expected_value, ignore_case=False, fail_on_error=True` | Asserts the value of the dropdown option at a zero-based index equals the expected value. |
| **Generic Assert Dropdown Option Text At Index Equals** | `select_locator, index, expected_text, ignore_case=False, fail_on_error=True` | Asserts the visible text of the dropdown option at a zero-based index equals the expected text. |
| **Generic Assert Dropdown Option Value At Index Not Equals** | `select_locator, index, unexpected_value, ignore_case=False, fail_on_error=True` | Asserts the value of the dropdown option at a zero-based index differs from the unexpected value. |
| **Generic Assert Dropdown Option Text At Index Not Equals** | `select_locator, index, unexpected_text, ignore_case=False, fail_on_error=True` | Asserts the visible text of the dropdown option at a zero-based index differs from the unexpected text. |
| **Generic Capture Dropdown Option Value At Index** | `select_locator, index` | Returns the value of the dropdown option at a zero-based index, or an empty string. |
| **Generic Capture Dropdown Option Text At Index** | `select_locator, index` | Returns the visible text of the dropdown option at a zero-based index, or an empty string. |
| **Generic Assert Dropdown Option Value At Index Contains** | `select_locator, index, expected_substring, ignore_case=False, fail_on_error=True` | Asserts the value of the dropdown option at a zero-based index contains a substring. |
| **Generic Assert Dropdown Option Text At Index Contains** | `select_locator, index, expected_substring, ignore_case=False, fail_on_error=True` | Asserts the visible text of the dropdown option at a zero-based index contains a substring. |
| **Generic Assert Dropdown Option Value At Index Starts With** | `select_locator, index, expected_prefix, ignore_case=False, fail_on_error=True` | Asserts the value of the dropdown option at a zero-based index starts with a prefix. |
| **Generic Assert Dropdown Option Text At Index Starts With** | `select_locator, index, expected_prefix, ignore_case=False, fail_on_error=True` | Asserts the visible text of the dropdown option at a zero-based index starts with a prefix. |
| **Generic Assert Dropdown Option Value At Index Ends With** | `select_locator, index, expected_suffix, ignore_case=False, fail_on_error=True` | Asserts the value of the dropdown option at a zero-based index ends with a suffix. |
| **Generic Assert Dropdown Option Text At Index Ends With** | `select_locator, index, expected_suffix, ignore_case=False, fail_on_error=True` | Asserts the visible text of the dropdown option at a zero-based index ends with a suffix. |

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
| **Generic Assert Accordion Expanded** | `title_text, container_locator=None, exact=False, fail_on_error=True` | Asserts an accordion item with the given title is expanded. |
| **Generic Assert Accordion Collapsed** | `title_text, container_locator=None, exact=False, fail_on_error=True` | Asserts an accordion item with the given title is collapsed. |
| **Generic Assert Modal Visible** | `fail_on_error=True` | Asserts a modal/dialog is currently visible. |
| **Generic Assert Accordion Item Exists** | `title_text, container_locator=None, exact=False, fail_on_error=True` | Asserts an accordion item with the given title exists. |
| **Generic Capture Modal By Title** | `title_text, exact=False` | Returns metadata for the first visible modal whose title matches the given text. |
| **Generic Assert Modal Not Visible** | `fail_on_error=True` | Asserts no modal/dialog is currently visible. |
| **Generic Assert Toast Visible** | `toast_text=None, fail_on_error=True` | Asserts at least one toast/snackbar is visible, optionally containing the given text. |
| **Generic Assert Toast Not Visible** | `fail_on_error=True` | Asserts no toast/snackbar is currently visible. |
| **Generic Assert Toast Count At Least** | `minimum_count, fail_on_error=True` | Asserts at least the minimum number of toast/snackbar messages are visible. |
| **Generic Assert Toast Count At Most** | `maximum_count, fail_on_error=True` | Asserts at most the maximum number of toast/snackbar messages are visible. |
| **Generic Assert Alert Banner Visible** | `alert_text=None, fail_on_error=True` | Asserts at least one alert banner is visible, optionally containing the given text. |
| **Generic Assert Alert Banner Not Visible** | `fail_on_error=True` | Asserts no alert banner is currently visible. |
| **Generic Capture Alert Banner By Text** | `text, exact=False, ignore_case=True` | Returns the first visible alert banner text matching the given text, or an empty string. |
| **Generic Assert Modal Title Not Empty** | `fail_on_error=True` | Asserts a visible modal is present and has a non-empty title. |
| **Generic Capture Toast By Text** | `toast_text, exact=False, ignore_case=True` | Returns the first visible toast message matching the given text, or an empty string. |
| **Generic Assert Modal Has Button** | `button_text, exact=False, fail_on_error=True` | Asserts a modal/dialog button with the given text exists. |
| **Generic Assert Modal Button Disabled** | `button_text, exact=False, fail_on_error=True` | Asserts a modal button matching the given text exists and is disabled. |
| **Generic Assert Modal Button Enabled** | `button_text, exact=False, fail_on_error=True` | Asserts a modal button matching the given text exists and is enabled. |
| **Generic Assert Toast Count Equals** | `expected_count, fail_on_error=True` | Asserts the number of visible toast/snackbar messages equals the expected count. |
| **Generic Assert Alert Banner Count Equals** | `expected_count, fail_on_error=True` | Asserts the number of visible alert banners equals the expected count. |
| **Generic Assert Toast Message Contains** | `expected_text, ignore_case=False, fail_on_error=True` | Asserts at least one visible toast/snackbar message contains the expected text. |
| **Generic Assert Alert Banner Text Not Contains** | `unexpected_text, ignore_case=False, fail_on_error=True` | Asserts no visible alert banner text contains the unexpected text. |
| **Generic Assert Modal Title Contains** | `expected_text, ignore_case=False, fail_on_error=True` | Asserts the visible modal/dialog title contains the expected text. |
| **Generic Assert Accordion Count At Least** | `minimum_count, container_locator=None, fail_on_error=True` | Asserts the page contains at least the minimum number of accordion items. |
| **Generic Assert Modal Title Not Contains** | `unexpected_text, ignore_case=False, fail_on_error=True` | Asserts the visible modal/dialog title does not contain the unexpected text. |
| **Generic Assert Alert Banner Count At Least** | `minimum_count, fail_on_error=True` | Asserts at least the minimum number of visible alert banners are shown. |
| **Generic Assert Modal Title Starts With** | `title_prefix, ignore_case=False, fail_on_error=True` | Asserts the visible modal/dialog title starts with the expected prefix. |
| **Generic Assert Toast Count Not Equals** | `unexpected_count, fail_on_error=True` | Asserts the number of visible toast/snackbar messages differs from the unexpected count. |
| **Generic Assert Modal Count At Least** | `minimum_count, fail_on_error=True` | Asserts at least the minimum number of modals/dialogs are open. |
| **Generic Assert Toast Message Not Contains** | `unexpected_text, ignore_case=False, fail_on_error=True` | Asserts no visible toast/snackbar message contains the unexpected text. |
| **Generic Assert Modal Count At Most** | `maximum_count, fail_on_error=True` | Asserts at most the maximum number of modals/dialogs are open. |
| **Generic Assert Accordion Collapsed Count At Least** | `minimum_count, container_locator=None, fail_on_error=True` | Asserts the container has at least the minimum number of collapsed accordion items. |
| **Generic Assert Modal Button Count At Least** | `minimum_count, modal_locator=None, fail_on_error=True` | Asserts the modal has at least the minimum number of buttons. |
| **Generic Assert Modal Button Count At Most** | `maximum_count, modal_locator=None, fail_on_error=True` | Asserts the modal has at most the maximum number of buttons. |
| **Generic Assert Modal Button Count Not Equals** | `unexpected_count, modal_locator=None, fail_on_error=True` | Asserts the modal button count differs from the unexpected count. |
| **Generic Assert Modal Has No Disabled Buttons** | `modal_locator=None, fail_on_error=True` | Asserts the modal has no disabled buttons. |
| **Generic Assert Modal Title Ends With** | `title_suffix, ignore_case=False, fail_on_error=True` | Asserts the modal title ends with the expected suffix. |
| **Generic Assert Modal Title Not Ends With** | `unexpected_suffix, ignore_case=False, fail_on_error=True` | Asserts the modal title does not end with the unexpected suffix. |
| **Generic Assert Modal Count Not Equals** | `unexpected_count, fail_on_error=True` | Asserts the number of open modals/dialogs differs from the unexpected count. |
| **Generic Assert Accordion Count At Most** | `maximum_count, container_locator=None, fail_on_error=True` | Asserts the page contains at most the maximum number of accordion items. |
| **Generic Assert Alert Banner Count At Most** | `maximum_count, fail_on_error=True` | Asserts the visible alert banner count is at most the maximum. |
| **Generic Assert Accordion Collapsed Count At Most** | `maximum_count, container_locator=None, fail_on_error=True` | Asserts the collapsed accordion item count is at most the maximum. |
| **Generic Assert Alert Banner Count Not Equals** | `unexpected_count, fail_on_error=True` | Asserts the visible alert banner count differs from the unexpected count. |
| **Generic Assert Accordion Count Not Equals** | `unexpected_count, container_locator=None, fail_on_error=True` | Asserts the accordion item count differs from the unexpected count. |
| **Generic Assert Toast Message Equals** | `expected_text, ignore_case=False, fail_on_error=True` | Asserts a visible toast/snackbar message equals the expected text. |
| **Generic Assert Accordion Expanded Count At Least** | `minimum_count, container_locator=None, fail_on_error=True` | Asserts the expanded accordion item count is at least the minimum. |
| **Generic Assert Accordion Expanded Count At Most** | `maximum_count, container_locator=None, fail_on_error=True` | Asserts the expanded accordion item count is at most the maximum. |
| **Generic Assert Accordion Expanded Count Not Equals** | `unexpected_count, container_locator=None, fail_on_error=True` | Asserts the expanded accordion item count differs from the unexpected count. |
| **Generic Assert Modal Title Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts the visible modal/dialog title matches a regular expression. |
| **Generic Assert Toast Message Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts a visible toast/snackbar message matches a regular expression. |
| **Generic Assert Modal Title Not Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts the visible modal/dialog title does not match a regular expression. |
| **Generic Assert Toast Message Not Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts no visible toast/snackbar message matches a regular expression. |
| **Generic Assert Toast Message Empty** | `fail_on_error=True` | Asserts no visible toast/snackbar message is currently shown. |
| **Generic Assert Toast Message Not Empty** | `fail_on_error=True` | Asserts at least one visible toast/snackbar message is currently shown. |
| **Generic Assert Alert Banner Text Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts at least one visible alert/toast banner text matches a regular expression. |
| **Generic Assert Alert Banner Text Not Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts no visible alert/toast banner text matches a regular expression. |
| **Generic Assert Toast Message Starts With** | `expected_prefix, ignore_case=False, fail_on_error=True` | Asserts a visible toast/snackbar message starts with the expected text. |
| **Generic Assert Toast Message Ends With** | `expected_suffix, ignore_case=False, fail_on_error=True` | Asserts a visible toast/snackbar message ends with the expected text. |
| **Generic Assert Toast Message Not Starts With** | `unexpected_prefix, ignore_case=False, fail_on_error=True` | Asserts no visible toast/snackbar message starts with the unexpected text. |
| **Generic Assert Toast Message Not Ends With** | `unexpected_suffix, ignore_case=False, fail_on_error=True` | Asserts no visible toast/snackbar message ends with the unexpected text. |
| **Generic Assert Alert Banner Text Empty** | `fail_on_error=True` | Asserts no visible alert/toast banner text is currently shown. |
| **Generic Assert Alert Banner Text Not Empty** | `fail_on_error=True` | Asserts at least one visible alert/toast banner text is currently shown. |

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
| **Generic Assert Table Column Empty Count At Least** | `table_locator, column_index, minimum_count, include_header=False, fail_on_error=True` | Asserts a table column has at least the minimum number of empty values. |
| **Generic Assert Table Column Non Empty Count At Most** | `table_locator, column_index, maximum_count, include_header=False, fail_on_error=True` | Asserts a table column has at most the maximum number of non-empty values. |
| **Generic Assert Table Row Count Not Equals** | `table_locator, unexpected_count, include_header=True, fail_on_error=True` | Asserts a table row count differs from the unexpected count. |
| **Generic Assert Table Cell By Header Contains** | `table_locator, row_index, header_text, expected_substring, include_header=True, ignore_case=True, fail_on_error=True` | Asserts a table cell located by column header contains the expected text. |
| **Generic Assert Table Column Empty Count Equals** | `table_locator, column_index, expected_count, include_header=False, fail_on_error=True` | Asserts a table column has exactly the expected number of empty values. |
| **Generic Capture Table Column Header Index** | `table_locator, header_text, exact=False, ignore_case=True` | Returns the zero-based column index for a table header text, or -1 when absent. |
| **Generic Assert Table Column Unique Count Equals** | `table_locator, column_index, expected_count, include_header=False, fail_on_error=True` | Asserts a table column has exactly the expected number of unique values. |
| **Generic Assert Table Column Non Empty Count Equals** | `table_locator, column_index, expected_count, include_header=False, fail_on_error=True` | Asserts a table column has exactly the expected number of non-empty values. |
| **Generic Assert Table Cell Text Length At Least** | `table_locator, row_index, column_index, minimum_length, include_header=True, fail_on_error=True` | Asserts a table cell's stripped text length is at least the minimum. |
| **Generic Assert Table Cell Text Length At Most** | `table_locator, row_index, column_index, maximum_length, include_header=True, fail_on_error=True` | Asserts a table cell's stripped text length is at most the maximum. |
| **Generic Assert Table Cell By Header Not Contains** | `table_locator, row_index, header_text, unexpected_substring, include_header=True, ignore_case=True, fail_on_error=True` | Asserts a table cell located by column header does not contain the given text. |
| **Generic Assert Table Cell By Header Matches Regex** | `table_locator, row_index, header_text, pattern, include_header=True, ignore_case=False, fail_on_error=True` | Asserts a table cell located by column header matches a regular expression. |
| **Generic Assert Table Column Sum Equals** | `table_locator, column_index, expected_sum, include_header=False, fail_on_error=True` | Asserts the sum of numeric values in a table column equals the expected sum. |
| **Generic Assert Table Column Average At Least** | `table_locator, column_index, minimum_average, include_header=False, fail_on_error=True` | Asserts the average of numeric values in a table column is at least the minimum. |
| **Generic Assert Table Column Sum At Least** | `table_locator, column_index, minimum_sum, include_header=False, fail_on_error=True` | Asserts the sum of numeric values in a table column is at least the minimum. |
| **Generic Assert Table Column Average At Most** | `table_locator, column_index, maximum_average, include_header=False, fail_on_error=True` | Asserts the average of numeric values in a table column is at most the maximum. |
| **Generic Assert Table Column Sum At Most** | `table_locator, column_index, maximum_sum, include_header=False, fail_on_error=True` | Asserts the sum of numeric values in a table column is at most the maximum. |
| **Generic Assert Table Column Average Equals** | `table_locator, column_index, expected_average, tolerance=0.01, include_header=False, fail_on_error=True` | Asserts the average of numeric values in a table column equals the expected average. |
| **Generic Assert Table Column Numeric Count At Most** | `table_locator, column_index, maximum_count, include_header=False, fail_on_error=True` | Asserts a table column contains at most the maximum count of numeric values. |
| **Generic Assert Table Column Range At Most** | `table_locator, column_index, maximum_range, include_header=False, fail_on_error=True` | Asserts the numeric range (max minus min) of a table column is at most the maximum. |
| **Generic Assert Table Column Non Numeric Count At Least** | `table_locator, column_index, minimum_count, include_header=False, fail_on_error=True` | Asserts a table column contains at least the minimum count of non-numeric values. |
| **Generic Assert Table Column Non Numeric Count At Most** | `table_locator, column_index, maximum_count, include_header=False, fail_on_error=True` | Asserts a table column contains at most the maximum count of non-numeric values. |
| **Generic Assert Table Column Median At Most** | `table_locator, column_index, maximum_median, include_header=False, fail_on_error=True` | Asserts the median of numeric values in a table column is at most the maximum. |
| **Generic Assert Table Column Median At Least** | `table_locator, column_index, minimum_median, include_header=False, fail_on_error=True` | Asserts the median of numeric values in a table column is at least the minimum. |
| **Generic Assert Table Column Max Value At Most** | `table_locator, column_index, maximum_value, include_header=False, fail_on_error=True` | Asserts the maximum numeric value in a table column is at most the maximum. |
| **Generic Assert Table Column Min Value At Least** | `table_locator, column_index, minimum_value, include_header=False, fail_on_error=True` | Asserts the minimum numeric value in a table column is at least the minimum. |
| **Generic Assert Table Column Sum Not Equals** | `table_locator, column_index, unexpected_sum, include_header=False, fail_on_error=True` | Asserts the sum of numeric values in a table column differs from the unexpected sum. |
| **Generic Assert Table Column Average Not Equals** | `table_locator, column_index, unexpected_average, tolerance=0.01, include_header=False, fail_on_error=True` | Asserts the average of numeric values in a table column differs from the unexpected average. |
| **Generic Assert Table Column Standard Deviation At Least** | `table_locator, column_index, minimum_std, include_header=False, fail_on_error=True` | Asserts the standard deviation of numeric values in a table column is at least the minimum. |
| **Generic Assert Table Column Standard Deviation At Most** | `table_locator, column_index, maximum_std, include_header=False, fail_on_error=True` | Asserts the standard deviation of numeric values in a table column is at most the maximum. |
| **Generic Assert Table Column First Value Equals** | `table_locator, column_index, expected_value, include_header=False, fail_on_error=True` | Asserts the first cell value in a table column equals the expected value. |
| **Generic Assert Table Column Last Value Equals** | `table_locator, column_index, expected_value, include_header=False, fail_on_error=True` | Asserts the last cell value in a table column equals the expected value. |
| **Generic Assert Table Headers Count At Least** | `table_locator, minimum_count, fail_on_error=True` | Asserts the table has at least the minimum number of header cells. |
| **Generic Assert Table Headers Count At Most** | `table_locator, maximum_count, fail_on_error=True` | Asserts the table has at most the maximum number of header cells. |
| **Generic Assert Table Headers Count Not Equals** | `table_locator, unexpected_count, fail_on_error=True` | Asserts the table header cell count differs from the unexpected count. |
| **Generic Assert Table Row Cell Count At Least** | `table_locator, row_index, minimum_count, include_header=True, fail_on_error=True` | Asserts a table row has at least the minimum number of cells. |
| **Generic Assert Table Row Cell Count At Most** | `table_locator, row_index, maximum_count, include_header=True, fail_on_error=True` | Asserts a table row has at most the maximum number of cells. |
| **Generic Assert Table Row Cell Count Not Equals** | `table_locator, row_index, unexpected_count, include_header=True, fail_on_error=True` | Asserts a table row cell count differs from the unexpected count. |
| **Generic Assert Table Headers Count Equals** | `table_locator, expected_count, fail_on_error=True` | Asserts the table header cell count equals the expected count. |
| **Generic Assert Table Column Non Empty Count Not Equals** | `table_locator, column_index, unexpected_count, include_header=False, fail_on_error=True` | Asserts a table column's non-empty cell count differs from the unexpected count. |
| **Generic Assert Table Column Empty Count Not Equals** | `table_locator, column_index, unexpected_count, include_header=False, fail_on_error=True` | Asserts a table column's empty cell count differs from the unexpected count. |
| **Generic Assert Table Column Unique Count Not Equals** | `table_locator, column_index, unexpected_count, include_header=False, fail_on_error=True` | Asserts a table column's unique value count differs from the unexpected count. |
| **Generic Assert Table Column Unique Count At Most** | `table_locator, column_index, maximum_count, include_header=False, fail_on_error=True` | Asserts a table column's unique value count is at most the maximum. |
| **Generic Assert Table Column Non Numeric Count Not Equals** | `table_locator, column_index, unexpected_count, include_header=False, fail_on_error=True` | Asserts a table column's non-numeric value count differs from the unexpected count. |
| **Generic Assert Table Column Standard Deviation Not Equals** | `table_locator, column_index, unexpected_value, include_header=False, fail_on_error=True` | Asserts a table column's numeric standard deviation differs from the unexpected value. |
| **Generic Assert Table Column Min Value Not Equals** | `table_locator, column_index, unexpected_value, include_header=False, fail_on_error=True` | Asserts a table column's minimum numeric value differs from the unexpected value. |
| **Generic Assert Table Column Max Value Not Equals** | `table_locator, column_index, unexpected_value, include_header=False, fail_on_error=True` | Asserts a table column's minimum numeric value differs from the unexpected value. |
| **Generic Assert Table Column Range Not Equals** | `table_locator, column_index, unexpected_range, include_header=False, fail_on_error=True` | Asserts a table column's numeric range differs from the unexpected value. |
| **Generic Assert Table Column Standard Deviation Equals** | `table_locator, column_index, expected_value, include_header=False, fail_on_error=True` | Asserts a table column's numeric standard deviation equals the expected value. |
| **Generic Assert Table Column Non Numeric Count Equals** | `table_locator, column_index, expected_count, include_header=False, fail_on_error=True` | Asserts a table column's non-numeric value count equals the expected count. |
| **Generic Assert Table Column Median Equals** | `table_locator, column_index, expected_value, include_header=False, fail_on_error=True` | Asserts a table column's numeric median equals the expected value. |
| **Generic Assert Table Column Median Not Equals** | `table_locator, column_index, unexpected_value, include_header=False, fail_on_error=True` | Asserts a table column's numeric median differs from the unexpected value. |
| **Generic Assert Table Column Variance Equals** | `table_locator, column_index, expected_value, include_header=False, fail_on_error=True` | Asserts a table column's numeric population variance equals the expected value. |
| **Generic Assert Table Column Variance Not Equals** | `table_locator, column_index, unexpected_value, include_header=False, fail_on_error=True` | Asserts a table column's numeric population variance differs from the unexpected value. |
| **Generic Assert Table Column Variance At Least** | `table_locator, column_index, minimum_variance, include_header=False, fail_on_error=True` | Asserts a table column's numeric population variance is at least the minimum. |
| **Generic Assert Table Column Variance At Most** | `table_locator, column_index, maximum_variance, include_header=False, fail_on_error=True` | Asserts a table column's numeric population variance is at most the maximum. |
| **Generic Assert Table Column Product Equals** | `table_locator, column_index, expected_value, include_header=False, fail_on_error=True` | Asserts the product of numeric values in a table column equals the expected value. |
| **Generic Assert Table Column Product Not Equals** | `table_locator, column_index, unexpected_value, include_header=False, fail_on_error=True` | Asserts the product of numeric values in a table column differs from the unexpected value. |
| **Generic Assert Table Column Sum Greater Than** | `table_locator, column_index, threshold, include_header=False, fail_on_error=True` | Asserts the numeric sum of a table column is strictly greater than the threshold. |
| **Generic Assert Table Column Sum Less Than** | `table_locator, column_index, threshold, include_header=False, fail_on_error=True` | Asserts the numeric sum of a table column is strictly less than the threshold. |
| **Generic Assert Table Column Average Greater Than** | `table_locator, column_index, threshold, include_header=False, fail_on_error=True` | Asserts the numeric average of a table column is strictly greater than the threshold. |
| **Generic Assert Table Column Average Less Than** | `table_locator, column_index, threshold, include_header=False, fail_on_error=True` | Asserts the numeric average of a table column is strictly less than the threshold. |

### Scrollers

`Library    Libraries/Keywords/Generic/Navigation/GenericScrollers.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Scroll To Text If Exists** | `text, exact=False, behavior='auto'` | Scrolls to the first element containing/matching text; returns False when not found. |
| **Generic Scroll Element To Left** | `element_locator` | Scrolls an element's horizontal scroll position to the far left. |
| **Generic Scroll Element To Right** | `element_locator` | Scrolls an element's horizontal scroll position to the far right. |
| **Generic Scroll Element Vertically To Fraction** | `element_locator, fraction=0.5` | Scrolls an element vertically to a fraction (0.0-1.0) of its scrollable height. |
| **Generic Capture Element Scroll Top** | `element_locator` | Returns the rounded vertical scrollTop position of an element. |
| **Generic Capture Element Scroll Left** | `element_locator` | Returns the rounded horizontal scrollLeft position of an element. |
| **Generic Capture Element Scroll Height** | `element_locator` | Returns the total scrollable height of an element in pixels. |
| **Generic Capture Element Scroll Width** | `element_locator` | Returns the total scrollable width of an element in pixels. |
| **Generic Assert Page Scroll Percentage At Least** | `minimum_percent, fail_on_error=True` | Asserts the vertical page scroll percentage is at least the minimum. |
| **Generic Assert Page Scroll Percentage At Most** | `maximum_percent, fail_on_error=True` | Asserts the vertical page scroll percentage is at most the maximum. |
| **Generic Capture Element Scroll Percentage** | `element_locator` | Returns how far an element is scrolled vertically as a percentage (0-100). |
| **Generic Assert Element Scroll Percentage At Least** | `element_locator, minimum_percent, fail_on_error=True` | Asserts an element's vertical scroll percentage is at least the minimum. |
| **Generic Assert Element Scroll Percentage At Most** | `element_locator, maximum_percent, fail_on_error=True` | Asserts an element's vertical scroll percentage is at most the maximum. |
| **Generic Scroll Page To Percentage** | `percent` | Scrolls the page vertically to the given percentage of its maximum scroll position. |
| **Generic Scroll Element To Percentage** | `element_locator, percent` | Scrolls an element vertically to the given percentage of its maximum scroll position. |
| **Generic Assert Element Scroll Percentage Equals** | `element_locator, expected_percent, tolerance=1.0, fail_on_error=True` | Asserts an element's vertical scroll percentage equals the expected value within tolerance. |
| **Generic Capture Element Scroll Remaining** | `element_locator` | Returns the remaining vertical scroll distance of an element in pixels. |
| **Generic Assert Element Scroll Remaining At Most** | `element_locator, maximum_pixels, fail_on_error=True` | Asserts an element's remaining vertical scroll distance is at most the maximum pixels. |
| **Generic Capture Page Scroll Remaining** | `element_locator=None` | Returns the remaining vertical scroll distance of the page in pixels. |
| **Generic Assert Page Scroll Remaining At Most** | `maximum_pixels, fail_on_error=True` | Asserts the page's remaining vertical scroll distance is at most the maximum pixels. |
| **Generic Capture Page Horizontal Scroll Remaining** | `element_locator=None` | Returns the remaining horizontal scroll distance of the page in pixels. |
| **Generic Assert Page Horizontal Scroll Remaining At Most** | `maximum_pixels, fail_on_error=True` | Asserts the page's remaining horizontal scroll distance is at most the maximum pixels. |
| **Generic Capture Page Scroll Left** | `element_locator=None` | Returns the current horizontal scroll offset of the page in pixels. |
| **Generic Assert Page Scroll Left At Most** | `maximum_pixels, fail_on_error=True` | Asserts the page horizontal scroll offset is at most the maximum pixels. |
| **Generic Capture Page Scroll Top** | `element_locator=None` | Returns the current vertical scroll offset of the page in pixels. |
| **Generic Assert Page Scroll Top At Least** | `minimum_pixels, fail_on_error=True` | Asserts the page vertical scroll offset is at least the minimum pixels. |
| **Generic Assert Page Scroll Top At Most** | `maximum_pixels, fail_on_error=True` | Asserts the page vertical scroll offset is at most the maximum pixels. |
| **Generic Assert Page Scroll Left At Least** | `minimum_pixels, fail_on_error=True` | Asserts the page horizontal scroll offset is at least the minimum pixels. |
| **Generic Assert Page Scroll Top Not Equals** | `unexpected_pixels, fail_on_error=True` | Asserts the page vertical scroll offset differs from the unexpected pixels. |
| **Generic Assert Page Scroll Left Not Equals** | `unexpected_pixels, fail_on_error=True` | Asserts the page horizontal scroll offset differs from the unexpected pixels. |
| **Generic Assert Page Scroll Percentage Not Equals** | `unexpected_percent, tolerance=0.1, fail_on_error=True` | Asserts the page scroll percentage differs from the unexpected percentage. |
| **Generic Assert Element Scroll Percentage Not Equals** | `element_locator, unexpected_percent, tolerance=1.0, fail_on_error=True` | Asserts an element's vertical scroll percentage differs from the unexpected percentage. |
| **Generic Assert Page Not Scrolled To Bottom** | `fail_on_error=True` | Asserts the page still has remaining vertical scroll distance. |
| **Generic Assert Element Not Scrolled To Bottom** | `element_locator, fail_on_error=True` | Asserts a scrollable element still has remaining vertical scroll distance. |
| **Generic Assert Page Scroll Remaining At Least** | `minimum_pixels, fail_on_error=True` | Asserts the page's remaining vertical scroll distance is at least the minimum pixels. |
| **Generic Assert Element Scroll Remaining At Least** | `element_locator, minimum_pixels, fail_on_error=True` | Asserts a scrollable element's remaining vertical scroll distance is at least the minimum pixels. |
| **Generic Assert Page Horizontal Scroll Remaining At Least** | `minimum_pixels, fail_on_error=True` | Asserts the page's remaining horizontal scroll distance is at least the minimum pixels. |
| **Generic Assert Page Horizontal Scroll Remaining Not Equals** | `unexpected_pixels, fail_on_error=True` | Asserts the page's remaining horizontal scroll distance differs from the unexpected pixels. |
| **Generic Assert Page Scroll Top Greater Than** | `minimum_pixels, fail_on_error=True` | Asserts the page's current vertical scroll offset is greater than the minimum pixels. |
| **Generic Assert Page Scroll Left Greater Than** | `minimum_pixels, fail_on_error=True` | Asserts the page's current horizontal scroll offset is greater than the minimum pixels. |
| **Generic Assert Element Scroll Top At Least** | `element_locator, minimum_pixels, fail_on_error=True` | Asserts a scrollable element's vertical scroll offset is at least the minimum pixels. |
| **Generic Assert Element Scroll Top At Most** | `element_locator, maximum_pixels, fail_on_error=True` | Asserts a scrollable element's vertical scroll offset is at most the maximum pixels. |
| **Generic Assert Element Scroll Left At Least** | `element_locator, minimum_pixels, fail_on_error=True` | Asserts a scrollable element's horizontal scroll offset is at least the minimum pixels. |
| **Generic Assert Element Scroll Left At Most** | `element_locator, maximum_pixels, fail_on_error=True` | Asserts a scrollable element's horizontal scroll offset is at most the maximum pixels. |
| **Generic Assert Element Scroll Top Not Equals** | `element_locator, unexpected_pixels, fail_on_error=True` | Asserts a scrollable element's vertical scroll offset differs from the unexpected pixels. |
| **Generic Assert Element Scroll Left Not Equals** | `element_locator, unexpected_pixels, fail_on_error=True` | Asserts a scrollable element's horizontal scroll offset differs from the unexpected pixels. |
| **Generic Assert Element Scroll Top Equals** | `element_locator, expected_pixels, fail_on_error=True` | Asserts a scrollable element's vertical scroll offset equals the expected pixels. |
| **Generic Assert Element Scroll Left Equals** | `element_locator, expected_pixels, fail_on_error=True` | Asserts a scrollable element's horizontal scroll offset equals the expected pixels. |
| **Generic Assert Element Scroll Height At Least** | `element_locator, minimum_pixels, fail_on_error=True` | Asserts a scrollable element's scroll height is at least the minimum pixels. |
| **Generic Assert Element Scroll Height At Most** | `element_locator, maximum_pixels, fail_on_error=True` | Asserts a scrollable element's scroll height is at most the maximum pixels. |
| **Generic Assert Element Scroll Width At Least** | `element_locator, minimum_pixels, fail_on_error=True` | Asserts a scrollable element's scroll width is at least the minimum pixels. |
| **Generic Assert Element Scroll Width At Most** | `element_locator, maximum_pixels, fail_on_error=True` | Asserts a scrollable element's scroll width is at most the maximum pixels. |
| **Generic Assert Element Scroll Width Greater Than** | `element_locator, threshold_pixels, fail_on_error=True` | Asserts a scrollable element's scroll width is strictly greater than the threshold. |
| **Generic Assert Element Scroll Width Less Than** | `element_locator, threshold_pixels, fail_on_error=True` | Asserts a scrollable element's scroll width is strictly less than the threshold. |
| **Generic Assert Page Scroll Width At Least** | `minimum_pixels, fail_on_error=True` | Asserts the page scroll width is at least the minimum pixels. |
| **Generic Assert Page Scroll Width At Most** | `maximum_pixels, fail_on_error=True` | Asserts the page scroll width is at most the maximum pixels. |
| **Generic Assert Page Has Horizontal Scrollbar** | `fail_on_error=True` | Asserts the page document is wider than the viewport and has horizontal overflow. |
| **Generic Assert Page Has No Horizontal Scrollbar** | `fail_on_error=True` | Asserts the page document is not wider than the viewport and has no horizontal overflow. |
| **Generic Assert Page Has Vertical Scrollbar** | `fail_on_error=True` | Asserts the page document is taller than the viewport and has vertical overflow. |
| **Generic Assert Page Has No Vertical Scrollbar** | `fail_on_error=True` | Asserts the page document is not taller than the viewport and has no vertical overflow. |
| **Generic Assert Page Scroll Height At Least** | `minimum_pixels, fail_on_error=True` | Asserts the page scroll height is at least the minimum pixels. |
| **Generic Assert Page Scroll Height At Most** | `maximum_pixels, fail_on_error=True` | Asserts the page scroll height is at most the maximum pixels. |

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
| **Generic Iframe Capture Element Value Length** | `frame_selector, inner_selector` | Returns the character length of an input/textarea/select value inside an iframe. |
| **Generic Iframe Assert Element Value Matches Regex** | `frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True` | Asserts an iframe element's value matches the given regular expression. |
| **Generic Iframe Assert Element Attribute Not Matches Regex** | `frame_selector, inner_selector, attribute_name, pattern, fail_on_error=True` | Asserts an iframe element's attribute value does not match a regular expression. |
| **Generic Iframe Assert Element Text Length At Least** | `frame_selector, inner_selector, minimum_length, fail_on_error=True` | Asserts an iframe element's stripped visible text length is at least the minimum. |
| **Generic Iframe Assert Element Value Empty** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an iframe input/textarea/select element exists and its value is empty. |
| **Generic Iframe Assert Element Value Not Empty** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an iframe input/textarea/select element exists and its value is not empty. |
| **Generic Iframe Assert Element Text Length At Most** | `frame_selector, inner_selector, maximum_length, fail_on_error=True` | Asserts an iframe element's stripped visible text length is at most the maximum. |
| **Generic Iframe Assert Element Value Length At Most** | `frame_selector, inner_selector, maximum_length, fail_on_error=True` | Asserts an iframe input/textarea/select value length is at most the maximum. |
| **Generic Iframe Assert Element Attribute Not Empty** | `frame_selector, inner_selector, attribute_name, fail_on_error=True` | Asserts an iframe element exists and its attribute value is not empty. |
| **Generic Iframe Assert Element Value Length At Least** | `frame_selector, inner_selector, minimum_length, fail_on_error=True` | Asserts an iframe input/textarea/select value length is at least the minimum. |
| **Generic Iframe Assert Element Attribute Length At Least** | `frame_selector, inner_selector, attribute_name, minimum_length, fail_on_error=True` | Asserts an iframe element attribute exists and its value length is at least the minimum. |
| **Generic Iframe Assert Element Attribute Length At Most** | `frame_selector, inner_selector, attribute_name, maximum_length, fail_on_error=True` | Asserts an iframe element attribute exists and its value length is at most the maximum. |
| **Generic Iframe Assert Element Text Length Equals** | `frame_selector, inner_selector, expected_length, fail_on_error=True` | Asserts an iframe element's stripped visible text length equals the expected value. |
| **Generic Iframe Assert Element Attribute Length Equals** | `frame_selector, inner_selector, attribute_name, expected_length, fail_on_error=True` | Asserts an iframe element attribute length equals the expected value. |
| **Generic Iframe Assert Element Text Length Not Equals** | `frame_selector, inner_selector, unexpected_length, fail_on_error=True` | Asserts an iframe element's stripped visible text length differs from the unexpected length. |
| **Generic Iframe Assert Element Value Length Equals** | `frame_selector, inner_selector, expected_length, fail_on_error=True` | Asserts an iframe input/textarea/select value length equals the expected value. |
| **Generic Iframe Assert Element Value Length Not Equals** | `frame_selector, inner_selector, unexpected_length, fail_on_error=True` | Asserts an iframe element's value length differs from the unexpected length. |
| **Generic Iframe Assert Element Attribute Length Not Equals** | `frame_selector, inner_selector, attribute_name, unexpected_length, fail_on_error=True` | Asserts an iframe element attribute length differs from the unexpected length. |
| **Generic Iframe Capture Element Attribute Length** | `frame_selector, inner_selector, attribute_name` | Returns the character length of an element attribute inside an iframe. |
| **Generic Iframe Assert Element Attribute Length Not Empty** | `frame_selector, inner_selector, attribute_name, fail_on_error=True` | Asserts an iframe element attribute exists and has a non-empty value. |
| **Generic Iframe Assert Element Text Length Not Empty** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an iframe element's stripped visible text is non-empty. |
| **Generic Iframe Assert Element Value Length Not Empty** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an iframe input/textarea/select value is non-empty. |
| **Generic Iframe Capture Element Attribute** | `frame_selector, inner_selector, attribute_name` | Returns an element attribute value inside an iframe as a string. |
| **Generic Iframe Assert Element Text Not Matches Regex** | `frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True` | Asserts an iframe element's stripped visible text does not match a regular expression. |
| **Generic Iframe Capture Element HTML** | `frame_selector, inner_selector` | Returns the HTML markup of an element inside an iframe. |
| **Generic Iframe Assert Element Text Contains Ignore Case** | `frame_selector, inner_selector, expected_text, fail_on_error=True` | Asserts an iframe element's visible text contains the expected text, ignoring case. |
| **Generic Iframe Assert Element HTML Not Empty** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an iframe element exists and has non-empty HTML markup. |
| **Generic Iframe Assert Element HTML Contains** | `frame_selector, inner_selector, expected_html, ignore_case=False, fail_on_error=True` | Asserts an iframe element's HTML markup contains the expected text. |
| **Generic Iframe Assert Element HTML Not Contains** | `frame_selector, inner_selector, unexpected_html, ignore_case=False, fail_on_error=True` | Asserts an iframe element's HTML markup does not contain the unexpected text. |
| **Generic Iframe Assert Element HTML Matches Regex** | `frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True` | Asserts an iframe element's HTML markup matches a regular expression. |
| **Generic Iframe Capture Element Tag Name** | `frame_selector, inner_selector` | Returns the lowercase tag name of an element inside an iframe. |
| **Generic Iframe Assert Element Text Not Starts With** | `frame_selector, inner_selector, unexpected_prefix, ignore_case=False, fail_on_error=True` | Asserts an iframe element's stripped visible text does not start with the prefix. |
| **Generic Iframe Assert Element Tag Name Equals** | `frame_selector, inner_selector, expected_tag_name, fail_on_error=True` | Asserts an iframe element's lowercase tag name equals the expected tag. |
| **Generic Iframe Assert Element Tag Name Not Equals** | `frame_selector, inner_selector, unexpected_tag_name, fail_on_error=True` | Asserts an iframe element's lowercase tag name differs from the unexpected tag. |
| **Generic Iframe Assert Element Tag Name Not Empty** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an iframe element has a non-empty lowercase tag name. |
| **Generic Iframe Assert Element Tag Name Not Matches Regex** | `frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True` | Asserts an iframe element's lowercase tag name does not match a regular expression. |
| **Generic Iframe Capture Element Tag Name Length** | `frame_selector, inner_selector` | Returns the character length of an iframe element's lowercase tag name. |
| **Generic Iframe Assert Element Tag Name Length At Least** | `frame_selector, inner_selector, minimum_length, fail_on_error=True` | Asserts an iframe element's tag name length is at least the minimum length. |
| **Generic Iframe Assert Element Tag Name Length At Most** | `frame_selector, inner_selector, maximum_length, fail_on_error=True` | Asserts an iframe element's tag name length is at most the maximum length. |
| **Generic Iframe Assert Element Tag Name Length Not Equals** | `frame_selector, inner_selector, unexpected_length, fail_on_error=True` | Asserts an iframe element's tag name length differs from the unexpected length. |
| **Generic Iframe Assert Element Tag Name Length Equals** | `frame_selector, inner_selector, expected_length, fail_on_error=True` | Asserts an iframe element's tag name length equals the expected length. |
| **Generic Iframe Assert Element Tag Name Matches Regex** | `frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True` | Asserts an iframe element's lowercase tag name matches a regular expression. |
| **Generic Iframe Assert Element Tag Name Not Starts With** | `frame_selector, inner_selector, unexpected_prefix, ignore_case=False, fail_on_error=True` | Asserts an iframe element's lowercase tag name does not start with the prefix. |
| **Generic Iframe Assert Element Tag Name Not Ends With** | `frame_selector, inner_selector, unexpected_suffix, ignore_case=False, fail_on_error=True` | Asserts an iframe element's lowercase tag name does not end with the suffix. |
| **Generic Iframe Assert Element Tag Name Length Not Empty** | `frame_selector, inner_selector, fail_on_error=True` | Asserts an iframe element's tag name length is greater than zero. |
| **Generic Iframe Assert Element Value Not Matches Regex** | `frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True` | Asserts an iframe element's value does not match a regular expression. |
| **Generic Iframe Assert Element HTML Not Matches Regex** | `frame_selector, inner_selector, pattern, ignore_case=False, fail_on_error=True` | Asserts an iframe element's HTML does not match a regular expression. |
| **Generic Iframe Capture Element Text** | `frame_selector, inner_selector, strip_text=True` | Returns the visible text of an element inside an iframe. |
| **Generic Iframe Capture Element Count** | `frame_selector, inner_selector` | Returns the number of elements matching inner_selector inside an iframe. |
| **Generic Iframe Assert Element Count At Most** | `frame_selector, inner_selector, maximum_count, fail_on_error=True` | Asserts an iframe contains at most maximum_count matching elements. |
| **Generic Iframe Assert Element Count Equals** | `frame_selector, inner_selector, expected_count, fail_on_error=True` | Asserts an iframe contains exactly expected_count matching elements. |
| **Generic Iframe Assert Element Count Not Equals** | `frame_selector, inner_selector, unexpected_count, fail_on_error=True` | Asserts an iframe does not contain exactly unexpected_count matching elements. |
| **Generic Iframe Assert Element Attribute Not Contains** | `frame_selector, inner_selector, attribute_name, unexpected_substring, fail_on_error=True` | Asserts an iframe element's attribute does not contain the unexpected substring. |
| **Generic Iframe Assert Element Attribute Not Starts With** | `frame_selector, inner_selector, attribute_name, unexpected_prefix, fail_on_error=True` | Asserts an iframe element's attribute does not start with the unexpected prefix. |
| **Generic Iframe Assert Element Attribute Not Ends With** | `frame_selector, inner_selector, attribute_name, unexpected_suffix, fail_on_error=True` | Asserts an iframe element's attribute does not end with the unexpected suffix. |
| **Generic Iframe Assert Element Text Not Empty** | `frame_selector, inner_selector, strip_text=True, fail_on_error=True` | Asserts an iframe element's visible text is not empty. |
| **Generic Iframe Assert Element Attribute Empty** | `frame_selector, inner_selector, attribute_name, fail_on_error=True` | Asserts an iframe element's attribute is missing or has an empty trimmed value. |
| **Generic Iframe Assert Element Value Contains** | `frame_selector, inner_selector, expected_substring, ignore_case=False, fail_on_error=True` | Asserts an iframe input/textarea/select element's value contains the expected substring. |
| **Generic Iframe Assert Element Value Starts With** | `frame_selector, inner_selector, expected_prefix, ignore_case=False, fail_on_error=True` | Asserts an iframe input/textarea/select element's value starts with the expected prefix. |
| **Generic Iframe Assert Element Value Ends With** | `frame_selector, inner_selector, expected_suffix, ignore_case=False, fail_on_error=True` | Asserts an iframe input/textarea/select element's value ends with the expected suffix. |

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
| **Generic Shadow Assert Attribute Not Matches Regex** | `css_selector, attribute_name, pattern, fail_on_error=True` | Asserts a Shadow DOM element's attribute does not match the given regular expression. |
| **Generic Shadow Assert Text Not Matches Regex** | `css_selector, pattern, ignore_case=True, fail_on_error=True` | Asserts a Shadow DOM element's text does not match the given regular expression. |
| **Generic Shadow Assert Element Text Length At Least** | `css_selector, minimum_length, strip_text=True, fail_on_error=True` | Asserts a Shadow DOM element exists and its text length is at least the minimum. |
| **Generic Shadow Assert Attribute Not Empty** | `css_selector, attribute_name, fail_on_error=True` | Asserts a Shadow DOM element exists and its attribute value is not empty. |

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
| **Generic Assert Upload Field File Count Equals** | `element_locator, expected_count, fail_on_error=True` | Asserts a file input has exactly the expected number of selected files. |
| **Generic Assert Upload Field Total Size Bytes At Least** | `element_locator, minimum_bytes, fail_on_error=True` | Asserts the total size of selected upload files is at least the minimum number of bytes. |
| **Generic Assert Upload Field Accepts Csv** | `element_locator, fail_on_error=True` | Asserts a file input accepts CSV files based on its accept attribute. |
| **Generic Assert Upload Field Last File Name Ends With** | `element_locator, expected_suffix, ignore_case=False, fail_on_error=True` | Asserts the last selected file name ends with the expected suffix. |
| **Generic Assert Upload Field Accepts Json** | `element_locator, fail_on_error=True` | Asserts a file input accepts JSON files based on its accept attribute. |
| **Generic Assert Upload Field Accepts Zip** | `element_locator, fail_on_error=True` | Asserts a file input accepts ZIP files based on its accept attribute. |
| **Generic Assert Upload Field Accepts Excel** | `element_locator, fail_on_error=True` | Asserts a file input accepts Excel files based on its accept attribute. |
| **Generic Assert Upload Field Accepts Text** | `element_locator, fail_on_error=True` | Asserts a file input accepts plain text files based on its accept attribute. |
| **Generic Capture Upload Field Largest File Size Bytes** | `element_locator` | Returns the size in bytes of the largest selected file, or -1 when no file is selected. |
| **Generic Capture Upload Field Smallest File Size Bytes** | `element_locator` | Returns the size in bytes of the smallest selected file, or -1 when no file is selected. |
| **Generic Assert Upload Field File Count Not Equals** | `element_locator, unexpected_count, fail_on_error=True` | Asserts a file input's selected file count differs from the unexpected count. |
| **Generic Assert Upload Field Total Size Bytes At Most** | `element_locator, maximum_bytes, fail_on_error=True` | Asserts the total size of selected files is at most the maximum number of bytes. |
| **Generic Capture Upload Field Average File Size Bytes** | `element_locator` | Returns the average size in bytes of selected files, or -1 when no file is selected. |
| **Generic Capture Upload Field Median File Size Bytes** | `element_locator` | Returns the median size in bytes of selected files, or -1 when no file is selected. |
| **Generic Capture Upload Field File Sizes Bytes** | `element_locator` | Returns the sizes in bytes of all selected files in a file input. |
| **Generic Assert Upload Field Total Size Bytes Equals** | `element_locator, expected_bytes, fail_on_error=True` | Asserts the total size of selected files equals the expected number of bytes. |
| **Generic Capture Upload Field File Size Range Bytes** | `element_locator` | Returns the byte range between the largest and smallest selected files. |
| **Generic Assert Upload Field File Size Range Bytes At Most** | `element_locator, maximum_range, fail_on_error=True` | Asserts the byte range between largest and smallest selected files is at most the maximum. |
| **Generic Assert Upload Field File Size Range Bytes At Least** | `element_locator, minimum_range, fail_on_error=True` | Asserts the byte range between largest and smallest selected files is at least the minimum. |
| **Generic Assert Upload Field Largest File Size Bytes At Most** | `element_locator, maximum_bytes, fail_on_error=True` | Asserts the largest selected file size is at most the maximum bytes. |
| **Generic Assert Upload Field Smallest File Size Bytes At Least** | `element_locator, minimum_bytes, fail_on_error=True` | Asserts the smallest selected file size is at least the minimum bytes. |
| **Generic Assert Upload Field Smallest File Size Bytes At Most** | `element_locator, maximum_bytes, fail_on_error=True` | Asserts the smallest selected file size is at most the maximum bytes. |
| **Generic Capture Upload Field First File Extension** | `element_locator` | Returns the lowercase file extension of the first selected file. |
| **Generic Assert Upload Field First File Extension Equals** | `element_locator, expected_extension, fail_on_error=True` | Asserts the first selected file has the expected extension. |
| **Generic Assert Upload Field Largest File Size Bytes At Least** | `element_locator, minimum_bytes, fail_on_error=True` | Asserts the largest selected file size is at least the minimum bytes. |
| **Generic Assert Upload Field Smallest File Size Bytes Equals** | `element_locator, expected_bytes, fail_on_error=True` | Asserts the smallest selected file size equals the expected bytes. |
| **Generic Assert Upload Field Last File Name Equals** | `element_locator, expected_name, fail_on_error=True` | Asserts the last selected file name equals the expected name. |
| **Generic Assert Upload Field First File Name Contains** | `element_locator, expected_fragment, ignore_case=False, fail_on_error=True` | Asserts the first selected file name contains the expected fragment. |
| **Generic Assert Upload Field First File Size Bytes At Most** | `element_locator, maximum_bytes, fail_on_error=True` | Asserts the first selected file size is at most the maximum bytes. |
| **Generic Assert Upload Field Last File Size Bytes At Least** | `element_locator, minimum_bytes, fail_on_error=True` | Asserts the last selected file size is at least the minimum bytes. |
| **Generic Assert Upload Field First File Size Bytes At Least** | `element_locator, minimum_bytes, fail_on_error=True` | Asserts the first selected file size is at least the minimum bytes. |
| **Generic Assert Upload Field Last File Size Bytes At Most** | `element_locator, maximum_bytes, fail_on_error=True` | Asserts the last selected file size is at most the maximum bytes. |
| **Generic Assert Upload Field First File Size Bytes Not Equals** | `element_locator, unexpected_bytes, fail_on_error=True` | Asserts the first selected file size differs from the unexpected bytes. |
| **Generic Assert Upload Field Last File Size Bytes Not Equals** | `element_locator, unexpected_bytes, fail_on_error=True` | Asserts the last selected file size differs from the unexpected bytes. |
| **Generic Assert Upload Field Total Size Bytes Not Equals** | `element_locator, unexpected_bytes, fail_on_error=True` | Asserts the total selected file size differs from the unexpected bytes. |
| **Generic Assert Upload Field Average File Size Bytes At Most** | `element_locator, maximum_bytes, fail_on_error=True` | Asserts the average selected file size is at most the maximum bytes. |
| **Generic Assert Upload Field Average File Size Bytes At Least** | `element_locator, minimum_bytes, fail_on_error=True` | Asserts the average selected file size is at least the minimum bytes. |
| **Generic Assert Upload Field Average File Size Bytes Not Equals** | `element_locator, unexpected_bytes, fail_on_error=True` | Asserts the average selected file size differs from the unexpected bytes. |
| **Generic Assert Upload Field Largest File Size Bytes Equals** | `element_locator, expected_bytes, fail_on_error=True` | Asserts the largest selected file size equals the expected bytes. |
| **Generic Assert Upload Field Largest File Size Bytes Not Equals** | `element_locator, unexpected_bytes, fail_on_error=True` | Asserts the largest selected file size differs from the unexpected bytes. |
| **Generic Assert Upload Field Smallest File Size Bytes Not Equals** | `element_locator, unexpected_bytes, fail_on_error=True` | Asserts the smallest selected file size differs from the unexpected bytes. |
| **Generic Assert Upload Field File Size Range Bytes Equals** | `element_locator, expected_range, fail_on_error=True` | Asserts the byte range between largest and smallest selected files equals the expected range. |
| **Generic Assert Upload Field Average File Size Bytes Equals** | `element_locator, expected_bytes, fail_on_error=True` | Asserts the average selected file size equals the expected bytes. |
| **Generic Assert Upload Field File Size Range Bytes Not Equals** | `element_locator, unexpected_range, fail_on_error=True` | Asserts the byte range between largest and smallest selected files differs from the unexpected range. |
| **Generic Assert Upload Field First File Extension Not Equals** | `element_locator, unexpected_extension, fail_on_error=True` | Asserts the first selected file extension differs from the unexpected extension. |
| **Generic Assert Upload Field Last File Extension Equals** | `element_locator, expected_extension, fail_on_error=True` | Asserts the last selected file extension equals the expected extension. |
| **Generic Assert Upload Field Median File Size Bytes At Least** | `element_locator, minimum_bytes, fail_on_error=True` | Asserts the median selected file size is at least the minimum bytes. |
| **Generic Assert Upload Field Median File Size Bytes At Most** | `element_locator, maximum_bytes, fail_on_error=True` | Asserts the median selected file size is at most the maximum bytes. |
| **Generic Assert Upload Field Median File Size Bytes Equals** | `element_locator, expected_bytes, fail_on_error=True` | Asserts the median selected file size equals the expected bytes. |
| **Generic Assert Upload Field Median File Size Bytes Not Equals** | `element_locator, unexpected_bytes, fail_on_error=True` | Asserts the median selected file size differs from the unexpected bytes. |
| **Generic Capture Upload Field File Extension Count** | `element_locator` | Returns the number of selected files that have a file extension. |
| **Generic Assert Upload Field File Extension Count Equals** | `element_locator, expected_count, fail_on_error=True` | Asserts the number of selected files with extensions equals the expected count. |
| **Generic Assert Upload Field File Extension Count At Least** | `element_locator, minimum_count, fail_on_error=True` | Asserts the number of selected files with extensions is at least the minimum. |
| **Generic Assert Upload Field File Extension Count At Most** | `element_locator, maximum_count, fail_on_error=True` | Asserts the number of selected files with extensions is at most the maximum. |
| **Generic Assert Upload Field File Extension Count Not Equals** | `element_locator, unexpected_count, fail_on_error=True` | Asserts the number of selected files with extensions differs from the unexpected count. |
| **Generic Assert Upload Field All File Extensions Equal** | `element_locator, fail_on_error=True` | Asserts every selected file has an extension and all extensions are equal. |
| **Generic Capture Upload Field Unique File Extensions** | `element_locator` | Returns sorted unique lowercase file extensions for selected upload files. |
| **Generic Assert Upload Field Unique File Extension Count Equals** | `element_locator, expected_count, fail_on_error=True` | Asserts the number of unique selected file extensions equals the expected count. |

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
| **Generic Capture Viewport Center Point** | — | Returns the viewport center as an x/y coordinate dictionary. |
| **Generic Assert Viewport Aspect Ratio Equals** | `expected_ratio, tolerance=0.01, fail_on_error=True` | Asserts the viewport aspect ratio is within tolerance of the expected ratio. |
| **Generic Assert Viewport Area At Most** | `maximum_area, fail_on_error=True` | Asserts the viewport area is at most the maximum number of square pixels. |
| **Generic Assert Viewport Diagonal At Most** | `maximum_diagonal, fail_on_error=True` | Asserts the viewport diagonal is at most the maximum number of pixels. |
| **Generic Assert Viewport Width Not Equals** | `unexpected_width, fail_on_error=True` | Asserts the viewport width differs from the unexpected width. |
| **Generic Assert Viewport Height Not Equals** | `unexpected_height, fail_on_error=True` | Asserts the viewport height differs from the unexpected height. |
| **Generic Capture Screen Width** | — | Returns the current screen width in pixels, falling back to viewport width. |
| **Generic Capture Screen Height** | — | Returns the current screen height in pixels, falling back to viewport height. |
| **Generic Assert Screen Width At Least** | `minimum_width, fail_on_error=True` | Asserts the current screen width is at least the minimum pixels. |
| **Generic Assert Screen Height At Least** | `minimum_height, fail_on_error=True` | Asserts the current screen height is at least the minimum pixels. |
| **Generic Assert Screen Width At Most** | `maximum_width, fail_on_error=True` | Asserts the current screen width is at most the maximum pixels. |
| **Generic Assert Screen Height At Most** | `maximum_height, fail_on_error=True` | Asserts the current screen height is at most the maximum pixels. |
| **Generic Assert Viewport Area Not Equals** | `unexpected_area, fail_on_error=True` | Asserts the viewport area in square pixels differs from the unexpected area. |
| **Generic Assert Viewport Aspect Ratio Not Equals** | `unexpected_ratio, tolerance=0.01, fail_on_error=True` | Asserts the viewport aspect ratio differs from the unexpected ratio beyond tolerance. |
| **Generic Assert Viewport Width Greater Than** | `minimum_width, fail_on_error=True` | Asserts the viewport width is strictly greater than the minimum pixels. |
| **Generic Assert Viewport Height Greater Than** | `minimum_height, fail_on_error=True` | Asserts the viewport height is strictly greater than the minimum pixels. |
| **Generic Assert Viewport Size At Most** | `maximum_width, maximum_height, fail_on_error=True` | Asserts the viewport width and height are each at most the given maximums. |
| **Generic Assert Screen Width Not Equals** | `unexpected_width, tolerance=1, fail_on_error=True` | Asserts the current screen width differs from the unexpected width beyond tolerance. |
| **Generic Assert Screen Height Not Equals** | `unexpected_height, tolerance=1, fail_on_error=True` | Asserts the current screen height differs from the unexpected height beyond tolerance. |
| **Generic Assert Screen Width Less Than** | `maximum_width, fail_on_error=True` | Asserts the current screen width is strictly less than the maximum pixels. |
| **Generic Assert Screen Height Less Than** | `maximum_height, fail_on_error=True` | Asserts the current screen height is strictly less than the maximum pixels. |
| **Generic Assert Viewport Width Less Than** | `maximum_width, fail_on_error=True` | Asserts the current viewport width is strictly less than the maximum pixels. |
| **Generic Assert Screen Width Greater Than** | `minimum_width, fail_on_error=True` | Asserts the current screen width is strictly greater than the minimum pixels. |
| **Generic Assert Screen Height Greater Than** | `minimum_height, fail_on_error=True` | Asserts the current screen height is strictly greater than the minimum pixels. |
| **Generic Assert Viewport Area Greater Than** | `minimum_area, fail_on_error=True` | Asserts the viewport area is strictly greater than the minimum square pixels. |
| **Generic Assert Viewport Aspect Ratio Greater Than** | `minimum_ratio, fail_on_error=True` | Asserts the viewport aspect ratio is strictly greater than the minimum ratio. |
| **Generic Assert Viewport Area Less Than** | `maximum_area, fail_on_error=True` | Asserts the viewport area is strictly less than the maximum square pixels. |
| **Generic Assert Viewport Aspect Ratio Less Than** | `maximum_ratio, fail_on_error=True` | Asserts the viewport aspect ratio is strictly less than the maximum ratio. |
| **Generic Assert Viewport Area Equals** | `expected_area, fail_on_error=True` | Asserts the viewport area equals the expected number of square pixels. |
| **Generic Assert Viewport Diagonal Less Than** | `maximum_diagonal, fail_on_error=True` | Asserts the viewport diagonal is strictly less than the maximum pixels. |
| **Generic Assert Viewport Height Less Than** | `maximum_height, fail_on_error=True` | Asserts the viewport height is strictly less than the maximum pixels. |
| **Generic Assert Viewport Diagonal Equals** | `expected_diagonal, tolerance=1, fail_on_error=True` | Asserts the viewport diagonal equals the expected diagonal within tolerance. |
| **Generic Assert Viewport Aspect Ratio At Least** | `minimum_ratio, fail_on_error=True` | Asserts the viewport aspect ratio is at least the minimum ratio. |
| **Generic Assert Viewport Aspect Ratio At Most** | `maximum_ratio, fail_on_error=True` | Asserts the viewport aspect ratio is at most the maximum ratio. |
| **Generic Assert Viewport Shortest Side At Most** | `maximum_pixels, fail_on_error=True` | Asserts the viewport shortest side is at most the maximum pixels. |
| **Generic Assert Viewport Longest Side At Most** | `maximum_pixels, fail_on_error=True` | Asserts the viewport longest side is at most the maximum pixels. |
| **Generic Assert Viewport Shortest Side At Least** | `minimum_pixels, fail_on_error=True` | Asserts the viewport shortest side is at least the minimum pixels. |
| **Generic Assert Viewport Longest Side At Least** | `minimum_pixels, fail_on_error=True` | Asserts the viewport longest side is at least the minimum pixels. |
| **Generic Assert Viewport Center X At Least** | `minimum_x, fail_on_error=True` | Asserts the viewport horizontal center is at least the minimum coordinate. |
| **Generic Assert Viewport Center Y At Least** | `minimum_y, fail_on_error=True` | Asserts the viewport vertical center is at least the minimum coordinate. |
| **Generic Assert Viewport Center X At Most** | `maximum_x, fail_on_error=True` | Asserts the viewport horizontal center is at most the maximum coordinate. |
| **Generic Assert Viewport Center Y At Most** | `maximum_y, fail_on_error=True` | Asserts the viewport vertical center is at most the maximum coordinate. |
| **Generic Assert Viewport Center X Not Equals** | `unexpected_x, fail_on_error=True` | Asserts the viewport horizontal center differs from the unexpected coordinate. |
| **Generic Assert Viewport Center Y Not Equals** | `unexpected_y, fail_on_error=True` | Asserts the viewport vertical center differs from the unexpected coordinate. |
| **Generic Assert Viewport Shortest Side Not Equals** | `unexpected_pixels, fail_on_error=True` | Asserts the viewport shortest side differs from the unexpected pixel value. |
| **Generic Assert Viewport Longest Side Not Equals** | `unexpected_pixels, fail_on_error=True` | Asserts the viewport longest side differs from the unexpected pixel value. |
| **Generic Assert Viewport Width Between** | `minimum_pixels, maximum_pixels, fail_on_error=True` | Asserts the viewport width is within the inclusive pixel range. |
| **Generic Assert Viewport Height Between** | `minimum_pixels, maximum_pixels, fail_on_error=True` | Asserts the viewport height is within the inclusive pixel range. |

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
| **Generic Capture URL Fragment** | — | Returns the current URL fragment without the leading hash. |
| **Generic Assert URL Fragment Equals** | `expected_fragment, ignore_case=False, fail_on_error=True` | Asserts the current URL fragment equals the expected fragment. |
| **Generic Assert URL Fragment Contains** | `fragment_contains, ignore_case=False, fail_on_error=True` | Asserts the current URL fragment contains the expected text. |
| **Generic Assert URL Host Contains** | `host_contains, ignore_case=False, fail_on_error=True` | Asserts the current URL host (hostname:port) contains the expected text. |
| **Generic Assert URL Host Ends With** | `host_suffix, ignore_case=False, fail_on_error=True` | Asserts the current URL host ends with the expected suffix. |
| **Generic Assert URL Fragment Not Contains** | `unexpected_fragment, ignore_case=False, fail_on_error=True` | Asserts the current URL fragment does not contain the unexpected text. |
| **Generic Assert URL Query Parameter Names Contains** | `parameter_name, fail_on_error=True` | Asserts the current URL query parameter names include the given name. |
| **Generic Assert URL Query Parameter Count At Least** | `minimum_count, fail_on_error=True` | Asserts the current URL has at least the minimum number of query parameters. |
| **Generic Assert URL Query Parameter Contains** | `parameter_name, expected_substring, ignore_case=False, fail_on_error=True` | Asserts a URL query parameter exists and its value contains the expected substring. |
| **Generic Assert URL Query Parameter Matches Regex** | `parameter_name, pattern, ignore_case=False, fail_on_error=True` | Asserts a URL query parameter exists and its value matches a regular expression. |
| **Generic Assert URL Origin Not Equals** | `unexpected_origin, ignore_case=False, fail_on_error=True` | Asserts the current URL origin differs from the unexpected origin. |
| **Generic Assert URL Scheme Not Equals** | `unexpected_scheme, ignore_case=True, fail_on_error=True` | Asserts the current URL scheme differs from the unexpected scheme. |
| **Generic Capture URL Query Parameter Value Length** | `parameter_name` | Returns the character length of a URL query parameter value, or -1 when absent. |
| **Generic Assert URL Query Parameter Value Length At Least** | `parameter_name, minimum_length, fail_on_error=True` | Asserts a URL query parameter exists and its value length is at least the minimum. |
| **Generic Assert URL Query Parameter Value Length At Most** | `parameter_name, maximum_length, fail_on_error=True` | Asserts a URL query parameter exists and its value length is at most the maximum. |
| **Generic Assert URL Query Parameter Value Not Contains** | `parameter_name, unexpected_substring, ignore_case=False, fail_on_error=True` | Asserts a URL query parameter does not contain the unexpected substring. |
| **Generic Assert URL Query Parameter Value Length Equals** | `parameter_name, expected_length, fail_on_error=True` | Asserts a URL query parameter exists and its value length equals the expected value. |
| **Generic Assert URL Query Parameter Value Not Matches Regex** | `parameter_name, pattern, ignore_case=False, fail_on_error=True` | Asserts a URL query parameter is absent or its value does not match a regular expression. |
| **Generic Assert URL Query Parameter Value Length Not Equals** | `parameter_name, unexpected_length, fail_on_error=True` | Asserts a URL query parameter exists and its value length differs from the unexpected length. |
| **Generic Assert URL Filename Ends With** | `suffix, ignore_case=False, fail_on_error=True` | Asserts the current URL path filename ends with the given suffix. |
| **Generic Assert URL Filename Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts the current URL path filename matches a regular expression. |
| **Generic Assert URL Path Depth At Most** | `maximum_depth, fail_on_error=True` | Asserts the current URL path has at most the maximum number of non-empty segments. |
| **Generic Assert URL Query Parameter Names Not Contains** | `parameter_name, fail_on_error=True` | Asserts the query string does not contain a parameter with the given name. |
| **Generic Assert URL Scheme Starts With** | `prefix, ignore_case=False, fail_on_error=True` | Asserts the current URL scheme starts with the expected prefix. |
| **Generic Assert URL Query Parameter Names Count At Least** | `minimum_count, fail_on_error=True` | Asserts the current URL query string has at least the minimum number of parameters. |
| **Generic Assert URL Path Depth Not Equals** | `unexpected_depth, fail_on_error=True` | Asserts the current URL path depth differs from the unexpected depth. |
| **Generic Assert URL Scheme Ends With** | `suffix, ignore_case=False, fail_on_error=True` | Asserts the current URL scheme ends with the expected suffix. |
| **Generic Assert URL Query Parameter Names Count At Most** | `maximum_count, fail_on_error=True` | Asserts the current URL query string has at most the maximum number of parameters. |
| **Generic Assert URL Path First Segment Not Equals** | `segment, ignore_case=False, fail_on_error=True` | Asserts the first URL path segment differs from the unexpected segment. |
| **Generic Assert URL Path Last Segment Not Equals** | `segment, ignore_case=False, fail_on_error=True` | Asserts the last URL path segment differs from the unexpected segment. |
| **Generic Assert URL Path Depth At Least** | `minimum_depth, fail_on_error=True` | Asserts the current URL path has at least the minimum number of non-empty segments. |
| **Generic Assert URL Host Starts With** | `prefix, ignore_case=False, fail_on_error=True` | Asserts the current URL hostname starts with the expected prefix. |
| **Generic Assert URL Query Parameter Count At Most** | `maximum_count, fail_on_error=True` | Asserts the current URL has at most the maximum number of query parameters. |
| **Generic Assert URL Filename Not Ends With** | `unexpected_suffix, ignore_case=False, fail_on_error=True` | Asserts the current URL filename does not end with the unexpected suffix. |
| **Generic Assert URL Filename Contains** | `expected_substring, ignore_case=False, fail_on_error=True` | Asserts the current URL filename contains the expected substring. |
| **Generic Assert URL Filename Not Contains** | `unexpected_substring, ignore_case=False, fail_on_error=True` | Asserts the current URL filename does not contain the unexpected substring. |
| **Generic Assert URL Query Parameter Count Equals** | `expected_count, fail_on_error=True` | Asserts the current URL query parameter count equals the expected count. |
| **Generic Assert URL Query Parameter Names Count Equals** | `expected_count, fail_on_error=True` | Asserts the number of query parameter names in the current URL equals the expected count. |
| **Generic Assert URL Query Parameter Names Count Not Equals** | `unexpected_count, fail_on_error=True` | Asserts the number of query parameter names differs from the unexpected count. |
| **Generic Assert URL Port At Least** | `minimum_port, fail_on_error=True` | Asserts the current URL port is at least the minimum port number. |
| **Generic Assert URL Port At Most** | `maximum_port, fail_on_error=True` | Asserts the current URL port is at most the maximum port number. |
| **Generic Assert URL Query Parameter Count Not Equals** | `unexpected_count, fail_on_error=True` | Asserts the current URL query parameter count differs from the unexpected count. |
| **Generic Assert URL Path Depth Equals** | `expected_depth, fail_on_error=True` | Asserts the current URL path has exactly the expected number of segments. |
| **Generic Assert URL Filename Not Matches Regex** | `pattern, ignore_case=False, fail_on_error=True` | Asserts the current URL filename does not match a regular expression. |
| **Generic Assert URL Path First Segment Not Empty** | `fail_on_error=True` | Asserts the first non-empty segment of the current URL path is present. |
| **Generic Assert URL Path Last Segment Not Empty** | `fail_on_error=True` | Asserts the last non-empty segment of the current URL path is present. |
| **Generic Assert URL Path First Segment Equals** | `expected_segment, ignore_case=False, fail_on_error=True` | Asserts the first segment of the current URL path equals the expected segment. |
| **Generic Assert URL Path Last Segment Equals** | `expected_segment, ignore_case=False, fail_on_error=True` | Asserts the last segment of the current URL path equals the expected segment. |
| **Generic Wait For URL Path Equals** | `expected_path, ignore_case=False, timeout=None` | Waits until the current URL pathname equals the expected path. |
| **Generic Wait For URL Fragment Equals** | `expected_fragment, ignore_case=False, timeout=None` | Waits until the current URL fragment equals the expected fragment. |
| **Generic Wait For URL Query Parameter Equals** | `parameter_name, expected_value, ignore_case=False, timeout=None` | Waits until a URL query parameter equals the expected value. |
| **Generic Wait For URL Query Parameter Not Equals** | `parameter_name, unexpected_value, ignore_case=False, timeout=None` | Waits until a URL query parameter is absent or differs from the unexpected value. |
| **Generic Wait For URL Filename Equals** | `expected_filename, ignore_case=False, timeout=None` | Waits until the current URL filename equals the expected filename. |
| **Generic Wait For URL Hostname Equals** | `expected_hostname, ignore_case=False, timeout=None` | Waits until the current URL hostname equals the expected hostname. |
| **Generic Assert URL Path Not Empty** | `fail_on_error=True` | Asserts the current URL pathname contains at least one non-slash segment. |
| **Generic Wait For URL Port Equals** | `expected_port, timeout=None` | Waits until the current URL port equals the expected port. |
| **Generic Assert URL Hostname Equals** | `expected_hostname, ignore_case=False, fail_on_error=True` | Asserts the current URL hostname equals the expected hostname. |
| **Generic Assert URL Hostname Not Equals** | `unexpected_hostname, ignore_case=False, fail_on_error=True` | Asserts the current URL hostname differs from the unexpected hostname. |
| **Generic Assert URL Filename Not Equals** | `unexpected_filename, ignore_case=False, fail_on_error=True` | Asserts the current URL filename differs from the unexpected filename. |
| **Generic Assert URL Hostname Not Empty** | `fail_on_error=True` | Asserts the current URL hostname is not empty. |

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
| **Generic Log Truncated Message** | `message, max_length=120, suffix='...'` | Logs a message truncated to a maximum number of characters. |
| **Generic Log Key Value Pairs** | `mapping, separator=': ', item_separator=' | '` | Logs dictionary entries as key/value pairs in a single line. |
| **Generic Log Boxed Message** | `message, width=60` | Logs a message inside a simple text box. |
| **Generic Log List Length** | `items` | Logs the number of items in a list or collection. |
| **Generic Log Indented Message** | `message, indent=2` | Logs a message prefixed with spaces for visual indentation. |
| **Generic Log Dictionary Length** | `mapping` | Logs the number of entries in a dictionary or mapping. |
| **Generic Log Timestamped Message** | `message` | Logs a message prefixed with the current UTC timestamp. |
| **Generic Log Dictionary Sorted Keys** | `mapping` | Logs the keys of a dictionary in sorted order as a comma-separated list. |
| **Generic Log Dictionary Values** | `mapping` | Logs the values of a dictionary as a comma-separated list. |
| **Generic Log Capitalized Message** | `message` | Logs a message with its first character converted to uppercase. |
| **Generic Log List As JSON** | `values` | Logs a list serialized as compact JSON. |
| **Generic Log Dictionary As JSON** | `mapping` | Logs a dictionary serialized as compact JSON. |
| **Generic Log Dictionary Entries As Lines** | `mapping` | Logs dictionary entries as separate ``key: value`` lines. |
| **Generic Log Text Length** | `text` | Logs the character length of the supplied text. |
| **Generic Log List Unique Items** | `values` | Logs the unique items from a list in first-seen order. |
| **Generic Log Dictionary Values Sorted** | `mapping` | Logs dictionary values sorted ascending as strings. |
| **Generic Log List Count** | `values` | Logs the number of items in a list. |
| **Generic Log Reversed Message** | `message` | Logs a message with its characters in reverse order. |
| **Generic Log List Items Sorted** | `values` | Logs list items sorted ascending as strings. |
| **Generic Log Reversed Words** | `message` | Logs a message with its word order reversed. |
| **Generic Log List Unique Sorted Items** | `values` | Logs unique list items sorted ascending as strings. |
| **Generic Log Word Count** | `message` | Logs the number of whitespace-separated words in a message. |
| **Generic Log List Items Reversed** | `values` | Logs list items in reverse order as comma-separated strings. |
| **Generic Log Character Count** | `message` | Logs the number of characters in a message. |
| **Generic Log Unique Word Count** | `message` | Logs the number of unique words in a message, ignoring case. |
| **Generic Log Truncated Preview** | `message, maximum_length=30` | Logs a message truncated to the maximum length with an ellipsis when shortened. |
| **Generic Log List Items Uppercased** | `values` | Logs all list items converted to uppercase, separated by commas. |
| **Generic Log Dictionary Values Count** | `values` | Logs the number of values in a dictionary. |
| **Generic Log List Items Trimmed** | `values` | Logs list items with surrounding whitespace trimmed and comma-separated. |
| **Generic Log Dictionary Values Uppercased** | `values` | Logs dictionary values converted to uppercase, comma-separated. |
| **Generic Log List With Separator** | `values, separator=', '` | Logs list items joined by a custom separator. |
| **Generic Log Dictionary Values Trimmed** | `values` | Logs dictionary values with surrounding whitespace trimmed. |
| **Generic Log List Items With Index** | `values` | Logs list items numbered starting at 1, separated by semicolons. |
| **Generic Log Dictionary Keys Uppercased** | `values` | Logs dictionary keys converted to uppercase, comma-separated. |
| **Generic Log List Items Lowercased** | `values` | Logs list items converted to lowercase, comma-separated. |
| **Generic Log Dictionary Values Sorted Descending** | `values` | Logs dictionary values sorted in descending order, comma-separated. |
| **Generic Log Dictionary Keys Lowercased** | `values` | Logs dictionary keys converted to lowercase, comma-separated. |
| **Generic Log List Items With Prefix** | `values, prefix` | Logs list items prefixed with the given text, comma-separated. |
| **Generic Log List Items Wrapped In Brackets** | `values` | Logs list items comma-separated inside square brackets. |
| **Generic Log Dictionary Keys Sorted Descending** | `values` | Logs dictionary keys sorted in descending order, comma-separated. |
| **Generic Log List Items Wrapped In Parentheses** | `values` | Logs list items comma-separated inside parentheses. |
| **Generic Log Dictionary Values Wrapped In Brackets** | `values` | Logs dictionary values comma-separated inside square brackets. |
| **Generic Log List Items Wrapped In Braces** | `values` | Logs list items comma-separated inside curly braces. |
| **Generic Log Dictionary Entries Wrapped In Parentheses** | `values` | Logs dictionary key=value entries comma-separated inside parentheses. |
| **Generic Log Dictionary Values Wrapped In Braces** | `values` | Logs dictionary values comma-separated inside curly braces. |
| **Generic Log Dictionary Keys Wrapped In Brackets** | `values` | Logs dictionary keys comma-separated inside square brackets. |
| **Generic Log List Items Title Cased** | `values` | Logs list items converted to title case, comma-separated. |
| **Generic Log Dictionary Keys Title Cased** | `values` | Logs dictionary keys converted to title case, comma-separated. |
| **Generic Log List Items With Pipe Separator** | `values` | Logs list items joined with pipe characters. |
| **Generic Log Dictionary Entries With Pipe Separator** | `values` | Logs dictionary key=value entries joined with pipe characters. |
| **Generic Log List Items With Semicolon Separator** | `values` | Logs list items joined with semicolon separators. |
| **Generic Log Dictionary Entries With Semicolon Separator** | `values` | Logs dictionary key=value entries joined with semicolon separators. |
| **Generic Log List Items With Custom Separator** | `values, separator=', '` | Logs list items joined with a custom separator. |
| **Generic Log Dictionary Entries With Custom Separator** | `values, separator=', ', key_value_separator='='` | Logs dictionary key/value entries joined with custom separators. |
| **Generic Log List Items With Newline Separator** | `values` | Logs list items joined with newline separators. |
| **Generic Log Dictionary Entries With Newline Separator** | `values` | Logs dictionary key=value entries joined with newline separators. |
| **Generic Log List Contains Value** | `values, expected_value, ignore_case=False` | Logs whether a list contains the expected value and returns the result. |
| **Generic Log Dictionary Contains Key** | `values, expected_key` | Logs whether a dictionary contains the expected key and returns the result. |
| **Generic Log List Does Not Contain Value** | `values, unexpected_value, ignore_case=False` | Logs whether a list does not contain the unexpected value and returns the result. |
| **Generic Log Dictionary Does Not Contain Key** | `values, unexpected_key` | Logs whether a dictionary does not contain the unexpected key and returns the result. |
| **Generic Log List Items With Suffix** | `values, suffix='!'` | Logs each list item followed by a suffix. |
| **Generic Log Dictionary Keys With Suffix** | `values, suffix='!'` | Logs each dictionary key followed by a suffix. |

### Keyboard

`Library    Libraries/Keywords/Generic/Interaction/GenericKeyboard.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Press Shift Enter** | `element_locator=None` | Presses Shift+Enter on an element or the active page. |
| **Generic Press Control Enter** | `element_locator=None` | Presses Control+Enter on an element or the active page. |
| **Generic Press Tab Multiple Times** | `count=1, element_locator=None` | Presses Tab the specified number of times to move keyboard focus. |
| **Generic Press Shift End** | `element_locator=None` | Presses Shift+End on an element or the active page. |
| **Generic Press Enter Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses Enter repeatedly on an element or the active page. |
| **Generic Press Escape Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses Escape repeatedly on an element or the active page. |
| **Generic Press Backspace Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses Backspace repeatedly on an element or the active page. |
| **Generic Press Delete Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses Delete repeatedly on an element or the active page. |
| **Generic Press Arrow Down Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses Arrow Down repeatedly on an element or the active page. |
| **Generic Press Arrow Up Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses Arrow Up repeatedly on an element or the active page. |
| **Generic Press Page Down Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses Page Down repeatedly on an element or the active page. |
| **Generic Press Page Up Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses Page Up repeatedly on an element or the active page. |
| **Generic Press Home Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses Home repeatedly on an element or the active page. |
| **Generic Press End Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses End repeatedly on an element or the active page. |
| **Generic Press Arrow Left Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses Arrow Left repeatedly on an element or the active page. |
| **Generic Press Arrow Right Multiple Times** | `times=2, element_locator=None, delay_ms=0` | Presses Arrow Right repeatedly on an element or the active page. |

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
| **Generic Assert Page Title Length At Most** | `maximum_length, fail_on_error=True` | Asserts the document title length is at most the maximum number of characters. |
| **Generic Capture Document Language** | — | Returns the document language from the html lang attribute, falling back to the browser language. |
| **Generic Assert Page Has No Autofocus** | `fail_on_error=True` | Asserts the page has no elements with the autofocus attribute. |
| **Generic Capture Heading Level Counts** | — | Returns a dictionary with the count of each heading level (h1-h6). |
| **Generic Assert Page Has Heading Count At Most** | `maximum_count, fail_on_error=True` | Asserts the page has at most the maximum number of heading elements. |
| **Generic Assert Focusable Elements Count At Most** | `maximum_count, fail_on_error=True` | Asserts the page has at most maximum_count focusable elements. |
| **Generic Capture Links With Target Blank Missing Rel** | — | Returns links opening in a new tab without a rel attribute containing noopener or noreferrer. |
| **Generic Assert All Target Blank Links Have Rel** | `fail_on_error=True` | Asserts every link with target=_blank has rel containing noopener or noreferrer. |
| **Generic Capture Buttons Without Type** | — | Returns button elements that have no explicit non-empty type attribute. |
| **Generic Assert All Buttons Have Type** | `fail_on_error=True` | Asserts every button element defines an explicit non-empty type attribute. |
| **Generic Capture Buttons Without Accessible Names** | — | Returns buttons that have no visible text, aria-label or title. |
| **Generic Assert Page Has No Buttons Without Accessible Names** | `fail_on_error=True` | Asserts every button has visible text, an aria-label or a title. |
| **Generic Capture Empty Headings** | — | Returns heading elements whose normalized visible text is empty. |
| **Generic Assert Page Has Exactly One Main Landmark** | `fail_on_error=True` | Asserts the page has exactly one main landmark (main or role=main). |
| **Generic Capture Inputs Without Autocomplete** | — | Returns visible input fields that have no autocomplete attribute. |
| **Generic Assert All Inputs Have Autocomplete** | `fail_on_error=True` | Asserts every visible input field defines a non-empty autocomplete attribute. |
| **Generic Capture Iframes Without Title** | — | Returns iframe elements that have no non-empty title attribute. |
| **Generic Assert All Iframes Have Title** | `fail_on_error=True` | Asserts every iframe element defines a non-empty title attribute. |
| **Generic Capture Tables Without Headers** | — | Returns table elements that have no header cells, scope attributes or caption. |
| **Generic Assert All Tables Have Headers** | `fail_on_error=True` | Asserts every table element has at least one header cell, scope attribute or caption. |
| **Generic Capture Videos Without Captions** | — | Returns video elements that have no captions/subtitles track or accessible label. |
| **Generic Assert All Videos Have Captions** | `fail_on_error=True` | Asserts every video element has a captions/subtitles track or accessible label. |
| **Generic Capture Images Without Dimensions** | — | Returns image elements missing positive width or height attributes. |
| **Generic Assert All Images Have Dimensions** | `fail_on_error=True` | Asserts every image element defines positive width and height attributes. |
| **Generic Capture Inputs Without Placeholders** | — | Returns visible text-like input elements that have no non-empty placeholder attribute. |
| **Generic Assert All Inputs Have Placeholders** | `fail_on_error=True` | Asserts every visible text-like input defines a non-empty placeholder attribute. |
| **Generic Capture Iframes Without Sandbox** | — | Returns iframe elements that have no sandbox attribute. |
| **Generic Assert All Iframes Have Sandbox** | `fail_on_error=True` | Asserts every iframe element defines a sandbox attribute. |
| **Generic Capture Links Without Accessible Name** | — | Returns link elements that have no visible text and no accessible label. |
| **Generic Assert All Links Have Accessible Name** | `fail_on_error=True` | Asserts every link element has visible text, an aria-label/title or a described image. |
| **Generic Capture Forms Without Accessible Name** | — | Returns form elements that have no accessible label, title, aria-labelledby or name. |
| **Generic Assert All Forms Have Accessible Name** | `fail_on_error=True` | Asserts every form element has an accessible label, title, aria-labelledby or name. |
| **Generic Capture Selects Without Accessible Name** | — | Returns select elements that have no accessible label, title, aria-labelledby or name. |
| **Generic Assert All Selects Have Accessible Name** | `fail_on_error=True` | Asserts every select element has an accessible label, title, aria-labelledby or name. |
| **Generic Capture Textareas Without Accessible Name** | — | Returns textarea elements that have no accessible label, title, aria-labelledby or name. |
| **Generic Assert All Textareas Have Accessible Name** | `fail_on_error=True` | Asserts every textarea element has an accessible label, title, aria-labelledby or name. |
| **Generic Capture Fieldsets Without Legend** | — | Returns fieldset elements that have no non-empty legend. |
| **Generic Assert All Fieldsets Have Legend** | `fail_on_error=True` | Asserts every fieldset element has a non-empty legend. |
| **Generic Capture Inputs Without Name** | — | Returns input elements that have no non-empty name attribute. |
| **Generic Assert All Inputs Have Name** | `fail_on_error=True` | Asserts every input element has a non-empty name attribute. |
| **Generic Capture Selects Without Name** | — | Returns select elements that have no non-empty name attribute. |
| **Generic Assert All Selects Have Name** | `fail_on_error=True` | Asserts every select element has a non-empty name attribute. |
| **Generic Capture Textareas Without Name** | — | Returns textarea elements that have no non-empty name attribute. |
| **Generic Assert All Textareas Have Name** | `fail_on_error=True` | Asserts every textarea element has a non-empty name attribute. |
| **Generic Capture Buttons Without Name** | — | Returns button elements that have no non-empty name attribute. |
| **Generic Assert All Buttons Have Name** | `fail_on_error=True` | Asserts every button element has a non-empty name attribute. |
| **Generic Capture Links Without Text** | — | Returns link elements that have no visible text content. |
| **Generic Assert All Links Have Text** | `fail_on_error=True` | Asserts every link element has visible text content. |
| **Generic Capture Audio Without Controls** | — | Returns audio elements on the page that lack a controls attribute. |
| **Generic Assert All Audio Have Controls** | `fail_on_error=True` | Asserts every audio element on the page exposes playback controls. |
| **Generic Capture Videos Without Controls** | — | Returns video elements on the page that lack a controls attribute. |
| **Generic Assert All Videos Have Controls** | `fail_on_error=True` | Asserts every video element on the page exposes playback controls. |
| **Generic Capture Forms Without Autocomplete** | — | Returns form descriptors for forms that lack a non-empty autocomplete attribute. |
| **Generic Assert All Forms Have Autocomplete** | `fail_on_error=True` | Asserts every form on the page defines a non-empty autocomplete attribute. |
| **Generic Capture Links Without Title** | — | Returns link descriptors for links that lack a non-empty title attribute. |
| **Generic Assert All Links Have Title** | `fail_on_error=True` | Asserts every link element has a non-empty title attribute. |
| **Generic Capture Links Without Aria Label** | — | Returns link descriptors for links that lack a non-empty aria-label attribute. |
| **Generic Assert All Links Have Aria Label** | `fail_on_error=True` | Asserts every link element has a non-empty aria-label attribute. |
| **Generic Capture Tables Without Captions** | — | Returns table descriptors for tables that lack a non-empty caption element. |
| **Generic Assert All Tables Have Captions** | `fail_on_error=True` | Asserts every table on the page has a non-empty caption element. |

### Alertion

`Library    Libraries/Keywords/Generic/Diagnostics/GenericAlertion.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Custom Automation Alertion** | `alert_title, alert_context, timeout=5000, status_index=0, context_direction='rtl', alert_position=5, add_sleep=False, sleep_duration='1s'` | Performs the custom automation alertion keyword. |
| **Generic Accept Browser Alert** | `timeout=None` | Accepts browser alert. |
| **Generic Dismiss Browser Alert** | `timeout=None` | Dismisses browser alert. |
| **Generic Enter Text In Browser Prompt** | `text, action='accept', timeout=None` | Enters text in browser prompt. |
| **Generic Handle Browser Alert** | `action='accept', prompt_input='', timeout=None` | Handles a browser alert/confirm/prompt with accept or dismiss. |
| **Generic Accept Alert If Present** | `timeout=None` | Accepts a browser alert when one appears, otherwise returns False. |
| **Generic Dismiss Alert If Present** | `timeout=None` | Dismisses a browser alert when one appears, otherwise returns False. |
| **Generic Accept Alert And Capture Text** | `timeout=None` | Accepts a browser alert and returns its message text. |
| **Generic Dismiss Alert And Capture Text** | `timeout=None` | Dismisses a browser alert and returns its message text. |

### Clickables

`Library    Libraries/Keywords/Generic/Interaction/GenericClickables.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Click Element** | `element_locator, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element. |
| **Generic Hover On Element** | `element_locator, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers on element. |
| **Generic Menu Element Picker** | `menu_locator, menu_item_name=None, menu_main_action='click', custom_menu_item_locator=None, wait_for_elements=True, scroll_to_elements=True` | Selects an item from a menu. |
| **Generic Click Element Using Javascript** | `element_locator, scroll_to_element=True, wait_for_element_state=True, timeout=None, check_action='click', fire_click_natively=False, take_screen_shot=False` | Clicks element using javascript. |
| **Generic Click Invisible Element** | `element_locator, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False, parent_wrapper=None` | Clicks invisible element. |
| **Generic Click Invisible Element Using Javascript** | `element_locator, scroll_to_element=True, wait_for_element_state=True, timeout=None, check_action='click', fire_click_natively=False, take_screen_shot=False` | Clicks invisible element using javascript. |
| **Generic Double Click Element** | `element_locator, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks element. |
| **Generic Right Click Element** | `element_locator, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks element. |
| **Generic Click Element With Modifier Key** | `element_locator, modifier='ctrl', scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element with modifier key. |
| **Generic Click Element By Text** | `element_text, element_type=None, is_sub_string=False, is_unique=True, element_index=None, is_element_group=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element by text. |
| **Generic Drag And Drop** | `source_locator, target_locator, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Drags and drops. |
| **Generic Focus Element** | `element_locator` | Focuses element. |
| **Generic Blur Element** | `element_locator` | Blurs element. |
| **Generic Hover Element By Text** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers element by text. |
| **Generic Click Element By Role** | `role, name=None, element_type=None, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element by role. |
| **Generic Click Element If Visible** | `element_locator, scroll_to_element=True, take_screen_shot=False` | Clicks element if visible. |
| **Generic Click Link By Text** | `element_text, is_sub_string=False, is_unique=True, element_index=None, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks link by text. |
| **Generic Click Element By Test Id** | `test_id, element_type=None, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element by test ID. |
| **Generic Hover Element By Role** | `role, name=None, element_type=None, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers element by role. |
| **Generic Click Element By Placeholder** | `placeholder, element_type=None, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element by placeholder. |
| **Generic Click Element By Label** | `label_text, exact_match=True, scroll_to_element=True, take_screen_shot=False` | Clicks element by label. |
| **Generic Click First Visible Element** | `element_locator, scroll_to_element=True, timeout=None` | Clicks first visible element. |
| **Generic Click Element By Aria Label** | `label, element_type=None, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element by ARIA label. |
| **Generic Click Element By Title** | `title, element_type=None, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element by title. |
| **Generic Click Element If Enabled** | `element_locator, scroll_to_element=True, take_screen_shot=False` | Clicks element if enabled. |
| **Generic Click Element By Href** | `href, exact=True, element_type='a', scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element by href. |
| **Generic Click Element If Exists** | `element_locator, scroll_to_element=True, timeout=None, take_screen_shot=False` | Clicks element if exists. |
| **Generic Drag And Drop By Offset** | `element_locator, x=0, y=0, scroll_to_element=True, wait_for_element_state=True, timeout=None` | Drags and drops by offset. |
| **Generic Click Element By Index** | `element_locator, index=0, scroll_to_element=True, timeout=None` | Clicks element by index. |
| **Generic Click Submit Button** | `form_locator=None` | Clicks submit button. |
| **Generic Click Element By Text If Exists** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, timeout=None, take_screen_shot=False` | Clicks element by text if exists. |
| **Generic Hover Element By Test Id** | `test_id, element_type=None, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers element by test ID. |
| **Generic Click Last Visible Element** | `element_locator, scroll_to_element=True, timeout=None` | Clicks last visible element. |
| **Generic Click Element By Id** | `element_id, element_type=None, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element by ID. |
| **Generic Click Element By Name** | `name, element_type=None, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element by name. |
| **Generic Click Element By Class** | `class_name, element_type=None, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element by class. |
| **Generic Click Image By Alt** | `alt_text, exact=True, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks image by alt. |
| **Generic Hover Element By Placeholder** | `placeholder, element_type=None, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers element by placeholder. |
| **Generic Click Element By Attribute** | `attribute_name, attribute_value, element_type=None, exact=True, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks element by attribute. |
| **Generic Click Element At Position** | `element_locator, x_offset=0, y_offset=0, scroll_to_element=True, wait_for_element_state=True, timeout=None` | Clicks an element at a pixel offset relative to its top-left corner. |
| **Generic Click First Available Element** | `element_locators, scroll_to_element=True, timeout=None, take_screen_shot=False` | Clicks the first locator from a list that matches a visible element. |
| **Generic Double Click Element By Text** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks element by text. |
| **Generic Right Click Element By Text** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks element by text. |
| **Generic Hover Element By Id** | `element_id, element_type=None, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers element by ID. |
| **Generic Click Element By Data Attribute** | `attribute_name, attribute_value, element_type=None, exact=True, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks an element located by a data-* attribute value. |
| **Generic Click Element By Value** | `value, element_type=None, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks an element whose value attribute matches the given value. |
| **Generic Click Last Element By Text** | `element_text, element_type=None, exact=True, ignore_case=False, scroll_to_element=True` | Clicks the last visible element whose text matches the given text. |
| **Generic Click Element By Tag Name** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks the element at a zero-based index among elements with the given tag name. |
| **Generic Click First Element By Text** | `element_text, element_type=None, exact=True, ignore_case=False, scroll_to_element=True` | Clicks the first visible element whose text matches the given text. |
| **Generic Hover Element By Tag Name** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers the element at a zero-based index among elements with the given tag name. |
| **Generic Double Click Element By Tag Name** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the element at a zero-based index among elements with the given tag name. |
| **Generic Right Click Element By Tag Name** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks the element at a zero-based index among elements with the given tag name. |
| **Generic Triple Click Element** | `element_locator, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks an element. |
| **Generic Triple Click Element By Tag Name** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the element at a zero-based index among elements with the given tag name. |
| **Generic Click Element By Tag Name If Exists** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks the matching tag-name element when it exists, otherwise returns False. |
| **Generic Hover Element By Tag Name If Exists** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers the matching tag-name element when it exists, otherwise returns False. |
| **Generic Click Last Element By Tag Name** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks the last element with the given tag name. |
| **Generic Hover Last Element By Tag Name** | `tag_name, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers the last element with the given tag name. |
| **Generic Double Click Last Element By Text** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the last element matching the given text. |
| **Generic Right Click Last Element By Text** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks the last element matching the given text. |
| **Generic Click First Element By Tag Name** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks the first element with the given tag name. |
| **Generic Hover First Element By Tag Name** | `tag_name, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers the first element with the given tag name. |
| **Generic Click Nth Element By Tag Name** | `tag_name, position, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks the Nth element with the given tag name. |
| **Generic Hover Nth Element By Tag Name** | `tag_name, position, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers the Nth element with the given tag name. |
| **Generic Click Last Element By Tag Name If Exists** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks the last element with the given tag name if any exists. |
| **Generic Hover Last Element By Tag Name If Exists** | `tag_name, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers the last element with the given tag name if any exists. |
| **Generic Click First Element By Tag Name If Exists** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks the first element with the given tag name if any exists. |
| **Generic Hover First Element By Tag Name If Exists** | `tag_name, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers the first element with the given tag name if any exists. |
| **Generic Click Nth Element By Tag Name If Exists** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Clicks an element at a zero-based index among elements with the given tag name if it exists. |
| **Generic Hover Nth Element By Tag Name If Exists** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers an element at a zero-based index among elements with the given tag name if it exists. |
| **Generic Double Click Element By Tag Name If Exists** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks an element at a zero-based tag index if it exists. |
| **Generic Right Click Element By Tag Name If Exists** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks an element at a zero-based tag index if it exists. |
| **Generic Triple Click Element By Tag Name If Exists** | `tag_name, index=0, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks an element at a zero-based tag index if it exists. |
| **Generic Double Click Element If Exists** | `element_locator, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the element if it exists. |
| **Generic Double Click First Element By Tag Name** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the first element with the given tag name. |
| **Generic Right Click First Element By Tag Name** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks the first element with the given tag name. |
| **Generic Double Click Last Element By Tag Name** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the last element with the given tag name. |
| **Generic Right Click Last Element By Tag Name** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks the last element with the given tag name. |
| **Generic Double Click Nth Element By Tag Name** | `tag_name, position, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the Nth element with the given tag name. |
| **Generic Right Click Nth Element By Tag Name** | `tag_name, position, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks the Nth element with the given tag name. |
| **Generic Triple Click First Element By Tag Name** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the first element with the given tag name. |
| **Generic Triple Click Last Element By Tag Name** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the last element with the given tag name. |
| **Generic Double Click First Element By Tag Name If Exists** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the first element with the given tag name if it exists. |
| **Generic Right Click First Element By Tag Name If Exists** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks the first element with the given tag name if it exists. |
| **Generic Double Click Last Element By Tag Name If Exists** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the last element with the given tag name if it exists. |
| **Generic Right Click Last Element By Tag Name If Exists** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks the last element with the given tag name if it exists. |
| **Generic Triple Click First Element By Tag Name If Exists** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the first element with the given tag name if it exists. |
| **Generic Triple Click Last Element By Tag Name If Exists** | `tag_name, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the last element with the given tag name if it exists. |
| **Generic Double Click Nth Element By Tag Name If Exists** | `tag_name, position, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the Nth element with the given tag name if it exists. |
| **Generic Right Click Nth Element By Tag Name If Exists** | `tag_name, position, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks the Nth element with the given tag name if it exists. |
| **Generic Triple Click First Element By Text** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the first element matching the given text. |
| **Generic Triple Click Last Element By Text** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the last element matching the given text. |
| **Generic Triple Click First Element By Text If Exists** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the first element matching the given text if it exists. |
| **Generic Triple Click Last Element By Text If Exists** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the last element matching the given text if it exists. |
| **Generic Triple Click Nth Element By Text** | `element_text, index=0, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the Nth zero-based element matching the given text. |
| **Generic Triple Click Nth Element By Text If Exists** | `element_text, index=0, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the Nth zero-based element matching the given text if it exists. |
| **Generic Double Click Nth Element By Text** | `element_text, index=0, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the Nth zero-based element matching the given text. |
| **Generic Right Click Nth Element By Text** | `element_text, index=0, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks the Nth zero-based element matching the given text. |
| **Generic Double Click Nth Element By Text If Exists** | `element_text, index=0, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the Nth zero-based element matching the given text if it exists. |
| **Generic Right Click Nth Element By Text If Exists** | `element_text, index=0, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Right-clicks the Nth zero-based element matching the given text if it exists. |
| **Generic Hover Nth Element By Text** | `element_text, index=0, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers over the Nth zero-based element matching the given text. |
| **Generic Hover Nth Element By Text If Exists** | `element_text, index=0, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Hovers over the Nth zero-based element matching the given text if it exists. |
| **Generic Triple Click Element By Text If Exists** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Triple-clicks the first element matching the given text if it exists. |
| **Generic Double Click Element By Text If Exists** | `element_text, element_type=None, is_sub_string=False, scroll_to_element=True, wait_for_element_state=True, timeout=None, take_screen_shot=False` | Double-clicks the first element matching the given text if it exists. |

### Fillers

`Library    Libraries/Keywords/Generic/Interaction/GenericFillers.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Generic Fill Input Field Element** | `element_locator, text_to_fill, scroll_to_element=True, wait_for_element_state=True, secret_txt=False, take_screen_shot=False` | Fills input field element. |
| **Generic Unfilled Input Field Element** | `element_locator, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Performs the unfilled input field element keyword. |
| **Fill Input Field Using Javascript** | `element_locator, text_to_fill, scroll_to_element=True, wait_for_element_state=True, trigger_action=False, action=None, take_screen_shot=False` | Fills input field using javascript. |
| **Generic Fill Secret Input Field Element** | `element_locator, text_to_fill, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Fills secret input field element. |
| **Generic Append Text To Input Field** | `element_locator, text_to_append, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Appends text to input field. |
| **Generic Fill Input Field By Label** | `label_text, text_to_fill, exact_match=True, scroll_to_element=True, take_screen_shot=False` | Fills input field by label. |
| **Generic Press Key** | `key, element_locator=None` | Presses key. |
| **Generic Press Key Sequence** | `element_locator, *keys` | Presses key sequence. |
| **Generic Fill Input Field By Placeholder** | `placeholder, text_to_fill, element_type=None, scroll_to_element=True, wait_for_element_state=True, secret_txt=False, take_screen_shot=False` | Fills input field by placeholder. |
| **Generic Fill Input Field By Test Id** | `test_id, text_to_fill, element_type=None, scroll_to_element=True, wait_for_element_state=True, secret_txt=False, take_screen_shot=False` | Fills input field by test ID. |
| **Generic Clear Input Field By Label** | `label_text, exact_match=True, scroll_to_element=True, take_screen_shot=False` | Clears input field by label. |
| **Generic Type Text With Delay** | `element_locator, text_to_fill, delay='0.2s', scroll_to_element=True, wait_for_element_state=True, secret_txt=False, take_screen_shot=False` | Types text with delay. |
| **Generic Fill Content Editable** | `element_locator, text_to_fill, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Fills content editable. |
| **Generic Clear Content Editable** | `element_locator, scroll_to_element=True, wait_for_element_state=True` | Clears content editable. |
| **Generic Fill Input Field By Name** | `name, text_to_fill, element_type=None, scroll_to_element=True, wait_for_element_state=True, secret_txt=False, take_screen_shot=False` | Fills input field by name. |
| **Generic Fill Input Field By Id** | `element_id, text_to_fill, element_type=None, scroll_to_element=True, wait_for_element_state=True, secret_txt=False, take_screen_shot=False` | Fills input field by ID. |
| **Generic Fill Input Field By Aria Label** | `label, text_to_fill, element_type=None, scroll_to_element=True, wait_for_element_state=True, secret_txt=False, take_screen_shot=False` | Fills input field by ARIA label. |
| **Generic Fill Input Field By Title** | `title, text_to_fill, element_type=None, scroll_to_element=True, wait_for_element_state=True, secret_txt=False, take_screen_shot=False` | Fills input field by title. |
| **Generic Fill Input Field If Visible** | `element_locator, text_to_fill, scroll_to_element=True, secret_txt=False, take_screen_shot=False` | Fills input field if visible. |
| **Generic Set Range Input** | `element_locator, value, scroll_to_element=True, wait_for_element_state=True, take_screen_shot=False` | Sets range input. |
| **Generic Append Text By Label** | `label_text, text_to_append, exact_match=True, scroll_to_element=True` | Appends text by label. |
| **Generic Fill Input Field By Attribute** | `attribute_name, attribute_value, text_to_fill, element_type=None, scroll_to_element=True, wait_for_element_state=True, secret_txt=False, take_screen_shot=False` | Fills input field by attribute. |
| **Generic Fill OTP Inputs** | `otp_code, container_locator=None, input_selector=None` | Fills a multi-box OTP input group, dispatching input/change events per box. |
| **Generic Capture OTP Value** | `container_locator=None, input_selector=None` | Reads and concatenates the current values of OTP input boxes. |
| **Generic Fill Input Field And Press Enter** | `element_locator, text_to_fill, scroll_to_element=True, wait_for_element_state=True, secret_txt=False, take_screen_shot=False` | Fills an input field and presses Enter in the same element. |
| **Generic Fill Input Field By Data Attribute** | `attribute_name, attribute_value, text_to_fill, element_type=None, scroll_to_element=True, wait_for_element_state=True, secret_txt=False, take_screen_shot=False` | Fills an input field located by a data-* attribute value. |
| **Generic Clear Input Field By Test Id** | `test_id, scroll_to_element=True` | Clears an input field located by its data-testid attribute. |
| **Generic Append Text By Placeholder** | `placeholder, text_to_append, scroll_to_element=True` | Appends text to an input/textarea located by its placeholder attribute. |
| **Generic Append Text By Test Id** | `test_id, text_to_append, scroll_to_element=True` | Appends text to an input/textarea located by its data-testid attribute. |
| **Generic Append Text By Name** | `field_name, text_to_append, scroll_to_element=True` | Appends text to an input/textarea located by its name attribute. |
| **Generic Append Text By Id** | `field_id, text_to_append, scroll_to_element=True` | Appends text to an input/textarea located by its id attribute. |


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

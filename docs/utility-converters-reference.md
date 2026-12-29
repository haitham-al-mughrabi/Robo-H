# Utility Converter Keywords Reference

Reference for the shared converter keywords added to `Libraries/Utilities/`. They are available in both the Browser (`templates/new_project`) and Selenium (`templates/new_project_selenium`) templates with identical behaviour.

## Usage

Import each utility library you need:

```robot
*** Settings ***
Library    Libraries/Utilities/EncodingUtils.py
Library    Libraries/Utilities/DateUtils.py
Library    Libraries/Utilities/StringOperations.py
Library    Libraries/Utilities/MathOperations.py
Library    Libraries/Utilities/DataStructure.py
Library    Libraries/Utilities/UnitConversionUtils.py
```

Converters are pure helpers: pass a value and use the returned value directly in assertions, request payloads or generated test data.

```robot
*** Test Cases ***
Round Trip Conversions
    ${encoded}=    Encode Base64    Hello
    ${decoded}=    Decode Base64    ${encoded}
    Should Be Equal    ${decoded}    Hello

    ${epoch}=    Convert DateTime To Epoch    2025-01-01T12:00:00    timezone_name=UTC
    ${iso}=    Convert Epoch To ISO DateTime    ${epoch}    UTC

    ${row}=    Convert JSON String Object To PyDict    {"name": "Ali", "age": 30}
    Should Be Equal    ${row}[name]    Ali
```

## Encoding, hashing and tokens

`Library    Libraries/Utilities/EncodingUtils.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Decode Base64** | `data, urlsafe=False` | Decodes Base64 text into UTF-8. Set `urlsafe=True` for URL-safe Base64. |
| **Encode Hex** | `data` | Encodes UTF-8 text as lowercase hexadecimal. |
| **Decode Hex** | `hex_string` | Decodes hexadecimal text (with optional `0x` prefix or spaces) into UTF-8. |
| **Escape HTML** | `text` | Escapes HTML special characters such as `<`, `>` and `&`. |
| **Unescape HTML** | `text` | Decodes HTML entities such as `&lt;` and `&amp;`. |
| **Hash Text** | `text, algorithm=sha256` | Returns a hex digest using any `hashlib` algorithm (for example `md5`, `sha1`, `sha256`, `sha512`). |
| **Create HMAC Signature** | `text, secret, algorithm=sha256` | Creates a hexadecimal HMAC signature for a message. |
| **Verify HMAC Signature** | `text, secret, signature, algorithm=sha256` | Returns `True` when the HMAC signature matches. Uses constant-time comparison. |
| **Decode JWT Payload** | `token` | Decodes the payload section of `header.payload.signature` without verifying it. |
| **Verify JWT Signature** | `token, secret, algorithm=HS256` | Verifies an HMAC-signed JWT (`HS256`, `HS384` or `HS512`). |

## Epoch and datetime conversions

`Library    Libraries/Utilities/DateUtils.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Convert DateTime To Epoch** | `datetime_value, input_format=None, timezone_name=UTC` | Converts a date or datetime string to integer Unix epoch seconds. Supports ISO text, explicit `strptime` formats and timezones. |
| **Convert Epoch To DateTime** | `epoch, timezone_name=UTC, output_format=None` | Converts Unix epoch seconds to an ISO-8601 datetime or a custom `strftime` format. |
| **Convert ISO Date To Epoch** | `iso_date, timezone_name=UTC` | Shortcut for converting an ISO date/datetime string to epoch seconds. |
| **Convert Epoch To ISO DateTime** | `epoch, timezone_name=UTC` | Shortcut for converting epoch seconds to an ISO-8601 datetime with timezone offset. |

## String case conversions

`Library    Libraries/Utilities/StringOperations.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Convert To Kebab Case** | `string` | Converts text to lowercase kebab-case (`hello-world`). |
| **Convert To Pascal Case** | `string` | Converts text to PascalCase (`HelloWorld`). |
| **Convert To Title Case** | `string` | Converts text to space-separated Title Case (`Hello World`). |

## Number bases, Roman numerals and rounding

`Library    Libraries/Utilities/MathOperations.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Convert Decimal To Binary** | `value` | Converts a base-10 integer to a binary string without `0b`. |
| **Convert Binary To Decimal** | `value` | Converts binary text (optional `0b` prefix or spaces) to an integer. |
| **Convert Decimal To Hex** | `value, uppercase=False` | Converts a base-10 integer to hexadecimal without `0x`; set `uppercase=True` for uppercase digits. |
| **Convert Hex To Decimal** | `value` | Converts hexadecimal text (optional `0x` prefix or spaces) to an integer. |
| **Convert Decimal To Octal** | `value` | Converts a base-10 integer to an octal string without `0o`. |
| **Convert Octal To Decimal** | `value` | Converts octal text (optional `0o` prefix or spaces) to an integer. |
| **Convert Number To Roman** | `value` | Converts an integer from 1 to 3999 to a Roman numeral. |
| **Convert Roman To Number** | `value` | Converts a Roman numeral string to an integer. |
| **Round Number** | `value, decimal_places=None` | Rounds to an integer when `decimal_places` is omitted, otherwise to the given decimal places. |
| **Round Number Up** | `value` | Returns the ceiling integer. |
| **Round Number Down** | `value` | Returns the floor integer. |

## JSON, CSV, XML and YAML conversions

`Library    Libraries/Utilities/DataStructure.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Convert JSON String To Pretty JSON** | `json_string, indent=2, sort_keys=False` | Reformat JSON text with indentation and optional key sorting. |
| **Convert JSON String To Minified JSON** | `json_string` | Reformat JSON text without extra whitespace. |
| **Validate JSON String** | `json_string` | Returns `True` when text is valid JSON, otherwise `False`. |
| **Convert CSV String To List Of Dictionaries** | `csv_string, delimiter=,` | Parses CSV text with a header row into a list of row dictionaries. |
| **Convert List Of Dictionaries To CSV String** | `rows, fieldnames=None, delimiter=,` | Serializes row dictionaries to CSV text with a header row. |
| **Convert XML String To Dictionary** | `xml_string` | Parses XML into a dictionary keyed by the root tag. Attributes use `@name`, text uses `#text` and repeated children become lists. |
| **Convert Dictionary To XML String** | `data, root_tag=None` | Serializes a dictionary using the same `@attribute`, `#text` and child-tag conventions. |
| **Convert YAML String To Dictionary** | `yaml_string` | Parses YAML with `yaml.safe_load`. Requires `PyYAML`. |
| **Convert Dictionary To YAML String** | `data, sort_keys=False` | Serializes a dictionary or list to YAML with `yaml.safe_dump`. Requires `PyYAML`. |

## Unit conversions

`Library    Libraries/Utilities/UnitConversionUtils.py`

| Keyword | Arguments | Description |
| --- | --- | --- |
| **Convert Celsius To Fahrenheit** | `celsius` | Converts degrees Celsius to Fahrenheit. |
| **Convert Fahrenheit To Celsius** | `fahrenheit` | Converts degrees Fahrenheit to Celsius. |
| **Convert Celsius To Kelvin** | `celsius` | Converts degrees Celsius to Kelvin. |
| **Convert Kelvin To Celsius** | `kelvin` | Converts Kelvin to degrees Celsius. |
| **Convert Kilometers To Miles** | `kilometers` | Converts kilometers to miles. |
| **Convert Miles To Kilometers** | `miles` | Converts miles to kilometers. |
| **Convert Kilograms To Pounds** | `kilograms` | Converts kilograms to pounds. |
| **Convert Pounds To Kilograms** | `pounds` | Converts pounds to kilograms. |
| **Convert Square Meters To Square Feet** | `square_meters` | Converts area from square meters to square feet. |
| **Convert Square Feet To Square Meters** | `square_feet` | Converts area from square feet to square meters. |

## Dependencies

All converter libraries use only the Python standard library except YAML conversion, which requires `PyYAML>=6.0`. Both template `requirements.txt` files include it.

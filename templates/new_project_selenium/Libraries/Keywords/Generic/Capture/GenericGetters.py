import re

from robot.api.deco import keyword

from Libraries.Utilities.GenericSupport import GenericSupport


class GenericGetters(GenericSupport):
    """Generic locator/XPath creator keywords (Browser or Selenium)."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    @keyword("Generic XPath Creator By Element Text")
    def generic_xpath_creator_by_element_text(
        self,
        element_text,
        element_type=None,
        is_sub_string=False,
        is_unique=True,
        element_index=None,
        is_element_group=False,
    ):
        """Creates an XPath locator by element text.

        Arguments:
        - ``element_text`` (required): Text expected in or used to locate the element.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``is_sub_string`` (default ``False``): Boolean flag controlling is sub string.
        - ``is_unique`` (default ``True``): Boolean flag controlling is unique.
        - ``element_index`` (default ``None``): Optional element index value; the default or a generated value is used when omitted.
        - ``is_element_group`` (default ``False``): Boolean flag controlling is element group.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic XPath Creator By Element Text | Hello |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(element_text)
        if self._bool(is_unique):
            if self._bool(is_sub_string):
                return f"//{tag}[contains(text(),{literal})]"
            return f"//{tag}[text()={literal}]"
        if self._bool(is_sub_string):
            if self._bool(is_element_group):
                return f"(//{tag}[contains(text(),{literal})])[{element_index}]"
            return f"//{tag}[contains(text(),{literal})][{element_index}]"
        if self._bool(is_element_group):
            return f"(//{tag}[text()={literal}])[{element_index}]"
        return f"//{tag}[text()={literal}][{element_index}]"

    @keyword("Generic XPath Creator By Element Attribute")
    def generic_xpath_creator_by_element_attribute(
        self,
        attribute_value,
        element_attribute=None,
        element_type=None,
        is_sub_string=False,
        is_unique=True,
        element_index=None,
        is_element_group=False,
    ):
        """Creates an XPath locator by element attribute.

        Arguments:
        - ``attribute_value`` (required): Expected or supplied HTML attribute value.
        - ``element_attribute`` (default ``None``): Optional element attribute value; the default or a generated value is used when omitted.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``is_sub_string`` (default ``False``): Boolean flag controlling is sub string.
        - ``is_unique`` (default ``True``): Boolean flag controlling is unique.
        - ``element_index`` (default ``None``): Optional element index value; the default or a generated value is used when omitted.
        - ``is_element_group`` (default ``False``): Boolean flag controlling is element group.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic XPath Creator By Element Attribute | active |
        """
        attribute = element_attribute or self._var("TEXT_ATTRIBUTE", "text()")
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(attribute_value)
        if self._bool(is_unique):
            if self._bool(is_sub_string):
                return f"//{tag}[contains({attribute},{literal})]"
            return f"//{tag}[{attribute}={literal}]"
        if self._bool(is_sub_string):
            if self._bool(is_element_group):
                return f"(//{tag}[contains({attribute},{literal})])[{element_index}]"
            return f"//{tag}[contains({attribute},{literal})][{element_index}]"
        if self._bool(is_element_group):
            return f"(//{tag}[contains({attribute},{literal})])[{element_index}]"
        return f"//{tag}[{attribute}={literal}][{element_index}]"

    @keyword("Generic Locator Creator By Test Id")
    def generic_locator_creator_by_test_id(self, test_id, element_type=None):
        """Creates a locator by test ID.

        Arguments:
        - ``test_id`` (required): ``data-testid`` attribute value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Test Id | submit |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[@data-testid={self._xpath_literal(test_id)}]"

    @keyword("Generic Locator Creator By Role")
    def generic_locator_creator_by_role(self, role, name=None, element_type=None):
        """Creates a locator by role.

        Arguments:
        - ``role`` (required): ARIA role or element role to match.
        - ``name`` (default ``None``): Optional display name override.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Role | button |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        role_literal = self._xpath_literal(role)
        if name is None:
            return f"//{tag}[@role={role_literal}]"
        name_literal = self._xpath_literal(name)
        return (
            f"//{tag}[@role={role_literal} and "
            f"(normalize-space(.)={name_literal} or @aria-label={name_literal} "
            f"or @title={name_literal})]"
        )

    @keyword("Generic Locator Creator By Placeholder")
    def generic_locator_creator_by_placeholder(self, placeholder, element_type=None):
        """Creates a locator by placeholder.

        Arguments:
        - ``placeholder`` (required): Placeholder text used to locate the input.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Placeholder | Search |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[@placeholder={self._xpath_literal(placeholder)}]"

    @keyword("Generic Locator Creator By Label")
    def generic_locator_creator_by_label(self, label_text):
        """Creates a locator by label.

        Arguments:
        - ``label_text`` (required): Visible label text.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Label | Email |
        """
        literal = self._xpath_literal(label_text)
        return (
            f"//label[normalize-space(.)={literal}]/following::"
            f"*[self::input or self::textarea or self::select][1]"
        )

    @keyword("Generic XPath Creator By Element Index")
    def generic_xpath_creator_by_element_index(self, element_type=None, index=1):
        """Creates an XPath locator by element index.

        Arguments:
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``index`` (default ``1``): Zero-based tab or chip index; negative values count from the end where supported.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic XPath Creator By Element Index |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"(//{tag})[{index}]"

    @keyword("Generic Locator Creator By Id")
    def generic_locator_creator_by_id(self, element_id, element_type=None):
        """Creates a locator by ID.

        Arguments:
        - ``element_id`` (required): HTML ``id`` attribute of the element.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Id | login-button |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[@id={self._xpath_literal(element_id)}]"

    @keyword("Generic Locator Creator By Name")
    def generic_locator_creator_by_name(self, name, element_type=None):
        """Creates a locator by name.

        Arguments:
        - ``name`` (required): Optional display name override.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Name | Sample |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[@name={self._xpath_literal(name)}]"

    @keyword("Generic Locator Creator By Class")
    def generic_locator_creator_by_class(self, class_name, element_type=None):
        """Creates a locator by class.

        Arguments:
        - ``class_name`` (required): CSS class name to match.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Class | active |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(str(class_name).strip())
        return f"//{tag}[contains(concat(' ', normalize-space(@class), ' '), concat(' ', {literal}, ' '))]"

    @keyword("Generic Locator Creator By Aria Label")
    def generic_locator_creator_by_aria_label(self, label, element_type=None):
        """Creates a locator by ARIA label.

        Arguments:
        - ``label`` (required): Visible label text used to locate the field.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Aria Label | Email |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[@aria-label={self._xpath_literal(label)}]"

    @keyword("Generic Locator Creator By Title")
    def generic_locator_creator_by_title(self, title, element_type=None):
        """Creates a locator by title.

        Arguments:
        - ``title`` (required): Optional title shown for the attachment.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Title | Sample |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[@title={self._xpath_literal(title)}]"

    @keyword("Generic Locator Creator By Href")
    def generic_locator_creator_by_href(self, href, exact=True, element_type="a"):
        """Creates a locator by href.

        Arguments:
        - ``href`` (required): Link href value to locate or compare.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.
        - ``element_type`` (default ``'a'``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Href | /home |
        """
        tag = element_type or "a"
        literal = self._xpath_literal(href)
        if self._bool(exact):
            return f"//{tag}[@href={literal}]"
        return f"//{tag}[contains(@href,{literal})]"

    @keyword("Generic Locator Creator By Attribute")
    def generic_locator_creator_by_attribute(
        self,
        attribute_name,
        attribute_value,
        element_type=None,
        exact=True,
    ):
        """Creates a locator by attribute.

        Arguments:
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``attribute_value`` (required): Expected or supplied HTML attribute value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Attribute | data-testid | active |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(attribute_value)
        if self._bool(exact):
            return f"//{tag}[@{attribute_name}={literal}]"
        return f"//{tag}[contains(@{attribute_name},{literal})]"

    @keyword("Generic Locator Creator By Text Exact")
    def generic_locator_creator_by_text_exact(self, text, element_type=None):
        """Creates a locator by text exact.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Text Exact | Welcome |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[normalize-space(.)={self._xpath_literal(text)}]"

    @keyword("Generic Locator Creator By Text Contains")
    def generic_locator_creator_by_text_contains(self, text, element_type=None):
        """Creates a locator by text contains.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Text Contains | Welcome |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(normalize-space(.),{self._xpath_literal(text)})]"

    @keyword("Generic Locator Creator By Attribute Prefix")
    def generic_locator_creator_by_attribute_prefix(self, attribute_name, prefix, element_type=None):
        """Creates a locator by attribute prefix.

        Arguments:
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``prefix`` (required): Key prefix to match.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Attribute Prefix | data-testid | draft_ |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@{attribute_name},{self._xpath_literal(prefix)})]"

    @keyword("Generic Locator Creator By Placeholder Contains")
    def generic_locator_creator_by_placeholder_contains(self, placeholder, element_type=None):
        """Creates a locator by placeholder contains.

        Arguments:
        - ``placeholder`` (required): Placeholder text used to locate the input.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Placeholder Contains | Search |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(@placeholder,{self._xpath_literal(placeholder)})]"

    @keyword("Generic Locator Creator By Label Contains")
    def generic_locator_creator_by_label_contains(self, label_text):
        """Creates a locator by label contains.

        Arguments:
        - ``label_text`` (required): Visible label text.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Label Contains | Email |
        """
        literal = self._xpath_literal(label_text)
        return (
            f"//label[contains(normalize-space(.),{literal})]/following::"
            f"*[self::input or self::textarea or self::select][1]"
        )

    @keyword("Generic Locator Creator For Link")
    def generic_locator_creator_for_link(self, text, contains=False):
        """Creates a locator for link.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``contains`` (default ``False``): Optional contains value; the default or a generated value is used when omitted.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator For Link | Welcome |
        """
        tag = "a"
        literal = self._xpath_literal(text)
        if self._bool(contains):
            return f"//{tag}[contains(normalize-space(.),{literal})]"
        return f"//{tag}[normalize-space(.)={literal}]"

    @keyword("Generic Locator Creator By Image Alt")
    def generic_locator_creator_by_image_alt(self, alt_text, exact=True):
        """Creates a locator by image alt.

        Arguments:
        - ``alt_text`` (required): Alt text of the target image or image to locate.
        - ``exact`` (default ``True``): When ``True``, require exact normalized text match; ``False`` allows substring matching.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Image Alt | Company logo |
        """
        literal = self._xpath_literal(alt_text)
        if self._bool(exact):
            return f"//img[@alt={literal}]"
        return f"//img[contains(@alt,{literal})]"

    @keyword("Generic Locator Creator By Input Type")
    def generic_locator_creator_by_input_type(self, input_type, element_type="input"):
        """Creates a locator by input type.

        Arguments:
        - ``input_type`` (required): HTML input type (for example ``text``, ``email`` or ``checkbox``).
        - ``element_type`` (default ``'input'``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Input Type | text |
        """
        tag = element_type or "input"
        return f"//{tag}[@type={self._xpath_literal(input_type)}]"

    @keyword("Generic Locator Creator By Value")
    def generic_locator_creator_by_value(self, value, element_type="option"):
        """Creates a locator by value.

        Arguments:
        - ``value`` (required): Value to use or validate.
        - ``element_type`` (default ``'option'``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Value | 42 |
        """
        tag = element_type or "*"
        return f"//{tag}[@value={self._xpath_literal(value)}]"

    @keyword("Generic Locator Creator By Tag")
    def generic_locator_creator_by_tag(self, tag):
        """Creates a locator by tag.

        Arguments:
        - ``tag`` (required): HTML tag name.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Tag | div |
        """
        return f"//{tag}"


    @keyword("Generic Locator Creator By Href Contains")
    def generic_locator_creator_by_href_contains(self, href_fragment, element_type="a"):
        """Creates an XPath locator for a link whose href contains the given fragment.

        Arguments:
        - ``href_fragment`` (required): Substring matched inside a link href.
        - ``element_type`` (default ``'a'``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Href Contains | ${HREF_FRAGMENT} |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(@href,{self._xpath_literal(href_fragment)})]"

    @keyword("Generic Locator Creator By Attribute Contains")
    def generic_locator_creator_by_attribute_contains(self, attribute_name, value_fragment, element_type=None):
        """Creates an XPath locator for an element whose attribute contains a value fragment.

        Arguments:
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``value_fragment`` (required): Substring matched against option values.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Attribute Contains | data-testid | annual |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(@{attribute_name},{self._xpath_literal(value_fragment)})]"


    @keyword("Generic Locator Creator By Id Contains")
    def generic_locator_creator_by_id_contains(self, id_fragment, element_type=None):
        """Creates an XPath locator for an element whose id contains the given fragment.

        Arguments:
        - ``id_fragment`` (required): Substring matched inside an ``id`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Id Contains | ${ID_FRAGMENT} |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(@id,{self._xpath_literal(id_fragment)})]"

    @keyword("Generic Locator Creator By Title Contains")
    def generic_locator_creator_by_title_contains(self, title_fragment, element_type=None):
        """Creates an XPath locator for an element whose title contains the given fragment.

        Arguments:
        - ``title_fragment`` (required): Substring matched inside the title.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Title Contains | ${TITLE_FRAGMENT} |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(@title,{self._xpath_literal(title_fragment)})]"


    @keyword("Generic Locator Creator By Class Contains")
    def generic_locator_creator_by_class_contains(self, class_fragment, element_type=None):
        """Creates an XPath locator for an element whose class contains the given fragment.

        Arguments:
        - ``class_fragment`` (required): CSS class substring to match or exclude.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Class Contains | active |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(@class,{self._xpath_literal(class_fragment)})]"

    @keyword("Generic Locator Creator By Test Id Contains")
    def generic_locator_creator_by_test_id_contains(self, test_id_fragment, element_type=None):
        """Creates an XPath locator for an element whose data-testid contains the fragment.

        Arguments:
        - ``test_id_fragment`` (required): Substring matched inside ``data-testid``.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Test Id Contains | ${TEST_ID_FRAGMENT} |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(@data-testid,{self._xpath_literal(test_id_fragment)})]"


    @keyword("Generic Locator Creator By Attribute Ends With")
    def generic_locator_creator_by_attribute_ends_with(self, attribute_name, suffix, element_type=None):
        """Creates an XPath locator for an element whose attribute ends with the suffix.

        Arguments:
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``suffix`` (required): Suffix text to match or append.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Attribute Ends With | data-testid | .com |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(suffix)
        return f"//{tag}[substring(@{attribute_name}, string-length(@{attribute_name}) - string-length({literal}) + 1) = {literal}]"

    @keyword("Generic Locator Creator By Text Starts With")
    def generic_locator_creator_by_text_starts_with(self, text, element_type=None):
        """Creates an XPath locator for an element whose normalized text starts with the value.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Text Starts With | Welcome |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(normalize-space(.),{self._xpath_literal(text)})]"


    @keyword("Generic Locator Creator By Attribute Starts With")
    def generic_locator_creator_by_attribute_starts_with(self, attribute_name, prefix, element_type=None):
        """Creates an XPath locator for an element whose attribute starts with the prefix.

        Arguments:
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``prefix`` (required): Key prefix to match.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Attribute Starts With | data-testid | draft_ |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@{attribute_name},{self._xpath_literal(prefix)})]"

    @keyword("Generic Locator Creator By Text Ends With")
    def generic_locator_creator_by_text_ends_with(self, text, element_type=None):
        """Creates an XPath locator for an element whose normalized text ends with the value.

        Arguments:
        - ``text`` (required): Visible text to locate and scroll to.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Text Ends With | Welcome |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(text)
        return f"//{tag}[substring(normalize-space(.), string-length(normalize-space(.)) - string-length({literal}) + 1) = {literal}]"


    @keyword("Generic Locator Creator By Name Contains")
    def generic_locator_creator_by_name_contains(self, name_fragment, element_type=None):
        """Creates an XPath locator for an element whose name attribute contains the fragment.

        Arguments:
        - ``name_fragment`` (required): Substring matched inside a name attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Name Contains | ${NAME_FRAGMENT} |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(@name,{self._xpath_literal(name_fragment)})]"

    @keyword("Generic Locator Creator By Attribute Not Contains")
    def generic_locator_creator_by_attribute_not_contains(self, attribute_name, value_fragment, element_type=None):
        """Creates an XPath locator for elements with the attribute present but not containing the fragment.

        Arguments:
        - ``attribute_name`` (required): HTML attribute name to read or match.
        - ``value_fragment`` (required): Substring matched against option values.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Attribute Not Contains | data-testid | annual |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(value_fragment)
        return f"//{tag}[@{attribute_name} and not(contains(@{attribute_name},{literal}))]"


    @keyword("Generic Locator Creator By Class Not Contains")
    def generic_locator_creator_by_class_not_contains(self, class_fragment, element_type=None):
        """Creates an XPath locator for elements with class present but not containing the fragment.

        Arguments:
        - ``class_fragment`` (required): CSS class substring to match or exclude.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string matching the tag with a class attribute that does not contain the fragment.

        Example:
        | ${result}= | Generic Locator Creator By Class Not Contains | active |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(class_fragment)
        return f"//{tag}[@class and not(contains(@class,{literal}))]"

    @keyword("Generic Locator Creator By Tag And Class")
    def generic_locator_creator_by_tag_and_class(self, tag_name, class_fragment):
        """Creates an XPath locator for a specific tag whose class contains the given fragment.

        Arguments:
        - ``tag_name`` (required): HTML tag name to match.
        - ``class_fragment`` (required): CSS class substring to match or exclude.

        Returns:
        XPath locator string matching the tag whose class contains the fragment.

        Example:
        | ${result}= | Generic Locator Creator By Tag And Class | button | active |
        """
        tag = tag_name or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(@class,{self._xpath_literal(class_fragment)})]"


    @keyword("Generic Locator Creator By Href Ends With")
    def generic_locator_creator_by_href_ends_with(self, href_suffix, element_type="a"):
        """Creates an XPath locator for a link whose href ends with the given suffix.

        Arguments:
        - ``href_suffix`` (required): Required suffix of the link href attribute.
        - ``element_type`` (default ``'a'``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string matching a link whose href ends with the suffix.

        Example:
        | ${result}= | Generic Locator Creator By Href Ends With | /login |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(href_suffix)
        return f"//{tag}[substring(@href, string-length(@href) - string-length({literal}) + 1) = {literal}]"

    @keyword("Generic Locator Creator By Aria Label Contains")
    def generic_locator_creator_by_aria_label_contains(self, label_fragment, element_type=None):
        """Creates an XPath locator for an element whose aria-label contains the fragment.

        Arguments:
        - ``label_fragment`` (required): Substring expected inside the element's aria-label.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string matching an element whose aria-label contains the fragment.

        Example:
        | ${result}= | Generic Locator Creator By Aria Label Contains | Close |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(@aria-label,{self._xpath_literal(label_fragment)})]"



    @keyword("Generic Locator Creator By Role And Name")
    def generic_locator_creator_by_role_and_name(self, role, accessible_name):
        """Creates an XPath locator for an element with the given ARIA role and accessible name.

        Arguments:
        - ``role`` (required): ARIA role value to match.
        - ``accessible_name`` (required): Accessible name matched against visible text, aria-label or title.

        Returns:
        XPath locator string matching the role and accessible name.

        Example:
        | ${result}= | Generic Locator Creator By Role And Name | button | Save |
        """
        role_lit = self._xpath_literal(role)
        name_lit = self._xpath_literal(accessible_name)
        return (
            f"//*[@role={role_lit} and (normalize-space(.)={name_lit} "
            f"or @aria-label={name_lit} or @title={name_lit})]"
        )

    @keyword("Generic Locator Creator By Aria Label Exact")
    def generic_locator_creator_by_aria_label_exact(self, label, element_type=None):
        """Creates an XPath locator for an element whose aria-label equals the given text.

        Arguments:
        - ``label`` (required): Exact aria-label text to match.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string matching the exact aria-label.

        Example:
        | ${result}= | Generic Locator Creator By Aria Label Exact | Close | button |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[@aria-label={self._xpath_literal(label)}]"



    @keyword("Generic Locator Creator By Placeholder Exact")
    def generic_locator_creator_by_placeholder_exact(self, placeholder, element_type=None):
        """Creates an XPath locator for an element whose placeholder attribute exactly matches the text.

        Arguments:
        - ``placeholder`` (required): Exact placeholder attribute value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string matching the exact placeholder.

        Example:
        | ${result}= | Generic Locator Creator By Placeholder Exact | Search | input |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[@placeholder={self._xpath_literal(placeholder)}]"

    @keyword("Generic Locator Creator By Aria Labelledby Contains")
    def generic_locator_creator_by_aria_labelledby_contains(self, id_fragment, element_type=None):
        """Creates an XPath locator for an element whose aria-labelledby contains the given id fragment.

        Arguments:
        - ``id_fragment`` (required): Substring matched inside the ``aria-labelledby`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string matching ``aria-labelledby`` containing the fragment.

        Example:
        | ${result}= | Generic Locator Creator By Aria Labelledby Contains | label-name |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[contains(@aria-labelledby,{self._xpath_literal(id_fragment)})]"



    @keyword("Generic Locator Creator By Tag And Text Contains")
    def generic_locator_creator_by_tag_and_text_contains(self, tag_name, text):
        """Creates an XPath locator for a tag whose normalized text contains the given text.

        Arguments:
        - ``tag_name`` (required): HTML tag name to match.
        - ``text`` (required): Text substring expected inside the element text.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Tag And Text Contains | button | Save |
        """
        return f"//{tag_name}[contains(normalize-space(.),{self._xpath_literal(text)})]"

    @keyword("Generic Locator Creator By Aria Label Starts With")
    def generic_locator_creator_by_aria_label_starts_with(self, label_prefix, element_type=None):
        """Creates an XPath locator for an element whose aria-label starts with the prefix.

        Arguments:
        - ``label_prefix`` (required): Required prefix of the ``aria-label`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Aria Label Starts With | Close |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@aria-label,{self._xpath_literal(label_prefix)})]"



    @keyword("Generic Locator Creator By Title Starts With")
    def generic_locator_creator_by_title_starts_with(self, title_prefix, element_type=None):
        """Creates an XPath locator for an element whose title attribute starts with the prefix.

        Arguments:
        - ``title_prefix`` (required): Required prefix of the ``title`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Title Starts With | Edit |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@title,{self._xpath_literal(title_prefix)})]"

    @keyword("Generic Locator Creator By Placeholder Starts With")
    def generic_locator_creator_by_placeholder_starts_with(self, placeholder_prefix, element_type=None):
        """Creates an XPath locator for an element whose placeholder starts with the prefix.

        Arguments:
        - ``placeholder_prefix`` (required): Required prefix of the ``placeholder`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Placeholder Starts With | Enter | input |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@placeholder,{self._xpath_literal(placeholder_prefix)})]"



    @keyword("Generic Locator Creator By Name Starts With")
    def generic_locator_creator_by_name_starts_with(self, name_prefix, element_type=None):
        """Creates an XPath locator for an element whose name attribute starts with the prefix.

        Arguments:
        - ``name_prefix`` (required): Required prefix of the ``name`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Name Starts With | billing_ | input |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@name,{self._xpath_literal(name_prefix)})]"

    @keyword("Generic Locator Creator By Aria Label Ends With")
    def generic_locator_creator_by_aria_label_ends_with(self, label_suffix, element_type=None):
        """Creates an XPath locator for an element whose aria-label ends with the suffix.

        Arguments:
        - ``label_suffix`` (required): Required suffix of the ``aria-label`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Aria Label Ends With | required |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        lit = self._xpath_literal(label_suffix)
        return f"//{tag}[substring(@aria-label, string-length(@aria-label) - string-length({lit}) + 1) = {lit}]"



    @keyword("Generic Locator Creator By Name Ends With")
    def generic_locator_creator_by_name_ends_with(self, name_suffix, element_type=None):
        """Creates an XPath locator for an element whose name attribute ends with the suffix.

        Arguments:
        - ``name_suffix`` (required): Required suffix of the ``name`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Name Ends With | _email | input |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        lit = self._xpath_literal(name_suffix)
        return f"//{tag}[substring(@name, string-length(@name) - string-length({lit}) + 1) = {lit}]"

    @keyword("Generic Locator Creator By Class Starts With")
    def generic_locator_creator_by_class_starts_with(self, class_prefix, element_type=None):
        """Creates an XPath locator for an element whose class attribute starts with the prefix.

        Arguments:
        - ``class_prefix`` (required): Required prefix of the class attribute value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Class Starts With | btn- | button |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(normalize-space(@class),{self._xpath_literal(class_prefix)})]"



    @keyword("Generic Locator Creator By Id Ends With")
    def generic_locator_creator_by_id_ends_with(self, id_suffix, element_type=None):
        """Creates an XPath locator for an element whose id attribute ends with the suffix.

        Arguments:
        - ``id_suffix`` (required): Required suffix of the ``id`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Id Ends With | -submit | button |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        lit = self._xpath_literal(id_suffix)
        return f"//{tag}[substring(@id, string-length(@id) - string-length({lit}) + 1) = {lit}]"

    @keyword("Generic Locator Creator By Href Starts With")
    def generic_locator_creator_by_href_starts_with(self, href_prefix, element_type="a"):
        """Creates an XPath locator for a link whose href starts with the given prefix.

        Arguments:
        - ``href_prefix`` (required): Required prefix of the href attribute.
        - ``element_type`` (default ``'a'``): Optional tag name to restrict the XPath; defaults to ``a``.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Href Starts With | /docs |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@href,{self._xpath_literal(href_prefix)})]"



    @keyword("Generic Locator Creator By Test Id Starts With")
    def generic_locator_creator_by_test_id_starts_with(self, test_id_prefix, element_type=None):
        """Creates an XPath locator for an element whose data-testid starts with the prefix.

        Arguments:
        - ``test_id_prefix`` (required): Required prefix of the ``data-testid`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Test Id Starts With | order- |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@data-testid,{self._xpath_literal(test_id_prefix)})]"

    @keyword("Generic Locator Creator By Title Ends With")
    def generic_locator_creator_by_title_ends_with(self, title_suffix, element_type=None):
        """Creates an XPath locator for an element whose title attribute ends with the suffix.

        Arguments:
        - ``title_suffix`` (required): Required suffix of the ``title`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Title Ends With | tooltip |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        lit = self._xpath_literal(title_suffix)
        return f"//{tag}[substring(@title, string-length(@title) - string-length({lit}) + 1) = {lit}]"



    @keyword("Generic Locator Creator By Image Alt Starts With")
    def generic_locator_creator_by_image_alt_starts_with(self, alt_prefix, element_type="img"):
        """Creates an XPath locator for an image whose alt attribute starts with the prefix.

        Arguments:
        - ``alt_prefix`` (required): Required prefix of the ``alt`` attribute.
        - ``element_type`` (default ``'img'``): Optional tag name to restrict the XPath; defaults to ``img``.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Image Alt Starts With | Product -
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@alt,{self._xpath_literal(alt_prefix)})]"

    @keyword("Generic Locator Creator By Placeholder Ends With")
    def generic_locator_creator_by_placeholder_ends_with(self, placeholder_suffix, element_type=None):
        """Creates an XPath locator for an element whose placeholder ends with the suffix.

        Arguments:
        - ``placeholder_suffix`` (required): Required suffix of the ``placeholder`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Placeholder Ends With | required |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        lit = self._xpath_literal(placeholder_suffix)
        return f"//{tag}[substring(@placeholder, string-length(@placeholder) - string-length({lit}) + 1) = {lit}]"



    @keyword("Generic Locator Creator By Id Starts With")
    def generic_locator_creator_by_id_starts_with(self, id_prefix, element_type=None):
        """Creates an XPath locator for an element whose id attribute starts with the prefix.

        Arguments:
        - ``id_prefix`` (required): Required prefix of the ``id`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Id Starts With | user- |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@id,{self._xpath_literal(id_prefix)})]"

    @keyword("Generic Locator Creator By Class Ends With")
    def generic_locator_creator_by_class_ends_with(self, class_suffix, element_type=None):
        """Creates an XPath locator for an element whose class attribute ends with the suffix.

        Arguments:
        - ``class_suffix`` (required): Required suffix of the class attribute value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Class Ends With | -active |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        lit = self._xpath_literal(class_suffix)
        return f"//{tag}[substring(@class, string-length(@class) - string-length({lit}) + 1) = {lit}]"



    @keyword("Generic Locator Creator By Placeholder Not Contains")
    def generic_locator_creator_by_placeholder_not_contains(self, placeholder_fragment, element_type=None):
        """Creates an XPath locator for an element whose placeholder does not contain the fragment.

        Arguments:
        - ``placeholder_fragment`` (required): Substring that must not appear in the placeholder.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Placeholder Not Contains | optional |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[not(contains(@placeholder,{self._xpath_literal(placeholder_fragment)}))]"

    @keyword("Generic Locator Creator By Test Id Ends With")
    def generic_locator_creator_by_test_id_ends_with(self, test_id_suffix, element_type=None):
        """Creates an XPath locator for an element whose data-testid ends with the suffix.

        Arguments:
        - ``test_id_suffix`` (required): Required suffix of the ``data-testid`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Test Id Ends With | -submit |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        lit = self._xpath_literal(test_id_suffix)
        return f"//{tag}[substring(@data-testid, string-length(@data-testid) - string-length({lit}) + 1) = {lit}]"



    @keyword("Generic Locator Creator By Href Not Contains")
    def generic_locator_creator_by_href_not_contains(self, href_fragment, element_type="a"):
        """Creates an XPath locator for a link whose href does not contain the fragment.

        Arguments:
        - ``href_fragment`` (required): Substring that must not appear in the href.
        - ``element_type`` (default ``'a'``): Optional tag name to restrict the XPath; defaults to ``a``.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Href Not Contains | /logout |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[not(contains(@href,{self._xpath_literal(href_fragment)}))]"

    @keyword("Generic Locator Creator By Name Not Contains")
    def generic_locator_creator_by_name_not_contains(self, name_fragment, element_type=None):
        """Creates an XPath locator for an element whose name does not contain the fragment.

        Arguments:
        - ``name_fragment`` (required): Substring that must not appear in the ``name`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to any element.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Name Not Contains | temp_ |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[not(contains(@name,{self._xpath_literal(name_fragment)}))]"

    @keyword("Generic Locator Creator By Data Attribute")
    def generic_locator_creator_by_data_attribute(self, attribute_name, value, element_type=None, exact=True):
        """Creates an XPath locator for a data-* attribute value.

        Arguments:
        - ``attribute_name`` (required): Data attribute name, with or without the ``data-`` prefix (for example ``testid`` or ``user-id``).
        - ``value`` (required): Expected data attribute value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.
        - ``exact`` (default ``True``): When ``True``, require an exact value match; ``False`` uses substring matching.

        Returns:
        XPath locator string using the normalized ``data-*`` attribute.

        Example:
        | ${result}= | Generic Locator Creator By Data Attribute | testid | submit |
        """
        name = str(attribute_name).strip()
        if not name.lower().startswith("data-"):
            name = "data-" + re.sub(r"([a-z0-9])([A-Z])", r"\1-\2", name).replace("_", "-").lower()
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(value)
        if self._bool(exact):
            return f"//{tag}[@{name}={literal}]"
        return f"//{tag}[contains(@{name},{literal})]"

    @keyword("Generic Locator Creator By Id Not Contains")
    def generic_locator_creator_by_id_not_contains(self, id_fragment, element_type=None):
        """Creates an XPath locator for elements whose id does not contain a fragment.

        Arguments:
        - ``id_fragment`` (required): Substring that must not appear inside the element ``id`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string excluding elements whose id contains the fragment.

        Example:
        | ${result}= | Generic Locator Creator By Id Not Contains | temp- |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[not(contains(@id,{self._xpath_literal(id_fragment)}))]"

    @keyword("Generic Locator Creator By Data Attribute Contains")
    def generic_locator_creator_by_data_attribute_contains(self, attribute_name, value, element_type=None):
        """Creates an XPath locator for a data-* attribute containing a value.

        Arguments:
        - ``attribute_name`` (required): Data attribute name, with or without the ``data-`` prefix.
        - ``value`` (required): Substring expected inside the data attribute value.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string using a contains() match on the normalized ``data-*`` attribute.

        Example:
        | ${result}= | Generic Locator Creator By Data Attribute Contains | testid | submit |
        """
        return self.generic_locator_creator_by_data_attribute(
            attribute_name, value, element_type=element_type, exact=False
        )

    @keyword("Generic Locator Creator By Id Prefix")
    def generic_locator_creator_by_id_prefix(self, id_prefix, element_type=None):
        """Creates an XPath locator for elements whose id starts with a prefix.

        Arguments:
        - ``id_prefix`` (required): Prefix expected at the start of the element ``id`` attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string using starts-with() on the id attribute.

        Example:
        | ${result}= | Generic Locator Creator By Id Prefix | login- |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@id,{self._xpath_literal(id_prefix)})]"

    @keyword("Generic Locator Creator By Data Attribute Prefix")
    def generic_locator_creator_by_data_attribute_prefix(self, attribute_name, prefix, element_type=None):
        """Creates an XPath locator for a data-* attribute whose value starts with a prefix.

        Arguments:
        - ``attribute_name`` (required): Data attribute name such as ``data-testid`` or ``data-role``.
        - ``prefix`` (required): Value prefix to match.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string matching elements whose data attribute starts with the prefix.

        Example:
        | ${result}= | Generic Locator Creator By Data Attribute Prefix | data-testid | cart_ |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        return f"//{tag}[starts-with(@{attribute_name},{self._xpath_literal(prefix)})]"

    @keyword("Generic Locator Creator For Button")
    def generic_locator_creator_for_button(self, text, index=0):
        """Creates an XPath locator for a button whose visible text matches exactly.

        Arguments:
        - ``text`` (required): Visible button text to locate.
        - ``index`` (default ``0``): Zero-based index among matching buttons.

        Returns:
        XPath locator string for the matching button.

        Example:
        | ${result}= | Generic Locator Creator For Button | Save |
        """
        return f"(//button[normalize-space(.)={self._xpath_literal(text)}])[{int(index) + 1}]"

    @keyword("Generic Locator Creator By Test Id Not Contains")
    def generic_locator_creator_by_test_id_not_contains(self, test_id_fragment, element_type=None):
        """Creates an XPath locator for elements with data-testid present but not containing a fragment.

        Arguments:
        - ``test_id_fragment`` (required): Substring that must not appear in the data-testid attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Test Id Not Contains | legacy_ |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(test_id_fragment)
        return f"//{tag}[@data-testid and not(contains(@data-testid,{literal}))]"

    @keyword("Generic Locator Creator By Aria Label Not Contains")
    def generic_locator_creator_by_aria_label_not_contains(self, label_fragment, element_type=None):
        """Creates an XPath locator for elements with aria-label present but not containing a fragment.

        Arguments:
        - ``label_fragment`` (required): Substring that must not appear in the aria-label attribute.
        - ``element_type`` (default ``None``): Optional tag name to restrict the XPath; defaults to the configured element tag or any tag.

        Returns:
        XPath locator string.

        Example:
        | ${result}= | Generic Locator Creator By Aria Label Not Contains | old |
        """
        tag = element_type or self._var("DEFAULT_GENERIC_ELEMENT_TAG", "*")
        literal = self._xpath_literal(label_fragment)
        return f"//{tag}[@aria-label and not(contains(@aria-label,{literal}))]"

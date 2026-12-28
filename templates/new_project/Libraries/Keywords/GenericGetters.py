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

from robot.api import logger
from robot.api.deco import keyword

from Libraries.Utilities.WebLibraryAdapter import WebLibraryAdapter


class PageSupport:
    """Page/element helper keywords using Browser or SeleniumLibrary."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_AUTO_KEYWORDS = False

    def __init__(self):
        self.web = WebLibraryAdapter()

    @keyword("Check Page Scrollability")
    def check_page_scrollability(self):
        return self.web.is_page_scrollable()

    @keyword("Add Attribute To Element Using Javascript")
    def add_attribute_to_element_using_javascript(
        self, element_locator, attribute_name, attribute_value
    ):
        script = (
            "(elements,arg)=>{ elements.setAttribute(arg[0], arg[1]); }"
        )
        self.web.evaluate_javascript(
            str(element_locator).replace("\n", ""),
            script,
            arg=[attribute_name, attribute_value],
            all_elements=False,
        )

    @keyword("Remove Attribute To Element Using Javascript")
    def remove_attribute_to_element_using_javascript(self, element_locator, attribute_name):
        script = "(elements,arg)=>{ elements.removeAttribute(arg[0]); }"
        self.web.evaluate_javascript(
            str(element_locator).replace("\n", ""),
            script,
            arg=[attribute_name],
            all_elements=False,
        )

    @keyword("Element Has Attribute")
    def element_has_attribute(self, xpath, attribute_name):
        locator = str(xpath).replace("\n", "")
        logger.info(f'Checking XPath: "{locator}" for attribute: "{attribute_name}"')
        try:
            if self.web.get_element_count(locator) < 1:
                logger.warn(f"Element with XPath '{locator}' not found")
                return False
        except Exception:
            logger.warn(f"Element with XPath '{locator}' not found")
            return False
        result = self.web.evaluate_javascript(
            locator,
            "(elements,arg)=>{ return Boolean(elements && elements.hasAttribute(arg[0])); }",
            arg=[attribute_name],
            all_elements=False,
        )
        return bool(result)

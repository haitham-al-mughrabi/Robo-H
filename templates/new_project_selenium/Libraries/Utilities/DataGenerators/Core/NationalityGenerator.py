from robot.api.deco import keyword, library
import random
import json
from Libraries.Variables.Countries import NATIONALITIES


@library(scope="GLOBAL", auto_keywords=False, doc_format = 'ROBOT')
class NationalityGenerator:
    """
    Robot Framework library for generating random nationalities 
    from complete 195+ countries list (English + Arabic).
    Uses external countries_data.py for easy maintenance.
    """

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'
    ROBOT_LIBRARY_VERSION = '1.0.0'

    def __init__(self):
        self.nationalities = NATIONALITIES
    
    @keyword("Generate Random Nationality")
    def generate_random_nationality(self):
        """Generates random nationality from 195+ countries (English + Arabic dict).

        Arguments:
        No arguments.

        Returns:
        Dictionary with keys: ``english``, ``arabic``.

        Example:
        | ${result}= | Generate Random Nationality |
        """
        nationality = random.choice(self.nationalities)
        return {"english": nationality["en"], "arabic": nationality["ar"]}
    
    @keyword("Get All Nationalities Count")
    def get_all_nationalities_count(self):
        """Returns total count of available nationalities.

        Arguments:
        No arguments.

        Returns:
        Supported value(s) returned by the keyword.

        Example:
        | ${values}= | Get All Nationalities Count |
        """
        return len(self.nationalities)
    
    @keyword("Get Nationality By Index")
    def get_nationality_by_index(self, index):
        """Get specific nationality by 0-based index.

        Arguments:
        - ``index`` (required): Zero-based index value.

        Returns:
        Dictionary with keys: ``english``, ``arabic``.

        Example:
        | ${values}= | Get Nationality By Index | 0 |
        """
        idx = int(index) % len(self.nationalities)
        nationality = self.nationalities[idx]
        return {"english": nationality["en"], "arabic": nationality["ar"]}

    @keyword("Generate Dual Nationality")
    def generate_dual_nationality(self) -> list:
        """Generates two distinct nationalities (dual-citizen form testing).

        Arguments:
        No arguments.

        Returns:
            List of two nationality dictionaries.

        Example:
        | @{nats}= | Generate Dual Nationality |
        """
        first, second = random.sample(self.nationalities, 2)
        return [{"english": first["en"], "arabic": first["ar"]},
                {"english": second["en"], "arabic": second["ar"]}]

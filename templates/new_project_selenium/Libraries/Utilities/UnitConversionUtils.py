from robot.api.deco import keyword, library


@library(doc_format='ROBOT')
class UnitConversionUtils:
    """Unit conversion helpers for temperature, distance, weight and area."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_LIBRARY_VERSION = "1.0.0"

    @keyword("Convert Celsius To Fahrenheit")
    def convert_celsius_to_fahrenheit(self, celsius):
        """Converts Celsius to Fahrenheit.

        Arguments:
        - ``celsius`` (required): Temperature in degrees Celsius.

        Returns:
        Float temperature in degrees Fahrenheit.

        Example:
        | ${value}= | Convert Celsius To Fahrenheit | 25 |
        """
        return float(celsius) * 9.0 / 5.0 + 32.0

    @keyword("Convert Fahrenheit To Celsius")
    def convert_fahrenheit_to_celsius(self, fahrenheit):
        """Converts Fahrenheit to Celsius.

        Arguments:
        - ``fahrenheit`` (required): Temperature in degrees Fahrenheit.

        Returns:
        Float temperature in degrees Celsius.

        Example:
        | ${value}= | Convert Fahrenheit To Celsius | 77 |
        """
        return (float(fahrenheit) - 32.0) * 5.0 / 9.0

    @keyword("Convert Celsius To Kelvin")
    def convert_celsius_to_kelvin(self, celsius):
        """Converts Celsius to Kelvin.

        Arguments:
        - ``celsius`` (required): Temperature in degrees Celsius.

        Returns:
        Float temperature in Kelvin.

        Example:
        | ${value}= | Convert Celsius To Kelvin | 25 |
        """
        return float(celsius) + 273.15

    @keyword("Convert Kelvin To Celsius")
    def convert_kelvin_to_celsius(self, kelvin):
        """Converts Kelvin to Celsius.

        Arguments:
        - ``kelvin`` (required): Temperature in Kelvin.

        Returns:
        Float temperature in degrees Celsius.

        Example:
        | ${value}= | Convert Kelvin To Celsius | 298.15 |
        """
        return float(kelvin) - 273.15

    @keyword("Convert Kilometers To Miles")
    def convert_kilometers_to_miles(self, kilometers):
        """Converts kilometers to miles.

        Arguments:
        - ``kilometers`` (required): Distance in kilometers.

        Returns:
        Float distance in miles.

        Example:
        | ${value}= | Convert Kilometers To Miles | 10 |
        """
        return float(kilometers) * 0.6213711922

    @keyword("Convert Miles To Kilometers")
    def convert_miles_to_kilometers(self, miles):
        """Converts miles to kilometers.

        Arguments:
        - ``miles`` (required): Distance in miles.

        Returns:
        Float distance in kilometers.

        Example:
        | ${value}= | Convert Miles To Kilometers | 10 |
        """
        return float(miles) / 0.6213711922

    @keyword("Convert Kilograms To Pounds")
    def convert_kilograms_to_pounds(self, kilograms):
        """Converts kilograms to pounds.

        Arguments:
        - ``kilograms`` (required): Weight in kilograms.

        Returns:
        Float weight in pounds.

        Example:
        | ${value}= | Convert Kilograms To Pounds | 70 |
        """
        return float(kilograms) * 2.2046226218

    @keyword("Convert Pounds To Kilograms")
    def convert_pounds_to_kilograms(self, pounds):
        """Converts pounds to kilograms.

        Arguments:
        - ``pounds`` (required): Weight in pounds.

        Returns:
        Float weight in kilograms.

        Example:
        | ${value}= | Convert Pounds To Kilograms | 154.3 |
        """
        return float(pounds) / 2.2046226218

    @keyword("Convert Square Meters To Square Feet")
    def convert_square_meters_to_square_feet(self, square_meters):
        """Converts square meters to square feet.

        Arguments:
        - ``square_meters`` (required): Area in square meters.

        Returns:
        Float area in square feet.

        Example:
        | ${value}= | Convert Square Meters To Square Feet | 100 |
        """
        return float(square_meters) * 10.7639104167

    @keyword("Convert Square Feet To Square Meters")
    def convert_square_feet_to_square_meters(self, square_feet):
        """Converts square feet to square meters.

        Arguments:
        - ``square_feet`` (required): Area in square feet.

        Returns:
        Float area in square meters.

        Example:
        | ${value}= | Convert Square Feet To Square Meters | 1000 |
        """
        return float(square_feet) / 10.7639104167

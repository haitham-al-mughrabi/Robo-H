from robot.api import logger
from robot.api.deco import keyword, library
import re
import math


@library(doc_format = 'ROBOT')
class MathOperations:
    def __init__(self, force_return_type = None):
        """
        Initializes the MathOperations library.

        Args:
            force_return_type (str, optional): If specified, forces all operations to return this type.
                                              Valid values are 'int', 'float', 'str', or None (default).
        """
        self.force_return_type = force_return_type

    @keyword("Add Numbers")
    def add_numbers(self, num1, num2, return_type = None):
        """
        Adds two numbers.

        Arguments:
            num1         The first number.
            num2         The second number.
            return_type  Optional type for result. Valid values: 'int', 'float', 'str', or None (use default behavior).

        Returns the result of the addition with the specified type or same type as input when possible.
        """
        # Store original force_return_type
        original_force_type = self.force_return_type
        # Set temporary return type if specified
        if return_type:
            self.force_return_type = return_type
        original_types = [ type(num1), type(num2) ]
        num1, num2, target_type = self.convert_to_numbers_with_type(num1, num2)
        result = num1 + num2
        logger.info(f"Added {num1} and {num2}: {result}")

        # Convert to target type
        converted_result = self.convert_result_to_target_type(result, target_type, original_types)

        # Restore original force_return_type if temporary was set
        if return_type:
            self.force_return_type = original_force_type

        return converted_result

    @keyword("Subtract Numbers")
    def subtract_numbers(self, num1, num2, return_type = None):
        """
        Subtracts the second number from the first number.

        Arguments:
            num1         The first number.
            num2         The second number.
            return_type  Optional type for result. Valid values: 'int', 'float', 'str', or None (use default behavior).

        Returns the result of the subtraction with the specified type or same type as input when possible.
        """
        # Store original force_return_type
        original_force_type = self.force_return_type
        # Set temporary return type if specified
        if return_type:
            self.force_return_type = return_type

        original_types = [ type(num1), type(num2) ]
        num1, num2, target_type = self.convert_to_numbers_with_type(num1, num2)
        result = num1 - num2
        logger.info(f"Subtracted {num2} from {num1}: {result}")

        # Convert to target type
        converted_result = self.convert_result_to_target_type(result, target_type, original_types)

        # Restore original force_return_type if temporary was set
        if return_type:
            self.force_return_type = original_force_type

        return converted_result

    @keyword("Multiply Numbers")
    def multiply_numbers(self, num1, num2, return_type = None):
        """
        Multiplies two numbers.

        Arguments:
            num1         The first number.
            num2         The second number.
            return_type  Optional type for result. Valid values: 'int', 'float', 'str', or None (use default behavior).

        Returns the result of the multiplication with the specified type or same type as input when possible.
        """
        # Store original force_return_type
        original_force_type = self.force_return_type
        # Set temporary return type if specified
        if return_type:
            self.force_return_type = return_type

        original_types = [ type(num1), type(num2) ]
        num1, num2, target_type = self.convert_to_numbers_with_type(num1, num2)
        result = num1 * num2
        logger.info(f"Multiplied {num1} and {num2}: {result}")

        # Convert to target type
        converted_result = self.convert_result_to_target_type(result, target_type, original_types)

        # Restore original force_return_type if temporary was set
        if return_type:
            self.force_return_type = original_force_type

        return converted_result

    @keyword("Divide Numbers")
    def divide_numbers(self, num1, num2, return_type = None):
        """
        Divides the first number by the second number.

        Arguments:
            num1         The first number.
            num2         The second number.
            return_type  Optional type for result. Valid values: 'int', 'float', 'str', or None (use default behavior).

        Returns the result of the division with the specified type or same type as input when possible.
        """
        # Store original force_return_type
        original_force_type = self.force_return_type
        # Set temporary return type if specified
        if return_type:
            self.force_return_type = return_type

        original_types = [ type(num1), type(num2) ]
        num1, num2, target_type = self.convert_to_numbers_with_type(num1, num2)
        if num2 == 0:
            raise ValueError("Division by zero is not allowed.")
        result = num1 / num2
        logger.info(f"Divided {num1} by {num2}: {result}")

        # Convert to target type
        converted_result = self.convert_result_to_target_type(result, target_type, original_types)

        # Restore original force_return_type if temporary was set
        if return_type:
            self.force_return_type = original_force_type

        return converted_result

    @keyword("Toggle Sign")
    def toggle_sign(self, num, return_type = None):
        """
        Toggles the sign of a number (positive to negative or vice versa).

        Arguments:
            num          The number to toggle.
            return_type  Optional type for result. Valid values: 'int', 'float', 'str', or None (use default behavior).

        Returns the number with toggled sign with the specified type or same type as input when possible.
        """
        # Store original force_return_type
        original_force_type = self.force_return_type
        # Set temporary return type if specified
        if return_type:
            self.force_return_type = return_type

        original_type = type(num)
        num, _ = self.convert_to_number_with_type(num)
        result = -num
        logger.info(f"Toggled sign of {num}: {result}")

        # Convert to target type
        converted_result = self.convert_result_to_target_type(result, None, [ original_type ])

        # Restore original force_return_type if temporary was set
        if return_type:
            self.force_return_type = original_force_type

        return converted_result

    @keyword("Format Decimal To Fixed Integer")
    def format_decimal_to_fixed_integer(self, num, decimal_places = 0):
        """
        Formats a decimal number to a fixed integer.

        Arguments:
            num              The number to format.
            decimal_places   The number of decimal places to round to.

        Returns the formatted integer.
        """
        num, _ = self.convert_to_number_with_type(num)
        result = int(round(num, decimal_places))
        logger.info(f"Formatted {num} to fixed integer: {result}")
        return result

    @keyword("Format Fixed Number To Decimal")
    def format_fixed_number_to_decimal(self, num, decimal_places = 2):
        """
        Formats a fixed number to a decimal.

        Arguments:
            num              The number to format.
            decimal_places   The number of decimal places to round to.

        Returns the formatted decimal.
        """
        num, _ = self.convert_to_number_with_type(num)
        result = round(float(num), decimal_places)
        logger.info(f"Formatted {num} to decimal: {result}")
        return result

    @keyword("Division Remainder")
    def division_remainder(self, num1, num2, return_type = None):
        """
        Returns the remainder of dividing the first number by the second number.

        Arguments:
            num1         The first number.
            num2         The second number.
            return_type  Optional type for result. Valid values: 'int', 'float', 'str', or None (use default behavior).

        Returns the remainder of the division with the specified type or same type as input when possible.
        """
        # Store original force_return_type
        original_force_type = self.force_return_type
        # Set temporary return type if specified
        if return_type:
            self.force_return_type = return_type

        original_types = [ type(num1), type(num2) ]
        num1, num2, target_type = self.convert_to_numbers_with_type(num1, num2)
        if num2 == 0:
            raise ValueError("Division by zero is not allowed.")
        result = num1 % num2
        logger.info(f"Remainder of {num1} divided by {num2}: {result}")

        # Convert to target type
        converted_result = self.convert_result_to_target_type(result, target_type, original_types)

        # Restore original force_return_type if temporary was set
        if return_type:
            self.force_return_type = original_force_type

        return converted_result

    @keyword("Evaluate Expression")
    def evaluate_expression(self, expression):
        """
        Evaluates a mathematical or logical expression following standard rules.

        Arguments:
            expression    The expression to evaluate (e.g., "7+8*5 > 40" or "10 < 20 and 5 == 5").

        Returns the result of the evaluated expression (boolean for logical expressions, numeric for mathematical expressions).
        """
        # Validate the expression to ensure it only contains numbers, operators, and spaces
        if not self.is_valid_expression(expression):
            raise ValueError(f"Invalid expression: {expression}")

        try:
            # Evaluate the expression using Python's built-in eval()
            result = eval(expression)
            logger.info(f"Evaluated expression '{expression}': {result}")

            # Try to maintain type consistency if result is numeric
            if isinstance(result, (int, float)) and not isinstance(result, bool):
                # Try to convert to int if it's a whole number
                if result == int(result):
                    result = int(result)

            return result
        except Exception as e:
            logger.error(f"Failed to evaluate expression: {e}")
            raise ValueError(f"Failed to evaluate expression: {e}")

    def is_valid_expression(self, expression):
        """
        Validates the expression to ensure it only contains numbers, operators, and spaces.

        Args:
            expression (str): The expression to validate.

        Returns:
            bool: True if the expression is valid, otherwise False.
        """
        # Regular expression to match valid mathematical and logical expressions
        pattern = r"^[\d\s\+\-\*\/\.\(\)<>=!&|]+$"
        return bool(re.match(pattern, expression))

    def convert_to_numbers_with_type(self, num1, num2):
        """
        Converts two inputs to numbers while tracking original types.

        Args:
            num1: The first input.
            num2: The second input.

        Returns:
            tuple: Two numbers and target type.
        """
        num1_val, num1_type = self.convert_to_number_with_type(num1)
        num2_val, num2_type = self.convert_to_number_with_type(num2)

        # Determine target type (precedence: float > int > str)
        if float in [ num1_type, num2_type ]:
            target_type = float
        else:
            target_type = int

        return num1_val, num2_val, target_type

    def convert_to_number_with_type(self, num):
        """
        Converts an input to a number while tracking original type.

        Args:
            num: The input to convert.

        Returns:
            tuple: The converted number and its original type.
        """
        if isinstance(num, str):
            try:
                # Handle decimal numbers
                if "." in num:
                    return float(num), float
                else:
                    # Use regular int() without base specification but first make
                    # sure we strip any leading zeros to avoid octal interpretation
                    cleaned_num = num.lstrip('0')
                    # If it was all zeros, return 0
                    if not cleaned_num:
                        return 0, int
                    return int(cleaned_num), int
            except ValueError as e:
                raise ValueError(f"Could not convert string '{num}' to a number: {str(e)}")
        elif isinstance(num, int):
            return num, int
        elif isinstance(num, float):
            return num, float
        else:
            raise ValueError(f"Invalid input type: {type(num)}")

    def convert_result_to_target_type(self, result, target_type, original_types):
        """
        Converts the result to the most appropriate type based on inputs.

        Args:
            result: The calculation result.
            target_type: The target numeric type (int or float).
            original_types: List of original input types.

        Returns:
            The result converted to the appropriate type.
        """
        # First check if force_return_type is set
        if self.force_return_type:
            if self.force_return_type == 'int':
                return int(result) if result == int(result) else int(round(result))
            elif self.force_return_type == 'float':
                return float(result)
            elif self.force_return_type == 'str':
                # For strings, avoid decimal point if it's a whole number
                if result == int(result):
                    return str(int(result))
                return str(result)

        # Check if result is a whole number
        is_whole_number = result == int(result)

        # If all inputs were strings
        if all(t == str for t in original_types):
            # If it's a whole number, return string without decimal
            if is_whole_number:
                return str(int(result))
            return str(result)

        # If result is a whole number, prefer int representation
        if is_whole_number:
            # Even for division which normally returns float, convert to int
            return int(result)

        # If one of the inputs was a float, or the result cannot be expressed as an int
        if float in original_types or target_type == float:
            return float(result)

        # Default to int for whole numbers (should not reach here if above logic is correct)
        return int(result) if is_whole_number else float(result)

    def convert_to_number(self, num):
        """
        Legacy method for backward compatibility.

        Args:
            num: The input to convert.

        Returns:
            The converted number.
        """
        val, _ = self.convert_to_number_with_type(num)
        return val

    def convert_to_numbers(self, num1, num2):
        """
        Legacy method for backward compatibility.

        Args:
            num1: The first input.
            num2: The second input.

        Returns:
            tuple: Two converted numbers.
        """
        n1, n2, _ = self.convert_to_numbers_with_type(num1, num2)
        return n1, n2

    @keyword("Convert Decimal To Binary")
    def convert_decimal_to_binary(self, value):
        """Converts a base-10 integer to a binary string.

        Arguments:
        - ``value`` (required): Base-10 integer value or numeric string.

        Returns:
        Binary string without the ``0b`` prefix.

        Example:
        | ${bin}= | Convert Decimal To Binary | 10 |
        """
        return format(int(float(str(value).strip())), "b")

    @keyword("Convert Binary To Decimal")
    def convert_binary_to_decimal(self, value):
        """Converts a binary string to a base-10 integer.

        Arguments:
        - ``value`` (required): Binary string, optionally prefixed with ``0b``.

        Returns:
        Base-10 integer.

        Example:
        | ${dec}= | Convert Binary To Decimal | 1010 |
        """
        text = str(value).strip().replace(" ", "").removeprefix("0b").removeprefix("0B")
        return int(text, 2)

    @keyword("Convert Decimal To Hex")
    def convert_decimal_to_hex(self, value, uppercase=False):
        """Converts a base-10 integer to a hexadecimal string.

        Arguments:
        - ``value`` (required): Base-10 integer value or numeric string.
        - ``uppercase`` (default ``False``): Return uppercase hex digits when ``True``.

        Returns:
        Hexadecimal string without the ``0x`` prefix.

        Example:
        | ${hex}= | Convert Decimal To Hex | 255 |
        """
        text = format(int(float(str(value).strip())), "X" if self._is_true(uppercase) else "x")
        return text

    @keyword("Convert Hex To Decimal")
    def convert_hex_to_decimal(self, value):
        """Converts a hexadecimal string to a base-10 integer.

        Arguments:
        - ``value`` (required): Hexadecimal string, optionally prefixed with ``0x``.

        Returns:
        Base-10 integer.

        Example:
        | ${dec}= | Convert Hex To Decimal | ff |
        """
        text = str(value).strip().replace(" ", "").removeprefix("0x").removeprefix("0X")
        return int(text, 16)

    @keyword("Convert Decimal To Octal")
    def convert_decimal_to_octal(self, value):
        """Converts a base-10 integer to an octal string.

        Arguments:
        - ``value`` (required): Base-10 integer value or numeric string.

        Returns:
        Octal string without the ``0o`` prefix.

        Example:
        | ${octal}= | Convert Decimal To Octal | 64 |
        """
        return format(int(float(str(value).strip())), "o")

    @keyword("Convert Octal To Decimal")
    def convert_octal_to_decimal(self, value):
        """Converts an octal string to a base-10 integer.

        Arguments:
        - ``value`` (required): Octal string, optionally prefixed with ``0o``.

        Returns:
        Base-10 integer.

        Example:
        | ${dec}= | Convert Octal To Decimal | 100 |
        """
        text = str(value).strip().replace(" ", "").removeprefix("0o").removeprefix("0O")
        return int(text, 8)

    @keyword("Convert Number To Roman")
    def convert_number_to_roman(self, value):
        """Converts an integer from 1 to 3999 to a Roman numeral.

        Arguments:
        - ``value`` (required): Integer in the range 1-3999.

        Returns:
        Uppercase Roman numeral string.

        Example:
        | ${roman}= | Convert Number To Roman | 2025 |
        """
        number = int(float(str(value).strip()))
        if number < 1 or number > 3999:
            raise ValueError("Number must be between 1 and 3999")
        pairs = [(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),(100,"C"),(90,"XC"),(50,"L"),(40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]
        out = []
        for arabic, roman in pairs:
            while number >= arabic:
                out.append(roman)
                number -= arabic
        return "".join(out)

    @keyword("Convert Roman To Number")
    def convert_roman_to_number(self, value):
        """Converts a Roman numeral string to an integer.

        Arguments:
        - ``value`` (required): Roman numeral text.

        Returns:
        Integer value.

        Example:
        | ${number}= | Convert Roman To Number | MMXXV |
        """
        text = str(value).strip().upper()
        if not text:
            raise ValueError("Roman numeral cannot be empty")
        values = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        total = 0
        prev = 0
        for char in reversed(text):
            if char not in values:
                raise ValueError(f"Invalid Roman numeral character: {char}")
            current = values[char]
            total = total - current if current < prev else total + current
            prev = current
        return total

    @keyword("Round Number")
    def round_number(self, value, decimal_places=None):
        """Rounds a number to an integer or fixed decimal places.

        Arguments:
        - ``value`` (required): Number to round.
        - ``decimal_places`` (default ``None``): Optional number of decimal places; returns an integer when omitted.

        Returns:
        Rounded integer or float.

        Example:
        | ${rounded}= | Round Number | 12.345 | 2 |
        """
        number = float(str(value).strip())
        if decimal_places is None or str(decimal_places).strip() == "":
            return int(round(number))
        return round(number, int(decimal_places))

    @keyword("Round Number Up")
    def round_number_up(self, value):
        """Rounds a number up to the nearest integer (ceiling).

        Arguments:
        - ``value`` (required): Number to round up.

        Returns:
        Ceiling integer.

        Example:
        | ${value}= | Round Number Up | 4.1 |
        """
        return int(math.ceil(float(str(value).strip())))

    @keyword("Round Number Down")
    def round_number_down(self, value):
        """Rounds a number down to the nearest integer (floor).

        Arguments:
        - ``value`` (required): Number to round down.

        Returns:
        Floor integer.

        Example:
        | ${value}= | Round Number Down | 4.9 |
        """
        return int(math.floor(float(str(value).strip())))

    @staticmethod
    def _is_true(value):
        return str(value).strip().lower() in ("1", "true", "yes", "on")

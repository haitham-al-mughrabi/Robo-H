from robot.api.deco import keyword, library
from collections import defaultdict
from json import dumps, loads
import csv
import io
import xml.etree.ElementTree as ET


@library(doc_format='ROBOT')
class DataStructure:
    @keyword("Update Or Create Dictionary")
    def update_or_create_dict(self, base_dict=None, reference_dict=None, *args, **kwargs):
        """
        Creates or updates a dictionary based on a reference dictionary.

        Arguments:
        - base_dict (dict, optional): A dictionary that serves as the base.
        - reference_dict (dict, optional): A dictionary whose keys will be used as a template for updating.
        - *args (dict): Additional dictionaries to merge into base_dict.
        - **kwargs: Key-value pairs to be added or updated.

        Returns:
        - A merged dictionary with updated values.
        """

        # Validate or initialize base dictionary
        if base_dict is None:
            base_dict = {}
        elif not isinstance(base_dict, dict):
            raise ValueError("First argument (base_dict) must be a dictionary or None.")
        else:
            base_dict = base_dict.copy()  # Prevent modification of original dictionary

        # Merge reference dictionary into base_dict (if provided)
        if reference_dict:
            if not isinstance(reference_dict, dict):
                raise ValueError("Reference dictionary must be a valid dictionary.")
            base_dict = self._deep_merge(base_dict, reference_dict)

        # Merge dictionaries from *args
        for arg in args:
            if not isinstance(arg, dict):
                raise ValueError("All arguments in *args must be dictionaries.")
            base_dict = self._deep_merge(base_dict, arg)

        # Merge keyword arguments into dictionary
        base_dict.update(kwargs)

        return base_dict

    def _deep_merge(self, dict1, dict2):
        """Recursively merges two dictionaries, preserving nested structures."""
        for key, value in dict2.items():
            # Convert numeric values properly
            if key in dict1:
                dict1[key] = self._convert_type(dict1[key], value)
            else:
                dict1[key] = value
        return dict1

    def _convert_type(self, existing_value, new_value):
        """Ensures type consistency between old and new values."""
        if isinstance(existing_value, int) and isinstance(new_value, str):
            try:
                return int(new_value)  # Convert string numbers to int
            except ValueError:
                return new_value  # Keep as is if conversion fails
        return new_value

    @keyword("Create New Tuple")
    def py_tuple(self, *args):
        """
        Create a python tuple
        :param args:
        :return:
        """
        return tuple(args)

    @keyword("Check Item In Tuple")
    def check_item_in_tuple(self, pytuple: tuple, item: any) -> bool:
        """
        Check if the passed item in the provided pytuple
        :param pytuple:
        :param item:
        :return:
        """
        if item in pytuple:
            return True
        else:
            return False

    @keyword("Update Item In Tuple")
    def update_tuple(self, pytuple: tuple, item_index: int, new_value: any) -> tuple:
        """
        Change Value In An Exists Tuple
        :param pytuple:
        :param item_index:
        :param new_value:
        :return:
        """
        converted_tuple = list(pytuple)
        converted_tuple[item_index] = new_value
        pytuple = self.py_tuple(*converted_tuple)
        return pytuple

    @keyword("Append To Tuple")
    def append_to_tuple(self, pytuple: tuple, new_value: any) -> tuple:
        """
        Add New Item To An Existing Tuple
        :param pytuple:
        :param new_value:
        :return:
        """
        converted_tuple = list(pytuple)
        converted_tuple.append(new_value)
        pytuple = self.py_tuple(*converted_tuple)
        return pytuple

    @keyword("Count Item Occurrence In Tuple")
    def count_items_in_tuple(self, pytuple: tuple, item: any) -> int:
        """
        Count Item Occurrence In Tuple
        :param pytuple:
        :param item:
        :return:
        """
        return pytuple.count(item)

    @keyword("Remove Item From Tuple")
    def remove_item_from_tuple(self, pytuple: tuple, item: any):
        """
        Remove Item From Tuple
        :param pytuple:
        :param item:
        :return:
        """
        converted_tuple = list(pytuple)
        converted_tuple.remove(item)
        pytuple = self.py_tuple(*converted_tuple)
        return pytuple

    @keyword("Create New Set")
    def py_set(self, *args):
        """
        Create a Python set
        :param args:
        :return:
        """
        return set(args)

    @keyword("Check Item In Set")
    def check_item_in_set(self, pyset: set, item: any) -> bool:
        """
        Check if the passed item is in the provided pyset
        :param pyset:
        :param item:
        :return:
        """
        return item in pyset

    @keyword("Update Item In Set")
    def update_set(self, pyset: set, old_value: any, new_value: any) -> set:
        """
        Change value in an existing set
        :param pyset:
        :param old_value:
        :param new_value:
        :return:
        """
        pyset.discard(old_value)
        pyset.add(new_value)
        return pyset

    @keyword("Add To Set")
    def add_to_set(self, pyset: set, new_value: any) -> set:
        """
        Add new item to an existing set
        :param pyset:
        :param new_value:
        :return:
        """
        pyset.add(new_value)
        return pyset

    @keyword("Remove Item From Set")
    def remove_item_from_set(self, pyset: set, item: any) -> set:
        """
        Remove item from set
        :param pyset:
        :param item:
        :return:
        """
        pyset.discard(item)
        return pyset

    @keyword(name="Create New PyList")
    def create_new_pylist(self, *args):
        """
        Create a Python list from the given arguments.

        :param args: Any number of arguments to be included in the list.
        :return: A Python list containing the provided arguments.
        """
        return list(args)

    @keyword(name="Add To PyList")
    def add_to_pylist(self, pylist_instance: list, *args):
        """
            Adds the provided arguments to a base list or creates a new list if none is provided.

            :param pylist_instance: An existing list to which items will be added (optional).
            :param args: Additional items to be added to the list.
            :return: The updated list with the added items.
            """
        # If no base list is provided, initialize an empty list
        if pylist_instance is None:
            pylist_instance = []

        # Add the provided arguments to the list
        pylist_instance.extend(args)

    @keyword("Clean List")
    def clean_pylist(self, list_instance):
        list_instance.clear()
        return list_instance

    @keyword("Clean Dictionary")
    def clean_pydict(self, dictionary_instance):
        dictionary_instance.clear()
        return dictionary_instance

    @keyword("Convert PyDict To JSON Object")
    def convert_dict_to_json(self, dict_object: dict) -> str:
        json_object = dumps(dict_object)
        return json_object

    @keyword("Convert JSON String Object To PyDict")
    def convert_json_to_dict(self, json_string_object: str) -> dict:
        dict_object = loads(json_string_object)
        return dict_object

    @keyword("Remove Key From Dict List")
    def remove_key_from_dict_list(self, dict_list, key_name):
        """
        Removes a specific key from each dictionary in a list.

        Args:
            dict_list (list): List of dictionaries to process
            key_name (str): Key to remove from each dictionary

        Returns:
            list: New list with dictionaries where the specified key has been removed
        """
        result_list = [ ]

        for item in dict_list:
            # Create a copy to avoid modifying the original dictionary
            item_copy = item.copy()

            # Remove the key if it exists
            if key_name in item_copy:
                item_copy.pop(key_name)

            result_list.append(item_copy)

        return result_list

    @keyword("Convert JSON String To Pretty JSON")
    def convert_json_to_pretty_json(self, json_string, indent=2, sort_keys=False):
        """Reformats a JSON string with indentation.

        Arguments:
        - ``json_string`` (required): JSON text to reformat.
        - ``indent`` (default ``2``): Number of spaces per indentation level.
        - ``sort_keys`` (default ``False``): Sort object keys alphabetically when ``True``.

        Returns:
        Pretty-printed JSON string.

        Example:
        | ${pretty}= | Convert JSON String To Pretty JSON | {"a":1} | 2 |
        """
        return dumps(loads(str(json_string)), indent=int(indent), sort_keys=bool(sort_keys), ensure_ascii=False)

    @keyword("Convert JSON String To Minified JSON")
    def convert_json_to_minified_json(self, json_string):
        """Reformats a JSON string with no extra whitespace.

        Arguments:
        - ``json_string`` (required): JSON text to minify.

        Returns:
        Minified JSON string.

        Example:
        | ${minified}= | Convert JSON String To Minified JSON | {"a": 1} |
        """
        return dumps(loads(str(json_string)), separators=(",", ":"), ensure_ascii=False)

    @keyword("Validate JSON String")
    def validate_json_string(self, json_string):
        """Checks whether text is valid JSON.

        Arguments:
        - ``json_string`` (required): Text to validate.

        Returns:
        Boolean ``True`` when valid JSON, otherwise ``False``.

        Example:
        | ${valid}= | Validate JSON String | {"a": 1} |
        """
        try:
            loads(str(json_string))
            return True
        except (ValueError, TypeError):
            return False

    @keyword("Convert CSV String To List Of Dictionaries")
    def convert_csv_to_list_of_dicts(self, csv_string, delimiter=","):
        """Parses CSV text into a list of dictionaries using the header row.

        Arguments:
        - ``csv_string`` (required): CSV text including a header row.
        - ``delimiter`` (default ``','``): Field delimiter character.

        Returns:
        List of row dictionaries.

        Example:
        | ${rows}= | Convert CSV String To List Of Dictionaries | name,age\\nAli,30 |
        """
        return list(csv.DictReader(io.StringIO(str(csv_string)), delimiter=str(delimiter)))

    @keyword("Convert List Of Dictionaries To CSV String")
    def convert_list_of_dicts_to_csv(self, rows, fieldnames=None, delimiter=","):
        """Serializes a list of dictionaries into CSV text.

        Arguments:
        - ``rows`` (required): List or iterable of row dictionaries.
        - ``fieldnames`` (default ``None``): Optional column order; defaults to keys of the first row.
        - ``delimiter`` (default ``','``): Field delimiter character.

        Returns:
        CSV string with header row.

        Example:
        | ${csv}= | Convert List Of Dictionaries To CSV String | ${ROWS} |
        """
        row_list = list(rows)
        if not row_list:
            return ""
        fields = list(fieldnames) if fieldnames else list(row_list[0].keys())
        out = io.StringIO()
        writer = csv.DictWriter(out, fieldnames=fields, delimiter=str(delimiter), lineterminator="\n", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(row_list)
        return out.getvalue()

    @staticmethod
    def _xml_element_to_value(element):
        value = {}
        if element.attrib:
            for attr_name, attr_value in element.attrib.items():
                value[f"@{attr_name}"] = str(attr_value)
        text = (element.text or "").strip()
        children = list(element)
        if children:
            for child in children:
                child_value = DataStructure._xml_element_to_value(child)
                if child.tag in value:
                    if not isinstance(value[child.tag], list):
                        value[child.tag] = [value[child.tag]]
                    value[child.tag].append(child_value)
                else:
                    value[child.tag] = child_value
            if text:
                value["#text"] = text
            return value
        if text:
            if value:
                value["#text"] = text
                return value
            return text
        return value

    @keyword("Convert XML String To Dictionary")
    def convert_xml_to_dictionary(self, xml_string):
        """Parses XML text into a nested dictionary keyed by the root tag.

        Arguments:
        - ``xml_string`` (required): XML text to parse.

        Returns:
        Dictionary with the root element tag as its single key.

        Example:
        | ${data}= | Convert XML String To Dictionary | <root><name>Ali</name></root> |
        """
        root = ET.fromstring(str(xml_string).strip())
        return {root.tag: self._xml_element_to_value(root)}

    @staticmethod
    def _append_xml_value(parent, tag, value):
        if isinstance(value, list):
            for item in value:
                DataStructure._append_xml_value(parent, tag, item)
            return
        child = ET.SubElement(parent, str(tag))
        if isinstance(value, dict):
            for key, item in value.items():
                if str(key).startswith("@"):
                    child.set(str(key)[1:], str(item))
                elif str(key) == "#text":
                    child.text = str(item)
                else:
                    DataStructure._append_xml_value(child, key, item)
        elif value is not None:
            child.text = str(value)

    @keyword("Convert Dictionary To XML String")
    def convert_dictionary_to_xml(self, data, root_tag=None):
        """Serializes a dictionary into XML text.

        Arguments:
        - ``data`` (required): Dictionary using ``@attribute``, ``#text`` and child-tag keys; a single root-key wrapper is also accepted.
        - ``root_tag`` (default ``None``): Optional root tag when ``data`` represents the root content instead of a root wrapper.

        Returns:
        XML string.

        Example:
        | ${xml}= | Convert Dictionary To XML String | {"root": {"name": "Ali"}} |
        """
        if not isinstance(data, dict):
            raise ValueError("XML data must be a dictionary")
        if root_tag is None:
            if len(data) != 1:
                raise ValueError("Provide root_tag or a dictionary with exactly one root key")
            tag, content = next(iter(data.items()))
        else:
            tag, content = str(root_tag), data
        root = ET.Element(str(tag))
        if isinstance(content, dict):
            for key, item in content.items():
                if str(key).startswith("@"):
                    root.set(str(key)[1:], str(item))
                elif str(key) == "#text":
                    root.text = str(item)
                else:
                    self._append_xml_value(root, key, item)
        elif content is not None:
            root.text = str(content)
        return ET.tostring(root, encoding="unicode")

    @keyword("Convert YAML String To Dictionary")
    def convert_yaml_to_dictionary(self, yaml_string):
        """Parses YAML text into a Python dictionary or list.

        Arguments:
        - ``yaml_string`` (required): YAML text to parse.

        Returns:
        Parsed Python object (usually a dictionary).

        Example:
        | ${data}= | Convert YAML String To Dictionary | name: Ali\\nage: 30 |
        """
        try:
            import yaml
        except ImportError as exc:
            raise ImportError("PyYAML is required for YAML conversion keywords") from exc
        return yaml.safe_load(str(yaml_string))

    @keyword("Convert Dictionary To YAML String")
    def convert_dictionary_to_yaml(self, data, sort_keys=False):
        """Serializes a Python dictionary or list into YAML text.

        Arguments:
        - ``data`` (required): Dictionary or list to serialize.
        - ``sort_keys`` (default ``False``): Sort keys alphabetically when ``True``.

        Returns:
        YAML string.

        Example:
        | ${yaml}= | Convert Dictionary To YAML String | {"name": "Ali"} |
        """
        try:
            import yaml
        except ImportError as exc:
            raise ImportError("PyYAML is required for YAML conversion keywords") from exc
        return yaml.safe_dump(data, sort_keys=bool(sort_keys), allow_unicode=True, default_flow_style=False)

import json
import unittest
import xml.etree.ElementTree as ET

from hello_world.formater import (
    format_to_json,
    format_to_xml,
    plain_text,
    plain_text_lower_case,
    plain_text_upper_case,
)


class TestFormater(unittest.TestCase):

    def test_plain_text(self):
        result = plain_text("Hello World!", "Dorian")
        self.assertEqual(result, "Dorian Hello World!")

    def test_plain_text_upper_case(self):
        result = plain_text_upper_case("hello world!", "dorian")
        self.assertEqual(result, "DORIAN HELLO WORLD!")

    def test_plain_text_lower_case(self):
        result = plain_text_lower_case("HELLO WORLD!", "DORIAN")
        self.assertEqual(result, "dorian hello world!")

    def test_format_to_json(self):
        result = format_to_json('Hello "World"', "Dorian")
        data = json.loads(result)

        self.assertEqual(data["imie"], "Dorian")
        self.assertEqual(data["msg"], 'Hello "World"')

    def test_format_to_xml(self):
        result = format_to_xml("Hello World!", "Dorian")

        expected = (
            "<greetings>"
            "<name>Dorian</name>"
            "<msg>Hello World!</msg>"
            "</greetings>"
        )

        self.assertEqual(result, expected)

    def test_format_to_xml_special_characters(self):
        result = format_to_xml("Tom & Jerry", "Dorian")

        root = ET.fromstring(result)

        self.assertEqual(root.find("name").text, "Dorian")
        self.assertEqual(root.find("msg").text, "Tom & Jerry")


if __name__ == "__main__":
    unittest.main()

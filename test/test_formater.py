from hello_world.formater import format_to_json,  format_to_xml
import json

from hello_world.formater import plain_text_upper_case
import unittest


class TestFormater(unittest.TestCase):
    def test_plain_uppercase(self):
        r = plain_text_upper_case("wwww", "EEEMSG")
        name = r.split(" ")[0]
        msg = r.split(" ")[1]
        self.assertTrue(name.isupper())
        self.assertTrue(msg.isupper())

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

import unittest
import json
from hello_world import app
from hello_world.formater import SUPPORTED


class FlaskrTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.app = app.test_client()

    def test_outputs(self):
        rv = self.app.get('/outputs')
        self.assertIn(', '.join(SUPPORTED).encode(), rv.data)

    def test_msg_with_output(self):
        rv = self.app.get('/?output=json')
        data = json.loads(rv.data)

        self.assertEqual(data["imie"], "moje_imie")
        self.assertEqual(data["msg"], "Hello World!")

    def test_custom_name(self):
        rv = self.app.get('/?name=apolonia&output=json')
        data = json.loads(rv.data)
        self.assertEqual(data["imie"], "apolonia")
        self.assertEqual(data["msg"], "Hello World!")

import json
import unittest
from lambda_function import FALLBACK, lambda_handler, reply

class Tests(unittest.TestCase):
    def test_greeting(self):
        self.assertIn("Welcome", reply("Hi"))

    def test_hours_with_punctuation_and_caps(self):
        self.assertIn("8 AM", reply("When do you open?"))

    def test_menu_ignores_stop_words(self):
        self.assertIn("coffee", reply("what is the menu").lower())

    def test_unknown_question(self):
        self.assertEqual(reply("can I fly a kite"), FALLBACK)

    def test_handler_ok_and_bad_input(self):
        ok = lambda_handler({"body": json.dumps({"message": "bye"})}, None)
        self.assertEqual(ok["statusCode"], 200)
        for bad in ["not json", json.dumps({"message": ""}), json.dumps([1])]:
            self.assertEqual(lambda_handler({"body": bad}, None)["statusCode"], 400)

if __name__ == "__main__":
    unittest.main()

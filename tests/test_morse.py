import unittest
from morse import text_to_morse, morse_to_text


class TestMorseTranslator(unittest.TestCase):

    def test_text_to_morse(self):
        self.assertEqual(
            text_to_morse("SOS"),
            "... --- ..."
        )

    def test_morse_to_text(self):
        self.assertEqual(
            morse_to_text("... --- ..."),
            "SOS"
        )

    def test_text_to_morse_with_spaces(self):
        self.assertEqual(
            text_to_morse("HELLO WORLD"),
            ".... . .-.. .-.. --- / .-- --- .-. .-.. -.."
        )

    def test_morse_to_text_with_spaces(self):
        self.assertEqual(
            morse_to_text(".... . .-.. .-.. --- / .-- --- .-. .-.. -.."),
            "HELLO WORLD"
        )

    def test_empty_input(self):
        self.assertEqual(text_to_morse(""), "")
        self.assertEqual(morse_to_text(""), "")

    def test_unsupported_character(self):
        with self.assertRaises(ValueError):
            text_to_morse("HELLO!")

    def test_unknown_morse_code(self):
        with self.assertRaises(ValueError):
            morse_to_text("........")
if __name__ == "__main__":
    unittest.main()
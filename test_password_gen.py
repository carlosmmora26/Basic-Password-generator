import unittest
import string
from password_gen import get_character_set, generate_password

class TestPasswordGen(unittest.TestCase):

    def test_get_character_set_defaults(self):
        charset = get_character_set()
        expected = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
        self.assertEqual(len(charset), len(expected))
        self.assertEqual(set(charset), set(expected))

    def test_get_character_set_only_lower(self):
        charset = get_character_set(lower=True, upper=False, digits=False, symbols=False)
        self.assertEqual(charset, string.ascii_lowercase)

    def test_get_character_set_exclude_ambiguous(self):
        charset = get_character_set(exclude_ambiguous=True)
        ambiguous = "il1Lo0O"
        for char in ambiguous:
            self.assertNotIn(char, charset)

    def test_get_character_set_empty_error(self):
        with self.assertRaises(ValueError):
            get_character_set(lower=False, upper=False, digits=False, symbols=False)

    def test_generate_password_length(self):
        length = 20
        charset = get_character_set()
        password = generate_password(length, charset)
        self.assertEqual(len(password), length)

    def test_generate_password_charset_error(self):
        with self.assertRaises(ValueError):
            generate_password(16, "")

if __name__ == "__main__":
    unittest.main()

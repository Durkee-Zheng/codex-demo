import unittest

from hello import hello


class HelloTests(unittest.TestCase):
    def test_greeting(self):
        self.assertEqual(hello("Codex"), "Hello, Codex!")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            hello("")


if __name__ == "__main__":
    unittest.main()

import unittest

from textlens import analyze


class TestCore(unittest.TestCase):
    TEXT = "DevOps is fun. Git makes teamwork easy!"

    def test_words(self):
        self.assertEqual(analyze("words", self.TEXT), 7)

    def test_chars(self):
        self.assertEqual(analyze("chars", "ab c"), 4)

    def test_sentences(self):
        self.assertEqual(analyze("sentences", self.TEXT), 2)

    def test_top_word(self):
        self.assertEqual(analyze("topword", "git push git pull"), "git")

    def test_reading_time(self):
        self.assertEqual(analyze("readtime", "word " * 100), 0.5)

    def test_vowels(self):
        self.assertEqual(analyze("vowels", "DevOps"), 2)

    def test_longest(self):
        self.assertEqual(analyze("longest", "git is awesome"), "awesome")

    def test_unknown(self):
        with self.assertRaises(ValueError):
            analyze("bogus", self.TEXT)


if __name__ == "__main__":
    unittest.main()

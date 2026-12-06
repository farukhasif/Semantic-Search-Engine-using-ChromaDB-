import unittest

from src.chunking import recursive_split


class TestChunking(unittest.TestCase):

    def test_empty_text(self):
        self.assertEqual(recursive_split(""), [])
        self.assertEqual(recursive_split("   \n\n  "), [])

    def test_short_text_single_chunk(self):
        self.assertEqual(
            recursive_split("Hello world", 100),
            ["Hello world"]
        )

    def test_chunk_size_limit(self):
        text = "Python is useful. " * 100

        for size in [50, 100, 300]:
            for chunk in recursive_split(text, size):
                self.assertLessEqual(len(chunk), size)

    def test_no_words_lost(self):
        text = "Python is useful for artificial intelligence."
        output = recursive_split(text, 300)

        self.assertEqual(
            " ".join(output).split(),
            text.split()
        )

    def test_long_word_without_spaces(self):
        output = recursive_split("a" * 250, 100)

        self.assertEqual(len(output), 3)
        self.assertTrue(
            all(len(chunk) <= 100 for chunk in output)
        )


if __name__ == "__main__":
    unittest.main()

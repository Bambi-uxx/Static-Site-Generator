import unittest

from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        markdown = "# Hello World"
        title = extract_title(markdown)
        self.assertEqual(title, "Hello World")

    def test_extract_title_with_extra_whitespace(self):
        markdown = "#   Spaced Title   "
        title = extract_title(markdown)
        self.assertEqual(title, "Spaced Title")

    def test_extract_title_in_document(self):
        markdown = """Some text

# The Title

More text"""
        title = extract_title(markdown)
        self.assertEqual(title, "The Title")


if __name__ == "__main__":
    unittest.main()

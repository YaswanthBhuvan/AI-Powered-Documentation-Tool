import unittest
from core.doc_tool import DocumentationGenerator

class TestNegativeCases(unittest.TestCase):

    def test_empty_input(self):
        generator = DocumentationGenerator()
        with self.assertRaises(ValueError):
            generator.generate("")

    def test_invalid_format(self):
        generator = DocumentationGenerator()
        with self.assertRaises(TypeError):
            generator.generate(b"\x00\x01\x02")

if __name__ == "__main__":
    unittest.main()
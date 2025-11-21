import unittest
from core.doc_tool import DocumentationGenerator

class TestPositiveCases(unittest.TestCase):

    def test_generate_from_valid_atf_script(self):
        input_data = "ATF Script: Validate Login Workflow"
        generator = DocumentationGenerator()
        result = generator.generate(input_data)
        self.assertIn("Test Case", result)
        self.assertIn("Expected Result", result)

    def test_generate_from_valid_workflow(self):
        input_data = "Workflow: User Registration Process"
        generator = DocumentationGenerator()
        result = generator.generate(input_data)
        self.assertIn("Documentation", result)

if __name__ == "__main__":
    unittest.main()
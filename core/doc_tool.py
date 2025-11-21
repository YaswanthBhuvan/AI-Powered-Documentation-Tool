import logging
from core.preprocessor import Preprocessor
from core.formatter import Formatter
from core.ai_model import AIModel

logging.basicConfig(level=logging.INFO)

class DocumentationGenerator:
    def __init__(self):
        self.preprocessor = Preprocessor()
        self.formatter = Formatter()
        self.ai_model = AIModel()

    def generate(self, input_data: str) -> str:
        logging.info("Starting documentation generation...")
        
        # Validate input
        if not input_data or input_data.strip() == "":
            logging.error("Empty input provided.")
            raise ValueError("No input provided. Please upload valid source.")

        if isinstance(input_data, bytes):
            logging.error("Unsupported binary input format.")
            raise TypeError("Unsupported format. Accepted formats: text only.")

        # Step 1: Preprocess
        processed = self.preprocessor.clean(input_data)
        logging.info(f"Preprocessed input: {processed}")

        # Step 2: AI Model
        ai_output = self.ai_model.generate_documentation(processed)
        logging.info("AI model generated documentation.")

        # Step 3: Format
        final_output = self.formatter.format(ai_output)
        logging.info("Documentation formatted successfully.")

        return final_output
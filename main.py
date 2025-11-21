"""
Entry point for AI-Powered Documentation Tool
"""

import logging
from core.doc_tool import DocumentationGenerator
import config

# Configure logging
logging.basicConfig(level=getattr(logging, config.LOG_LEVEL))

def run_demo():
    generator = DocumentationGenerator()

    # Example input
    sample_input = "ATF Script: Validate Login Workflow"
    logging.info("Running documentation generator demo...")

    try:
        output = generator.generate(sample_input)
        print(output)
    except Exception as e:
        logging.error(f"Error generating documentation: {e}")

if __name__ == "__main__":
    run_demo()
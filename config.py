"""
Configuration file for AI-Powered Documentation Tool
"""

import os

# === API Keys ===
# Store sensitive keys in environment variables for security
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-openai-key-here")

# === Repository Details ===
CODE_REPO_URL = "https://github.com/hexaware/genai-doc-tool"

# === Documentation Settings ===
DEFAULT_OUTPUT_FORMAT = "markdown"   # options: markdown, pdf, html
LOG_LEVEL = "INFO"

# === AI Model Settings ===
MODEL_NAME = "gpt-4"   # or "gpt-3.5-turbo"
MAX_TOKENS = 1000
TEMPERATURE = 0.3
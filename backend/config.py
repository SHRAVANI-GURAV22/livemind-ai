
import os
from dotenv import load_dotenv

# Load environment variables from the project root
load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_MCP_URL = os.getenv("GITHUB_MCP_URL")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GITHUB_USERNAME = os.getenv("GITHUB_USERNAME")


def validate_config():

    if not GITHUB_TOKEN:
        raise ValueError("GITHUB_TOKEN is missing in .env")

    if not GITHUB_MCP_URL:
        raise ValueError("GITHUB_MCP_URL is missing in .env")

    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is missing in .env")

    



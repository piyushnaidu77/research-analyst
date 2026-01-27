import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
MODEL_NAME = "gpt-4.1-mini"
TEMPERATURE = 0.7
MAX_SEARCH_RESULTS = 5
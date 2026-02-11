import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
MODEL_NAME = "gpt-4.1-mini"
TEMPERATURE = 0.7
MAX_SEARCH_RESULTS = 5

# RAG Settings
RAG_ENABLED = True
RAG_SIMILARITY_THRESHOLD = 0.85  # High threshold for cache hits
RAG_RELATED_THRESHOLD = 0.5      # Lower threshold for related research
VECTOR_STORE_PATH = "data/vector_store"
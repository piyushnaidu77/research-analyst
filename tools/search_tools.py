from langchain_tavily import TavilySearch
from typing import List, Dict
import os

class SearchTool:
    def __init__(self):
        self.tavily = TavilySearch(
            max_results=5,
            api_key=os.getenv("TAVILY_API_KEY")
        )
    
    def search(self, query: str) -> List[Dict]:
        """Perform web search and return results"""
        try:
            results = self.tavily.invoke({"query": query})
            return results if isinstance(results, list) else []
        except Exception as e:
            print(f"Search error: {e}")
            return []
    
    def format_results(self, results: List[Dict]) -> str:
        """Format search results for agent consumption"""
        if not results:
            return "No results found."
        
        formatted = ""
        for i, result in enumerate(results, 1):
            formatted += f"\n{i}. {result.get('title', 'N/A')}\n"
            formatted += f"   URL: {result.get('url', 'N/A')}\n"
            formatted += f"   Content: {result.get('content', 'N/A')}\n"
        return formatted
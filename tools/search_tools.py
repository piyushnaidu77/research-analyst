from langchain_tavily import TavilySearch
from typing import List, Dict
import os
from utils.logger import get_logger

class SearchTool:
    def __init__(self):
        self.logger = get_logger()
        self.tavily = TavilySearch(
            max_results=5,
            api_key=os.getenv("TAVILY_API_KEY")
        )
    
    def search(self, query: str) -> List[Dict]:
        """Perform web search and return results"""
        try:
            self.logger.debug(f"Searching for: {query}")
            results = self.tavily.invoke({"query": query})
            results_list = results if isinstance(results, list) else []
            
            self.logger.log_search_query(query, len(results_list))
            return results_list
            
        except Exception as e:
            self.logger.error(f"Search failed for '{query}': {str(e)}")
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
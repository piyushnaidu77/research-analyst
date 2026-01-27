from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from config.settings import OPENAI_API_KEY, MODEL_NAME, TEMPERATURE
from prompts.templates import RESEARCHER_PROMPT
from tools.search_tools import SearchTool

class ResearcherAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=MODEL_NAME,
            temperature=TEMPERATURE,
            openai_api_key=OPENAI_API_KEY
        )
        self.prompt = PromptTemplate(
            input_variables=["research_question", "search_results"],
            template=RESEARCHER_PROMPT
        )
        self.chain = self.prompt | self.llm
        self.search_tool = SearchTool()
    
    def research(self, question: str) -> str:
        """Research a specific question using web search"""
        # Perform search
        raw_results = self.search_tool.search(question)
        formatted_results = self.search_tool.format_results(raw_results)
        
        # Analyze results
        response = self.chain.invoke({
            "research_question": question,
            "search_results": formatted_results
        })
        return response.content
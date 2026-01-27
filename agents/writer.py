from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from config.settings import OPENAI_API_KEY, MODEL_NAME, TEMPERATURE
from prompts.templates import WRITER_PROMPT

class WriterAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=MODEL_NAME,
            temperature=0.5,  # Lower temperature for more focused writing
            openai_api_key=OPENAI_API_KEY
        )
        self.prompt = PromptTemplate(
            input_variables=["query", "analysis"],
            template=WRITER_PROMPT
        )
        self.chain = self.prompt | self.llm
    
    def write_report(self, query: str, analysis: str) -> str:
        """Create final report from analysis"""
        response = self.chain.invoke({
            "query": query,
            "analysis": analysis
        })
        return response.content
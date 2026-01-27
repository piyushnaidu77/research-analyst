from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from config.settings import OPENAI_API_KEY, MODEL_NAME, TEMPERATURE
from prompts.templates import REVIEWER_PROMPT

class ReviewerAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=MODEL_NAME,
            temperature=0.3,
            openai_api_key=OPENAI_API_KEY
        )
        self.prompt = PromptTemplate(
            input_variables=["draft_report"],
            template=REVIEWER_PROMPT
        )
        self.chain = self.prompt | self.llm
    
    def review(self, draft_report: str) -> str:
        """Review and improve the draft report"""
        response = self.chain.invoke({"draft_report": draft_report})
        return response.content
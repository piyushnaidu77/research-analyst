from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from config.settings import OPENAI_API_KEY, MODEL_NAME, TEMPERATURE
from prompts.templates import ANALYST_PROMPT

class AnalystAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=MODEL_NAME,
            temperature=TEMPERATURE,
            openai_api_key=OPENAI_API_KEY
        )
        self.prompt = PromptTemplate(
            input_variables=["research_question", "findings"],
            template=ANALYST_PROMPT
        )
        self.chain = self.prompt | self.llm
    
    def analyze(self, question: str, findings: str) -> str:
        """Analyze research findings"""
        response = self.chain.invoke({
            "research_question": question,
            "findings": findings
        })
        return response.content
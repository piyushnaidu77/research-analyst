from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from config.settings import OPENAI_API_KEY, MODEL_NAME, TEMPERATURE
from prompts.templates import PLANNER_PROMPT

class PlannerAgent:
    def __init__(self):
        self.llm = ChatOpenAI(
            model_name=MODEL_NAME,
            temperature=TEMPERATURE,
            openai_api_key=OPENAI_API_KEY
        )
        self.prompt = PromptTemplate(
            input_variables=["query"],
            template=PLANNER_PROMPT
        )
        self.chain = self.prompt | self.llm
    
    def plan(self, query: str) -> list:
        """Generate research questions from user query"""
        response = self.chain.invoke({"query": query})
        # Parse the numbered list into individual questions
        questions = [q.strip() for q in response.content.split('\n') if q.strip() and q[0].isdigit()]
        return questions
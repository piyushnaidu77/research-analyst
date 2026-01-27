from agents.planner import PlannerAgent
from agents.researcher import ResearcherAgent
from agents.analyst import AnalystAgent
from agents.writer import WriterAgent
from agents.reviewer import ReviewerAgent
from typing import Dict, List
from utils.logger import get_logger
import time

class ResearchOrchestrator:
    def __init__(self):
        self.logger = get_logger()
        self.planner = PlannerAgent()
        self.researcher = ResearcherAgent()
        self.analyst = AnalystAgent()
        self.writer = WriterAgent()
        self.reviewer = ReviewerAgent()
    
    def execute(self, query: str, progress_callback=None) -> Dict:
        """Execute the full research pipeline"""
        start_time = time.time()
        self.logger.log_pipeline_start(query)

        results = {
            "query": query,
            "research_questions": [],
            "findings": [],
            "analysis": [],
            "draft_report": "",
            "final_report": ""
        }
        
        # Step 1: Planning
        self.logger.info("Step 1: Planning research strategy")
        if progress_callback:
            progress_callback("🔍 Planning research strategy...")
        results["research_questions"] = self.planner.plan(query)
        
        # Step 2: Research each question
        self.logger.info(f"Step 2: Researching {len(results['research_questions'])} questions")
        for i, question in enumerate(results["research_questions"]):
            if progress_callback:
                progress_callback(f"📚 Researching question {i+1}/{len(results['research_questions'])}...")
            
            findings = self.researcher.research(question)
            results["findings"].append({
                "question": question,
                "findings": findings
            })
        
        # Step 3: Analyze findings
        self.logger.info("Step 3: Analyzing findings")
        if progress_callback:
            progress_callback("🧠 Analyzing research findings...")
        
        for item in results["findings"]:
            analysis = self.analyst.analyze(item["question"], item["findings"])
            results["analysis"].append({
                "question": item["question"],
                "analysis": analysis
            })
        
        # Step 4: Write report
        self.logger.info("Step 4: Writing report")
        if progress_callback:
            progress_callback("✍️ Writing comprehensive report...")
        
        combined_analysis = "\n\n".join([
            f"Question: {item['question']}\nAnalysis: {item['analysis']}"
            for item in results["analysis"]
        ])
        
        results["draft_report"] = self.writer.write_report(query, combined_analysis)
        
        # Step 5: Review and finalize
        self.logger.info("Step 5: Reviewing and finalizing")
        if progress_callback:
            progress_callback("📝 Reviewing and finalizing report...")
        
        results["final_report"] = self.reviewer.review(results["draft_report"])

        duration = time.time() - start_time
        self.logger.log_pipeline_end(success=True, duration=duration)
        
        return results
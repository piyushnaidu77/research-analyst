from agents.planner import PlannerAgent
from agents.researcher import ResearcherAgent
from agents.analyst import AnalystAgent
from agents.writer import WriterAgent
from agents.reviewer import ReviewerAgent
from typing import Dict, List

class ResearchOrchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.researcher = ResearcherAgent()
        self.analyst = AnalystAgent()
        self.writer = WriterAgent()
        self.reviewer = ReviewerAgent()
    
    def execute(self, query: str, progress_callback=None) -> Dict:
        """Execute the full research pipeline"""
        results = {
            "query": query,
            "research_questions": [],
            "findings": [],
            "analysis": [],
            "draft_report": "",
            "final_report": ""
        }
        
        # Step 1: Planning
        if progress_callback:
            progress_callback("🔍 Planning research strategy...")
        results["research_questions"] = self.planner.plan(query)
        
        # Step 2: Research each question
        for i, question in enumerate(results["research_questions"]):
            if progress_callback:
                progress_callback(f"📚 Researching question {i+1}/{len(results['research_questions'])}...")
            
            findings = self.researcher.research(question)
            results["findings"].append({
                "question": question,
                "findings": findings
            })
        
        # Step 3: Analyze findings
        if progress_callback:
            progress_callback("🧠 Analyzing research findings...")
        
        for item in results["findings"]:
            analysis = self.analyst.analyze(item["question"], item["findings"])
            results["analysis"].append({
                "question": item["question"],
                "analysis": analysis
            })
        
        # Step 4: Write report
        if progress_callback:
            progress_callback("✍️ Writing comprehensive report...")
        
        combined_analysis = "\n\n".join([
            f"Question: {item['question']}\nAnalysis: {item['analysis']}"
            for item in results["analysis"]
        ])
        
        results["draft_report"] = self.writer.write_report(query, combined_analysis)
        
        # Step 5: Review and finalize
        if progress_callback:
            progress_callback("📝 Reviewing and finalizing report...")
        
        results["final_report"] = self.reviewer.review(results["draft_report"])
        
        return results
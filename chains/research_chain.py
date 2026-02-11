from agents.planner import PlannerAgent
from agents.researcher import ResearcherAgent
from agents.analyst import AnalystAgent
from agents.writer import WriterAgent
from agents.reviewer import ReviewerAgent
from utils.rag_manager import RAGManager
from utils.logger import get_logger
from typing import Dict, List, Optional
import time

class ResearchOrchestrator:
    def __init__(self, use_rag: bool = True):
        self.planner = PlannerAgent()
        self.researcher = ResearcherAgent()
        self.analyst = AnalystAgent()
        self.writer = WriterAgent()
        self.reviewer = ReviewerAgent()
        
        # Initialize RAG
        self.use_rag = use_rag
        self.rag_manager = RAGManager() if use_rag else None
        self.logger = get_logger()
    
    def execute(self, query: str, progress_callback=None, use_cache: bool = True) -> Dict:
        """Execute the full research pipeline with RAG support"""
        start_time = time.time()
        self.logger.log_pipeline_start(query)
        
        results = {
            "query": query,
            "research_questions": [],
            "findings": [],
            "analysis": [],
            "draft_report": "",
            "final_report": "",
            "cached": False,
            "related_research": []
        }
        
        try:
            # Check cache first
            if self.use_rag and use_cache:
                if progress_callback:
                    progress_callback("🔍 Checking cache for similar queries...")
                
                cached_result = self.rag_manager.check_cache(query, similarity_threshold=0.85)
                
                if cached_result:
                    if progress_callback:
                        progress_callback("✅ Found cached result! Loading previous research...")
                    
                    results.update(cached_result)
                    results["cached"] = True
                    
                    duration = time.time() - start_time
                    self.logger.log_pipeline_end(success=True, duration=duration)
                    self.logger.info(f"Returned cached result (saved ~{duration:.1f}s)")
                    
                    return results
                
                # Get related research for context
                related = self.rag_manager.get_related_research(query, k=3)
                if related:
                    results["related_research"] = related
                    self.logger.info(f"Found {len(related)} related research items")
            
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
            
            # Add related research context if available
            if results["related_research"]:
                context = "\n\nRelated Previous Research:\n"
                for rel in results["related_research"]:
                    context += f"- {rel['query']}: {rel['summary'][:200]}...\n"
                combined_analysis += context
            
            results["draft_report"] = self.writer.write_report(query, combined_analysis)
            
            # Step 5: Review and finalize
            if progress_callback:
                progress_callback("📝 Reviewing and finalizing report...")
            
            results["final_report"] = self.reviewer.review(results["draft_report"])
            
            # Cache the result
            if self.use_rag:
                if progress_callback:
                    progress_callback("💾 Caching results for future use...")
                self.rag_manager.add_research_result(query, results)
            
            duration = time.time() - start_time
            self.logger.log_pipeline_end(success=True, duration=duration)
            
            return results
            
        except Exception as e:
            duration = time.time() - start_time
            self.logger.error(f"Pipeline failed: {str(e)}", exc_info=True)
            self.logger.log_pipeline_end(success=False, duration=duration)
            raise
    
    def get_rag_statistics(self) -> Optional[Dict]:
        """Get RAG statistics"""
        if self.rag_manager:
            return self.rag_manager.get_statistics()
        return None
    
    def clear_rag_cache(self):
        """Clear RAG cache"""
        if self.rag_manager:
            self.rag_manager.clear_cache()
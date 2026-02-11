from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document
from typing import List, Dict, Optional
import os
import json
from datetime import datetime
from pathlib import Path
from utils.logger import get_logger

class RAGManager:
    """
    Manages RAG functionality for caching and retrieving previous research results.
    Uses FAISS vector store for efficient similarity search.
    """
    
    def __init__(self, persist_directory: str = "data/vector_store"):
        """
        Initialize RAG Manager.
        
        Args:
            persist_directory: Directory to persist vector store
        """
        self.logger = get_logger()
        self.persist_directory = Path(persist_directory)
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        
        # Initialize embeddings
        self.embeddings = OpenAIEmbeddings(
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )
        
        # Load or create vector store
        self.vector_store = self._load_or_create_vector_store()
        
        # Metadata storage for full results
        self.metadata_path = self.persist_directory / "metadata.json"
        self.metadata = self._load_metadata()
        
        self.logger.info("RAGManager initialized")
    
    def _load_or_create_vector_store(self) -> FAISS:
        """Load existing vector store or create new one"""
        faiss_path = self.persist_directory / "faiss_index"
        
        try:
            if faiss_path.exists():
                self.logger.info("Loading existing FAISS vector store")
                return FAISS.load_local(
                    str(faiss_path),
                    self.embeddings,
                    allow_dangerous_deserialization=True
                )
            else:
                self.logger.info("Creating new FAISS vector store")
                # Create empty vector store with a dummy document
                dummy_doc = Document(
                    page_content="Initialization document",
                    metadata={"type": "init", "timestamp": datetime.now().isoformat()}
                )
                return FAISS.from_documents([dummy_doc], self.embeddings)
        except Exception as e:
            self.logger.error(f"Error loading vector store: {e}")
            # Create new vector store on error
            dummy_doc = Document(
                page_content="Initialization document",
                metadata={"type": "init", "timestamp": datetime.now().isoformat()}
            )
            return FAISS.from_documents([dummy_doc], self.embeddings)
    
    def _load_metadata(self) -> Dict:
        """Load metadata from JSON file"""
        if self.metadata_path.exists():
            try:
                with open(self.metadata_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                self.logger.error(f"Error loading metadata: {e}")
                return {}
        return {}
    
    def _save_metadata(self):
        """Save metadata to JSON file"""
        try:
            with open(self.metadata_path, 'w', encoding='utf-8') as f:
                json.dump(self.metadata, f, indent=2, ensure_ascii=False)
        except Exception as e:
            self.logger.error(f"Error saving metadata: {e}")
    
    def _save_vector_store(self):
        """Persist vector store to disk"""
        try:
            faiss_path = self.persist_directory / "faiss_index"
            self.vector_store.save_local(str(faiss_path))
            self.logger.debug("Vector store saved successfully")
        except Exception as e:
            self.logger.error(f"Error saving vector store: {e}")
    
    def add_research_result(self, query: str, results: Dict):
        """
        Add a research result to the RAG system.
        
        Args:
            query: Original research query
            results: Complete research results dictionary
        """
        try:
            # Generate unique ID
            result_id = f"research_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            
            # Create document for vector store
            # Combine query and key findings for better semantic search
            content = f"Query: {query}\n\n"
            
            if "research_questions" in results:
                content += "Research Questions:\n"
                for q in results["research_questions"]:
                    content += f"- {q}\n"
            
            if "final_report" in results:
                # Add executive summary portion for better matching
                report_preview = results["final_report"][:1000]  # First 1000 chars
                content += f"\nReport Preview:\n{report_preview}"
            
            # Create document with metadata
            doc = Document(
                page_content=content,
                metadata={
                    "result_id": result_id,
                    "query": query,
                    "timestamp": datetime.now().isoformat(),
                    "type": "research_result"
                }
            )
            
            # Add to vector store
            self.vector_store.add_documents([doc])
            
            # Save full results in metadata
            self.metadata[result_id] = {
                "query": query,
                "timestamp": datetime.now().isoformat(),
                "results": results
            }
            
            # Persist changes
            self._save_vector_store()
            self._save_metadata()
            
            self.logger.info(f"Added research result to RAG: {result_id}")
            self.logger.log_agent_activity("RAG", "Cache", f"Stored query: {query[:50]}...")
            
        except Exception as e:
            self.logger.error(f"Error adding research result: {e}", exc_info=True)
    
    def search_similar_queries(self, query: str, k: int = 3, similarity_threshold: float = 0.7) -> List[Dict]:
        """
        Search for similar previous queries.
        
        Args:
            query: Query to search for
            k: Number of results to return
            similarity_threshold: Minimum similarity score (0-1)
            
        Returns:
            List of similar research results with metadata
        """
        try:
            self.logger.debug(f"Searching for similar queries: {query}")
            
            # Perform similarity search with scores
            docs_and_scores = self.vector_store.similarity_search_with_score(query, k=k)
            
            # Filter by similarity threshold and exclude init documents
            similar_results = []
            for doc, score in docs_and_scores:
                # FAISS returns distance, lower is better
                # Convert to similarity score (1 - normalized distance)
                similarity = 1 - (score / 2)  # Rough normalization
                
                if (similarity >= similarity_threshold and 
                    doc.metadata.get("type") == "research_result"):
                    
                    result_id = doc.metadata.get("result_id")
                    if result_id and result_id in self.metadata:
                        similar_results.append({
                            "result_id": result_id,
                            "query": doc.metadata.get("query"),
                            "similarity": similarity,
                            "timestamp": doc.metadata.get("timestamp"),
                            "preview": doc.page_content[:200] + "..."
                        })
            
            self.logger.info(f"Found {len(similar_results)} similar queries above threshold")
            return similar_results
            
        except Exception as e:
            self.logger.error(f"Error searching similar queries: {e}", exc_info=True)
            return []
    
    def get_full_result(self, result_id: str) -> Optional[Dict]:
        """
        Retrieve full research result by ID.
        
        Args:
            result_id: Unique result identifier
            
        Returns:
            Full research results dictionary or None
        """
        return self.metadata.get(result_id, {}).get("results")
    
    def check_cache(self, query: str, similarity_threshold: float = 0.85) -> Optional[Dict]:
        """
        Check if query exists in cache with high similarity.
        
        Args:
            query: Query to check
            similarity_threshold: Minimum similarity for cache hit
            
        Returns:
            Cached results if found, None otherwise
        """
        similar = self.search_similar_queries(query, k=1, similarity_threshold=similarity_threshold)
        
        if similar:
            result_id = similar[0]["result_id"]
            cached_result = self.get_full_result(result_id)
            
            if cached_result:
                self.logger.info(f"Cache HIT for query: {query[:50]}...")
                self.logger.log_agent_activity("RAG", "Cache Hit", 
                                             f"Similarity: {similar[0]['similarity']:.2f}")
                return cached_result
        
        self.logger.info(f"Cache MISS for query: {query[:50]}...")
        return None
    
    def get_related_research(self, query: str, k: int = 5) -> List[Dict]:
        """
        Get related research for context enhancement.
        
        Args:
            query: Current query
            k: Number of related results
            
        Returns:
            List of related research with summaries
        """
        similar = self.search_similar_queries(query, k=k, similarity_threshold=0.5)
        
        related = []
        for item in similar:
            result_id = item["result_id"]
            full_result = self.get_full_result(result_id)
            
            if full_result and "final_report" in full_result:
                # Extract executive summary if available
                report = full_result["final_report"]
                summary = report[:500] + "..." if len(report) > 500 else report
                
                related.append({
                    "query": item["query"],
                    "similarity": item["similarity"],
                    "timestamp": item["timestamp"],
                    "summary": summary
                })
        
        return related
    
    def get_statistics(self) -> Dict:
        """Get RAG system statistics"""
        total_cached = len([m for m in self.metadata.values() 
                           if m.get("results") is not None])
        
        return {
            "total_cached_queries": total_cached,
            "vector_store_size": self.vector_store.index.ntotal if hasattr(self.vector_store, 'index') else 0,
            "metadata_size_kb": self.metadata_path.stat().st_size / 1024 if self.metadata_path.exists() else 0
        }
    
    def clear_cache(self):
        """Clear all cached data"""
        try:
            # Create new empty vector store
            dummy_doc = Document(
                page_content="Initialization document",
                metadata={"type": "init", "timestamp": datetime.now().isoformat()}
            )
            self.vector_store = FAISS.from_documents([dummy_doc], self.embeddings)
            
            # Clear metadata
            self.metadata = {}
            
            # Save changes
            self._save_vector_store()
            self._save_metadata()
            
            self.logger.info("RAG cache cleared successfully")
            
        except Exception as e:
            self.logger.error(f"Error clearing cache: {e}", exc_info=True)
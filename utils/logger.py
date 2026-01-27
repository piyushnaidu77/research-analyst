import logging
import os
from datetime import datetime
from pathlib import Path

class ResearchLogger:
    """
    Custom logger for the Multi-Agent Research Analyst system.
    Provides structured logging with file and console output.
    """
    
    def __init__(self, name: str = "ResearchAgent", log_dir: str = "logs"):
        """
        Initialize the logger.
        
        Args:
            name: Logger name
            log_dir: Directory to store log files
        """
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        # Create logs directory if it doesn't exist
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        
        # Remove existing handlers to avoid duplicates
        if self.logger.handlers:
            self.logger.handlers.clear()
        
        # Create formatters
        detailed_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        simple_formatter = logging.Formatter(
            '%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%H:%M:%S'
        )
        
        # File handler - detailed logs
        log_file = self.log_dir / f"research_{datetime.now().strftime('%Y%m%d')}.log"
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(detailed_formatter)
        
        # Console handler - simpler logs
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(simple_formatter)
        
        # Add handlers
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def debug(self, message: str):
        """Log debug message"""
        self.logger.debug(message)
    
    def info(self, message: str):
        """Log info message"""
        self.logger.info(message)
    
    def warning(self, message: str):
        """Log warning message"""
        self.logger.warning(message)
    
    def error(self, message: str, exc_info: bool = False):
        """Log error message"""
        self.logger.error(message, exc_info=exc_info)
    
    def critical(self, message: str, exc_info: bool = False):
        """Log critical message"""
        self.logger.critical(message, exc_info=exc_info)
    
    def log_agent_activity(self, agent_name: str, action: str, details: str = ""):
        """
        Log agent-specific activity.
        
        Args:
            agent_name: Name of the agent
            action: Action being performed
            details: Additional details
        """
        message = f"[{agent_name}] {action}"
        if details:
            message += f" - {details}"
        self.info(message)
    
    def log_search_query(self, query: str, results_count: int):
        """
        Log search query details.
        
        Args:
            query: Search query
            results_count: Number of results returned
        """
        self.info(f"Search Query: '{query}' - Results: {results_count}")
    
    def log_api_call(self, model: str, tokens_used: int = None, cost: float = None):
        """
        Log API call details.
        
        Args:
            model: Model name
            tokens_used: Number of tokens used
            cost: Estimated cost
        """
        message = f"API Call: {model}"
        if tokens_used:
            message += f" - Tokens: {tokens_used}"
        if cost:
            message += f" - Cost: ${cost:.4f}"
        self.debug(message)
    
    def log_pipeline_start(self, query: str):
        """Log the start of research pipeline"""
        self.info("="*50)
        self.info(f"RESEARCH PIPELINE STARTED: '{query}'")
        self.info("="*50)
    
    def log_pipeline_end(self, success: bool, duration: float = None):
        """Log the end of research pipeline"""
        status = "SUCCESS" if success else "FAILED"
        message = f"RESEARCH PIPELINE {status}"
        if duration:
            message += f" - Duration: {duration:.2f}s"
        self.info(message)
        self.info("="*50)


# Singleton instance
_logger_instance = None

def get_logger(name: str = "ResearchAgent") -> ResearchLogger:
    """
    Get or create logger instance.
    
    Args:
        name: Logger name
        
    Returns:
        ResearchLogger instance
    """
    global _logger_instance
    if _logger_instance is None:
        _logger_instance = ResearchLogger(name)
    return _logger_instance


# Convenience functions
def log_info(message: str):
    """Quick info log"""
    get_logger().info(message)

def log_error(message: str, exc_info: bool = False):
    """Quick error log"""
    get_logger().error(message, exc_info=exc_info)

def log_debug(message: str):
    """Quick debug log"""
    get_logger().debug(message)
# Multi-Agent Research Analyst

The Multi-Agent Research Analyst is an advanced AI-powered research automation system built with LangChain and OpenAI's GPT models. It demonstrates how multiple specialized AI agents can collaborate to perform complex research tasks that would typically require significant human effort.
This project implements a divide-and-conquer approach where specialized agents handle specific aspects of the research pipeline:

- Better Results: Each agent is optimized for its specific task
- Modularity: Easy to extend, modify, or replace individual agents
- Scalability: Process multiple research questions in parallel
- Transparency: Clear audit trail of the research process


## Specialized Agents

- Research Planner: Breaks down complex queries into actionable research questions
- Web Search Agent: Retrieves real-time information from the web using Tavily API
- Analysis Agent: Synthesizes findings and extracts key insights
- Writer Agent: Produces professional, structured research reports
- Quality Reviewer: Reviews and refines outputs for accuracy and clarity

## Key Capabilities

- Real-time web search integration
- Automatic source citation and referencing
- Professional report generation (Executive Summary, Findings, Analysis, Conclusions)
- Interactive Streamlit UI with progress tracking
- Export reports in Markdown and Text formats
- Comprehensive logging and error handling
- Modular architecture for easy extension


## Architecture
```
multi-agent-research-analyst/
├── app.py                      # Streamlit UI
├── requirements.txt
├── .env                        # API keys
├── config/
│   └── settings.py            # Configuration
├── agents/
│   ├── __init__.py
│   ├── planner.py             # Research Planner Agent
│   ├── researcher.py          # Web Search Agent
│   ├── analyst.py             # Analysis Agent
│   ├── writer.py              # Writer Agent
│   └── reviewer.py            # Quality Reviewer Agent
├── tools/
│   ├── __init__.py
│   ├── search_tools.py        # Web search functionality
│   └── scraping_tools.py      # Web scraping utilities
├── chains/
│   ├── __init__.py
│   └── research_chain.py      # Main orchestration chain
├── prompts/
│   ├── __init__.py
│   └── templates.py           # Prompt templates for each agent
├── utils/
│   ├── __init__.py
│   ├── output_parser.py       # Parse agent outputs
│   └── logger.py              # Logging utilities
└── data/
    └── cache/                 # Store cached results
```

## Installation

# Create virtual environment
```bash
python -m venv venv
```

# Activate virtual environment
```bash
venv\Scripts\activate
```

# Upgrade pip
```bash
pip install --upgrade pip wheel setuptools
```

# Install dependencies
```bash
pip install -r requirements.txt
```

## Configuration
### Environment Variables
Create a .env file in the project root:
``` .env ```
```bash
OPENAI_API_KEY=sk-your-openai-api-key-here
TAVILY_API_KEY=tvly-your-tavily-api-key-here
```

## Usage
### Running the Application

```bash 
streamlit run app.py
```
The application will open in your default browser at http://localhost:8501

### Using the Interface

- Enter your research question in the text area
- Click "Start Research" to begin the process
- Monitor progress through the progress bar and status updates
- View results in organized tabs:

📄 Final Report: Complete research report
🔍 Research Process: Step-by-step breakdown
📊 Analysis: Detailed analytical insights


## Agent Details
1. Research Planner Agent
- Purpose: Decompose user queries into specific, actionable research questions
- Input: User's research question
- Output: 3-5 targeted research questions
- Temperature: 0.7
Example:

Input: "What is quantum computing?"

Output:

- What are the fundamental principles of quantum computing?
- What are the current applications of quantum computing?
- What are the major challenges in quantum computing?
- Who are the leading companies in quantum computing?



2. Web Search Agent
- Purpose: Retrieve relevant information from the web
- Input: Research question
- Output: Formatted search results with sources
- Tool: Tavily Search API
- Max Results: 5 per query
Features:

Real-time web search
Automatic result formatting
Source URL tracking
Error handling and retries

3. Analysis Agent
- Purpose: Synthesize and analyze research findings
- Input: Research question + Search results
- Output: Analytical insights
- Temperature: 0.7
Provides:

Key insights and patterns
Connections between information
Implications and conclusions
Identified gaps or limitations

4. Writer Agent
- Purpose: Create structured, professional reports
- Input: Original query + Combined analysis
- Output: Formatted research report
- Temperature: 0.5 (for consistency)
Report Sections:

Executive Summary
Main Findings
Analysis and Insights
Conclusions
Sources/References

5. Quality Reviewer Agent
- Purpose: Review and refine the draft report
- Input: Draft report
- Output: Final polished report
- Temperature: 0.3 (for precision)
Checks:

Overall quality assessment
Factual consistency
Clarity and structure
Grammar and formatting

## Future Improvements


- Intelligent Caching & Memory System - Integrate vector databases (ChromaDB/Pinecone) to cache previous research results.

- Multi-Format Export & Sharing - Add comprehensive export capabilities including PDF generation, Word documents with proper formatting, PowerPoint presentations with auto-generated slides.

- Fact-Checking & Source Verification Agent - Develop a dedicated agent that cross-references claims across multiple sources, assigns credibility scores to information based on source authority, identifies potential misinformation, and flags conflicting data for human review.

- Cost Optimization & Token Management - Implement smart token budgeting with real-time cost tracking, automatic switching between GPT-4 and GPT-3.5 based on query complexity.

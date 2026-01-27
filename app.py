import streamlit as st
from chains.research_chain import ResearchOrchestrator
import time
from utils.logger import get_logger, log_info, log_error

# Initialize logger
logger = get_logger()

# Page configuration
st.set_page_config(
    page_title="Multi-Agent Research Analyst",
    page_icon="🔬",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .stProgress > div > div > div > div {
        background-color: #1f77b4;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.markdown('<p class="main-header">🔬 Multi-Agent Research Analyst</p>', unsafe_allow_html=True)

st.markdown("""
This AI-powered research system uses multiple specialized agents to:
- 📋 Plan comprehensive research strategies
- 🔍 Search and gather information from the web
- 🧠 Analyze and synthesize findings
- ✍️ Write professional reports
- 📝 Review and refine the output
""")

# Initialize session state
if 'research_complete' not in st.session_state:
    st.session_state.research_complete = False
if 'results' not in st.session_state:
    st.session_state.results = None

# Main input
with st.container():
    query = st.text_area(
        "Enter your research question:",
        placeholder="e.g., What are the latest developments in quantum computing?",
        height=100
    )
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        research_button = st.button("🚀 Start Research", use_container_width=True, type="primary")

# Research execution
if research_button and query:
    st.session_state.research_complete = False
    log_info(f"User initiated research: {query}")
    
    # Progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    def update_progress(message):
        status_text.markdown(f"**{message}**")
    
    try:
        # Initialize orchestrator
        orchestrator = ResearchOrchestrator()
        
        # Execute research
        progress_bar.progress(10)
        results = orchestrator.execute(query, progress_callback=update_progress)
        progress_bar.progress(100)
        
        st.session_state.results = results
        st.session_state.research_complete = True
        log_info("Research completed successfully")
        
        status_text.markdown("**✅ Research complete!**")
        time.sleep(1)
        status_text.empty()
        progress_bar.empty()
        
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        st.stop()

# Display results
if st.session_state.research_complete and st.session_state.results:
    results = st.session_state.results
    
    # Tabs for different views
    tab1, tab2, tab3, tab4 = st.tabs([
        "📄 Final Report", 
        "🔍 Research Process", 
        "📊 Analysis", 
        "💾 Export"
    ])
    
    with tab1:
        st.markdown("## Final Research Report")
        st.markdown(results["final_report"])
    
    with tab2:
        st.markdown("## Research Process")
        
        st.markdown("### 📋 Research Questions")
        for i, question in enumerate(results["research_questions"], 1):
            st.markdown(f"{i}. {question}")
        
        st.markdown("### 📚 Findings")
        for item in results["findings"]:
            with st.expander(f"🔍 {item['question']}"):
                st.markdown(item["findings"])
    
    with tab3:
        st.markdown("## Detailed Analysis")
        for item in results["analysis"]:
            with st.expander(f"🧠 {item['question']}"):
                st.markdown(item["analysis"])
    
    with tab4:
        st.markdown("## Export Options")
        
        # Download as markdown
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="📥 Download Report (Markdown)",
                data=results["final_report"],
                file_name="research_report.md",
                mime="text/markdown"
            )
        
        with col2:
            # Download as text
            st.download_button(
                label="📥 Download Report (Text)",
                data=results["final_report"],
                file_name="research_report.txt",
                mime="text/plain"
            )

# Sidebar
with st.sidebar:
    st.markdown("## About")
    st.markdown("""
    This Multi-Agent Research Analyst demonstrates:
    - **Agent Orchestration**: Multiple AI agents working together
    - **LangChain Integration**: Advanced LLM workflows
    - **Web Research**: Real-time information gathering
    - **Intelligent Analysis**: Synthesis and insight generation
    """)
    
    st.markdown("## Technologies")
    st.markdown("""
    - OpenAI GPT-4
    - LangChain
    - Tavily Search API
    - Streamlit
    """)
    
    st.markdown("---")
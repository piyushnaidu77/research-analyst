import streamlit as st
from chains.research_chain import ResearchOrchestrator
import time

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
    .cache-badge {
        background-color: #28a745;
        color: white;
        padding: 5px 10px;
        border-radius: 5px;
        font-size: 0.9rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.markdown('<p class="main-header">🔬 Multi-Agent Research Analyst</p>', unsafe_allow_html=True)

st.markdown("""
This AI-powered research system uses multiple specialized agents with **intelligent caching** to:
- 📋 Plan comprehensive research strategies
- 🔍 Search and gather information from the web
- 🧠 Analyze and synthesize findings
- ✍️ Write professional reports
- 📝 Review and refine the output
- 💾 Cache results for instant retrieval
""")

# Initialize session state
if 'research_complete' not in st.session_state:
    st.session_state.research_complete = False
if 'results' not in st.session_state:
    st.session_state.results = None

# Sidebar with RAG controls
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    
    use_cache = st.checkbox("Use Cache", value=True, 
                           help="Check cache for similar queries before running research")
    
    st.markdown("---")
    st.markdown("## 📊 Cache Statistics")
    
    # Initialize orchestrator to get stats
    orchestrator = ResearchOrchestrator(use_rag=True)
    stats = orchestrator.get_rag_statistics()
    
    if stats:
        st.metric("Cached Queries", stats["total_cached_queries"])
        st.metric("Vector Store Size", f"{stats['vector_store_size']}")
        st.metric("Metadata Size", f"{stats['metadata_size_kb']:.2f} KB")
    
    st.markdown("---")
    
    if st.button("🗑️ Clear Cache", type="secondary"):
        orchestrator.clear_rag_cache()
        st.success("Cache cleared successfully!")
        st.rerun()
    
    st.markdown("---")
    st.markdown("## About")
    st.markdown("""
    This Multi-Agent Research Analyst features:
    - **Smart Caching**: Instant results for similar queries
    - **Vector Search**: FAISS-powered similarity matching
    - **Context Aware**: Leverages related research
    """)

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
    
    # Progress tracking
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    def update_progress(message):
        status_text.markdown(f"**{message}**")
    
    try:
        # Execute research
        progress_bar.progress(10)
        results = orchestrator.execute(query, progress_callback=update_progress, use_cache=use_cache)
        progress_bar.progress(100)
        
        st.session_state.results = results
        st.session_state.research_complete = True
        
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
    
    # Show cache badge if cached
    if results.get("cached"):
        st.markdown('<span class="cache-badge">⚡ Cached Result - Instant Response!</span>', 
                   unsafe_allow_html=True)
        st.info("This result was retrieved from cache, saving time and API costs!")
    
    # Show related research if available
    if results.get("related_research"):
        with st.expander("🔗 Related Previous Research", expanded=False):
            for i, rel in enumerate(results["related_research"], 1):
                st.markdown(f"**{i}. {rel['query']}**")
                st.markdown(f"*Similarity: {rel['similarity']:.2%} | {rel['timestamp'][:10]}*")
                st.markdown(f"{rel['summary'][:200]}...")
                st.markdown("---")
    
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
        
        # Download buttons
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="📥 Download Report (Markdown)",
                data=results["final_report"],
                file_name="research_report.md",
                mime="text/markdown"
            )
        
        with col2:
            st.download_button(
                label="📥 Download Report (Text)",
                data=results["final_report"],
                file_name="research_report.txt",
                mime="text/plain"
            )
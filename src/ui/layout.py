import streamlit as st

def setup_page():
    st.set_page_config(
        page_title="WP Kickoff Auditor",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for premium feel
    st.markdown("""
        <style>
        .main {
            background-color: #f8f9fa;
        }
        .stButton button {
            width: 100%;
            border-radius: 8px;
            font-weight: 600;
        }
        .report-card {
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
            margin-bottom: 20px;
        }
        .risk-high { border-left: 5px solid #ff4444; }
        .risk-medium { border-left: 5px solid #ff8800; }
        .risk-low { border-left: 5px solid #00aa00; }
        
        h1, h2, h3 { font-family: 'Inter', sans-serif; }
        </style>
    """, unsafe_allow_html=True)

def render_header():
    st.title("🚀 WP Kickoff Auditor")
    st.markdown("### Professional WordPress Project Architect Agent")
    st.markdown("Transform requirements, designs, and docs into a senior-level technical audit and implementation plan.")
    st.divider()


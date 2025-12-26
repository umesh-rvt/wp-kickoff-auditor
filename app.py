import streamlit as st
import os
from dotenv import load_dotenv

# Load env
load_dotenv()

# Import new modules
from src.config import APP_TITLE, APP_ICON
from src.ui.layout import setup_page, render_header
from src.ui.screens import render_wizard

# 1. Page Setup
setup_page()

# 2. Sidebar / API Key
with st.sidebar:
    st.header(f"{APP_ICON} Settings")
    
    # Try to get from env, else input
    env_key = os.getenv("OPENAI_API_KEY")
    api_key = st.text_input("OpenAI API Key", value=env_key if env_key else "", type="password")
    
    if api_key:
        st.session_state["api_key"] = api_key
    
    st.divider()
    st.info("Input artifacts are processed in-memory and sent to OpenAI API. No data is stored permanently.")

# 3. Main Layout
render_header()

if not st.session_state.get("api_key"):
    st.warning("Please enter your OpenAI API key in the sidebar to continue.")
else:
    render_wizard()

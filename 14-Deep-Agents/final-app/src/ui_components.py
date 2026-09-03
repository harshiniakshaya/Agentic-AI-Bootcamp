import streamlit as st
from pathlib import Path
from typing import Dict

def inject_custom_css():
    """Injects modern dark theme and custom glassmorphism CSS into Streamlit UI."""
    st.markdown(
        """
        <style>
        /* Modern Container Styling */
        .stApp {
            background-color: #0e1117;
            color: #e0e6ed;
        }
        
        .main-header {
            background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
            padding: 1.5rem 2rem;
            border-radius: 12px;
            border: 1px solid #334155;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
            margin-bottom: 2rem;
        }
        
        .main-title {
            color: #38bdf8;
            font-size: 2.2rem;
            font-weight: 700;
            margin: 0;
        }
        
        .main-subtitle {
            color: #94a3b8;
            font-size: 1.05rem;
            margin-top: 0.5rem;
        }
        
        /* Explanation Card Box */
        .explanation-card {
            background: #1e293b;
            border-left: 4px solid #38bdf8;
            padding: 1rem 1.25rem;
            border-radius: 6px;
            margin-bottom: 1rem;
        }
        
        /* Badges */
        .badge {
            background-color: #0284c7;
            color: white;
            padding: 0.25rem 0.5rem;
            border-radius: 4px;
            font-size: 0.8rem;
            font-weight: 600;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

def render_header(title: str, subtitle: str):
    """Renders styled main header block."""
    st.markdown(
        f"""
        <div class="main-header">
            <h1 class="main-title">🤖 {title}</h1>
            <p class="main-subtitle">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

def render_markdown_file(file_path: Path):
    """Safely reads and renders a markdown file with fallback handling."""
    if file_path.exists():
        content = file_path.read_text(encoding="utf-8")
        st.markdown(content)
    else:
        st.warning(f"Explanation file not found: `{file_path.name}`")

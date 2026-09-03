import os
from pathlib import Path
import streamlit as st

from config import APP_TITLE, APP_SUBTITLE, AVAILABLE_MODELS, DEFAULT_MODEL, SKILL_NAMES
from src.ui_components import inject_custom_css, render_header, render_markdown_file
from src.agent import build_deep_agent
from src.skills_manager import get_skill_overview, load_virtual_skills_backend_files
from langgraph.checkpoint.memory import MemorySaver

# Streamlit Page Config
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply CSS
inject_custom_css()

# Session State Initialization
if "messages" not in st.session_state:
    st.session_state.messages = []

if "thread_id" not in st.session_state:
    st.session_state.thread_id = "session_thread_101"

if "checkpointer" not in st.session_state:
    st.session_state.checkpointer = MemorySaver()

# Header
render_header(APP_TITLE, APP_SUBTITLE)

# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Agent Controls & Setup")
    
    selected_model = st.selectbox(
        "Select LLM Reasoning Model",
        AVAILABLE_MODELS,
        index=0
    )
    
    st.divider()
    st.subheader("🧠 Memory & State")
    st.info(f"Active Session Thread: `{st.session_state.thread_id}`")
    
    if st.button("Clear Chat History & Memory", use_container_width=True):
        st.session_state.messages = []
        st.session_state.checkpointer = MemorySaver()
        st.session_state.thread_id = f"session_thread_{os.urandom(2).hex()}"
        st.rerun()

    st.divider()
    st.subheader("⚡ Preloaded Skills Seeded")
    for s_name in SKILL_NAMES:
        st.caption(f"✓ `{s_name}` (/skills/{s_name}/SKILL.md)")

# Main Tabs
tab_chat, tab_explanations, tab_skills = st.tabs([
    "💬 Deep Agent Chatbot",
    "📚 Notebook Explanations Explorer",
    "🛠️ Preloaded Skills Inspector"
])

# TAB 1: Chatbot Interface
with tab_chat:
    st.caption("Ask questions, perform research, write code, or request structured reports. The Deep Agent uses stateful memory and skills.")

    # Quick Prompt Examples
    st.markdown("**Sample Prompt Templates:**")
    col1, col2, col3 = st.columns(3)
    
    prompt_to_submit = None
    with col1:
        if st.button("📝 Generate Report on Python Best Practices", use_container_width=True):
            prompt_to_submit = "Please generate a technical report on Python async and Pydantic best practices using the report-writer skill."
    with col2:
        if st.button("🕸️ How to build a LangGraph Workflow?", use_container_width=True):
            prompt_to_submit = "Explain how to define StateGraph and TypedDict schemas in LangGraph using the langgraph-skill."
    with col3:
        if st.button("☁️ AWS S3 Presigned URL Example", use_container_width=True):
            prompt_to_submit = "Show me a boto3 example for uploading files to S3 and generating presigned URLs using the aws-skill."

    st.divider()

    # Display Conversation History
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Handle Chat Input
    chat_input_user = st.chat_input("Ask Deep Agent anything...")
    user_query = prompt_to_submit or chat_input_user

    if user_query:
        # Append User Message
        st.session_state.messages.append({"role": "user", "content": user_query})
        with st.chat_message("user"):
            st.markdown(user_query)

        # Execute Deep Agent
        with st.chat_message("assistant"):
            with st.spinner("Deep Agent reasoning, inspecting skills & executing tools..."):
                try:
                    agent = build_deep_agent(
                        model_name=selected_model,
                        checkpointer=st.session_state.checkpointer
                    )
                    
                    skills_files = load_virtual_skills_backend_files()
                    config = {"configurable": {"thread_id": st.session_state.thread_id}}
                    initial_state = {
                        "messages": [{"role": "user", "content": user_query}],
                        "files": skills_files
                    }
                    
                    response_state = agent.invoke(initial_state, config=config)
                    
                    # Extract last AI Message content
                    messages = response_state.get("messages", [])
                    final_reply = "No response generated."
                    if messages:
                        last_msg = messages[-1]
                        final_reply = getattr(last_msg, "content", str(last_msg))

                    st.markdown(final_reply)
                    st.session_state.messages.append({"role": "assistant", "content": final_reply})

                except Exception as e:
                    error_msg = f"Error executing Deep Agent: {e}"
                    st.error(error_msg)

# TAB 2: Notebook Explanations Explorer
with tab_explanations:
    st.subheader("📖 Deep Agents Concept Notebooks Guide")
    st.caption("Select a notebook module below to explore the theoretical and architectural foundations of Deep Agents.")

    exp_dir = Path(__file__).parent / "explanations"

    selected_doc = st.selectbox(
        "Select Notebook Topic:",
        [
            "01. Basic Deep Agents & Reasoning Architecture",
            "02. Backends & Filesystem Operations",
            "03. Context Engineering & Memory",
            "04. Context Engineering & Skills (Progressive Disclosure)",
            "05. Architecture Summary & Unified System Diagram"
        ]
    )

    st.divider()

    doc_map = {
        "01. Basic Deep Agents & Reasoning Architecture": exp_dir / "01_basic_deep_agents.md",
        "02. Backends & Filesystem Operations": exp_dir / "02_backends_and_filesystem.md",
        "03. Context Engineering & Memory": exp_dir / "03_context_engineering_memory.md",
        "04. Context Engineering & Skills (Progressive Disclosure)": exp_dir / "04_context_engineering_skills.md",
        "05. Architecture Summary & Unified System Diagram": exp_dir / "05_architecture_summary.md"
    }

    render_markdown_file(doc_map[selected_doc])

# TAB 3: Preloaded Skills Inspector
with tab_skills:
    st.subheader("🛠️ Inspect Loaded Deep Agent Skills")
    st.caption("These skills are seeded into the agent's StateBackend virtual filesystem (`/skills/`).")

    selected_skill = st.selectbox("Select Skill to Inspect:", SKILL_NAMES)
    
    skill_data = get_skill_overview(selected_skill)

    skill_tab1, skill_tab2, skill_tab3 = st.tabs(["SKILL.md (Overview)", "instruction.md (Rules)", "examples.md (Snippets)"])

    with skill_tab1:
        st.markdown(skill_data["SKILL.md"] or "*No SKILL.md found*")
    with skill_tab2:
        st.markdown(skill_data["instruction.md"] or "*No instruction.md found*")
    with skill_tab3:
        st.markdown(skill_data["examples.md"] or "*No examples.md found*")

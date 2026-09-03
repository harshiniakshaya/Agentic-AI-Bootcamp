import os
from typing import Optional
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import MemorySaver
from deepagents import create_deep_agent
from deepagents.backends import StateBackend

from src.tools import get_default_tools
from src.skills_manager import load_virtual_skills_backend_files
from config import DEFAULT_MODEL

SYSTEM_PROMPT_TEMPLATE = """You are a Deep Agent—a stateful, autonomous reasoning assistant.
You have access to:
1. Virtual Filesystem & Skills (/skills/python-skill, /skills/langgraph-skill, /skills/aws-skill, /skills/report-writer-skill).
2. Web Search & Math Tools.

Guidelines:
- Decompose complex tasks into reasoning steps.
- When asked technical questions, use progressive disclosure: inspect skill guidelines and examples in /skills/ when needed.
- If asked to write a report, follow report-writer-skill guidelines: Executive Summary, Key Findings, GitHub alert boxes (> [!NOTE], > [!IMPORTANT]), clean code snippets, and Next Steps.
"""

def build_deep_agent(
    model_name: str = DEFAULT_MODEL,
    custom_system_prompt: Optional[str] = None,
    checkpointer: Optional[MemorySaver] = None
):
    """
    Constructs and compiles a Deep Agent with StateBackend seeded with virtual skills.
    """
    # Ensure Groq API Key is configured in environment
    groq_key = os.getenv("GROQ_API_KEY")
    if not groq_key:
        raise ValueError("GROQ_API_KEY is missing from environment. Check your .env file.")

    # Initialize model using init_chat_model
    model = init_chat_model(f"groq:{model_name}")

    # Initialize StateBackend and skills list
    backend = StateBackend()

    # Use checkpointer if provided, or default to MemorySaver
    if checkpointer is None:
        checkpointer = MemorySaver()

    system_prompt = custom_system_prompt or SYSTEM_PROMPT_TEMPLATE

    agent = create_deep_agent(
        model=model,
        tools=get_default_tools(),
        backend=backend,
        skills=["/skills/"],
        system_prompt=system_prompt,
        checkpointer=checkpointer
    )

    return agent

import os
from dotenv import load_dotenv, find_dotenv

# Load root .env environment variables automatically
load_dotenv(find_dotenv())

# Model & App Defaults
DEFAULT_MODEL = "llama-3.3-70b-versatile"
AVAILABLE_MODELS = [
    "llama-3.3-70b-versatile",
    "mixtral-8x7b-32768",
    "qwen-2.5-coder-32b",
    "openai/gpt-oss-20b",
    "openai/gpt-oss-120b"
]

SKILL_NAMES = [
    "python-skill",
    "langgraph-skill",
    "aws-skill",
    "report-writer-skill"
]

APP_TITLE = "Deep Agent Autonomous Workspace"
APP_SUBTITLE = "Stateful Reasoning, File Operations, Multi-Turn Memory & Progressive Disclosure Skills"

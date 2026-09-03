# Notebook 1: Basic Deep Agents & Reasoning Architecture

## 1. Concept Overview

A **Deep Agent** is an agentic framework designed to handle multi-step, complex tasks by combining reasoning models with state management, tools, and persistent memory.

Unlike simple single-turn LLM completions:
```text
Simple LLM: User Request → Prompt → LLM → Direct Response
```

A Deep Agent operates as a closed-loop reasoning and action engine:
```text
User Task → Understand Task → Create Plan → Select & Execute Tool → Observe Result → Re-plan / Complete → Final Answer
```

---

## 2. Core Components

1. **Model**: The LLM reasoning engine (e.g., Groq `llama-3.3-70b-versatile`) responsible for intent recognition, task decomposition, and decision making.
2. **System Instructions**: Define agent role, rules, constraints, formatting standards, and persona.
3. **Tools**: Functions exposed to the agent to perform external actions (Web search, file operations, calculations, Python code execution).
4. **Planning Loop**: The ReAct (Reason + Act) loop where the agent inspects intermediate observations before issuing the next tool call or final response.

---

## 3. Key Notebook Snippets

### Basic Tool Definition & Agent Initialization

```python
import os
from tavily import TavilyClient
from langchain.chat_models import init_chat_model
from deepagents import create_deep_agent

# Initialize Model & Tools
model = init_chat_model("groq:openai/gpt-oss-20b")
tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def web_search(query: str, max_results: int = 5):
    """Run a web search for real-time information."""
    return tavily_client.search(query=query, max_results=max_results)

# Instantiate Deep Agent
deepagent = create_deep_agent(
    model=model,
    tools=[web_search],
    system_prompt="You are an autonomous research assistant. Use tools when necessary and provide cited summaries."
)

# Execution
result = deepagent.invoke({"messages": [{"role": "user", "content": "What is a Deep Agent?"}]})
```

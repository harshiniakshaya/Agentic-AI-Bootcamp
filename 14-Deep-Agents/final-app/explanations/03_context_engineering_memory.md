# Notebook 3: Context Engineering & Persistent Memory

## 1. Concept Overview

**Context Engineering** is the practice of structuring information passed to the LLM to maximize reasoning accuracy while preventing context window overload.

```text
Context = System Prompt + Instructions + Active Conversation + Tool Results + Retrieved State
```

---

## 2. Conversation Memory & Checkpointing

To maintain multi-turn memory across user sessions, Deep Agents use checkpointing with `MemorySaver` (or database checkpointers like `SqliteSaver`):

```python
from langgraph.checkpoint.memory import MemorySaver
from deepagents import create_deep_agent

checkpointer = MemorySaver()

agent = create_deep_agent(
    model=model,
    checkpointer=checkpointer
)

# Multi-turn interaction with session thread ID
config = {"configurable": {"thread_id": "user_session_101"}}

res1 = agent.invoke({"messages": [{"role": "user", "content": "Hi, my name is Harsh."}]}, config=config)
res2 = agent.invoke({"messages": [{"role": "user", "content": "What is my name?"}]}, config=config)
# Agent remembers: "Your name is Harsh."
```

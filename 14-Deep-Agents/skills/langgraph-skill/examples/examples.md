# LangGraph Code Examples

This document provides reference implementations for common LangGraph patterns.

## 1. Basic Sequential StateGraph

```python
from typing import List, Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_core.messages import HumanMessage, AIMessage

# 1. State Definition (with all custom keys declared)
class PipelineState(TypedDict, total=False):
    messages: Annotated[List, add_messages]
    raw_query: str
    processed_summary: str
    status: str

# 2. Node Functions
def preprocess_node(state: PipelineState) -> dict:
    query = state["messages"][-1].content
    return {"raw_query": query.strip(), "status": "preprocessed"}

def process_node(state: PipelineState) -> dict:
    summary = f"Processed query: '{state['raw_query']}' successfully."
    return {"processed_summary": summary, "status": "completed"}

# 3. Graph Assembly
builder = StateGraph(PipelineState)
builder.add_node("preprocess", preprocess_node)
builder.add_node("process", process_node)

builder.add_edge(START, "preprocess")
builder.add_edge("preprocess", "process")
builder.add_edge("process", END)

graph = builder.compile()

# 4. Sync Invocation
result = graph.invoke({"messages": [HumanMessage(content="  Summarize financial reports  ")]})
print("Result State:", result)
```

## 2. Tool-Calling ReAct Agent with Conditional Edges

```python
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_groq import ChatGroq
from langchain_core.tools import tool

@tool
def calculate_area(length: float, width: float) -> float:
    """Calculate the area of a rectangle."""
    return length * width

tools = [calculate_area]
llm = ChatGroq(model="llama-3.3-70b-versatile").bind_tools(tools)

def chatbot_node(state: dict) -> dict:
    response = llm.invoke(state["messages"])
    return {"messages": [response]}

builder = StateGraph(dict)
builder.add_node("chatbot", chatbot_node)
builder.add_node("tools", ToolNode(tools))

builder.add_edge(START, "chatbot")
builder.add_conditional_edges("chatbot", tools_condition)
builder.add_edge("tools", "chatbot")

graph = builder.compile()
```

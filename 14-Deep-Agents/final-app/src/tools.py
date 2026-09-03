import os
from typing import Literal
from tavily import TavilyClient
from langchain_core.tools import tool

@tool
def web_search(
    query: str,
    max_results: int = 5,
    topic: Literal["general", "sports", "news", "finance"] = "general"
) -> dict:
    """
    Run a web search using Tavily API to retrieve up-to-date real-time web results.
    Args:
        query: Search query string.
        max_results: Maximum number of search results to return.
        topic: Search topic domain.
    """
    tavily_key = os.getenv("TAVILY_API_KEY")
    if not tavily_key:
        return {"error": "TAVILY_API_KEY environment variable is missing."}
    try:
        client = TavilyClient(api_key=tavily_key)
        response = client.search(
            query=query,
            max_results=max_results,
            topic=topic
        )
        return response
    except Exception as e:
        return {"error": f"Tavily search failed: {e}"}

@tool
def calculator(expression: str) -> str:
    """
    Safely evaluate a mathematical expression.
    Args:
        expression: Math expression to evaluate, e.g., "(3 + 5) * 12"
    """
    allowed_chars = set("0123456789+-*/(). ")
    if not set(expression).issubset(allowed_chars):
        return "Error: Invalid characters in math expression."
    try:
        result = eval(expression, {"__builtins__": {}})
        return f"Calculation Result: {result}"
    except Exception as e:
        return f"Calculation Error: {e}"

def get_default_tools():
    """Returns the default toolset for the Deep Agent."""
    return [web_search, calculator]

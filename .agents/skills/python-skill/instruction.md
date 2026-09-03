# Python Coding Instructions

Follow these step-by-step instructions when developing Python applications and Deep Agent modules.

## 1. Type Annotations & Data Structures
- Always annotate function parameters and return values with explicit types (`str`, `int`, `List`, `Dict`, `Optional`, `Any`).
- Use **Pydantic `BaseModel`** for validating external data, requests, responses, and agent state configurations.
- Use `TypedDict` when working with dictionary-based state graphs (e.g., LangGraph state schemas).

## 2. Asynchronous Programming (`asyncio`)
- Use `async def` for I/O bound tasks (HTTP requests, LLM API calls, database operations).
- Use `asyncio.sleep()` instead of `time.sleep()`.
- Use `httpx.AsyncClient` or `aiohttp` for asynchronous HTTP requests.
- Always use `ainvoke()` or `astream()` when calling LangChain/LangGraph objects inside async functions to avoid blocking the event loop.

## 3. Environment Variables & Credentials
- Load environment variables using `dotenv.load_dotenv(find_dotenv())`.
- Never hardcode API keys or secret credentials directly into Python source code.
- Validate the presence of required environment keys at startup.

## 4. Exception & Error Handling
- Never use bare `except:` blocks or swallow exceptions silently.
- Catch specific errors (`ValueError`, `KeyError`, `httpx.HTTPStatusError`).
- Log diagnostic tracebacks using Python's standard `logging` module before raising custom errors.

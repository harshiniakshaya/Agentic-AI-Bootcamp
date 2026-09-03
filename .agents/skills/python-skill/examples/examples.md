# Python Code Examples

This document contains practical Python code snippets illustrating best practices.

## 1. Pydantic Model & Data Validation

```python
from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional

class AgentRequest(BaseModel):
    user_id: str = Field(..., description="Unique user identifier")
    query: str = Field(..., description="User prompt or task instruction")
    tags: List[str] = Field(default_factory=list, description="Metadata tags")
    max_tokens: Optional[int] = Field(default=1024, description="Token limit")

# Instantiation & Data Validation
request = AgentRequest(
    user_id="usr_9988",
    query="Analyze current cloud infrastructure costs",
    tags=["aws", "cost-analysis"]
)
print(request.model_dump_json(indent=2))
```

## 2. Async HTTP Fetching with `httpx`

```python
import asyncio
import httpx
from typing import Dict, Any

async def fetch_api_data(url: str, timeout: float = 10.0) -> Dict[str, Any]:
    async with httpx.AsyncClient(timeout=timeout) as client:
        try:
            response = await client.get(url)
            response.raise_for_status()
            return response.json()
        except httpx.HTTPStatusError as exc:
            raise RuntimeError(f"HTTP error {exc.response.status_code} requesting {url}") from exc
        except httpx.RequestError as exc:
            raise RuntimeError(f"Network error connecting to {url}: {exc}") from exc

async def main():
    data = await fetch_api_data("https://api.github.com/orgs/langchain-ai")
    print(f"Organization Name: {data.get('name')}")

if __name__ == "__main__":
    asyncio.run(main())
```

## 3. Safe Environment Loading

```python
import os
from dotenv import load_dotenv, find_dotenv

def get_required_env(key: str) -> str:
    load_dotenv(find_dotenv())
    value = os.getenv(key)
    if not value:
        raise ValueError(f"Environment variable '{key}' is required but not set in .env")
    return value

api_key = get_required_env("GROQ_API_KEY")
```

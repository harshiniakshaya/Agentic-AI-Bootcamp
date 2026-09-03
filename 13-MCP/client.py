from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv("../.env")

import asyncio
import os

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio"
            },
            "weather": {
                "url": "http://127.0.0.1:8000/mcp",
                "transport": "streamable_http"
            }
        }
    )

    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY", "")
    tools = await client.get_tools()
    model = ChatGroq(
        model = "openai/gpt-oss-120b"
    )
    agent = create_agent(
        model, tools
    )
    math_response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "what is (3+5)x12?"
                }
            ]
        }
    )
    print(f"Math response: {math_response['messages'][-1].content}")

    weather_response = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "what is the weather in chennai?"
                }
            ]
        }
    )
    print(f"Weather response: {weather_response['messages'][-1].content}")
    

asyncio.run(main())
from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langserve import add_routes
import os
from dotenv import load_dotenv
load_dotenv("../../.env")

groq_api_key = os.getenv("GROQ_API_KEY")
llm = ChatGroq(
    model = "llama-3.1-8b-instant",
    groq_api_key = groq_api_key
)

# Create Prompt Template
system_template = "Translate the following message into {language} language"
prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_template),
    ("user", "message: {text}")
])

# Create Ouput Parser
parser = StrOutputParser()

# Create Chain
chain = prompt_template | llm | parser

# App definition
app = FastAPI(
    title= "Langchain Server",
    version= "1.0",
    description= "A simple API server using Langchain runnable interface"
)

# Add Chain route
add_routes(
    app,
    chain,
    path = "/chain"
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host = "127.0.0.1", #http://127.0.0.1:8000/docs
        port = 8000
    )
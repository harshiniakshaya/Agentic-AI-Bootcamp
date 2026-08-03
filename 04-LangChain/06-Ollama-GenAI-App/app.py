import os
from dotenv import load_dotenv
import streamlit as st #streamlit run app.py
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv("../../.env")

# LangSmith Tracking
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_ENDPOINT"] = "https://api.smith.langchain.com"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY").replace('"', '').replace("'", "")
os.environ["LANGCHAIN_PROJECT"] = "GenAIAppWithLangChain"

# Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system","You are a helpful assistant. Please respond to the question asked"),
    ("user","Question: {question}")
])

# Streamlit Framework
st.title("LangChain Demo With Google Gemma 2B Model")
input_text = st.text_input("What question you have in mind?")

# Ollama Gemma 2B Model
llm = ChatOllama(model = "gemma:2b")
output_parser = StrOutputParser()

chain = prompt | llm | output_parser

if input_text:
    response = chain.invoke({
        "question": input_text
    })
    st.write(response)
import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
import json

class DisplayResultStreamlit:
    def __init__(self, usecase, graph, user_message):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message

    def display_result_on_ui(self):
        usecase = self.usecase
        graph = self.graph
        user_message = self.user_message
        if usecase == "Basic Chatbot":
            with st.chat_message("user"):
                st.write(user_message)
            for event in graph.stream({
                "messages": [
                    ("user", user_message)
                ]
            }):
                print(event.values())
                for value in event.values():
                    msg = value.get("messages")
                    if msg:
                        with st.chat_message("assistant"):
                            st.write(msg.content if hasattr(msg, "content") else str(msg))

        elif usecase == "Chatbot with Web Tool":
            initial_state = {"messages": [HumanMessage(content=user_message)]}
            res = graph.invoke(initial_state)
            for message in res["messages"]:
                if isinstance(message, HumanMessage):
                    with st.chat_message("user"):
                        st.write(message.content)
                elif isinstance(message, ToolMessage):
                    with st.chat_message("assistant"):
                        st.markdown("**🔧 Tool Execution Result:**")
                        st.write(message.content)
                elif isinstance(message, AIMessage) and message.content:
                    with st.chat_message("assistant"):
                        st.write(message.content)

        elif usecase == "AI News":
            with st.chat_message("user"):
                st.write(f"Fetch {user_message} AI News")
            with st.spinner("Fetching and summarizing latest AI News..."):
                try:
                    initial_state = {"messages": [HumanMessage(content=user_message)]}
                    res = graph.invoke(initial_state)
                    summary = res.get("summary")
                    filename = res.get("filename")
                    if summary:
                        with st.chat_message("assistant"):
                            st.markdown(summary)
                        if filename:
                            st.success(f"Summary saved to `{filename}`")
                    else:
                        st.error("Error: Could not generate AI News summary.")
                except Exception as e:
                    st.error(f"Error executing AI News workflow: {e}")
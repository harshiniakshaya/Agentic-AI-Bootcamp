import streamlit as st 

from src.frontend.load import LoadStreamlitUI

def load_ui():
    """
    
    """

    # Load UI
    ui = LoadStreamlitUI()
    user_input = ui.load_streamlit_ui()

    if not user_input:
        st.error("Error: Failed to load user input from the UI!")
        return

    user_message = st.chat_input("Enter your message: ")
    if user_message:
        return
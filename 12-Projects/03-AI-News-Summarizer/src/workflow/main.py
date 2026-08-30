import streamlit as st 

from src.frontend.load import LoadStreamlitUI
from src.workflow.LLMs.groqLLM import GroqLLM
from src.workflow.graph.graph_builder import GraphBuilder
from src.frontend.display_result import DisplayResultStreamlit

def load_ui():
    """
    
    """

    # Load UI
    ui = LoadStreamlitUI()
    user_input = ui.load_streamlit_ui()
    # print(user_input)

    if not user_input:
        st.error("Error: Failed to load user input from the UI!")
        return

    user_message = st.chat_input("Enter your message: ")

    usecase = user_input.get("selected_usecase")

    # Check if AI News "Fetch latest AI News" button was clicked in sidebar
    if usecase == "AI News" and st.session_state.get("IsFetchButtonClicked"):
        time_frame = st.session_state.get("time_frame", "Daily")
        user_message = time_frame
        st.session_state["IsFetchButtonClicked"] = False

    if user_message:
        try:
            obj_llm_config = GroqLLM(
                user_controls_input=user_input
            )
            model = obj_llm_config.get_llm_model()
            if not model:
                st.error("Error: LLM model could not be initialized!")
                return

            if not usecase:
                st.error("Error: No use case selected.")
                return

            graph_builder = GraphBuilder(model)
            try:
                graph = graph_builder.setup_graph(usecase)
                DisplayResultStreamlit(usecase, graph, user_message).display_result_on_ui()
            except Exception as e:
                st.error(f"Error: Graph set up failed!!!\n{e}")
                return

        except Exception as e:
            st.error(f"Error: Graph set up failed!\n{e}")
            return

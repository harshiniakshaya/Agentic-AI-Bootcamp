from src.workflow.state.state import State

class ChatbotWithWebToolNode:
    """
    Chatbot logic enhanced with tool integration
    """
    def __init__(self, model):
        self.llm = model

    # METHOD 1
    def process(self, state: State) -> dict:
            """
            Processes the input state and generates a response with tool integration.
            """
            user_input = state["messages"][-1] if state["messages"] else ""
            llm_response = self.llm.invoke([
                 {
                      "role": "user",
                      "content": user_input
                 }
            ])

            tools_response = f"Tool integration for: '{user_input}'"

            return {
                "messages": [
                     llm_response,
                     tools_response
                ]
            }

    # METHOD 2
    def create_chatbot(self, tools):
        
        """
        Returns a chatbot node function
        """
        llm_with_tools = self.llm.bind_tools(tools)

        def chatbot_node(state: State):
            """
            Chatbot logic for processing the input state and returning a response
            """
            return {
                "messages": [
                    llm_with_tools.invoke(state["messages"])
                ]
            }
        return chatbot_node

    
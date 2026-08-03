**Message History in LangChain**

Message history in LangChain refers to the storage and management of past conversation messages (such as user inputs and AI responses) so that a model can maintain context across multiple interactions.

**Why it is needed**

LLMs are stateless by default, meaning they do not remember previous interactions. Message history allows the system to provide context from earlier messages, enabling more natural and coherent conversations.

**How it works**

1. User sends a message  
2. The message is stored in history  
3. The model generates a response  
4. The response is also stored  
5. Future queries are sent along with previous messages  

**Types of messages**

- HumanMessage → messages from the user  
- AIMessage → responses from the model  
- SystemMessage → instructions or system-level context  

**Example**

User: "What is AI?"  
AI: "AI stands for Artificial Intelligence."  
User: "Give examples"  

Without history → model may not understand "examples of what"  
With history → model understands the context is about AI
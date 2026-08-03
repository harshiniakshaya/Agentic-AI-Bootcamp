# Agent Basics

## Topics Covered Previously

Before understanding agents, the following concepts were introduced:

* Chains
* Routers
* Tools
* Chatbots with single and multiple tools
* Conditional edges
* Node conditions

These concepts form the foundation for building AI agents. 

---

# Basic Chatbot with Tools

### Architecture

```text
Start
   │
   ▼
  LLM
   │
 ┌─┴──────────┐
 │            │
 ▼            ▼
Tool Call     End
 │
 ▼
End
```

### Working

1. User gives a natural language input.
2. Input goes to the LLM.
3. LLM decides:

   * Does it need a tool?

     * Yes → Call the tool.
     * No → Generate the answer and end.

### Key Point

The **LLM acts as the brain** of the chatbot by deciding whether a tool call is required. 

---

# What is an Agent?

An **Agent** is a system that can make decisions **without human intervention**.

It decides:

* Whether to call a tool.
* Which tool to call.
* Whether another tool is needed.
* When to stop and return the final answer. 

---

# ReAct Agent Architecture

**ReAct = Reason + Act**

It is a **general agent architecture** consisting of three important stages:

1. Act
2. Observe
3. Reason 

---

# 1. Act

### Definition

The model performs an action based on the user's input.

Usually this means:

* Calling a tool.
* Or deciding that no tool is required.

### Example

Input:

```text
What is 5 + 5?
```

LLM checks:

* Is there an Add tool?

  * Yes → Call Add tool.
  * No → Answer directly.

**Purpose:** Decide what action to perform. 

---

# 2. Observe

### Definition

After the tool executes, **do not end the conversation**.

Instead:

* Take the tool's output.
* Send it back to the LLM.

Example:

```
Add Tool

5 + 5 = 10
```

Output returned to the LLM:

```
10
```

The LLM now has new information for the next decision. 

---

# 3. Reason

### Definition

The LLM reasons over:

* Original user input.
* Tool output.

Then decides:

* Call another tool?
* Or finish the conversation?

This reasoning loop makes agents "smart." 

---

# ReAct Architecture Flow

```text
                User Input
                     │
                     ▼
                 ┌────────┐
                 │  LLM   │
                 └────────┘
                 /        \
                /          \
          End Answer     Tool Call
                             │
                             ▼
                         Execute Tool
                             │
                             ▼
                     Tool Result
                             │
                             ▼
                 ┌───────────────┐
                 │ Back to LLM   │
                 └───────────────┘
                             │
                 Reason Again
                             │
                 Another Tool?
                     │
          Yes ───────┘
                     │
                    No
                     ▼
                    End
```

Unlike a basic chatbot, the tool output is fed back into the LLM instead of ending immediately. 

---

# Example 1: Single Tool Call

### User Input

```text
What is 5 + 5?
```

### Execution

```
User
 ↓
LLM
 ↓
Add Tool
 ↓
10
 ↓
LLM
 ↓
End
```

Since the task is complete after one tool call, the conversation ends. 

---

# Example 2: Multiple Tool Calls

### User Input

```text
Please add 5 + 5 and then multiply by 3.
```

### Execution

```
User
 ↓
LLM
 ↓
Add Tool
 ↓
10
 ↓
LLM reasons again
 ↓
Multiply Tool
 ↓
30
 ↓
LLM
 ↓
End
```

The LLM:

1. Calls the Add tool.
2. Observes the result (`10`).
3. Reasons that another operation is required.
4. Calls the Multiply tool.
5. Observes the result (`30`).
6. Ends because the request is complete. 

---

# Why ReAct is Better

In a basic chatbot:

```
Tool
 ↓
End
```

In a ReAct agent:

```
Tool
 ↓
LLM
 ↓
Reason
 ↓
Tool (if needed)
 ↓
LLM
 ↓
End
```

This loop allows the agent to solve multi-step problems instead of stopping after a single tool execution. 

---

# Key Takeaways

* **LLM acts as the brain** and decides whether tools are needed.
* **ReAct = Reason + Act**.
* ReAct has three stages:

  1. **Act** – Perform an action (usually call a tool).
  2. **Observe** – Feed the tool's output back to the LLM.
  3. **Reason** – Decide the next action based on the tool's output and the original input.
* Unlike a basic chatbot, a ReAct agent can make **multiple sequential tool calls** before producing the final answer. 

---

# Quick Interview Questions

**Q1. What is an AI Agent?**

* An AI agent is a system that autonomously decides whether to use tools, which tools to use, and when to stop, based on the user's input. 

**Q2. What are the three stages of the ReAct architecture?**

* Act, Observe, and Reason. 

**Q3. Why is "Observe" important?**

* It returns the tool's output to the LLM so the model can continue reasoning instead of ending after one tool call. 

**Q4. How is a ReAct agent different from a basic chatbot with tools?**

* A basic chatbot ends after a tool executes, whereas a ReAct agent loops the tool output back to the LLM for further reasoning and possible additional tool calls. 
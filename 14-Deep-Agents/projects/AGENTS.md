# Agent Context - Deep Agents

## 1. Overview

A Deep Agent is an agentic system designed to handle complex, multi-step tasks by combining a language model with tools, planning, memory/context, and persistent resources.

A Deep Agent should not be thought of as simply:

```text
User → LLM → Response
```

Instead, a Deep Agent can be viewed as:

```text
                    ┌─────────────────────┐
                    │        User         │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │     Deep Agent      │
                    │                     │
                    │ Instructions        │
                    │ Planning            │
                    │ Reasoning           │
                    │ State               │
                    │ Tool Selection      │
                    └──────────┬──────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
        ┌──────────┐     ┌──────────┐     ┌──────────┐
        │  Model   │     │  Tools   │     │ Backend  │
        └──────────┘     └──────────┘     └──────────┘
                              │                │
                              ▼                ▼
                         External         Files/Data/
                         Systems          Resources
```

The agent decides what actions are required to accomplish the user's goal.

---

# 2. Core Architecture

A Deep Agent can be understood through the following components:

```text
┌──────────────────────────────────────────────┐
│                  DEEP AGENT                  │
│                                              │
│  ┌──────────────┐      ┌─────────────────┐  │
│  │ Instructions  │      │      State      │  │
│  └──────────────┘      └─────────────────┘  │
│                                              │
│  ┌──────────────┐      ┌─────────────────┐  │
│  │     Model    │◄────►│     Planning    │  │
│  └──────────────┘      └─────────────────┘  │
│          │                                   │
│          ▼                                   │
│  ┌────────────────────────────────────────┐  │
│  │                 Tools                  │  │
│  └────────────────────────────────────────┘  │
│          │                                   │
│          ▼                                   │
│  ┌────────────────────────────────────────┐  │
│  │                Backend                 │  │
│  └────────────────────────────────────────┘  │
│          │                                   │
│          ▼                                   │
│  Files / Database / APIs / External Systems │
└──────────────────────────────────────────────┘
```

---

# 3. Model

The model is the reasoning engine used by the agent.

It is responsible for:

* Understanding the user's request
* Reasoning about the task
* Deciding what actions may be necessary
* Selecting tools
* Interpreting tool results
* Producing the final response

Conceptually:

```text
User Request
     ↓
   Model
     ↓
Decide what to do
     ↓
Tool / Action
     ↓
Observe result
     ↓
Model
     ↓
Next action or final response
```

The model itself does not necessarily perform external operations. Tools provide the ability to interact with external systems.

---

# 4. Instructions

Instructions define how the agent should behave.

They may contain:

* Agent role
* Objectives
* Rules
* Constraints
* Preferred workflows
* Domain knowledge
* Formatting requirements

Example:

```text
You are a research agent.

Research the requested topic.
Use available tools when necessary.
Verify important information.
Provide a concise summary with sources.
```

Instructions are different from tools.

Instructions tell the agent **what it should do**.

Tools provide the ability to **actually do something**.

---

# 5. Tools

Tools allow the agent to interact with systems outside the language model.

Examples:

```text
Tools
 ├── Web Search
 ├── Calculator
 ├── Database
 ├── API
 ├── File Operations
 ├── Python
 └── Custom Functions
```

A typical agent loop is:

```text
User
 ↓
Agent
 ↓
Model decides:
"I need information"
 ↓
Call tool
 ↓
Tool returns result
 ↓
Model interprets result
 ↓
Call another tool OR answer
```

The agent should use tools when they provide information or capabilities that the model cannot reliably obtain by reasoning alone.

---

# 6. Planning

Planning is one of the important characteristics of a Deep Agent.

Simple tasks may require one action:

```text
Request
  ↓
Action
  ↓
Answer
```

Complex tasks may require multiple steps:

```text
                    User Task
                        │
                        ▼
                     Planning
                        │
            ┌───────────┼───────────┐
            ▼           ▼           ▼
         Task 1       Task 2       Task 3
            │           │           │
            ▼           ▼           ▼
         Action       Action       Action
            │           │           │
            └───────────┼───────────┘
                        ▼
                    Combine Results
                        │
                        ▼
                    Final Answer
```

The agent should decompose complex tasks into smaller actionable steps.

---

# 7. Agent Loop

A useful mental model for an agent is:

```text
        ┌───────────────┐
        │  Receive Task │
        └───────┬───────┘
                ↓
        ┌───────────────┐
        │ Understand    │
        │ Task          │
        └───────┬───────┘
                ↓
        ┌───────────────┐
        │ Create Plan   │
        └───────┬───────┘
                ↓
        ┌───────────────┐
        │ Take Action   │
        └───────┬───────┘
                ↓
        ┌───────────────┐
        │ Observe       │
        │ Result        │
        └───────┬───────┘
                ↓
        ┌────────────────┐
        │ Task Complete? │
        └───────┬────────┘
             No │  Yes
                │
          ┌─────┘       └──────► Final Response
          ▼
       Re-plan
          │
          └──────────────► Action
```

This loop allows an agent to adapt based on the results of previous actions.

---

# 8. Backend

A backend provides the agent with access to persistent or external resources.

For example, a filesystem backend may allow an agent to work with files.

Conceptually:

```text
Agent
  │
  ▼
Backend
  │
  ├── Read
  ├── Write
  ├── Edit
  ├── Search
  └── Manage resources
```

The backend should be considered separately from the model.

The model reasons about what should happen.

The backend provides mechanisms for interacting with resources.

Backend implementations and APIs may vary depending on the installed Deep Agents version.

---

# 9. Filesystem-Based Agents

A filesystem-enabled agent can work with project files.

Example project:

```text
project/
│
├── Agent.md
├── README.md
├── src/
│   ├── main.py
│   └── utils.py
│
├── data/
│   └── input.json
│
└── tests/
    └── test_main.py
```

The agent may:

```text
Inspect files
     ↓
Understand project
     ↓
Plan changes
     ↓
Modify files
     ↓
Run/check code
     ↓
Inspect results
     ↓
Fix problems
```

This is particularly useful for coding agents.

---

# 10. Agent.md

`Agent.md` can contain persistent instructions and domain context that an agent can load when it starts or when the file is explicitly provided to the agent.

It can contain:

* Project architecture
* Coding conventions
* Agent instructions
* Domain knowledge
* Important constraints
* File descriptions
* Development workflow
* Information the agent should remember while working

Example:

```text
Agent.md
   │
   ├── Agent role
   ├── Project architecture
   ├── Important rules
   ├── Coding conventions
   └── Domain knowledge
```

The existence of an `Agent.md` file does not automatically guarantee that every Deep Agents setup will load it. The agent/application must have a mechanism that reads or injects the file into the agent's context.

---

# 11. Context

Context is the information available to the agent while solving a task.

Context may include:

```text
Context
 ├── User request
 ├── System instructions
 ├── Agent instructions
 ├── Conversation history
 ├── Tool results
 ├── Files
 └── Retrieved information
```

A major challenge in agent systems is managing context efficiently.

Large amounts of information should not always be placed directly into the model context.

Files and external resources can be used to store information and retrieve only what is needed.

---

# 12. State

State represents information maintained during an agent's execution.

It can include things such as:

* Current task
* Intermediate results
* Tool results
* Progress
* Messages
* Variables
* Execution information

Conceptually:

```text
                    Agent State
                        │
       ┌────────────────┼────────────────┐
       ▼                ▼                ▼
   Messages          Progress        Results
       │                │                │
       └────────────────┼────────────────┘
                        ▼
                     Agent
```

State and long-term storage are related but are not necessarily the same thing.

---

# 13. Memory

Memory refers to information that can persist beyond a single interaction or execution.

A simplified distinction is:

```text
Context
  = Information currently available to the model

State
  = Information maintained during execution

Memory
  = Information retained for future interactions
```

Example:

```text
Current task
    ↓
Context / State

User preference saved for future tasks
    ↓
Memory
```

Memory architecture depends on the specific agent framework and application.

---

# 14. Subagents

A Deep Agent can delegate specialized work to subagents.

Example:

```text
                       Main Agent
                           │
          ┌────────────────┼────────────────┐
          │                │                │
          ▼                ▼                ▼
    Research Agent     Coding Agent     Testing Agent
          │                │                │
          ▼                ▼                ▼
      Research           Code             Tests
          │                │                │
          └────────────────┼────────────────┘
                           ▼
                     Main Agent
                           │
                           ▼
                      Final Result
```

Subagents are useful when:

* A task has clearly separable components
* Specialized instructions are useful
* Parallel or delegated work is beneficial
* The main agent would otherwise become overloaded

Subagents should not be introduced unnecessarily for very simple tasks.

---

# 15. Main Agent vs Subagent

The main agent is responsible for the overall task.

A subagent is responsible for a delegated portion of the task.

```text
Main Agent
   │
   ├── Understand overall objective
   ├── Plan
   ├── Delegate
   ├── Monitor results
   └── Produce final result

Subagent
   │
   ├── Receive specific task
   ├── Perform specialized work
   └── Return result
```

---

# 16. Deep Agent vs Simple LLM Call

A simple LLM application might look like:

```text
User
 ↓
Prompt
 ↓
LLM
 ↓
Response
```

An agentic application looks more like:

```text
User
 ↓
Agent
 ↓
Understand task
 ↓
Plan
 ↓
Use tools
 ↓
Inspect results
 ↓
Re-plan if necessary
 ↓
Use more tools
 ↓
Complete task
 ↓
Response
```

The key difference is the ability to perform multi-step actions rather than simply generating one response.

---

# 17. Example: Coding Agent

Suppose the user asks:

```text
Fix the authentication bug in my project.
```

A Deep Agent might perform:

```text
1. Inspect project
       ↓
2. Find authentication code
       ↓
3. Read relevant files
       ↓
4. Understand the bug
       ↓
5. Create a plan
       ↓
6. Modify code
       ↓
7. Run tests
       ↓
8. Inspect failures
       ↓
9. Fix remaining issues
       ↓
10. Run tests again
       ↓
11. Report result
```

The agent is therefore operating as an iterative problem solver.

---

# 18. Important Mental Model

When reasoning about Deep Agents, use this mental model:

```text
                 ┌───────────────┐
                 │     USER      │
                 └───────┬───────┘
                         │
                         ▼
                 ┌───────────────┐
                 │  DEEP AGENT   │
                 │               │
                 │ Instructions  │
                 │ Planning      │
                 │ State         │
                 │ Context       │
                 └───────┬───────┘
                         │
                         ▼
                 ┌───────────────┐
                 │     MODEL     │
                 └───────┬───────┘
                         │
                  Decide next action
                         │
             ┌───────────┼───────────┐
             ▼           ▼           ▼
           Tool        Backend    Subagent
             │           │           │
             └───────────┼───────────┘
                         ▼
                      Results
                         │
                         ▼
                       Model
                         │
                 ┌───────┴───────┐
                 │               │
              Continue          Done
                 │               │
                 └──────►   Response
```

---

# 19. Key Principles

When building Deep Agents:

1. **Give the agent a clear objective.**
2. **Provide tools only when they are useful.**
3. **Use planning for complex tasks.**
4. **Use files/backends for information that should not always occupy the context window.**
5. **Use subagents for meaningful delegation.**
6. **Keep agent instructions explicit.**
7. **Validate important tool results.**
8. **Allow the agent to inspect and correct its own work where appropriate.**
9. **Do not assume framework APIs are identical across versions.**
10. **Separate model reasoning from external actions.**

---

# 20. Learning Checklist

The following concepts are important when learning Deep Agents:

* [ ] What is an agent?
* [ ] How is an agent different from an LLM call?
* [ ] What is an agent loop?
* [ ] What is planning?
* [ ] What are tools?
* [ ] What is a backend?
* [ ] How does filesystem access work?
* [ ] What is context?
* [ ] What is state?
* [ ] What is memory?
* [ ] What are subagents?
* [ ] How does delegation work?
* [ ] How does an agent interact with files?
* [ ] How does an agent recover from tool errors?
* [ ] How does an agent verify its work?
* [ ] How does persistent information get loaded?
* [ ] How do different Deep Agents versions affect APIs?

---

# 21. Core Principle

A Deep Agent should be viewed as an **autonomous, tool-using, planning system** rather than simply a chatbot.

The fundamental pattern is:

```text
Understand
    ↓
Plan
    ↓
Act
    ↓
Observe
    ↓
Reason
    ↓
Act Again
    ↓
Verify
    ↓
Complete
```

The goal of a Deep Agent is not merely to generate text.

The goal is to **use reasoning, tools, context, state, files, and delegation to accomplish a task**.

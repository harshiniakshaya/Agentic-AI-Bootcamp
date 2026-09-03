# LangGraph Development Instructions

Follow these step-by-step guidelines when designing and implementing LangGraph workflows.

## 1. State Definition (`StateSchema`)
- Define state schemas using `typing_extensions.TypedDict` (or `pydantic.BaseModel`).
- Explicitly declare **all keys** returned by graph nodes in the `TypedDict` schema (e.g., `messages`, `summary`, `filename`, `results`). Undeclared keys are stripped by LangGraph when compiling state.
- Use `Annotated[List, add_messages]` for message lists so new messages are appended instead of overwritten.

## 2. Graph Construction Workflow
1. Initialize `StateGraph(StateSchema)`.
2. Register node functions using `builder.add_node("node_name", node_function)`.
3. Set the entry point (`builder.set_entry_point("node_name")` or `builder.add_edge(START, "node_name")`).
4. Define standard directed edges (`builder.add_edge("node_a", "node_b")`).
5. Define conditional edges (`builder.add_conditional_edges("node_a", routing_function, mapping_dict)`).
6. Compile the graph (`graph = builder.compile()`).

## 3. Node Functions & State Mutability
- Each node function receives `state: StateSchema` as its input parameter.
- Return a `dict` containing **only the state keys being updated** by that specific node.
- Keep node functions decoupled, functional, and side-effect free where possible.

## 4. Invocation & Async Execution
- For async applications (FastAPI, Streamlit, async CLI), invoke compiled graphs using `await graph.ainvoke(initial_state)`.
- Use `graph.astream()` for streaming events or real-time token output.

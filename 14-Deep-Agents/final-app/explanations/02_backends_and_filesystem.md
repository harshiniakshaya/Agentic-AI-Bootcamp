# Notebook 2: Backends & Filesystem Operations

## 1. Concept Overview

Deep Agents decouple **reasoning** from **resource management**. While the LLM decides *what* action to take, a **Backend** provides the mechanisms to read, write, edit, and inspect files or external state.

```text
Deep Agent → Model (Reasons) → Tools → Backend (Filesystem / State / DB)
```

---

## 2. Backend Types in Deep Agents

1. **`StateBackend`**: An in-memory virtual filesystem backend stored inside the graph state. Ideal for serverless or stateless environments where files are loaded in memory.
2. **Filesystem Backend**: Direct access to local workspace files allowing agents to read code, write documentation, edit files, and execute scripts.

---

## 3. Seed Files & `create_file_data`

The `StateBackend` allows pre-seeding virtual files into the agent's memory using `create_file_data()`:

```python
from pathlib import Path
from deepagents import create_deep_agent
from deepagents.backends import StateBackend
from deepagents.backends.utils import create_file_data

# Seed skills or configuration files into in-state memory
virtual_files = {
    "/skills/python-skill/SKILL.md": create_file_data(
        Path("skills/python-skill/SKILL.md").read_text(encoding="utf-8")
    ),
    "/notes/todo.txt": create_file_data("1. Record video\n2. Edit video\n3. Upload video\n")
}

backend = StateBackend(files=virtual_files)

agent = create_deep_agent(
    model=model,
    backend=backend
)
```

# Notebook 4: Skills & Progressive Disclosure

## 1. Concept Overview

**Skills** are modular packages of instructions, runbooks, standards, and examples that extend an agent's domain capabilities without overloading the system prompt.

### Progressive Disclosure Architecture
```text
System Prompt → (Only skill metadata: names + descriptions)
                      ↓
           User asks domain query
                      ↓
        Agent reads /skills/<name>/SKILL.md
                      ↓
   Agent reads /skills/<name>/instruction.md & examples
                      ↓
           Executes task with expert precision
```

---

## 2. Skill Directory Structure

```text
skills/python-skill/
├── SKILL.md          # Frontmatter (name + description) + index
├── instruction.md    # Detailed coding rules & standards
└── examples/
    └── examples.md   # Reference implementations
```

---

## 3. Dynamic Skill Seeding in Deep Agents

```python
from pathlib import Path
from deepagents import create_deep_agent
from deepagents.backends import StateBackend
from deepagents.backends.utils import create_file_data

skill_names = ["python-skill", "langgraph-skill", "aws-skill", "report-writer-skill"]

virtual_skills = {}
for name in skill_names:
    skill_path = Path(f"skills/{name}/SKILL.md")
    if skill_path.exists():
        virtual_skills[f"/skills/{name}/SKILL.md"] = create_file_data(
            skill_path.read_text(encoding="utf-8")
        )

backend = StateBackend(files=virtual_skills)
agent = create_deep_agent(model=model, backend=backend)
```

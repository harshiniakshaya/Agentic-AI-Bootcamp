# Deep Agent Comprehensive Architecture Summary

## 1. Unified Architectural Diagram

```text
┌─────────────────────────────────────────────────────────────┐
│                    DEEP AGENT ECOSYSTEM                     │
│                                                             │
│  ┌───────────────────┐            ┌──────────────────────┐  │
│  │ System Prompt &   │            │ MemorySaver Check-   │  │
│  │ Instructions      │            │ pointer (Sessions)   │  │
│  └─────────┬─────────┘            └──────────┬───────────┘  │
│            │                                 │              │
│            ▼                                 ▼              │
│  ┌───────────────────┐            ┌──────────────────────┐  │
│  │ Groq Reasoning    │◄──────────►│ StateBackend         │  │
│  │ LLM Engine        │            │ (Virtual Filesystem) │  │
│  └─────────┬─────────┘            └──────────┬───────────┘  │
│            │                                 │              │
│            ▼                                 ▼              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Multi-Tool Suite (Tavily, Math, Python, File Tools) │   │
│  └─────────────────────────┬────────────────────────────┘   │
│                            │                                │
│                            ▼                                │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ Skills Repository (/skills/python, langgraph, aws)   │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Core Operational Lifecycle

1. **User Prompt Ingestion**: Query received via UI or API.
2. **Context Resolution**: Checkpointer loads past thread memory (`thread_id`).
3. **Skill Metadata Discovery**: Agent inspects available `/skills/` in virtual filesystem.
4. **ReAct Reasoning & Action Loop**: Model selects web search, file read/write, or skill instruction inspection.
5. **Observation Evaluation**: Tool results returned to context window.
6. **Report Generation**: If reporting requested, `report-writer-skill` formats markdown output with GitHub alerts and diffs.

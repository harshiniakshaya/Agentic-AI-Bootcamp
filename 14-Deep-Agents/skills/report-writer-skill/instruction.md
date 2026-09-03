# Report Generation Instructions

Whenever the Deep Agent completes an analysis, code modification, debugging task, or workflow execution, follow these step-by-step instructions to compile a report artifact.

## 1. Mandatory Report Structure
Every report must follow this standardized hierarchy:

1. **Title (`# [Report Topic]`)**: Clear, professional title describing the task or analysis.
2. **Executive Summary**: A 2-3 sentence overview highlighting key outcomes and critical decisions.
3. **Key Findings / Highlights**: Use bullet points or GitHub alert blocks (`> [!NOTE]`, `> [!IMPORTANT]`, `> [!WARNING]`).
4. **Detailed Implementation / Technical Analysis**: Grouped logically by component or module.
5. **Code & Configuration Changes**: Clean fenced code blocks (`python`, `bash`, `json`, `diff`).
6. **Verification & Testing Results**: Summary of tests run, exit codes, and empirical validation log output.
7. **Next Steps / Recommendations**: Actionable items or recommendations for further development.

## 2. GitHub Markdown Alert Formatting
Strategically use GitHub alert blocks for visual contrast:
- `> [!NOTE]` for contextual information or background explanation.
- `> [!TIP]` for performance optimizations or efficiency suggestions.
- `> [!IMPORTANT]` for essential steps or critical requirements.
- `> [!WARNING]` for compatibility risks or breaking changes.
- `> [!CAUTION]` for high-risk operations or potential security vulnerabilities.

## 3. Formatting Standards
- Keep bullet points concise and scannable.
- Use markdown tables to compare metrics, APIs, or parameters.
- Provide file basenames and line numbers for code references (e.g. `app.py:L15-L25`).
- Ensure no raw unformatted code or unindented text is left floating.

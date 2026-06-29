# Agent Researcher — CrewAI Multi-Agent System

A multi-agent AI system built with [CrewAI](https://crewai.com) that autonomously researches a given topic using live web search and produces a structured markdown report.

---

## Overview

This crew consists of two specialized agents that work sequentially:

1. **Senior AI Researcher** — searches the web using DuckDuckGo to gather relevant, up-to-date information on the topic.
2. **AI Engineer** — takes the research findings and expands them into a detailed, well-structured markdown report.

The final output is saved as `report.md` in the project root.

---

## Architecture

```
agent_researcher/
├── src/agent_researcher/
│   ├── config/
│   │   ├── agents.yaml       # Agent roles, goals, and backstories
│   │   └── tasks.yaml        # Task descriptions and expected outputs
│   ├── tools/
│   │   └── custom_tool.py    # DuckDuckGo search tool (no API key required)
│   ├── crew.py               # Crew assembly — agents, tasks, process
│   └── main.py               # Entry point with topic input
├── knowledge/
│   └── user_preference.txt   # Optional context injected into agents
├── .env.example              # Environment variables template
├── run.py                    # Simple entry point — just run this
├── .gitignore
├── pyproject.toml
└── README.md
```

> `report.md` is generated at runtime and included in the repository as a sample output.

### Agents

| Agent | Role | Tool |
|---|---|---|
| `researcher` | Senior AI Researcher — uncovers the latest developments on the topic | DuckDuckGo Web Search |
| `ai_enginner` | AI Engineer — turns research into a structured report | None |

### Tasks

| Task | Agent | Output |
|---|---|---|
| `research_task` | researcher | 10 bullet points summarizing key findings |
| `ai_enginner_task` | ai_enginner | Full markdown report saved to `report.md` |

### Execution Flow

```
Input: topic
  │
  ▼
research_task  ──→  ai_enginner_task  ──→  report.md
(Researcher)        (AI Engineer)
```

Process: **Sequential** — each task runs after the previous one completes.

---

## Requirements

- Python `>=3.10, <3.14`
- [uv](https://docs.astral.sh/uv/) package manager
- A Groq API key (free tier available at [console.groq.com](https://console.groq.com))

---

## Setup

**1. Install uv** (if not already installed):
```bash
pip install uv
```

**2. Install dependencies** from the portfolio root:
```bash
cd /path/to/ai_agents_portfolio
uv sync
```

**3. Configure your `.env` file** by copying the provided template:
```bash
cp .env.example .env
```
Then edit `.env` and fill in your API key:
```env
MODEL=groq/llama-3.3-70b-versatile
GROQ_API_KEY=your_groq_api_key_here
```

> The `MODEL` variable follows LiteLLM's provider/model format.
> Compatible providers: `groq/`, `gemini/`, `openrouter/`, `openai/`.

---

## Running the Agent

From the `agent_researcher/` directory:

```bash
python3 run.py
```

That's it. The script loads `.env` automatically and runs the full crew.

The topic is configured in `src/agent_researcher/main.py` under the `inputs` dict:
```python
inputs = {
    'topic': 'AI Agents and LLMs'  # change this to any topic
}
```

---

## Search Tool

The crew uses **DuckDuckGo** for web search — no API key required.

Implemented in `src/agent_researcher/tools/custom_tool.py` using CrewAI's `@tool` decorator:

```python
@tool("DuckDuckGo Web Search")
def duckduckgo_search(query: str) -> str:
    """Searches the web using DuckDuckGo. Returns titles, URLs, and summaries."""
    ...
```

---

## Output

After a successful run, `report.md` is generated in the project root with a full structured report. Example sections:

- Applications of AI LLMs
- Frameworks overview
- Industry impact
- Challenges and limitations

---

## Model Compatibility

| Provider | Model example | Notes |
|---|---|---|
| Groq | `groq/llama-3.3-70b-versatile` | Recommended — fast inference |
| Gemini | `gemini/gemini-2.0-flash` | High rate limits on paid tier |
| OpenRouter | `openrouter/meta-llama/llama-3.3-70b-instruct:free` | Free models available |
| OpenAI | `openai/gpt-4o-mini` | Requires `OPENAI_API_KEY` |

> **Note:** Free tier models (Groq, Gemini, OpenRouter) have TPM/RPM limits.
> For agentic workflows, `llama-3.3-70b-versatile` on Groq is the most stable free option.

---

## Customization

| File | What to modify |
|---|---|
| `config/agents.yaml` | Agent roles, goals, and backstories |
| `config/tasks.yaml` | Task descriptions and expected outputs |
| `tools/custom_tool.py` | Add or replace search/data tools |
| `crew.py` | Change process type, add agents/tasks |
| `main.py` | Change the input topic |

# AgentLens

**AI-Powered LLM Discovery Assistant for Agentic AI Workflows**

AgentLens is an intelligent CLI tool that helps developers discover and select the best LLMs for their agentic AI workflows — combining real-time web search with local LLM-powered analysis to deliver contextual recommendations.

---

## Features

- **Web-Powered Research** — Queries DuckDuckGo for up-to-date LLM benchmarks and comparisons
- **Intelligent Recommendations** — Uses a local Ollama LLM to analyze and recommend models based on your specific workflow
- **Rich Model Comparison** — Displays results in a formatted table with parameters, features, and tool-calling support
- **Function Calling Focus** — Specifically evaluates models for tool use and agentic capabilities

---

## Prerequisites

- **Python 3.11+**
- **Ollama** running locally with a model available (default: `minimax-m2.5:cloud`)
- **Ollama server** running at `http://localhost:11434`

---

## Installation

```bash
# Clone the repository
git clone https://github.com/niahmad7/AgentLens.git
cd agent-lens

# Install dependencies
pip install -e .
# or
pip install openai ollama duckduckgo-search ddgs tabulate ipykernel
```

## Usage

```bash
python agent_lens.py
```

The tool will prompt you to describe your agentic workflow. Example inputs:

- `marketing agentic flow with tool use`
- `real-time data extraction with web browsing`
- `multi-agent orchestration for customer support`

### Sample Output

```
AgentLens – LLM Recommender for Agentic Workflows (Ollama + DDG)
Describe your agentic workflow: marketing agentic flow with tool use

🔍 Searching web & generating recommendations...

+----------------------+-------------------------------+-----------+-------------------------+------------+
| Model                | Description                   | Params    | Features                | Tool Call  |
+----------------------+-------------------------------+-----------+-------------------------+------------+
| Anthropic Claude 3.5 | ...                           | ...       | ...                     | ...        |
| GPT-4o               | ...                           | ...       | ...                     | ...        |
+----------------------+-------------------------------+-----------+-------------------------+------------+
```

---

## Configuration

| Setting | Default | Description |
|---------|---------|-------------|
| Ollama URL | `http://localhost:11434/v1` | Ollama server endpoint |
| Ollama API Key | `ollama` | API key for Ollama (placeholder) |
| Default Model | `minimax-m2.5:cloud` | Model used for analysis |
| Web Results | `7` | Number of DuckDuckGo results per query |

To change defaults, edit the constants in `agent_lens.py`.

---

## Project Structure

```
agent-lens/
├── agent_lens.py        # Main application
├── pyproject.toml       # Project configuration
├── uv.lock              # Locked dependencies
└── README.md            # This file
```

---

## Dependencies

| Package | Purpose |
|---------|---------|
| `openai` | OpenAI-compatible API client |
| `ollama` | Ollama Python SDK |
| `duckduckgo-search` / `ddgs` | Web search |
| `tabulate` | Table formatting |
| `ipykernel` | Jupyter notebook support |

---

## License

Open-Source

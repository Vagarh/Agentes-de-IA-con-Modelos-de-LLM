# Examples

This directory contains practical examples of how to use the AI agents library.

## Getting Started

Before running the examples, make sure you have:

1. Installed the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up your API keys in a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_openai_key_here
   GOOGLE_API_KEY=your_google_key_here (optional)
   TAVILY_API_KEY=your_tavily_key_here (optional)
   SERPAPI_API_KEY=your_serpapi_key_here (optional)
   ```

## Examples Overview

### 01_simple_agent.py
Basic agent that answers questions using a language model without external tools.

**Run:**
```bash
python examples/01_simple_agent.py
```

### 02_search_agent.py
Agent with search capabilities for answering questions about current events.

**Run:**
```bash
python examples/02_search_agent.py
```

### 03_tool_agent.py
Multi-tool agent that can use search, Python REPL, and Wikipedia to handle complex queries.

**Run:**
```bash
python examples/03_tool_agent.py
```

### 04_custom_tools.py
Demonstrates how to create and integrate custom tools with an agent.

**Run:**
```bash
python examples/04_custom_tools.py
```

## Creating Your Own Agents

You can easily create your own agents by:

1. Importing the necessary components:
   ```python
   from agentes_ia_llm import SimpleAgent, SearchAgent, ToolAgent
   from agentes_ia_llm.config import get_config
   ```

2. Loading configuration:
   ```python
   config = get_config()
   config.set_env_vars()
   ```

3. Creating an agent:
   ```python
   agent = ToolAgent(temperature=0.7, verbose=True)
   ```

4. Running queries:
   ```python
   response = agent.run("Your question here")
   ```

## Notebooks

For interactive examples and tutorials, check out the `notebooks/` directory which contains Jupyter notebooks with detailed explanations.

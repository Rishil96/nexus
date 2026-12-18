# Nexus

A personal AI assistant built as a small, stable chatbot core that grows through MCP servers.

The core is a LangGraph agent with a Streamlit chat UI. New capabilities are meant to be standalone MCP servers that plug into the core, so the core itself rarely changes.

## Stack

- Python 3.13, managed with `uv`
- LangGraph for orchestration
- OpenAI via `langchain-openai`
- Streamlit for the UI
- `pydantic-settings` for configuration

## How it works

The graph has two nodes. The agent node calls the LLM with the tools bound, and the tool node runs any requested tools. A conditional edge routes the agent either to the tool node or to the end, and the tool node always returns to the agent. Conversation history is kept per thread by an in-memory checkpointer.

## Setup

1. Clone the repository.
2. Install `uv` package manager.
3. Navigate to the project root folder via command prompt and run the below command to install dependencies
    ```bash
    uv sync
    ```
4. Create a `.env` file in the repo root:
    ```
    OPENAI_API_KEY=your-key-here
    MODEL_NAME=openai-model-name
    ```

## Run

```bash
uv run streamlit run src/nexus/app.py
```

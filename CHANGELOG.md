# Change Log

All the notable changes to this project will be documented in this file

## v1.0.0 - (2026-12-18)

### Add
- LangGraph agent with an agent node, a tool node, and a conditional loop between them
- Custom graph state with an `add_messages` reducer
- Three dummy tools: current date and time (IST), coin flip, and dice roll
- Single tools registry shared by the agent and the tool node
- Settings loaded from `.env` or the environment with `pydantic-settings`
- In-memory conversation history per thread using a checkpointer
- Streamlit chat UI with message history, a loading spinner, and error handling
- README with setup and run instructions
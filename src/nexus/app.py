import uuid

import streamlit as st
from langchain_core.messages import HumanMessage

from nexus.graph.builder import graph

# UI
st.title("Nexus")

# Set conversation ID
if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

# Configure thread ID for graph
config = {"configurable": {"thread_id": st.session_state.thread_id}}

# Read user message
prompt = st.chat_input("Message Nexus")

# Store message history for a single conversation
messages = graph.get_state(config).values.get("messages", [])

# Load message history
for message in messages:
    if message.type == "human":
        with st.chat_message("user"):
            st.write(message.content)
    elif message.type == "ai" and message.content != "":
        with st.chat_message("ai"):
            st.write(message.content)

if prompt:
    with st.chat_message("user"):
        st.write(prompt)
    try:
        # AI message response
        with st.spinner("Thinking..."):
            ai_response = graph.invoke({"messages": [HumanMessage(str(prompt))]}, config=config)
        with st.chat_message("ai"):
            st.write(ai_response["messages"][-1].content)
    except Exception as e:
        st.error(f"Something went wrong: {e}")

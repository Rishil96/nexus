from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import StateGraph, START
from langgraph.prebuilt import ToolNode, tools_condition
from nexus.graph.agent import agent_node
from nexus.graph.registry import tools_list
from nexus.graph.state import State


# Graph and Tool node object
graph_builder = StateGraph(State)   # noqa
tool_node = ToolNode(tools_list)
checkpointer = InMemorySaver()

# Create nodes
graph_builder.add_node("agent_node", agent_node)    # noqa
graph_builder.add_node("tools", tool_node)

graph_builder.add_edge(START, "agent_node")
graph_builder.add_conditional_edges("agent_node", tools_condition)
graph_builder.add_edge("tools", "agent_node")

graph = graph_builder.compile(checkpointer=checkpointer)

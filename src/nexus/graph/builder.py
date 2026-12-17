from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.graph import StateGraph, START
from nexus.graph.agent import agent_node
from nexus.graph.state import State
from nexus.graph.tools import flip_coin, get_current_date_and_time, roll_dice

# Graph and Tool node object
graph_builder = StateGraph(State)
tool_node = ToolNode([flip_coin, get_current_date_and_time, roll_dice])

# Create nodes
graph_builder.add_node("agent_node", agent_node)
graph_builder.add_node("tools", tool_node)

graph_builder.add_edge(START, "agent_node")
graph_builder.add_conditional_edges("agent_node", tools_condition)
graph_builder.add_edge("tools", "agent_node")

graph = graph_builder.compile()

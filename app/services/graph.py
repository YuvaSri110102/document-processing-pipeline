from langgraph.graph import StateGraph, END
from app.schemas.state import GraphState

from app.services.agents.segregator import segregator_node
from app.services.agents.id_agent import id_agent_node
from app.services.agents.discharge_agent import discharge_agent_node
from app.services.agents.itemized_agent import itemized_agent_node
from app.services.aggregator import aggregator_node


def build_graph():
    workflow = StateGraph(GraphState)

    workflow.add_node("segregator", segregator_node)
    workflow.add_node("id_agent", id_agent_node)
    workflow.add_node("discharge_agent", discharge_agent_node)
    workflow.add_node("itemized_agent", itemized_agent_node)
    workflow.add_node("aggregator", aggregator_node)

    # Flow definition
    workflow.set_entry_point("segregator")

    workflow.add_edge("segregator", "id_agent")
    workflow.add_edge("segregator", "discharge_agent")
    workflow.add_edge("segregator", "itemized_agent")

    workflow.add_edge("id_agent", "aggregator")
    workflow.add_edge("discharge_agent", "aggregator")
    workflow.add_edge("itemized_agent", "aggregator")

    workflow.add_edge("aggregator", END)

    return workflow.compile()

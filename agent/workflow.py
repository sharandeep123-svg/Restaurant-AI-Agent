
from langgraph.graph import StateGraph, START, END

from agent.state import RestaurantState

from agent.nodes import (
    classify_intent,
    menu_assistant,
    food_recommendation,
    order_assistant,
    reservation_assistant,
    general_assistant,
    greeting_assistant,
    order_status_assistant
)


# Conditional routing function
def route_intent(state: RestaurantState):

    intent = state["intent"]

    if intent == "greeting":
        return "greeting"

    elif intent == "menu":
        return "menu"

    elif intent == "recommendation":
        return "recommendation"

    elif intent == "order":
        return "order"

    elif intent == "reservation":
        return "reservation"

    elif intent == "order_status":
        return "order_status"

    else:
        return "general"


# Create workflow
def create_workflow():

    builder = StateGraph(RestaurantState)

    # Add nodes
    builder.add_node("classify_intent", classify_intent)
    builder.add_node("greeting", greeting_assistant)
    builder.add_node("menu", menu_assistant)
    builder.add_node("recommendation", food_recommendation)
    builder.add_node("order", order_assistant)
    builder.add_node("reservation", reservation_assistant)
    builder.add_node("order_status", order_status_assistant)
    builder.add_node("general", general_assistant)

    # Starting point
    builder.add_edge(START, "classify_intent")

    # Conditional routing
    builder.add_conditional_edges(
        "classify_intent",
        route_intent,
        {
            "greeting": "greeting",
            "menu": "menu",
            "recommendation": "recommendation",
            "order": "order",
            "reservation": "reservation",
            "order_status": "order_status",
            "general": "general"
        }
    )

    # Connect nodes to END
    builder.add_edge("greeting", END)
    builder.add_edge("menu", END)
    builder.add_edge("recommendation", END)
    builder.add_edge("order", END)
    builder.add_edge("reservation", END)
    builder.add_edge("order_status", END)
    builder.add_edge("general", END)

    # Compile workflow
    app = builder.compile()

    return app


from agent.state import RestaurantState
from llm import llm


# ==========================================
# RESTAURANT MENU
# ==========================================

RESTAURANT_MENU = """
VEGETARIAN ITEMS:
1. Veg Burger - Rs.120
2. Paneer Pizza - Rs.250
3. Veg Biryani - Rs.180
4. Masala Dosa - Rs.90
5. French Fries - Rs.100

NON-VEGETARIAN ITEMS:
6. Chicken Biryani - Rs.220
7. Chicken Burger - Rs.160
8. Chicken Pizza - Rs.280

BEVERAGES:
9. Cold Coffee - Rs.80
10. Fresh Lime Juice - Rs.60
"""


# ==========================================
# COMMON FUNCTION TO GENERATE AI RESPONSES
# ==========================================

def generate_response(state: RestaurantState, instruction: str):

    query = state["user_query"]

    prompt = f"""
    Green Chilli Restaurant AI Assistant.

    Your task:
    {instruction}

    Restaurant Menu:
    {RESTAURANT_MENU}

    Customer message: {query}

    Instructions:
    - Give helpful, simple and polite responses.
    - Use only the provided menu and prices.
    - Never invent food items or prices.
    - Do not claim an order or reservation is confirmed.
    - If information is missing, ask the customer for it.
    """

    result = llm.invoke(prompt)

    return {"response": result.content}


# ==========================================
# NODE 1: IDENTIFY CUSTOMER INTENT
# ==========================================

def classify_intent(state: RestaurantState):

    query = state["user_query"].lower().strip()

    # Greeting
    if any(word in query for word in [
        "hello", "hi", "hey", "hlo", "helo",
        "good morning", "good evening"
    ]):
        intent = "greeting"

    # Reservation
    elif any(word in query for word in [
        "book a table", "reserve", "reservation",
        "table booking", "book table"
    ]):
        intent = "reservation"

    # Order status
    elif any(word in query for word in [
        "order status", "track my order",
        "where is my order"
    ]):
        intent = "order_status"

    # Menu
    elif any(word in query for word in [
        "menu", "food items", "available",
        "price", "dishes"
    ]):
        intent = "menu"

    # Food recommendation
    elif any(word in query for word in [
        "suggest", "recommend"
    ]):
        intent = "recommendation"

    # Food ordering
    elif any(word in query for word in [
        "place an order", "order food",
        "buy food", "i want to order"
    ]):
        intent = "order"

    else:
        intent = "general"

    return {"intent": intent}


# ==========================================
# NODE 2: MENU ASSISTANT
# ==========================================

def menu_assistant(state: RestaurantState):

    return generate_response(
        state,
        "Help the customer explore the restaurant menu. "
        "Display the available food items and exact prices "
        "when the customer asks to see the menu. "
        "Answer questions about individual menu items."
    )


# ==========================================
# NODE 3: FOOD RECOMMENDATION
# ==========================================

def food_recommendation(state: RestaurantState):

    return generate_response(
        state,
        "Recommend suitable food items from the restaurant menu. "
        "Consider vegetarian or non-vegetarian preferences. "
        "Mention the exact prices of recommended items."
    )


# ==========================================
# NODE 4: ORDER ASSISTANT
# ==========================================

def order_assistant(state: RestaurantState):

    return generate_response(
        state,
        "Help the customer place a food order. "
        "Ask what food they want and the required quantity. "
        "Mention the menu price. "
        "Do not claim that the order has been placed."
    )


# ==========================================
# NODE 5: RESERVATION ASSISTANT
# ==========================================

def reservation_assistant(state: RestaurantState):

    return generate_response(
        state,
        "Help the customer reserve a restaurant table. "
        "Ask for the booking date, time and number of people. "
        "Do not claim that the reservation is confirmed."
    )


# ==========================================
# NODE 6: GENERAL ASSISTANT
# ==========================================

def general_assistant(state: RestaurantState):

    return generate_response(
        state,
        "Answer general restaurant-related questions. "
        "Politely explain your capabilities if needed."
    )


# ==========================================
# NODE 7: GREETING ASSISTANT
# ==========================================

def greeting_assistant(state: RestaurantState):

    return generate_response(
        state,
        "Greet the customer warmly and introduce yourself "
        "as a Restaurant AI Assistant."
    )


# ==========================================
# NODE 8: ORDER STATUS ASSISTANT
# ==========================================

def order_status_assistant(state: RestaurantState):

    return generate_response(
        state,
        "Help the customer check their order status. "
        "Ask for their order ID if they have not provided it. "
        "Do not invent order status information."
    )

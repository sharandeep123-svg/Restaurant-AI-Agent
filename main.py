from agent.workflow import create_workflow
from database import create_tables


# Initialize database
create_tables()

# Create restaurant agent
restaurant_agent = create_workflow()


print("\n===================================")
print("     RESTAURANT AI ASSISTANT")
print("===================================")
print("Welcome! How can I help you today?")
print("Type 'exit' to stop the conversation.")


while True:

    # Get customer input
    user_input = input("\nCustomer: ")

    if user_input.lower() == "exit":
        print("Thank you for visiting our restaurant!")
        break

    # Prepare initial state
    initial_state = {
        "user_query": user_input,
        "intent": None,
        "food_item": None,
        "quantity": None,
        "response": None
    }

    # Execute LangGraph workflow
    result = restaurant_agent.invoke(initial_state)

    # Display response
    print("\nRestaurant Assistant:", result["response"])
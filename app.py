
import streamlit as st
from agent.workflow import create_workflow

# Create LangGraph application
workflow = create_workflow()

st.set_page_config(
    page_title="Restaurant AI Assistant",
    page_icon="🍽️",
    layout="centered"
)

st.title("🍽️ Restaurant AI Assistant")
st.write("Welcome! I can help you explore the menu, order food, and book a table.")

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Customer input
user_input = st.chat_input("How can I help you today?")

if user_input:
    # Display customer message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    # Get response from LangGraph
    try:
        result = workflow.invoke({
            "user_query": user_input
        })

        assistant_response = result.get(
            "response",
            "Sorry, I could not generate a response."
        )

    except Exception as e:
        assistant_response = f"Something went wrong: {e}"

    # Display assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": assistant_response
    })

    with st.chat_message("assistant"):
        st.write(assistant_response)

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

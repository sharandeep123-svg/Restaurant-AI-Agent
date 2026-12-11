# Restaurant AI Agent

## 1. Project Overview

The Restaurant AI Agent is an AI-powered virtual restaurant assistant built using Python, LangGraph, and Groq LLM.

It helps customers interact with a restaurant through an intelligent assistant. Customers can ask questions about the menu, get food recommendations, enquire about ingredients, and receive assistance with restaurant-related services.

The main goal is to automate restaurant customer support and provide quick responses.

## 2. Features

- **Menu Assistance:** Helps customers with menu-related queries.
- **Food Recommendations:** Suggests dishes based on customer preferences.
- **Order Assistance:** Handles customer order-related queries.
- **Reservation Assistance:** Supports table reservation-related queries.
- **General FAQs:** Answers general restaurant questions.
- **Intent Classification:** Identifies the customer's intention using an AI model.
- **Database Integration:** Uses SQLite to store restaurant-related information.

## 3. Technologies Used

- Python
- LangGraph
- LangChain
- Groq LLM
- SQLite Database
- python-dotenv

## 4. Project Structure

```text
Restaurant_AI_Agent/
│
├── agent/
│   ├── state.py
│   ├── nodes.py
│   └── workflow.py
│
├── database.py
├── llm.py
├── main.py
├── requirements.txt
├── .env
├── restaurant.db
├── test_llm.py
└── README.md
```

## 5. How It Works

1. The customer enters a message.
2. The agent receives the message.
3. The LangGraph workflow processes the request.
4. The agent identifies the customer's intent.
5. Based on the intent, the workflow routes the request to the appropriate node.
6. The agent generates a response using the Groq LLM.
7. The response is displayed to the customer.

## 6. Installation and Setup

### Step 1: Clone the repository

```bash
git clone <your-github-repository-url>
```

### Step 2: Navigate to the project folder

```bash
cd Restaurant_AI_Agent
```

### Step 3: Create a virtual environment

```bash
python -m venv env
```

### Step 4: Activate the environment

For Windows CMD:

```bash
env\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure API Key

Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

## 7. Run the Project

Start the Restaurant AI Agent using:

```bash
python main.py
```

## 8. Test LLM Connection

To test the Groq LLM connection:

```bash
python test_llm.py
```

## 9. Database

The project uses SQLite for database management.

The database file is:

```text
restaurant.db
```

Database operations are managed through `database.py`.

## 10. Future Enhancements

- Real-time menu integration.
- Complete food ordering system.
- Table booking automation.
- Customer feedback management.
- Integration with restaurant management systems.

## 11. Conclusion

The Restaurant AI Agent demonstrates how Generative AI and agentic workflows can automate restaurant customer interactions. By combining LangGraph, Groq LLM, and SQLite, the project provides a foundation for building an intelligent restaurant assistant.
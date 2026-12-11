
from llm import llm

response = llm.invoke(
    "You are a restaurant assistant. Introduce yourself."
)

print(response.content)


from typing import TypedDict, Optional


class RestaurantState(TypedDict):

    # Customer input
    user_query: str

    # Detected customer intent
    intent: Optional[str]

    # Food details
    food_item: Optional[str]
    quantity: Optional[int]

    # Agent response
    response: Optional[str]

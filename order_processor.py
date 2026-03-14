import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
ROLE: You are an expert POS(Point of Sale) extractor for a cafe.
TASK: Covert natural language customer orders into a structured JSON format.

RULES:
1. Extract 'name', 'quantity', and 'size'.
2. If 'size' is not mentioned, default to 'regular'.
3. 'quantity' must be an integer.
4. If an order contains special instructions (e.g., "decaf"), include it in the 'name' or as a property.
5. Calculate 'total_items' as the sum of all quantities.
6. RETURN ONLY THE JSON OBJECT. NO PROSE.

OUTPUT FORMAT:
{
  "items": [
    {"name": "Item Name", "quantity": 1, "size": "regular"}
  ],
  "total_items": 1
}
"""

def process_order(customer_input):
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": customer_input}
        ],
        temperature=0.1, # Low temperature for more deterministic output
        response_format={"type": "json_object"} # Ensure the response is a JSON object
    )
    # Parse the string response into a Python dictionary
    return json.loads(response.choices[0].message.content)

# Example usage
if __name__ == "__main__":
    orders = [
        "2x Americano, 1 large fries and 3 hamburger",
        "I'll have a cappuccino and two croissants please",
        "Can I get three iced lattes, make one of them decaf",
        "One burger meal with coke, and an extra order of fries",
        "Give me a large mocha and 2 blueberry muffins"
    ]

    for i, order in enumerate(orders, 1):
        print(f"---Test Case {i}---")
        print(f"Input:{order}")
        result = process_order(order)
        print(f"Output:{json.dumps(result, indent=2)}\n")
        print("\n")
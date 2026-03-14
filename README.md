# Prompt Engineering Workshop
**A Natural Language to Structured JSON Converter for Cafe POS Systems.**

### Prompt Engineering Strategy
To ensure high reliability, the system prompt uses several key techniques:
1. **Role Prompting:** Assigned the model as a "Professional POS Assistant".

2. **Strict Constraints:** Explicitly told the AI to return only JSON and no conversational filler.

3. **Smart Defaults:** Logic to handle missing sizes (default to 'regular').

4. **Data Integrity:** Ensuring quantities are always integers for calculation.

### Example Output

```
---Test Case 1---
Input:2x Americano, 1 large fries and 3 hamburger
Output:{
  "items": [
    {
      "name": "Americano",
      "quantity": 2,
      "size": "regular"
    },
    {
      "name": "fries",
      "quantity": 1,
      "size": "large"
    },
    {
      "name": "hamburger",
      "quantity": 3,
      "size": "regular"
    }
  ],
  "total_items": 6
}



---Test Case 2---
Input:I'll have a cappuccino and two croissants please
Output:{
  "items": [
    {
      "name": "cappuccino",
      "quantity": 1,
      "size": "regular"
    },
    {
      "name": "croissant",
      "quantity": 2,
      "size": "regular"
    }
  ],
  "total_items": 3
}



---Test Case 3---
Input:Can I get three iced lattes, make one of them decaf
Output:{
  "items": [
    {
      "name": "iced latte",
      "quantity": 2,
      "size": "regular"
    },
    {
      "name": "iced latte decaf",
      "quantity": 1,
      "size": "regular"
    }
  ],
  "total_items": 3
}



---Test Case 4---
Input:One burger meal with coke, and an extra order of fries
Output:{
  "items": [
    {
      "name": "burger meal",
      "quantity": 1,
      "size": "regular"
    },
    {
      "name": "coke",
      "quantity": 1,
      "size": "regular"
    },
    {
      "name": "fries",
      "quantity": 1,
      "size": "regular"
    }
  ],
  "total_items": 3
}



---Test Case 5---
Input:Give me a large mocha and 2 blueberry muffins
Output:{
  "items": [
    {
      "name": "mocha",
      "quantity": 1,
      "size": "large"
    },
    {
      "name": "blueberry muffin",
      "quantity": 2,
      "size": "regular"
    }
  ],
  "total_items": 3
}

```
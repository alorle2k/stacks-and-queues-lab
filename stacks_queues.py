
import random
from collections import deque


# TASK 1: Parentheses Validator Using a Stack

def validate_parentheses(expression):
    stack = []

    for char in expression:
        if char == "(":
            stack.append(char)

        elif char == ")":
            if not stack:
                return False
            stack.pop()

    return len(stack) == 0


# TASK 2: Customer Raffle Using a Queue

def customer_raffle(customers):
    queue = deque(customers)

    print("\n--- Customer Raffle ---")
    print("Original customer queue:", list(queue))

    if not queue:
        print("No customers entered the raffle.")
        return

    winner = random.choice(list(queue))

    print("Random winner:", winner)

    print("\nProcessing customers:")

    while queue:
        customer = queue.popleft()
        print("Dequeued:", customer)

        if customer == winner:
            break

    print("\nRemaining customers:", list(queue))


# TASK 3: Test Both Operations

print("=== Parentheses Validator ===")

test_expressions = [
    "(hello)",
    "((hello))",
    "(hello))",
    "((hello)"
]

for expression in test_expressions:
    result = validate_parentheses(expression)
    print(expression, "->", "Balanced" if result else "Not Balanced")


# Run the customer raffle

customers = ["Alice", "Bob", "Charlie", "David", "Emma"]

customer_raffle(customers)

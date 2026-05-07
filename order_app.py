"""Simple CLI for a point-of-sales system for a restaurant."""
import datetime
from babel.dates import format_datetime
MENU = {
    "Burger": 50,
    "Fries": 40,
    "Drinks": 35,
}

MENU_OPTIONS = [
    "Add an order",
    "View all orders",
    "View the menu",
    "Add to menu",
    "View sales summary",
    "Exit",
]

def get_int(prompt):
    while True:
        try:
            value = input(prompt)
            return int(value.strip())
        except ValueError:
            print("Please enter a valid integer.")


def add_order(menu, customer_name):
    print("Add an order below.")
    counts = {}
    for item in menu.keys():
        # Create a plural form of the item name for the prompt  
        item_lower = item.lower()
        if item_lower.endswith('s'):
            plural = item_lower
        else:
            plural = item_lower + 's'
        qty = get_int(f"How many {plural} did the customer buy? >> ")
        counts[item] = qty

    print("Order:")
    total = 0
    for item_name, qty in counts.items():
        price = menu[item_name]
        line_total = qty * price
        print(f"{item_name} - {qty} x PHP{price} = PHP{line_total}")
        total += line_total

    print(f"TOTAL: PHP{total}")
    print(f"Thank you for ordering, {customer_name}!")

print(f"Today is {format_datetime(datetime.datetime.now(), locale='en_PH')}")

name = input("What is your name? >> ").strip()
while True:
    print(f"Hello, {name}!")
    print("Select an option by picking a number:")
    for idx, opt in enumerate(MENU_OPTIONS):
        print(f"[{idx + 1}] {opt}")

    choice = get_int(">> ")
    if choice < 1 or choice > len(MENU_OPTIONS):
        print("Invalid menu item.")
        continue
    if choice == 1:
        add_order(MENU, name)
    elif choice == 2 or choice == 3 or choice == 4 or choice == 5:
        # intentionally unimplemented
        print("This function hasn't been implemented yet. Stay tuned!")
    elif choice == 6:
        print(f"See you soon, {name}!")
        break
    else:
        print("Invalid menu item.")

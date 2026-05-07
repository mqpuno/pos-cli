"""Simple CLI for a point-of-sales system for a restaurant."""
import datetime
from babel.dates import format_datetime
from order_utils import get_int, add_order, view_all_orders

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
    elif choice == 2:
        view_all_orders()
    elif choice == 3 or choice == 4 or choice == 5:
        # intentionally unimplemented
        print("This function hasn't been implemented yet. Stay tuned!")
    elif choice == 6:
        print(f"See you soon, {name}!")
        break
    else:
        print("Invalid menu item.")

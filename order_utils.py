import csv 
import datetime
from babel.dates import format_datetime

ORDERS_FILE = "orders.csv"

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

    with open(ORDERS_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([datetime.datetime.now(), customer_name, total])

def view_all_orders():
    with open(ORDERS_FILE, 'r') as f:
        reader = csv.reader(f)
        rows = list(reader)

    for timestamp, customer_name, total in rows[1:]:
        dt = datetime.datetime.fromisoformat(timestamp)
        formatted_dt = format_datetime(dt, locale = 'en_PH')
        print(f"{formatted_dt} | {customer_name} | PHP {total}")
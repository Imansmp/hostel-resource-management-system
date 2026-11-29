# Resource Management: add resources, update quantities, track usage.
from utils import get_text, get_int


def add_resource(data):
    item = get_text("Enter item name (e.g. Chair, Bed, Fan): ").title()
    quantity = get_int("Enter quantity: ", minimum=1)
    if item in data["resources"]:
        data["resources"][item]["total"] += quantity
        print(f"Added {quantity} more. New total: {data['resources'][item]['total']}")
    else:
        data["resources"][item] = {"total": quantity, "in_use": 0}
        print("Resource added.")


def update_quantity(data):
    item = get_text("Enter item name to update: ").title()
    if item not in data["resources"]:
        print("Item not found.")
        return
    new_total = get_int("Enter new total quantity: ", minimum=0)
    if new_total < data["resources"][item]["in_use"]:
        print("New total cannot be less than the quantity currently in use.")
        return
    data["resources"][item]["total"] = new_total
    print("Quantity updated.")


def track_usage(data):
    item = get_text("Enter item name: ").title()
    if item not in data["resources"]:
        print("Item not found.")
        return
    res = data["resources"][item]
    action = input("Issue (I) or Return (R)? ").strip().upper()
    if action not in ("I", "R"):
        print("Invalid choice.")
        return
    amount = get_int("Enter quantity: ", minimum=1)
    if action == "I":
        if amount > res["total"] - res["in_use"]:
            print("Not enough available stock.")
            return
        res["in_use"] += amount
        print(f"{amount} {item}(s) issued.")
    else:
        if amount > res["in_use"]:
            print("Cannot return more than what is in use.")
            return
        res["in_use"] -= amount
        print(f"{amount} {item}(s) returned.")


def view_resources(data):
    if not data["resources"]:
        print("No resources recorded.")
        return
    print(f"\n{'Item':<18}{'Total':<10}{'In use':<10}{'Available'}")
    print("-" * 48)
    for item, r in data["resources"].items():
        print(f"{item:<18}{r['total']:<10}{r['in_use']:<10}{r['total'] - r['in_use']}")


def resource_menu(data):
    while True:
        print("\n--- Resource Management ---")
        print("1. Add resource")
        print("2. Update quantity")
        print("3. Track usage (issue / return)")
        print("4. View inventory")
        print("5. Back to main menu")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_resource(data)
        elif choice == "2":
            update_quantity(data)
        elif choice == "3":
            track_usage(data)
        elif choice == "4":
            view_resources(data)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

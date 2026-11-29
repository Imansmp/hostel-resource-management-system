# Complaint Management: register complaints, update status, view by status.
from datetime import date
from utils import get_text, get_int


def add_complaint(data):
    room = get_text("Enter room number: ")
    issue = get_text("Describe the issue: ")
    complaint = {
        "room": room,
        "issue": issue,
        "date": str(date.today()),
        "status": "Pending",
    }
    data["complaints"].append(complaint)
    print(f"Complaint registered. Complaint ID: {len(data['complaints'])}")


def view_complaints(data, status_filter=None):
    shown = False
    print(f"\n{'ID':<5}{'Room':<8}{'Date':<13}{'Status':<10}Issue")
    print("-" * 60)
    for i, c in enumerate(data["complaints"], start=1):
        if status_filter is None or c["status"] == status_filter:
            print(f"{i:<5}{c['room']:<8}{c['date']:<13}{c['status']:<10}{c['issue']}")
            shown = True
    if not shown:
        print("No complaints to show.")


def update_status(data):
    if not data["complaints"]:
        print("No complaints registered.")
        return
    cid = get_int("Enter complaint ID: ", minimum=1)
    if cid > len(data["complaints"]):
        print("Complaint ID not found.")
        return
    complaint = data["complaints"][cid - 1]
    if complaint["status"] == "Resolved":
        print("This complaint is already resolved.")
        return
    complaint["status"] = "Resolved"
    print("Complaint marked as Resolved.")


def complaint_menu(data):
    while True:
        print("\n--- Complaint Management ---")
        print("1. Add complaint")
        print("2. View all complaints")
        print("3. View pending complaints")
        print("4. View resolved complaints")
        print("5. Mark complaint as resolved")
        print("6. Back to main menu")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_complaint(data)
        elif choice == "2":
            view_complaints(data)
        elif choice == "3":
            view_complaints(data, "Pending")
        elif choice == "4":
            view_complaints(data, "Resolved")
        elif choice == "5":
            update_status(data)
        elif choice == "6":
            break
        else:
            print("Invalid choice.")

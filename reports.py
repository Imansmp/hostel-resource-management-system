# reports.py  (Member 5)
# Summary reports built from stored data.


def room_availability_report(data):
    rooms = data["rooms"]
    total_cap = sum(r["capacity"] for r in rooms.values())
    occupied = sum(len(r["occupants"]) for r in rooms.values())
    print("\n=== Room Availability Report ===")
    print(f"Total rooms     : {len(rooms)}")
    print(f"Total capacity  : {total_cap}")
    print(f"Occupied beds   : {occupied}")
    print(f"Free beds       : {total_cap - occupied}")
    if rooms:
        print(f"\n{'Room':<10}{'Occupied/Capacity':<20}Occupants")
        print("-" * 50)
        for room_no, r in rooms.items():
            occ = f"{len(r['occupants'])}/{r['capacity']}"
            names = ", ".join(data["students"][s]["name"] for s in r["occupants"]
                              if s in data["students"]) or "-"
            print(f"{room_no:<10}{occ:<20}{names}")


def complaint_status_report(data):
    complaints = data["complaints"]
    pending = sum(1 for c in complaints if c["status"] == "Pending")
    print("\n=== Complaint Status Report ===")
    print(f"Total complaints: {len(complaints)}")
    print(f"Pending         : {pending}")
    print(f"Resolved        : {len(complaints) - pending}")


def student_allocation_report(data):
    print("\n=== Student Allocation Report ===")
    if not data["students"]:
        print("No students registered.")
        return
    for sid, s in data["students"].items():
        room = s["room"] if s["room"] else "Not allocated"
        print(f"{sid:<12}{s['name']:<22}{room}")


def reports_menu(data):
    while True:
        print("\n--- Reports ---")
        print("1. Room availability report")
        print("2. Complaint status report")
        print("3. Student allocation report")
        print("4. Back to main menu")
        choice = input("Choose: ").strip()
        if choice == "1":
            room_availability_report(data)
        elif choice == "2":
            complaint_status_report(data)
        elif choice == "3":
            student_allocation_report(data)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")
# Room Management: add rooms, check availability, allocate, vacate.
from utils import get_text, get_int


def add_room(data):
    room_no = get_text("Enter room number: ")
    if room_no in data["rooms"]:
        print("Room already exists.")
        return
    capacity = get_int("Enter capacity: ", minimum=1)
    data["rooms"][room_no] = {"capacity": capacity, "occupants": []}
    print("Room added successfully.")


def view_available_rooms(data):
    available = {r: i for r, i in data["rooms"].items()
                 if len(i["occupants"]) < i["capacity"]}
    if not available:
        print("No rooms available.")
        return
    print(f"\n{'Room':<10}{'Capacity':<12}{'Occupied':<12}{'Free'}")
    print("-" * 40)
    for room_no, info in available.items():
        occupied = len(info["occupants"])
        print(f"{room_no:<10}{info['capacity']:<12}{occupied:<12}{info['capacity'] - occupied}")


def allocate_room(data):
    sid = get_text("Enter student ID: ")
    if sid not in data["students"]:
        print("Student not found. Add the student first.")
        return
    if data["students"][sid]["room"]:
        print(f"Student already has room {data['students'][sid]['room']}. Vacate first.")
        return
    room_no = get_text("Enter desired room number: ")
    room = data["rooms"].get(room_no)
    if room is None:
        print("Room unavailable: room does not exist.")
        return
    if len(room["occupants"]) >= room["capacity"]:
        print("Room unavailable: room is full.")
        return
    room["occupants"].append(sid)
    data["students"][sid]["room"] = room_no
    print("Room successfully allocated.")


def vacate_room(data):
    sid = get_text("Enter student ID to vacate: ")
    student = data["students"].get(sid)
    if student is None:
        print("Student not found.")
        return
    room_no = student["room"]
    if not room_no:
        print("This student has no room allocated.")
        return
    room = data["rooms"].get(room_no)
    if room is None:
        print("The allocated room no longer exists.")
        student["room"] = None
        return
    if sid in room["occupants"]:
        room["occupants"].remove(sid)
    student["room"] = None
    print(f"Room {room_no} vacated for student {sid}.")


def room_menu(data):
    while True:
        print("\n--- Room Management ---")
        print("1. Add room")
        print("2. View available rooms")
        print("3. Allocate room to student")
        print("4. Vacate room")
        print("5. Back to main menu")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_room(data)
        elif choice == "2":
            view_available_rooms(data)
        elif choice == "3":
            allocate_room(data)
        elif choice == "4":
            vacate_room(data)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

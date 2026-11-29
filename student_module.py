# Student Management: add, view, search, update.
from utils import get_text


def add_student(data):
    student_id = get_text("Enter student ID: ")
    if student_id in data["students"]:
        print("A student with this ID already exists.")
        return
    name = get_text("Enter name: ")
    contact = get_text("Enter contact number: ")
    data["students"][student_id] = {"name": name, "contact": contact, "room": None}
    print("Student added successfully.")


def view_students(data):
    if not data["students"]:
        print("No students registered yet.")
        return
    print(f"\n{'ID':<12}{'Name':<22}{'Contact':<15}{'Room'}")
    print("-" * 58)
    for sid, info in data["students"].items():
        room = info["room"] if info["room"] else "Not allocated"
        print(f"{sid:<12}{info['name']:<22}{info['contact']:<15}{room}")


def search_student(data):
    sid = get_text("Enter student ID to search: ")
    info = data["students"].get(sid)
    if info is None:
        print("Student not found.")
        return
    print(f"\nID: {sid}")
    print(f"Name: {info['name']}")
    print(f"Contact: {info['contact']}")
    print(f"Room: {info['room'] if info['room'] else 'Not allocated'}")


def update_student(data):
    sid = get_text("Enter student ID to update: ")
    info = data["students"].get(sid)
    if info is None:
        print("Student not found.")
        return
    print("Leave blank to keep the current value.")
    new_name = input(f"Name [{info['name']}]: ").strip()
    new_contact = input(f"Contact [{info['contact']}]: ").strip()
    if new_name:
        info["name"] = new_name
    if new_contact:
        info["contact"] = new_contact
    print("Student updated.")


def student_menu(data):
    while True:
        print("\n--- Student Management ---")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update student")
        print("5. Back to main menu")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_student(data)
        elif choice == "2":
            view_students(data)
        elif choice == "3":
            search_student(data)
        elif choice == "4":
            update_student(data)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

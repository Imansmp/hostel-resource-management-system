# main.py  (Member 5)
# Entry point: loads data, shows main menu in a while loop, saves after every module.
from storage import load_data, save_data
from student_module import student_menu
from room_module import room_menu
from resource_module import resource_menu
from complaint_module import complaint_menu
from reports import reports_menu


def main():
    data = load_data()
    while True:
        print("\n===== HOSTEL RESOURCE MANAGEMENT SYSTEM =====")
        print("1. Student Management")
        print("2. Room Management")
        print("3. Resource Management")
        print("4. Complaint Management")
        print("5. Reports")
        print("6. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            student_menu(data)
        elif choice == "2":
            room_menu(data)
        elif choice == "3":
            resource_menu(data)
        elif choice == "4":
            complaint_menu(data)
        elif choice == "5":
            reports_menu(data)
        elif choice == "6":
            save_data(data)
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")
            continue
        save_data(data)   # save after returning from any module


if __name__ == "__main__":
    main()
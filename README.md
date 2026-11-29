# Hostel Resource Management System

**Bennett University, School of Computer Science Engineering and Technology**
Computational Thinking and Programming (2026CSAE100), Python Mini Project, Academic Year 2026-27

## About the Project
The Hostel Resource Management System is a Python-based project developed by our group to digitize and simplify the day-to-day operations of a hostel. It replaces paper ledgers and scattered spreadsheets with a single, organized system that stores student records, manages room allocation, tracks hostel resources such as furniture and equipment, and logs maintenance complaints along with their resolution status.

The system checks room capacity before allocation to prevent overbooking, validates user input to avoid errors, and saves all data to a file so it is preserved between sessions. It also generates summary reports on room availability, student allocation and complaint status.

## Features
- **Student Management:** add, view, search and update student details
- **Room Management:** add rooms, view available rooms, allocate rooms with a capacity check, vacate rooms
- **Resource Management:** add items, update quantities, issue and return items, view inventory
- **Complaint Management:** register complaints, view all, pending or resolved complaints, mark complaints as resolved
- **Reports:** room availability, complaint status and student allocation reports
- **Data persistence:** all data is saved automatically to `hostel_data.json`

## Project Structure
| File | Purpose |
|---|---|
| `main.py` | Main menu and program loop |
| `student_module.py` | Student Management |
| `room_module.py` | Room Management |
| `resource_module.py` | Resource Management |
| `complaint_module.py` | Complaint Management |
| `reports.py` | Summary reports |
| `storage.py` | Saving and loading data (file handling) |
| `utils.py` | Input validation helpers |

## How to Run
1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder and run:
```
python main.py
```
4. Choose an option from the menu by typing its number.

## Computational Thinking Concepts Used
- **Decomposition:** the hostel system is split into separate modules
- **Pattern Recognition:** reusable functions for similar operations
- **Abstraction:** only the necessary data (ID, name, room, quantity) is stored
- **Algorithmic Thinking:** step-by-step room allocation with a capacity check

## Team Members
| Name | Enrollment Number |
|---|---|
| Iman Singha Mahapatra | S26CSEU2719 |
| Varun Goyal | S26CSEU2748 |
| Saket Sandelia | S26CSEU2743 |
| Chaitanya Singh | S26CSEU2717 |
| Animesh Bhatt | S26CSEU2724 |

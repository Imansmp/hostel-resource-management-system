# storage.py  (Member 5)
# File handling: save/load all hostel data to one JSON file.
import json
import os

DATA_FILE = "hostel_data.json"


def empty_data():
    return {
        "students": {},     # {student_id: {"name":..., "contact":..., "room": room_no or None}}
        "rooms": {},        # {room_no: {"capacity": int, "occupants": [student_ids]}}
        "resources": {},    # {item: {"total": int, "in_use": int}}
        "complaints": [],   # [{"room":..., "issue":..., "date":..., "status": "Pending"/"Resolved"}]
    }


def load_data():
    """Load data from file. If file is missing or broken, start fresh."""
    if not os.path.exists(DATA_FILE):
        return empty_data()
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            print("Warning: data file has an invalid format. Starting with empty data.")
            return empty_data()
        # make sure all keys exist
        for key, value in empty_data().items():
            data.setdefault(key, value)
        # make sure collection types are valid
        if not isinstance(data["students"], dict):
            data["students"] = {}
        if not isinstance(data["rooms"], dict):
            data["rooms"] = {}
        if not isinstance(data["resources"], dict):
            data["resources"] = {}
        if not isinstance(data["complaints"], list):
            data["complaints"] = []
        return data
    except (json.JSONDecodeError, OSError):
        print("Warning: data file unreadable. Starting with empty data.")
        return empty_data()


def save_data(data):
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except OSError:
        print("Error: could not save data to file.")
import json
import os

def generate_checklist(status):
    file_path = os.path.join(os.path.dirname(__file__), "..", "data", "checklist_items.json")
    with open(file_path, "r") as f:
        data = json.load(f)
    return data.get(status, [])

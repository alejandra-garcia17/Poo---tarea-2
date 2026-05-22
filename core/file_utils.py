import os
import json

TEMP_DIR = os.path.join(os.path.dirname(__file__), "temp_files")
os.makedirs(TEMP_DIR, exist_ok=True)

def get_path(filename):
    return os.path.join(TEMP_DIR, filename)

def save_json(data, filename):
    filepath = get_path(filename)
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)
    return filepath

def load_json(filename):
    filepath = get_path(filename)
    with open(filepath, "r") as f:
        return json.load(f)
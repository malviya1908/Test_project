import json
import os

def read_json(file_path):
    """Read JSON data from file."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    with open(file_path, "r") as file:
        return json.load(file)

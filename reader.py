import json
import os
import logging
from config import LOG_LEVEL, RETRY_COUNT

logging.basicConfig(level=LOG_LEVEL)

def read_json(file_path):
    """Read JSON data with retry logic."""
    for attempt in range(RETRY_COUNT):
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"File not found: {file_path}")
            with open(file_path, "r") as file:
                data = json.load(file)
            logging.info(f"File read successfully from {file_path}")
            return data
        except Exception as e:
            logging.warning(f"Attempt {attempt + 1}: Failed to read file due to {e}")
    raise Exception(f"Failed to read JSON file after {RETRY_COUNT} attempts.")

import json
import logging

def write_json(data, output_path):
    """Write transformed data with log message."""
    try:
        with open(output_path, "w") as file:
            json.dump(data, file, indent=4)
        logging.info(f"Data written successfully to {output_path}")
    except Exception as e:
        logging.error(f"Failed to write data: {e}")
        raise

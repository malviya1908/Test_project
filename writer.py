import json

def write_json(data, output_path):
    """Write transformed data to output file."""
    with open(output_path, "w") as file:
        json.dump(data, file, indent=4)
    print(f"Data written successfully to {output_path}")

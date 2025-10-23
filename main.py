from config import INPUT_PATH, OUTPUT_PATH
from reader import read_json
from transformer import transform_data
from writer import write_json

def main():
    print("Starting Data Pipeline (develop branch)...")
    try:
        data = read_json(INPUT_PATH)
        transformed = transform_data(data)
        write_json(transformed, OUTPUT_PATH)
        print("Pipeline execution completed successfully.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()

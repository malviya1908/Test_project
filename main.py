import logging
from config import INPUT_PATH, OUTPUT_PATH
from reader import read_json
from transformer import transform_data
from writer import write_json

logging.basicConfig(level=logging.INFO)

def main():
    logging.info("Starting Data Pipeline (GKE branch)...")
    try:
        data = read_json(INPUT_PATH)
        transformed = transform_data(data)
        write_json(transformed, OUTPUT_PATH)
        logging.info("Pipeline execution completed successfully.")
    except Exception as e:
        logging.error(f"Pipeline execution failed: {e}")

if __name__ == "__main__":
    main()

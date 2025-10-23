import os

# Input and output file paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

# Ensure directories exist
os.makedirs(DATA_DIR, exist_ok=True)

INPUT_PATH = os.path.join(DATA_DIR, "input.json")
OUTPUT_PATH = os.path.join(DATA_DIR, "output_gke.json")

# Environment-based settings
LOG_LEVEL = os.getenv("PIPELINE_LOG_LEVEL", "DEBUG")
DEFAULT_STATUS = os.getenv("DEFAULT_USER_STATUS", "Active")
RETRY_COUNT = int(os.getenv("MAX_RETRY_COUNT", 3))

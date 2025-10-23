import os

# Input and output file paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUT_PATH = os.path.join(BASE_DIR, "data", "input.json")
OUTPUT_PATH = os.path.join(BASE_DIR, "data", "output.json")

# Default settings
LOG_LEVEL = "INFO"
DEFAULT_STATUS = "active"
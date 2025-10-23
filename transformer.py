from datetime import datetime
import logging
from config import DEFAULT_STATUS

logging.basicConfig(level=logging.INFO)

def transform_data(records):
    """Transform input records - includes enhanced validation."""
    transformed = []
    for rec in records:
        user = rec.get("user", "").strip()
        status = rec.get("status", DEFAULT_STATUS).lower()
        if not user:
            logging.warning(f"Skipping record with missing username: {rec}")
            continue
        transformed.append({
            "user_id": rec.get("id"),
            "user_name": user,
            "user_status": status,
            "updated_timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
    logging.info(f"Transformed {len(transformed)} records successfully.")
    return transformed

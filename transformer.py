from datetime import datetime
from config import DEFAULT_STATUS

def transform_data(records):
    """Transform input records."""
    transformed = []
    for rec in records:
        transformed.append({
            "id": rec.get("id"),
            "username": rec.get("user"),
            "status": rec.get("status", DEFAULT_STATUS).lower(),
            "updated_at": datetime.now().isoformat()
        })
    return transformed

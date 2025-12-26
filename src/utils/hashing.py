import hashlib
import json

def compute_hash(content: str) -> str:
    """Compute SHA-256 hash of a string."""
    return hashlib.sha256(content.encode('utf-8')).hexdigest()

def compute_dict_hash(data: dict) -> str:
    """Compute hash of a dictionary."""
    serialized = json.dumps(data, sort_keys=True)
    return compute_hash(serialized)


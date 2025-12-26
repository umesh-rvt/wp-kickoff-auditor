import base64
from typing import Dict, Any

def encode_image_file(image_file) -> str:
    """Encodes a file-like image object to base64 string."""
    return base64.b64encode(image_file.getvalue()).decode('utf-8')

def prepare_image_payload(image_file) -> Dict[str, Any]:
    """Creates the OpenAI image payload part."""
    b64_str = encode_image_file(image_file)
    return {
        "type": "image_url",
        "image_url": {
            "url": f"data:image/jpeg;base64,{b64_str}",
            "detail": "auto"
        }
    }


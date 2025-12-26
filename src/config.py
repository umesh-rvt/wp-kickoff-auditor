import os

# App Info
APP_TITLE = "WP Kickoff Auditor"
APP_ICON = "🚀"
VERSION = "2.0.0"

# OpenAI Settings
DEFAULT_MODEL = "gpt-4o"
MAX_TOKENS = 4000
TEMPERATURE = 0.2

# File Upload Limits
MAX_FILE_SIZE_MB = 20
ALLOWED_EXTENSIONS = ["pdf", "docx", "txt", "md"]
ALLOWED_IMAGE_EXTENSIONS = ["png", "jpg", "jpeg", "webp"]

# Processing
MAX_CHARS_PER_DOC = 100000  # Safety limit for extraction
CHUNK_SIZE = 4000
CHUNK_OVERLAP = 200

# Cache Keys
CACHE_KEY_ANALYSIS = "analysis_result"
CACHE_KEY_INPUTS = "processed_inputs"


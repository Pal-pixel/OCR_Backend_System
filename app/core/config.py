import os

class Settings:
    UPLOAD_DIR = "uploads"
    OUTPUT_DIR = "outputs"
    MAX_FILE_SIZE = 5 * 1024 * 1024
    ALLOWED_TYPES = ["image/png", "image/jpeg"]

settings = Settings()

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(settings.OUTPUT_DIR, exist_ok=True)
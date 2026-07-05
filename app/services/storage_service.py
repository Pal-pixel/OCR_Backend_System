import os
import uuid
from datetime import datetime

# Base directories
UPLOAD_DIR = "uploads"
OUTPUT_DIR = "outputs"


# 🔹 Ensure directories exist
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)


class StorageService:

    @staticmethod
    def save_upload(content: bytes):
        """
        Save uploaded image file
        Returns: (file_id, file_path)
        """

        # Generate unique file id
        file_id = str(uuid.uuid4())

        # Create filename
        filename = f"{file_id}.png"
        file_path = os.path.join(UPLOAD_DIR, filename)

        # Save file
        with open(file_path, "wb") as f:
            f.write(content)

        return file_id, file_path


    @staticmethod
    def save_output(file_id: str, text: str):
        """
        Save OCR output as text file
        Returns: output file path
        """

        # Create output filename
        output_filename = f"{file_id}.txt"
        output_path = os.path.join(OUTPUT_DIR, output_filename)

        # 🔥 IMPORTANT: write extracted text
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)

        return output_path


    @staticmethod
    def cleanup(file_path: str):
        """
        Optional: delete temporary file
        """

        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except Exception as e:
            print("Cleanup error:", e)
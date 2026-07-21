import os
import cv2
import pytesseract
from pytesseract import Output


# Configure Tesseract only if an explicit path is provided
tesseract_cmd = os.getenv("TESSERACT_CMD")
if tesseract_cmd:
    pytesseract.pytesseract.tesseract_cmd = tesseract_cmd


class OCRPipeline:

    @staticmethod
    def run(image_path: str):
        # Load image
        image = cv2.imread(image_path)

        if image is None:
            raise FileNotFoundError(f"Unable to load image: {image_path}")

        # Convert to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        # Slight denoising
        gray = cv2.GaussianBlur(gray, (3, 3), 0)

        # Adaptive threshold for better OCR
        gray = cv2.adaptiveThreshold(
            gray,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            31,
            2,
        )

        config = "--oem 3 --psm 6"

        # Extract text
        text = pytesseract.image_to_string(
            gray,
            lang="eng",
            config=config,
        )

        # Calculate average confidence
        data = pytesseract.image_to_data(
            gray,
            lang="eng",
            config=config,
            output_type=Output.DICT,
        )

        confidences = []

        for conf in data["conf"]:
            try:
                value = float(conf)
                if value >= 0:
                    confidences.append(value)
            except ValueError:
                continue

        average_confidence = (
            round(sum(confidences) / len(confidences), 2)
            if confidences
            else 0.0
        )

        return {
            "success": True,
            "text": text.strip(),
            "confidence": average_confidence,
        }
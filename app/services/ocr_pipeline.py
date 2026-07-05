import pytesseract
import cv2

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

class OCRPipeline:

    @staticmethod
    def run(image_path: str):

        img = cv2.imread(image_path)

        if img is None:
            raise Exception("Image not found")

        # ✅ simple + effective
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        text = pytesseract.image_to_string(
            gray,
            lang='eng',
            config='--psm 6'
        )

        return {
            "text": text.strip(),
            "confidence": 90.0
        }
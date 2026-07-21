import pytesseract
import cv2

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

img = cv2.imread("uploads/test.png")

print("Image loaded:", img is not None)

# 🔥 Better preprocessing
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Increase contrast
gray = cv2.convertScaleAbs(gray, alpha=1.5, beta=0)

# Thresholding
_, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

text = pytesseract.image_to_string(thresh, lang='eng')

print("Extracted Text:")
print(text)
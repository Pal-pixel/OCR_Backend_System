# OCR Backend System

A high-performance OCR (Optical Character Recognition) backend built with **FastAPI**, **Tesseract OCR**, and **OpenCV**. The system extracts text from uploaded images and returns structured JSON responses, making it suitable for AI-powered applications such as document analysis, text extraction, intelligent search, and AI summarization.

---

## 🚀 Features

- 📷 Image upload API
- 🔍 Optical Character Recognition (OCR) using Tesseract
- 🖼️ Image preprocessing with OpenCV
- 📄 Extract text from images
- 📦 JSON response with extracted text
- 📊 Confidence score for OCR results
- ⚡ FastAPI REST API
- 🏗️ Modular and scalable project architecture
- 🤖 Ready for AI summarization integration

---

## 🛠️ Tech Stack

- Python 3
- FastAPI
- Uvicorn
- Tesseract OCR
- OpenCV
- Pytesseract
- Pydantic

---

## 📂 Project Structure

```text
OCR-Backend-System
│
├── app
│   ├── api
│   │   └── routes.py
│   │
│   ├── core
│   │   └── config.py
│   │
│   ├── models
│   │   └── schemas.py
│   │
│   ├── services
│   │   ├── ocr_pipeline.py
│   │   ├── storage_service.py
│   │   └── task_manager.py
│   │
│   ├── utils
│   │   ├── image_preprocessor.py
│   │   └── logger.py
│   │
│   └── main.py
│
├── uploads
│   └── .gitkeep
│
├── outputs
│   └── .gitkeep
│
├── test_ocr.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📡 API Endpoint

### OCR Endpoint

**POST**

```
/api/v1/ocr
```

### Request

Content-Type

```
multipart/form-data
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| image | File | ✅ | Image file to process |

---

## ✅ Response

```json
{
  "success": true,
  "file_id": "e2e07e3f-e05d-4bf0-b109-a0068ebbf3b9",
  "text": "Extracted text from the uploaded image...",
  "confidence": 92.65
}
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/Pal-pixel/OCR-Backend-System.git
```

### Navigate to the project

```bash
cd OCR-Backend-System
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Server

```bash
python -m uvicorn app.main:app --reload
```

The server will start at:

```
http://127.0.0.1:8000
```

---

## 📚 API Documentation

FastAPI automatically generates Swagger documentation.

Open:

```
http://127.0.0.1:8000/docs
```

---

## 🔄 OCR Workflow

```text
                Client
                  │
                  ▼
           Upload Image
                  │
                  ▼
         FastAPI Backend
                  │
                  ▼
       Image Preprocessing
                  │
                  ▼
          Tesseract OCR
                  │
                  ▼
         Extracted Text
                  │
                  ▼
          JSON Response
```

---

## 💡 Use Cases

- AI Document Summarization
- OCR APIs
- Screenshot Text Extraction
- Document Digitization
- Educational Applications
- Intelligent Search Systems
- Image-to-Text Conversion

---

## 🚀 Future Improvements

- 📄 PDF OCR Support
- 🌍 Multi-language OCR
- ✍️ Handwritten Text Recognition
- 📑 Batch Image Processing
- 📊 Table Extraction
- 🐳 Docker Support
- ☁️ Cloud Deployment
- ⚡ Async Task Queue

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

## 📄 License

This project is available for educational and portfolio purposes. You may modify and use it according to your needs.

---

## 👨‍💻 Author

**Pal Patel**

Computer Science Engineering Student

GitHub: https://github.com/Pal-pixel

---

⭐ If you found this project useful, consider giving it a star!
from app.services.ocr_pipeline import OCRPipeline
from app.services.storage_service import StorageService


class TaskManager:

    @staticmethod
    async def process(file_id: str, input_path: str):
        """
        Handles OCR processing:
        1. Extract text
        2. Save output file
        3. Return JSON data
        """

        try:
            result = OCRPipeline.run(input_path)

            text = result.get("text", "").strip()

            if not text:
                text = "No text detected in image."

            output_path = StorageService.save_output(
                file_id=file_id,
                text=text
            )

            return {
                "success": True,
                "file_id": file_id,
                "text": text,
                "confidence": result.get("confidence", 0),
                "processing_time": result.get("processing_time", 0),
                "output_path": output_path
            }

        except Exception as e:
            print("ERROR in TaskManager:", str(e))
            raise
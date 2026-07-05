import os
from app.services.ocr_pipeline import OCRPipeline
from app.services.storage_service import StorageService


class TaskManager:

    @staticmethod
    async def process(file_id: str, input_path: str):
        """
        Handles full OCR task:
        1. Run OCR
        2. Save output text
        3. Return output path
        """

        try:
            # 🔹 Step 1: Run OCR
            result = OCRPipeline.run(input_path)

            # 🔥 DEBUG (VERY IMPORTANT)
            print("OCR TEXT:", result["text"])

            # 🔹 Step 2: Ensure text is not empty
            if not result["text"]:
                result["text"] = "No text detected in image."

            # 🔹 Step 3: Save output file
            output_path = StorageService.save_output(
                file_id=file_id,
                text=result["text"]
            )

            # 🔹 Step 4: Return result
            return {
                "file_id": file_id,
                "output_path": output_path,
                "confidence": result.get("confidence", 0)
            }

        except Exception as e:
            print("ERROR in TaskManager:", str(e))
            raise e
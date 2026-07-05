from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from app.services.storage_service import StorageService
from app.services.task_manager import TaskManager
from app.core.config import settings

router = APIRouter()

@router.post("/ocr")
async def ocr_endpoint(image: UploadFile = File(...)):
    
    if image.content_type not in settings.ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail="Invalid file type")

    content = await image.read()

    file_id, path = StorageService.save_upload(content)

    result = await TaskManager.process(file_id, path)

    return FileResponse(
        path=result["output_path"],
        media_type="text/plain",
        filename=f"{file_id}.txt"
    )
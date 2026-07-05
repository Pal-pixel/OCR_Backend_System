from pydantic import BaseModel

class OCRResponse(BaseModel):
    status: str
    file_id: str
    confidence: float
from fastapi import APIRouter, UploadFile, File, Depends, Request
import easyocr
import numpy as np
import cv2

from app.auth import verify_api_key
from app.rate_limiter import limiter
from app.config import RATE_LIMIT

router = APIRouter()

reader = easyocr.Reader(['en'])


@router.post("/detect-text")
@limiter.limit(RATE_LIMIT)
async def detect_text(
    request: Request,
    file: UploadFile = File(...),
    api_key: str = Depends(verify_api_key)
):
    contents = await file.read()

    np_array = np.frombuffer(contents, np.uint8)
    image = cv2.imdecode(np_array, cv2.IMREAD_COLOR)

    results = reader.readtext(image)

    extracted_text = [text for (_, text, _) in results]

    return {
        "detected_text": extracted_text
    }
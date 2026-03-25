from fastapi import FastAPI
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded

from app.rate_limiter import limiter
from app.ocr import router as ocr_router

app = FastAPI(title="EasyOCR API Service")

# Rate limiting
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, lambda r, e: None)
app.add_middleware(SlowAPIMiddleware)

# Routes
app.include_router(ocr_router, prefix="/ocr", tags=["OCR"])
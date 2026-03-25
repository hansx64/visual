from fastapi import Security, HTTPException
from fastapi.security.api_key import APIKeyHeader
from app.config import API_KEY

API_KEY_HEADER = APIKeyHeader(name="X-API-Key")

def verify_api_key(api_key: str = Security(API_KEY_HEADER)):
    if api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Invalid API Key")
    return api_key
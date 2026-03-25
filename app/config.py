import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
RATE_LIMIT = os.getenv("RATE_LIMIT", "5/minute")
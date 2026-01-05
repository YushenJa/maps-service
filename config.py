import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    GOOGLE_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
    PORT = int(os.getenv("PORT", 8080))
    
    _origins_str = os.getenv("ALLOWED_ORIGINS", "*")
    ALLOWED_ORIGINS = [origin.strip() for origin in _origins_str.split(",")]

settings = Settings()
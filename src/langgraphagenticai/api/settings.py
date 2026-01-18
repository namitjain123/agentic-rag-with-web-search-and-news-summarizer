from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
    ENV: str = os.getenv("ENV", "dev")
    ALLOWED_ORIGINS: list[str] = [
        "http://localhost:5173",  # React dev server
        "http://127.0.0.1:5173",
    ]

settings = Settings()

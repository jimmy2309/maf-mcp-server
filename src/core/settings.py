import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_URL = os.getenv("DATABASE_URL")

    @classmethod
    def validate(cls):
        missing = []
        if not cls.DATABASE_URL:
            missing.append("DATABASE_URL")
            
        if missing:
            raise ValueError(f"CRITICAL ERROR: Missing environment variables in .env: {', '.join(missing)}")

# Validate settings on module import
Settings.validate()

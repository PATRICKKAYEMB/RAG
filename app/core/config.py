import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
        
        GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY","")
        LLM_MODEL:str = "gemini-2.5-flash"
        EMBEDDING_MODEL:str = "models/gemini-embedding-001"

settings = Settings()

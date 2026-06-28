import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    openai_api_key: str = ""
    elevenlabs_api_key: str = ""
    twilio_account_sid: str = ""
    twilio_auth_token: str = ""
    twilio_phone_number: str = ""
    deepgram_api_key: str = ""
    database_url: str = "postgresql://user:password@localhost:5432/telugu_ai_db"
    jwt_secret: str = "your_jwt_secret_here"
    jwt_algorithm: str = "HS256"

    class Config:
        env_file = os.path.join(os.path.dirname(__file__), "..", ".env")

settings = Settings()

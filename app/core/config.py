"""
Application configuration settings
"""
from pydantic_settings import BaseSettings
from typing import List, Optional
from pathlib import Path

class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    APP_NAME: str = "AI Marketing Platform"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Database
    DATABASE_URL: str = "postgresql://user:pass@localhost:5432/db"
    
    # OpenRouter API Keys (Multiple for fallback - up to 6 keys)
    OPENROUTER_API_KEY_1: str = "dummy-key"
    OPENROUTER_API_KEY_2: Optional[str] = None
    OPENROUTER_API_KEY_3: Optional[str] = None
    OPENROUTER_API_KEY_4: Optional[str] = None
    OPENROUTER_API_KEY_5: Optional[str] = None
    OPENROUTER_API_KEY_6: Optional[str] = None
    
    # OpenRouter Configuration
    OPENROUTER_BASE_URL: str = "https://openrouter.ai/api/v1/chat/completions"
    OPENROUTER_SITE_URL: Optional[str] = None
    OPENROUTER_SITE_NAME: str = "AI Marketing Platform"
    
    # JWT Configuration
    JWT_SECRET_KEY: str = "dummy-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # File Upload Configuration
    UPLOAD_DIR: str = "uploads"
    MAX_FILE_SIZE: int = 10485760  # 10MB
    ALLOWED_IMAGE_EXTENSIONS: str = "jpg,jpeg,png,webp"
    
    # CORS
    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:8080"
    
    @property
    def openrouter_api_keys(self) -> List[str]:
        """Get all available OpenRouter API keys"""
        keys = []
        for i in range(1, 7):  # Support up to 6 keys
            key = getattr(self, f"OPENROUTER_API_KEY_{i}", None)
            if key and key != "dummy-key" and key.strip():
                keys.append(key.strip())
        return keys
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Get CORS origins as a list"""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]
    
    @property
    def allowed_extensions_list(self) -> List[str]:
        """Get allowed file extensions as a list"""
        return [ext.strip() for ext in self.ALLOWED_IMAGE_EXTENSIONS.split(",")]
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Create settings instance
settings = Settings()

# Create upload directory if it doesn't exist
upload_path = Path(settings.UPLOAD_DIR)
upload_path.mkdir(exist_ok=True)

# AI Models Configuration
FREE_VISION_MODELS = {
    "Gemini 2.5 Flash Image Preview": "google/gemini-2.5-flash-image-preview:free",
    "Qwen2.5 VL 72B": "qwen/qwen2.5-vl-72b-instruct:free", 
    "Qwen2.5 VL 32B": "qwen/qwen2.5-vl-32b-instruct:free",
    "Llama 3.2 11B Vision": "meta-llama/llama-3.2-11b-vision-instruct:free",
    "Gemma 3 27B": "google/gemma-3-27b-it:free",
    "Mistral Small 3.2 24B": "mistralai/mistral-small-3.2-24b-instruct:free"
}

PRIMARY_MODEL = "google/gemini-2.5-flash-image-preview:free"

BACKUP_MODELS = [
    "qwen/qwen2.5-vl-72b-instruct:free",
    "qwen/qwen2.5-vl-32b-instruct:free", 
    "meta-llama/llama-3.2-11b-vision-instruct:free",
    "google/gemma-3-27b-it:free",
    "mistralai/mistral-small-3.2-24b-instruct:free"
]
"""
Configuration management using Pydantic Settings
"""
from typing import List, Optional
from pydantic_settings import BaseSettings
from pydantic import Field, validator


class Settings(BaseSettings):
    """Application settings"""

    # Environment
    ENVIRONMENT: str = Field(default="development")
    DEBUG: bool = Field(default=True)
    LOG_LEVEL: str = Field(default="INFO")

    # Database
    DATABASE_URL: str = Field(...)

    # Redis
    REDIS_URL: str = Field(...)

    # Security
    SECRET_KEY: str = Field(...)
    JWT_SECRET_KEY: str = Field(...)
    JWT_ALGORITHM: str = Field(default="HS256")
    JWT_EXPIRATION_HOURS: int = Field(default=24)

    # AI Models
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None
    GOOGLE_AI_API_KEY: Optional[str] = None

    # Services
    GOOGLE_MAPS_API_KEY: Optional[str] = None
    WEATHER_API_KEY: Optional[str] = None

    # Office 365
    O365_CLIENT_ID: Optional[str] = None
    O365_CLIENT_SECRET: Optional[str] = None
    O365_TENANT_ID: Optional[str] = None

    # Google Calendar
    GOOGLE_CALENDAR_CREDENTIALS: Optional[str] = None

    # Alexa
    ALEXA_CLIENT_ID: Optional[str] = None
    ALEXA_CLIENT_SECRET: Optional[str] = None

    # Voice Settings
    VOICE_ENGINE: str = Field(default="whisper")
    TTS_ENGINE: str = Field(default="openai")
    WAKE_WORD: str = Field(default="assistente")
    VAD_SENSITIVITY: int = Field(default=3)

    # Speech-to-Text
    WHISPER_MODEL: str = Field(default="base")
    WHISPER_LANGUAGE: str = Field(default="pt")

    # Text-to-Speech
    TTS_VOICE: str = Field(default="pt-BR-Standard-A")
    TTS_SPEED: float = Field(default=1.0)
    TTS_PITCH: float = Field(default=0.0)

    # Learning
    ROUTINE_DETECTION_THRESHOLD: int = Field(default=3)
    PATTERN_SIMILARITY_THRESHOLD: float = Field(default=0.85)
    LEARNING_UPDATE_INTERVAL: int = Field(default=3600)

    # Monitoring
    ENABLE_SELF_MONITORING: bool = Field(default=True)
    PERFORMANCE_CHECK_INTERVAL: int = Field(default=300)
    AUTO_IMPROVEMENT_ENABLED: bool = Field(default=True)
    HEALTH_CHECK_INTERVAL: int = Field(default=60)

    # Proactive Features
    ENABLE_PROACTIVE_SUGGESTIONS: bool = Field(default=True)
    MORNING_GREETING_TIME: str = Field(default="07:00")
    CONTEXT_ANALYSIS_INTERVAL: int = Field(default=600)

    # Cache
    CACHE_TTL: int = Field(default=3600)
    CACHE_MAX_SIZE: int = Field(default=1000)

    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = Field(default=60)
    RATE_LIMIT_PER_HOUR: int = Field(default=1000)

    # Storage
    DATA_DIR: str = Field(default="./data")
    MODELS_DIR: str = Field(default="./data/models")
    AUDIO_TEMP_DIR: str = Field(default="./data/temp/audio")
    EMBEDDINGS_DIR: str = Field(default="./data/embeddings")

    # Vector Database
    VECTOR_DIMENSION: int = Field(default=384)
    EMBEDDING_MODEL: str = Field(default="all-MiniLM-L6-v2")

    # Offline Mode
    OFFLINE_MODEL_PATH: str = Field(default="./data/models/offline")
    OFFLINE_FEATURES_ENABLED: str = Field(default="conversation,basic_commands")

    # CORS
    ALLOWED_ORIGINS: List[str] = Field(default=["http://localhost:3000", "http://localhost:8000"])

    # WebSocket
    WS_HEARTBEAT_INTERVAL: int = Field(default=30)
    WS_MAX_CONNECTIONS: int = Field(default=100)

    # Monitoring
    PROMETHEUS_ENABLED: bool = Field(default=True)
    PROMETHEUS_PORT: int = Field(default=9090)
    SENTRY_DSN: Optional[str] = None

    @validator("ALLOWED_ORIGINS", pre=True)
    def parse_origins(cls, v):
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v

    class Config:
        env_file = "config/.env"
        case_sensitive = True


# Create global settings instance
settings = Settings()

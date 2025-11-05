from pydantic import BaseModel
import os

class Settings(BaseModel):
    app_host: str = os.getenv("APP_HOST", "0.0.0.0")
    app_port: int = int(os.getenv("APP_PORT", "8000"))
    app_reload: bool = os.getenv("APP_RELOAD", "false").lower() == "true"

    redis_uri: str = os.getenv("REDIS_URI", "redis://localhost:6379/0")
    broker_url: str = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
    result_backend: str = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1")
    celery_always_eager: bool = os.getenv("CELERY_TASK_ALWAYS_EAGER", "false").lower() == "true"
    celery_timezone: str = os.getenv("CELERY_TIMEZONE", "UTC")

settings = Settings()

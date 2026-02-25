from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AutoLyricEditApp API"
    storage_dir: Path = Path("storage")
    upload_dir: Path = Path("storage/uploads")
    output_dir: Path = Path("storage/outputs")
    min_audio_seconds: int = 15
    max_audio_seconds: int = 60
    allowed_audio_formats: set[str] = {"mp3", "ogg"}
    allowed_video_format: str = "mp4"
    redis_url: str = "redis://localhost:6379/0"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()

for directory in (settings.storage_dir, settings.upload_dir, settings.output_dir):
    directory.mkdir(parents=True, exist_ok=True)

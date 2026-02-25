from dataclasses import dataclass, field


@dataclass
class Settings:
    app_name: str = "AutoLyricEditApp API"
    min_audio_seconds: int = 15
    max_audio_seconds: int = 60
    allowed_audio_formats: set[str] = field(default_factory=lambda: {"mp3", "ogg"})
    allowed_video_formats: set[str] = field(default_factory=lambda: {"mp4"})
    redis_url: str = "redis://localhost:6379/0"
    storage_mode: str = "local"
    local_output_dir: str = "./output"


settings = Settings()

from pathlib import Path

from app.config import settings


def validate_audio_extension(filename: str) -> None:
    ext = Path(filename).suffix.lower().replace(".", "")
    if ext not in settings.allowed_audio_formats:
        raise ValueError(f"Unsupported audio format '{ext}'. Allowed: {settings.allowed_audio_formats}")


def validate_video_extension(filename: str) -> None:
    ext = Path(filename).suffix.lower().replace(".", "")
    if ext not in settings.allowed_video_formats:
        raise ValueError(f"Unsupported video format '{ext}'. Allowed: {settings.allowed_video_formats}")


def validate_trim_window(start_seconds: float, end_seconds: float) -> None:
    duration = end_seconds - start_seconds
    if duration < settings.min_audio_seconds or duration > settings.max_audio_seconds:
        raise ValueError(
            f"Audio duration must be between {settings.min_audio_seconds} and {settings.max_audio_seconds} seconds"
        )

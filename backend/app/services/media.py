from pathlib import Path
import subprocess

from fastapi import HTTPException

from app.config import settings


def validate_extension(filename: str, allowed_extensions: set[str] | str) -> str:
    ext = filename.split(".")[-1].lower()
    if isinstance(allowed_extensions, str):
        allowed = {allowed_extensions}
    else:
        allowed = allowed_extensions
    if ext not in allowed:
        raise HTTPException(status_code=400, detail=f"Unsupported extension: .{ext}")
    return ext


def probe_duration(path: Path) -> float:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(path),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise HTTPException(status_code=400, detail="Failed to inspect media duration")
    return float(result.stdout.strip())


def validate_audio_duration(path: Path) -> float:
    duration = probe_duration(path)
    if duration < settings.min_audio_seconds or duration > settings.max_audio_seconds:
        raise HTTPException(
            status_code=400,
            detail=(
                f"Audio duration must be between {settings.min_audio_seconds} and "
                f"{settings.max_audio_seconds} seconds"
            ),
        )
    return duration


def trim_audio(input_path: Path, output_path: Path, start_seconds: float, end_seconds: float) -> None:
    if end_seconds <= start_seconds:
        raise HTTPException(status_code=400, detail="end_seconds must be greater than start_seconds")

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(input_path),
        "-ss",
        str(start_seconds),
        "-to",
        str(end_seconds),
        "-c:a",
        "aac",
        str(output_path),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise HTTPException(status_code=500, detail=f"Audio trim failed: {result.stderr}")

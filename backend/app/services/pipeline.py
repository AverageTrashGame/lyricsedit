from pathlib import Path
import subprocess
import uuid

from app.config import settings
from app.services.media import trim_audio
from app.services.subtitles import build_karaoke_ass
from app.services.transcription import WhisperService


def run_pipeline(audio_path: Path, video_path: Path, start_seconds: float, end_seconds: float) -> Path:
    job_id = uuid.uuid4().hex
    trimmed_audio = settings.output_dir / f"{job_id}_trimmed.m4a"
    subtitles_file = settings.output_dir / f"{job_id}.ass"
    final_video = settings.output_dir / f"{job_id}_final.mp4"

    trim_audio(audio_path, trimmed_audio, start_seconds=start_seconds, end_seconds=end_seconds)

    transcript = WhisperService().transcribe_with_words(trimmed_audio)
    build_karaoke_ass(transcript, subtitles_file)

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(video_path),
        "-i",
        str(trimmed_audio),
        "-vf",
        f"ass={subtitles_file}",
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c:v",
        "libx264",
        "-c:a",
        "aac",
        "-shortest",
        str(final_video),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"Video render failed: {result.stderr}")

    return final_video

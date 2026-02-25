from pathlib import Path
from uuid import uuid4

from celery import Celery

from app.config import settings
from app.services.pipeline import burn_subtitles, generate_ass, transcribe_audio, trim_audio

celery_app = Celery("lyrics_jobs", broker=settings.redis_url, backend=settings.redis_url)


@celery_app.task(bind=True)
def process_lyrics_video(self, audio_path: str, video_path: str, start_seconds: float, end_seconds: float) -> dict:
    job_dir = Path(settings.local_output_dir) / str(uuid4())
    job_dir.mkdir(parents=True, exist_ok=True)

    trimmed_audio = job_dir / "trimmed_audio.mp3"
    transcript_json = job_dir / "transcript.json"
    subtitles_ass = job_dir / "captions.ass"
    final_video = job_dir / "final.mp4"

    trim_audio(Path(audio_path), trimmed_audio, start_seconds, end_seconds)
    transcribe_audio(trimmed_audio, transcript_json)
    generate_ass(transcript_json, subtitles_ass)
    burn_subtitles(Path(video_path), subtitles_ass, final_video)

    return {"download_url": str(final_video)}

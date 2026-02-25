from celery import Celery

from app.config import settings
from app.services.pipeline import run_pipeline

celery_app = Celery("autolyriceedit", broker=settings.redis_url, backend=settings.redis_url)


@celery_app.task(name="process_media")
def process_media(audio_path: str, video_path: str, start_seconds: float, end_seconds: float) -> str:
    output = run_pipeline(audio_path=audio_path, video_path=video_path, start_seconds=start_seconds, end_seconds=end_seconds)
    return str(output)

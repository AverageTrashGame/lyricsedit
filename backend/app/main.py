from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, File, HTTPException, UploadFile

from app.config import settings
from app.models.schemas import JobStatusResponse, ProcessRequest, UploadInitResponse
from app.services.validation import validate_audio_extension, validate_trim_window, validate_video_extension
from app.tasks import celery_app, process_lyrics_video

app = FastAPI(title=settings.app_name)

UPLOAD_DIR = Path("./uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/upload/audio", response_model=UploadInitResponse)
async def upload_audio(file: UploadFile = File(...)) -> UploadInitResponse:
    try:
        validate_audio_extension(file.filename)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    file_id = f"{uuid4()}_{file.filename}"
    target = UPLOAD_DIR / file_id
    target.write_bytes(await file.read())
    return UploadInitResponse(job_id=file_id, message="Audio uploaded")


@app.post("/upload/video", response_model=UploadInitResponse)
async def upload_video(file: UploadFile = File(...)) -> UploadInitResponse:
    try:
        validate_video_extension(file.filename)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    file_id = f"{uuid4()}_{file.filename}"
    target = UPLOAD_DIR / file_id
    target.write_bytes(await file.read())
    return UploadInitResponse(job_id=file_id, message="Video uploaded")


@app.post("/process", response_model=UploadInitResponse)
def process_video(payload: ProcessRequest) -> UploadInitResponse:
    try:
        validate_audio_extension(payload.audio_filename)
        validate_video_extension(payload.video_filename)
        validate_trim_window(payload.start_seconds, payload.end_seconds)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    audio_path = str(UPLOAD_DIR / payload.audio_filename)
    video_path = str(UPLOAD_DIR / payload.video_filename)

    task = process_lyrics_video.delay(audio_path, video_path, payload.start_seconds, payload.end_seconds)
    return UploadInitResponse(job_id=task.id, message="Processing job queued")


@app.get("/jobs/{job_id}", response_model=JobStatusResponse)
def get_job(job_id: str) -> JobStatusResponse:
    result = celery_app.AsyncResult(job_id)

    if result.state == "SUCCESS":
        data = result.result or {}
        return JobStatusResponse(job_id=job_id, status="completed", download_url=data.get("download_url"))
    if result.state == "FAILURE":
        return JobStatusResponse(job_id=job_id, status="failed", error=str(result.result))
    return JobStatusResponse(job_id=job_id, status=result.state.lower())

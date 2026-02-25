from pathlib import Path
import uuid

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse

from app.config import settings
from app.schemas import JobStatusResponse, ProcessResponse
from app.services.media import validate_audio_duration, validate_extension
from app.workers.tasks import process_media

app = FastAPI(title=settings.app_name)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/process", response_model=ProcessResponse)
async def process(
    audio_file: UploadFile = File(...),
    video_file: UploadFile = File(...),
    start_seconds: float = Form(0.0),
    end_seconds: float = Form(30.0),
) -> ProcessResponse:
    validate_extension(audio_file.filename or "", settings.allowed_audio_formats)
    validate_extension(video_file.filename or "", settings.allowed_video_format)

    request_id = uuid.uuid4().hex
    audio_path = settings.upload_dir / f"{request_id}_audio.{audio_file.filename.split('.')[-1].lower()}"
    video_path = settings.upload_dir / f"{request_id}_video.{settings.allowed_video_format}"

    audio_path.write_bytes(await audio_file.read())
    video_path.write_bytes(await video_file.read())

    validate_audio_duration(audio_path)

    task = process_media.delay(str(audio_path), str(video_path), start_seconds, end_seconds)
    return ProcessResponse(job_id=task.id)


@app.get("/jobs/{job_id}", response_model=JobStatusResponse)
def job_status(job_id: str) -> JobStatusResponse:
    result = process_media.AsyncResult(job_id)
    if result.successful():
        return JobStatusResponse(job_id=job_id, status="completed", output_url=f"/download/{job_id}")
    if result.failed():
        return JobStatusResponse(job_id=job_id, status="failed", detail=str(result.result))
    return JobStatusResponse(job_id=job_id, status=result.status.lower())


@app.get("/download/{job_id}")
def download(job_id: str) -> FileResponse:
    matches = list(Path(settings.output_dir).glob(f"{job_id}_final.mp4"))
    if not matches:
        raise HTTPException(status_code=404, detail="Output not found")
    return FileResponse(matches[0], filename=f"{job_id}.mp4", media_type="video/mp4")

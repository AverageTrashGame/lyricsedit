from pydantic import BaseModel, Field


class UploadInitResponse(BaseModel):
    job_id: str
    message: str


class ProcessRequest(BaseModel):
    audio_filename: str = Field(..., examples=["song.mp3"])
    video_filename: str = Field(..., examples=["clip.mp4"])
    start_seconds: float = Field(..., ge=0)
    end_seconds: float = Field(..., gt=0)


class JobStatusResponse(BaseModel):
    job_id: str
    status: str
    download_url: str | None = None
    error: str | None = None

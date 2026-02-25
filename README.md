# AutoLyricEditApp (MVP Scaffold)

This repository contains a minimal implementation scaffold for **AutoLyricEditApp**:

- **Frontend**: React Native (Expo) uploader/status client.
- **Backend**: FastAPI API with Celery background processing.
- **Pipeline**: FFmpeg trim + Whisper transcription + ASS karaoke captions + burn-in render.

## Project Structure

- `frontend/` Expo app for file picking and render job polling.
- `backend/app/main.py` FastAPI routes (`/process`, `/jobs/{id}`, `/download/{id}`).
- `backend/app/services/` media utilities, Whisper integration, subtitle generation, pipeline orchestration.
- `backend/app/workers/tasks.py` Celery worker task entrypoint.
- `backend/tests/` lightweight unit tests for validation and subtitle generation.

## Backend Quickstart

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Run worker in another shell:

```bash
cd backend
celery -A app.workers.tasks.celery_app worker --loglevel=info
```

### Required System Dependencies

- `ffmpeg` and `ffprobe`
- Redis (for Celery broker/backend)

## API Flow

1. POST `/process` with multipart fields:
   - `audio_file` (`mp3` or `ogg`, duration 15-60 seconds)
   - `video_file` (`mp4`)
   - `start_seconds`, `end_seconds` (trim range)
2. Poll GET `/jobs/{job_id}`.
3. Download GET `/download/{job_id}` when complete.

## Notes

- Current storage is local filesystem (`storage/`).
- Default Whisper model is `base`; optimize later if needed.
- Optional future additions (scene detection, beat sync, cloud rendering) are intentionally deferred.

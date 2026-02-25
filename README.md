# AutoLyricEditApp MVP Scaffold

This repository now contains a practical MVP scaffold for the requested flow:

1. Upload audio (`mp3`, `ogg`) and video (`mp4`)
2. Trim audio between 15 and 60 seconds
3. Transcribe (placeholder contract for Whisper word timestamps)
4. Generate TikTok-style karaoke `.ass` captions
5. Burn captions into the video with FFmpeg
6. Export final `mp4` and provide download URL via async job status

## Structure

- `backend/` — FastAPI + Celery + FFmpeg pipeline
- `frontend/` — Expo React Native upload/start/status screen
- `docker-compose.yml` — API + worker + Redis local stack

## Backend quick start

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

In another shell (with Redis running):

```bash
cd backend
celery -A app.tasks.celery_app worker --loglevel=info
```

## Frontend quick start

```bash
cd frontend
npm install
npm run start
```

## Notes

- `transcribe_audio()` currently writes a mocked transcript payload to establish the pipeline contract.
- Swap it with Whisper/WhisperX inference to get real word-level timestamps.
- Local filesystem storage is used by default; S3 integration can be added behind the same task return format.

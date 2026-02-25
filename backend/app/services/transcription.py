from pathlib import Path

import whisper


class WhisperService:
    def __init__(self, model_name: str = "base") -> None:
        self.model = whisper.load_model(model_name)

    def transcribe_with_words(self, audio_path: Path) -> dict:
        return self.model.transcribe(str(audio_path), word_timestamps=True)

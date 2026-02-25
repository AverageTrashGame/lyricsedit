import pytest

from app.services.validation import (
    validate_audio_extension,
    validate_trim_window,
    validate_video_extension,
)


def test_valid_extensions() -> None:
    validate_audio_extension("song.mp3")
    validate_audio_extension("song.ogg")
    validate_video_extension("clip.mp4")


def test_invalid_audio_extension() -> None:
    with pytest.raises(ValueError):
        validate_audio_extension("song.wav")


def test_invalid_video_extension() -> None:
    with pytest.raises(ValueError):
        validate_video_extension("clip.mov")


def test_trim_window_bounds() -> None:
    with pytest.raises(ValueError):
        validate_trim_window(0, 10)

    with pytest.raises(ValueError):
        validate_trim_window(0, 61)

    validate_trim_window(0, 30)

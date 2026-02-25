import pytest
from fastapi import HTTPException

from app.services.media import validate_extension


def test_validate_extension_valid() -> None:
    assert validate_extension("song.mp3", {"mp3", "ogg"}) == "mp3"


def test_validate_extension_raises_for_invalid() -> None:
    with pytest.raises(HTTPException):
        validate_extension("clip.wav", {"mp3", "ogg"})

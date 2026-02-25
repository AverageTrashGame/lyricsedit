from pathlib import Path

from app.services.subtitles import ass_time, build_karaoke_ass


def test_ass_time_format() -> None:
    assert ass_time(12.34) == "0:00:12.34"


def test_build_karaoke_ass(tmp_path: Path) -> None:
    transcript = {
        "segments": [
            {
                "words": [
                    {"word": "Hello", "start": 0.0, "end": 0.5},
                    {"word": "world", "start": 0.5, "end": 1.0},
                ]
            }
        ]
    }

    output = build_karaoke_ass(transcript, tmp_path / "test.ass")
    content = output.read_text(encoding="utf-8")
    assert "{\\k50}Hello {\\k50}world" in content

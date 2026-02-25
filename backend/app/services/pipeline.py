import json
import subprocess
from pathlib import Path

from app.config import settings


def trim_audio(input_audio: Path, output_audio: Path, start: float, end: float) -> None:
    cmd = [
        "ffmpeg",
        "-y",
        "-ss",
        str(start),
        "-to",
        str(end),
        "-i",
        str(input_audio),
        "-c",
        "copy",
        str(output_audio),
    ]
    subprocess.run(cmd, check=True)


def transcribe_audio(trimmed_audio: Path, output_json: Path) -> None:
    """Placeholder transcription contract for Whisper integration."""
    fake_payload = {
        "segments": [
            {
                "start": 0.0,
                "end": 1.2,
                "text": "hello",
                "words": [
                    {"word": "hello", "start": 0.0, "end": 1.2},
                ],
            }
        ]
    }
    output_json.write_text(json.dumps(fake_payload, indent=2), encoding="utf-8")


def generate_ass(transcript_json: Path, ass_output: Path) -> None:
    transcript = json.loads(transcript_json.read_text(encoding="utf-8"))

    header = """[Script Info]
ScriptType: v4.00+
Collisions: Normal
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Karaoke,Arial,72,&H00FFFFFF,&H0000FFFF,&H00000000,&H64000000,1,0,0,0,100,100,0,0,1,3,0,2,80,80,180,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    lines = [header]
    for segment in transcript.get("segments", []):
        start = _ass_ts(segment["start"])
        end = _ass_ts(segment["end"])
        words = segment.get("words", [])
        karaoke = "".join(
            f"{{\\k{max(1, int((word['end'] - word['start']) * 100))}}}{word['word']} " for word in words
        )
        lines.append(f"Dialogue: 0,{start},{end},Karaoke,,0,0,0,,{karaoke.strip()}\n")

    ass_output.write_text("".join(lines), encoding="utf-8")


def burn_subtitles(input_video: Path, ass_file: Path, output_video: Path) -> None:
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(input_video),
        "-vf",
        f"ass={ass_file}",
        "-c:v",
        "libx264",
        "-c:a",
        "aac",
        "-movflags",
        "+faststart",
        str(output_video),
    ]
    subprocess.run(cmd, check=True)


def _ass_ts(seconds: float) -> str:
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    cs = int((seconds - int(seconds)) * 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"

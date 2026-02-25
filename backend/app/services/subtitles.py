from pathlib import Path


def ass_time(seconds: float) -> str:
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours}:{minutes:02d}:{secs:05.2f}"


def build_karaoke_ass(transcript: dict, output_path: Path) -> Path:
    header = """[Script Info]
Title: AutoLyricEditApp Karaoke
ScriptType: v4.00+
WrapStyle: 0
ScaledBorderAndShadow: yes
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,Arial,72,&H00FFFFFF,&H0000FFFF,&H00000000,&H50000000,1,0,0,0,100,100,0,0,1,3,0,2,120,120,220,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    lines: list[str] = [header]

    for segment in transcript.get("segments", []):
        words = [w for w in segment.get("words", []) if w.get("word", "").strip()]
        if not words:
            continue

        start = ass_time(words[0]["start"])
        end = ass_time(words[-1]["end"])
        karaoke_chunks = []
        for word in words:
            duration_cs = int((word["end"] - word["start"]) * 100)
            karaoke_chunks.append(f"{{\\k{duration_cs}}}{word['word'].strip()}")

        text = " ".join(karaoke_chunks)
        lines.append(f"Dialogue: 0,{start},{end},Lyric,,0,0,0,,{text}\n")

    output_path.write_text("".join(lines), encoding="utf-8")
    return output_path

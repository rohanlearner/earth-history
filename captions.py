"""Build animated (karaoke-style) captions as an ASS subtitle file.

Words pop on in sync with the narration and the active word is highlighted,
the look used by most high-retention Shorts. Pure local, no dependencies
beyond what ffmpeg's libass already provides.
"""
from __future__ import annotations

from pathlib import Path

import config

MAX_WORDS_PER_LINE = 4
MAX_CHARS_PER_LINE = 20


def _fmt(t: float) -> str:
    t = max(0.0, t)
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h:d}:{m:02d}:{s:05.2f}"


def _group(words: list[dict]) -> list[list[dict]]:
    lines, cur, chars = [], [], 0
    for w in words:
        wt = w["text"].strip()
        if not wt:
            continue
        if cur and (len(cur) >= MAX_WORDS_PER_LINE or chars + len(wt) > MAX_CHARS_PER_LINE):
            lines.append(cur)
            cur, chars = [], 0
        cur.append(w)
        chars += len(wt) + 1
    if cur:
        lines.append(cur)
    return lines


def _header() -> str:
    # &HAABBGGRR. Upcoming words = dim; active/past = solid white.
    return (
        "[Script Info]\n"
        "ScriptType: v4.00+\n"
        f"PlayResX: {config.WIDTH}\nPlayResY: {config.HEIGHT}\n"
        "WrapStyle: 2\nScaledBorderAndShadow: yes\n\n"
        "[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, "
        "OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, "
        "ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, "
        "MarginL, MarginR, MarginV, Encoding\n"
        "Style: Pop,Arial,86,&H00FFFFFF,&H64FFFFFF,&H00101010,&H96000000,"
        "-1,0,0,0,100,100,0,0,1,5,3,2,70,70,560,1\n\n"
        "[Events]\n"
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, "
        "Effect, Text\n"
    )


def build_ass(words: list[dict], out_path: Path) -> Path | None:
    """Write an ASS file. Returns the path, or None if no usable timings."""
    out_path = Path(out_path)
    usable = [w for w in words if w.get("text", "").strip()]
    if len(usable) < 3:
        return None

    lines = _group(usable)
    events = []
    for i, line in enumerate(lines):
        start = line[0]["start"]
        last_end = line[-1]["start"] + line[-1]["dur"]
        # Extend to the next line's start so captions never flicker off.
        end = lines[i + 1][0]["start"] if i + 1 < len(lines) else last_end + 0.25

        parts = []
        for j, w in enumerate(line):
            nxt = line[j + 1]["start"] if j + 1 < len(line) else (w["start"] + w["dur"])
            cs = max(1, round((nxt - w["start"]) * 100))
            text = w["text"].strip().replace("{", "(").replace("}", ")")
            parts.append(f"{{\\k{cs}}}{text} ")
        # A gentle pop-in via fade.
        events.append(
            f"Dialogue: 0,{_fmt(start)},{_fmt(end)},Pop,,0,0,0,,"
            f"{{\\fad(90,60)}}{''.join(parts).strip()}"
        )

    out_path.write_text(_header() + "\n".join(events) + "\n", encoding="utf-8")
    return out_path

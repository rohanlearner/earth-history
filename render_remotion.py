"""Render the video with Remotion (motion graphics) instead of ffmpeg.

Python stays the brain (topic, script, voice, images); Remotion is the visual
engine. We copy the audio + images into remotion/public/render, write a
props.json, and invoke the Remotion CLI to render the MP4.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import config

REMOTION_DIR = config.ROOT / "remotion"
PUBLIC = REMOTION_DIR / "public"
_BIN = REMOTION_DIR / "node_modules" / ".bin" / (
    "remotion.cmd" if __import__("os").name == "nt" else "remotion"
)


def available() -> bool:
    return _BIN.exists()


def ensure_browser() -> None:
    subprocess.run([str(_BIN), "browser", "ensure"], cwd=REMOTION_DIR,
                   capture_output=True, text=True, encoding="utf-8", errors="replace")


def render(images, audio, title, words, out_path, duration_s) -> Path:
    out_path = Path(out_path).resolve()
    render_dir = PUBLIC / "render"
    if render_dir.exists():
        shutil.rmtree(render_dir)
    render_dir.mkdir(parents=True)

    audio_dst = render_dir / f"audio{Path(audio).suffix}"
    shutil.copy(audio, audio_dst)
    images_rel = []
    for i, img in enumerate(images):
        dst = render_dir / f"img{i}{Path(img).suffix}"
        shutil.copy(img, dst)
        images_rel.append(f"render/{dst.name}")

    props = {
        "title": title,
        "audio": f"render/{audio_dst.name}",
        "images": images_rel,
        "words": [{"text": w["text"], "start": w["start"], "dur": w["dur"]} for w in words],
        "audioSeconds": round(float(duration_s), 3),
    }
    props_file = REMOTION_DIR / "props.json"
    props_file.write_text(json.dumps(props), encoding="utf-8")

    cmd = [
        str(_BIN), "render", "src/index.ts", "EarthVideo", str(out_path),
        "--props=props.json", "--log=error",
    ]
    proc = subprocess.run(cmd, cwd=REMOTION_DIR, capture_output=True,
                          text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0 or not out_path.exists():
        raise RuntimeError(f"Remotion render failed (rc={proc.returncode}):\n{proc.stderr[-1500:]}")
    return out_path

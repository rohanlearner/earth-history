"""Assemble narration + images into a dynamic vertical video.

Features (each degrades gracefully so a render never fails):
  * Per-image motion  : DepthFlow 2.5D parallax if available, else Ken Burns.
  * Transitions       : xfade cross-dissolves between shots, else hard cuts.
  * Animated captions : karaoke ASS burned in, if word timings are provided.
  * Music             : a bed from assets/music/ ducked under the narration.
"""
from __future__ import annotations

import json
import random
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import config
import captions as captions_mod

try:
    import depth_engine  # optional; present only after DepthFlow is installed
except Exception:  # noqa: BLE001
    depth_engine = None

FFMPEG = shutil.which("ffmpeg") or "ffmpeg"
FFPROBE = shutil.which("ffprobe") or "ffprobe"
MUSIC_DIR = config.ROOT / "assets" / "music"
TRANSITION = 0.5  # seconds of cross-dissolve
_XFADES = ["fade", "fade", "slideleft", "fadeblack", "wipeleft", "slideup"]


def _run(cmd: list[str], cwd: Path | None = None) -> None:
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed ({proc.returncode}):\n{proc.stderr[-1500:]}")


def _audio_duration(audio: Path) -> float:
    out = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration",
         "-of", "json", str(audio)], capture_output=True, text=True,
    )
    try:
        return float(json.loads(out.stdout)["format"]["duration"])
    except (ValueError, KeyError, json.JSONDecodeError):
        return 50.0


def _ken_burns_clip(image: Path, seconds: float, index: int, out: Path) -> None:
    w, h, fps = config.WIDTH, config.HEIGHT, config.FPS
    frames = max(1, int(round(seconds * fps)))
    if index % 2 == 0:
        zexpr = "min(zoom+0.0009,1.25)"
    else:
        zexpr = "if(eq(on,0),1.25,max(zoom-0.0009,1.0))"
    x, y = "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    vf = (
        f"scale={w*2}:{h*2},"
        f"zoompan=z='{zexpr}':x='{x}':y='{y}':d={frames}:s={w}x{h}:fps={fps},"
        f"format=yuv420p"
    )
    _run([
        FFMPEG, "-y", "-loop", "1", "-i", str(image), "-t", f"{seconds:.3f}",
        "-vf", vf, "-r", str(fps), "-c:v", "libx264", "-preset", "medium",
        "-crf", "20", "-pix_fmt", "yuv420p", str(out),
    ])


def _motion_clip(image: Path, seconds: float, index: int, out: Path, use_depth: bool) -> None:
    """Parallax if DepthFlow is available, otherwise Ken Burns."""
    if use_depth and depth_engine is not None:
        try:
            depth_engine.parallax_clip(image, seconds, index, out)
            return
        except Exception as exc:  # noqa: BLE001
            print(f"[build] depth clip failed ({exc}); using Ken Burns.")
    _ken_burns_clip(image, seconds, index, out)


def _xfade_concat(clips: list[Path], durs: list[float], out: Path) -> None:
    """Chain clips with cross-dissolves. Raises on failure (caller falls back)."""
    d = min(TRANSITION, min(durs) / 2)
    inputs: list[str] = []
    for c in clips:
        inputs += ["-i", str(c)]
    chain, prev, acc = [], "[0:v]", durs[0]
    for i in range(1, len(clips)):
        off = acc - d
        label = f"[v{i}]"
        trans = _XFADES[i % len(_XFADES)]
        chain.append(
            f"{prev}[{i}:v]xfade=transition={trans}:duration={d:.3f}:offset={off:.3f}{label}"
        )
        prev = label
        acc = acc + durs[i] - d
    fc = ";".join(chain)
    _run([
        FFMPEG, "-y", *inputs, "-filter_complex", fc, "-map", prev,
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p", str(out),
    ])


def _demux_concat(clips: list[Path], listfile: Path, out: Path) -> None:
    # Re-encode (not -c copy) so clips from different engines concat safely.
    listfile.write_text("".join(f"file '{c.as_posix()}'\n" for c in clips), encoding="utf-8")
    _run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(listfile),
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-pix_fmt", "yuv420p", str(out),
    ])


def _title_overlay(title: str, out_png: Path) -> None:
    w, h = config.WIDTH, config.HEIGHT
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arialbd.ttf", 64)
        small = ImageFont.truetype("arial.ttf", 36)
    except OSError:
        font = small = ImageFont.load_default()
    # Single-line-ish title pinned to the very bottom (captions own the middle).
    words, lines, cur = title.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= w * 0.9:
            cur = trial
        else:
            lines.append(cur); cur = word
    if cur:
        lines.append(cur)
    line_h = font.size + 12
    y = h - line_h * len(lines) - 70
    tag = "History of Earth"
    tw = draw.textlength(tag, font=small)
    draw.text(((w - tw) // 2, y - 46), tag, font=small, fill=(150, 190, 255, 220))
    for line in lines:
        tw = draw.textlength(line, font=font)
        x = (w - tw) // 2
        draw.text((x + 2, y + 2), line, font=font, fill=(0, 0, 0, 220))
        draw.text((x, y), line, font=font, fill=(255, 255, 255, 240))
        y += line_h
    img.save(out_png)


def _find_music() -> Path | None:
    if not MUSIC_DIR.exists():
        return None
    tracks = [p for p in MUSIC_DIR.iterdir()
              if p.suffix.lower() in (".mp3", ".m4a", ".wav", ".ogg", ".opus")]
    return random.choice(tracks) if tracks else None


def build(images, audio, title, out_path, words=None, use_depth=False):
    out_path = Path(out_path).resolve()  # final mux runs with cwd=tmp
    out_path.parent.mkdir(parents=True, exist_ok=True)
    audio = Path(audio).resolve()  # final mux runs with cwd=tmp; need absolute
    n = len(images)
    dur = _audio_duration(audio)

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        # Clip durations, padded so xfade overlaps don't shorten below audio.
        target_sum = dur + 0.6 + (n - 1) * TRANSITION
        per = max(2.5, target_sum / n)
        durs = [per] * n

        clips = []
        for i, img in enumerate(images):
            clip = tmp / f"clip_{i:02d}.mp4"
            _motion_clip(Path(img), durs[i], i, clip, use_depth)
            clips.append(clip)

        silent = tmp / "silent.mp4"
        try:
            _xfade_concat(clips, durs, silent)
        except Exception as exc:  # noqa: BLE001
            print(f"[build] xfade failed ({exc}); hard-cut concat.")
            _demux_concat(clips, tmp / "list.txt", silent)

        # Title overlay + optional captions
        overlay = tmp / "overlay.png"
        _title_overlay(title, overlay)
        vfilter = "[0:v][1:v]overlay=0:0[ov]"
        vlabel = "[ov]"
        if words:
            ass = captions_mod.build_ass(words, tmp / "subs.ass")
            if ass:
                vfilter += ";[ov]ass=subs.ass[v]"
                vlabel = "[v]"

        # Audio: narration, optionally ducked under a music bed
        music = _find_music()
        inputs = ["-i", str(silent), "-i", str(overlay), "-i", str(audio)]
        afilter, amap = "", "2:a"
        if music:
            inputs = ["-stream_loop", "-1", "-i", str(music)] + inputs  # input 0 = music
            # Re-index: music=0, silent=1, overlay=2, narration=3
            vfilter = vfilter.replace("[0:v]", "[1:v]").replace("[1:v]overlay", "[2:v]overlay")
            afilter = (
                ";[0:a]volume=0.22[m];"
                "[m][3:a]sidechaincompress=threshold=0.04:ratio=7:attack=5:release=260[md];"
                "[3:a][md]amix=inputs=2:normalize=0:dropout_transition=0[aout]"
            )
            amap = "[aout]"

        cmd = [
            FFMPEG, "-y", *inputs,
            "-filter_complex", vfilter + afilter,
            "-map", vlabel, "-map", amap,
            "-c:v", "libx264", "-preset", "medium", "-crf", "20",
            "-c:a", "aac", "-b:a", "192k", "-pix_fmt", "yuv420p",
            "-shortest", str(out_path),
        ]
        _run(cmd, cwd=tmp)
    return out_path

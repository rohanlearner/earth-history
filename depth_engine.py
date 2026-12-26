"""DepthFlow 2.5D parallax engine.

Turns a still image into a depth-aware parallax clip (foreground moves more
than background), which reads as real 3D motion rather than a flat pan.
Depth is auto-estimated (Depth Anything); the shader runs on the GPU.

Each clip is rendered in its OWN subprocess. DepthFlow/moderngl cannot create
more than one OpenGL context per process ("cannot create texture"), so process
isolation is the only reliable way to batch-render many clips. A clean UTF-8
environment also avoids its rich logger crashing on the Windows cp1252 console.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import config

_PY = sys.executable
_RENDER_TIMEOUT = 180  # seconds per clip; falls back to Ken Burns if exceeded


def available() -> bool:
    try:
        import depthflow  # noqa: F401
        return True
    except Exception:  # noqa: BLE001
        return False


def parallax_clip(image, seconds: float, index: int, out) -> Path:
    """Render a parallax clip from `image` in an isolated subprocess.

    Raises on any failure so the caller can fall back to Ken Burns.
    """
    out = Path(out).resolve()
    image = Path(image).resolve()
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    cmd = [
        _PY, "-m", "depthflow",
        "input", "--image", str(image),
        "main",
        "--width", str(config.WIDTH),
        "--height", str(config.HEIGHT),
        "--fps", str(config.FPS),
        "--time", f"{seconds:.3f}",
        "--ssaa", "1.0",
        "--output", str(out),
    ]
    proc = subprocess.run(
        cmd, env=env, capture_output=True,
        encoding="utf-8", errors="replace",  # child emits UTF-8 box-drawing logs
        timeout=_RENDER_TIMEOUT,
    )
    if proc.returncode != 0 or not out.exists() or out.stat().st_size == 0:
        raise RuntimeError(f"DepthFlow failed (rc={proc.returncode})")
    return out

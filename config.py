"""Central configuration for the Earth-history daily video pipeline.

Everything here has a sensible default so the pipeline runs with ZERO setup.
Override any value via environment variables (see .env.example).
"""
from __future__ import annotations

import os
from pathlib import Path

# --- Paths ------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent
OUTPUT_DIR = ROOT / "output"
CACHE_DIR = ROOT / "assets" / "cache"
LOG_DIR = ROOT / "logs"
STATE_FILE = ROOT / "state.json"

for _d in (OUTPUT_DIR, CACHE_DIR, LOG_DIR):
    _d.mkdir(parents=True, exist_ok=True)


def _env(name: str, default: str) -> str:
    val = os.environ.get(name)
    return val if val not in (None, "") else default


def _env_int(name: str, default: int) -> int:
    try:
        return int(_env(name, str(default)))
    except ValueError:
        return default


# --- Video format -----------------------------------------------------------
# Vertical "Shorts/Reels" format by default.
WIDTH = _env_int("EH_WIDTH", 1080)
HEIGHT = _env_int("EH_HEIGHT", 1920)
FPS = _env_int("EH_FPS", 30)

# --- Narration (edge-tts) ---------------------------------------------------
# Free Microsoft neural voices. The "Multilingual" voices are the warmest and
# most human. Andrew = natural, documentary storyteller. Alternatives:
# en-US-BrianMultilingualNeural, en-US-AvaMultilingualNeural, en-AU-WilliamMultilingualNeural.
# Run `edge-tts --list-voices` for the full list.
TTS_VOICE = _env("EH_TTS_VOICE", "en-US-AndrewMultilingualNeural")
TTS_RATE = _env("EH_TTS_RATE", "-3%")   # slightly slower = clearer narration

# --- Render engine ----------------------------------------------------------
# "remotion" = designed motion graphics (needs remotion/node_modules).
# "ffmpeg"   = DepthFlow parallax / Ken Burns. Auto-falls back to ffmpeg.
RENDER_ENGINE = _env("EH_RENDER_ENGINE", "remotion").lower()

# --- Imagery ----------------------------------------------------------------
# Wikimedia Commons needs no key. Pexels is optional (set EH_PEXELS_KEY).
PEXELS_KEY = _env("EH_PEXELS_KEY", "")
IMAGES_PER_VIDEO = _env_int("EH_IMAGES_PER_VIDEO", 7)
# A descriptive User-Agent is required by the Wikimedia API.
HTTP_UA = _env(
    "EH_HTTP_UA",
    "EarthHistoryBot/1.0 (https://example.com; contact@example.com)",
)

# --- Optional LLM script enhancement ---------------------------------------
# If an Anthropic key is present, scripts are rewritten by Claude for extra
# polish. If absent, the built-in curated scripts are used as-is. Either works.
ANTHROPIC_API_KEY = _env("ANTHROPIC_API_KEY", "")
ANTHROPIC_MODEL = _env("EH_ANTHROPIC_MODEL", "claude-opus-4-8")

# --- Upload -----------------------------------------------------------------
# "none" renders locally only. "youtube" uploads after render.
UPLOAD_TARGET = _env("EH_UPLOAD_TARGET", "none").lower()
YT_PRIVACY = _env("EH_YT_PRIVACY", "private")  # private | unlisted | public
YT_CLIENT_SECRET = ROOT / "client_secret.json"
YT_TOKEN = ROOT / "yt_token.json"

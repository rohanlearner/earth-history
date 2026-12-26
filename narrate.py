"""Edge TTS narration + per-word timings (for animated captions)."""
from __future__ import annotations

import asyncio
from pathlib import Path

import config


async def _synthesize(text: str, out_path: Path) -> list[dict]:
    """Stream audio to `out_path`, returning word-boundary timings.

    Each word: {"text": str, "start": seconds, "dur": seconds}.
    edge-tts reports offsets/durations in 100-nanosecond ticks.
    """
    import edge_tts

    communicate = edge_tts.Communicate(
        text, voice=config.TTS_VOICE, rate=config.TTS_RATE,
        boundary="WordBoundary",  # per-word timings for animated captions
    )
    words: list[dict] = []
    with open(out_path, "wb") as fh:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                fh.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append({
                    "text": chunk["text"],
                    "start": chunk["offset"] / 1e7,
                    "dur": chunk["duration"] / 1e7,
                })
    return words


def narrate(text: str, out_path: Path) -> tuple[Path, list[dict]]:
    """Synthesize `text` to mp3. Returns (path, word_timings)."""
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    words = asyncio.run(_synthesize(text, out_path))
    if not out_path.exists() or out_path.stat().st_size == 0:
        raise RuntimeError("edge-tts produced no audio (check internet connection).")
    return out_path, words


if __name__ == "__main__":
    demo = config.CACHE_DIR / "narrate_test.mp3"
    _, w = narrate("This is a test of the Earth history narrator.", demo)
    print("Wrote", demo, "with", len(w), "word timings")
    print(w[:5])

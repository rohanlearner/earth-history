"""Pick the day's topic and produce its narration script + metadata."""
from __future__ import annotations

import json
from datetime import date

import config
from topics import TOPICS


def _load_state() -> dict:
    if config.STATE_FILE.exists():
        try:
            return json.loads(config.STATE_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    return {"index": 0, "history": []}


def _save_state(state: dict) -> None:
    config.STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def pick_topic() -> dict:
    """Return the next topic in sequence, wrapping around the content bank."""
    state = _load_state()
    idx = state.get("index", 0) % len(TOPICS)
    topic = dict(TOPICS[idx])

    # Advance the pointer and record what we served today.
    state["index"] = (idx + 1) % len(TOPICS)
    state.setdefault("history", []).append(
        {"date": date.today().isoformat(), "id": topic["id"]}
    )
    state["history"] = state["history"][-400:]  # keep it bounded
    _save_state(state)
    return topic


def enhance_script(topic: dict) -> str:
    """Optionally rewrite the script with Claude for extra polish.

    Falls back silently to the curated script if no key / any error.
    """
    base = topic["script"]
    if not config.ANTHROPIC_API_KEY:
        return base
    try:
        import anthropic  # type: ignore

        client = anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY)
        prompt = (
            "Rewrite this short narration for a 60-second vertical video about the "
            "history of Earth. Keep it 90-120 words, vivid, factually accurate, and "
            "flowing as spoken narration. Return ONLY the narration text, no preamble.\n\n"
            f"Title: {topic['title']}\n\n{base}"
        )
        msg = client.messages.create(
            model=config.ANTHROPIC_MODEL,
            max_tokens=400,
            messages=[{"role": "user", "content": prompt}],
        )
        text = "".join(
            block.text for block in msg.content if getattr(block, "type", "") == "text"
        ).strip()
        return text or base
    except Exception as exc:  # noqa: BLE001 - never let polish break the pipeline
        print(f"[content] LLM enhance skipped ({exc}); using curated script.")
        return base


def build_metadata(topic: dict) -> dict:
    """YouTube-style title/description/tags for upload."""
    title = f"{topic['title']} | History of Earth #Shorts"
    description = (
        f"{topic['title']} — a short journey through the history of our planet.\n\n"
        "A new chapter every day. Subscribe to follow Earth's 4.5-billion-year story.\n\n"
        "#earth #history #science #shorts #space #documentary #educational"
    )
    tags = [
        "history of earth", "earth", "science", "documentary", "space",
        "evolution", "geology", "shorts", "educational", topic["title"].lower(),
    ]
    return {"title": title[:95], "description": description, "tags": tags}

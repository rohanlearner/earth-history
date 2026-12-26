"""Earth-history daily video pipeline — end to end.

Run:  python pipeline.py            # make today's video (+ upload if enabled)
      python pipeline.py --no-upload # force local-only
      python pipeline.py --dry-run   # pick topic + script only, no render
"""
from __future__ import annotations

import argparse
import os
import sys
import traceback
from datetime import datetime
from pathlib import Path

import config
import content
import media
import narrate
import build_video


def log(msg: str) -> None:
    stamp = datetime.now().strftime("%H:%M:%S")
    line = f"[{stamp}] {msg}"
    print(line)
    try:
        with open(config.LOG_DIR / "pipeline.log", "a", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


def get_topic_by_id(topic_id: str):
    from topics import TOPICS
    for t in TOPICS:
        if t["id"] == topic_id:
            return dict(t)
    return None


def run(no_upload: bool = False, dry_run: bool = False) -> Path | None:
    topic = content.pick_topic()
    log(f"Topic: {topic['title']} ({topic['id']})")
    if dry_run:
        script = content.enhance_script(topic)
        log(f"Script ({len(script.split())} words): {script[:90]}...")
        log("Dry run — stopping before render.")
        return None
    return render_topic(topic, no_upload=no_upload)


def render_topic(topic: dict, no_upload: bool = False) -> Path:
    """Render a specific topic to a video. Used by the CLI and the worker."""
    script = content.enhance_script(topic)
    meta = content.build_metadata(topic)
    log(f"Topic: {topic['title']} ({topic['id']})")
    log(f"Script ({len(script.split())} words): {script[:90]}...")

    datestamp = datetime.now().strftime("%Y-%m-%d")
    base = f"{datestamp}_{topic['id']}"
    audio_path = config.CACHE_DIR / f"{base}.mp3"
    video_path = config.OUTPUT_DIR / f"{base}.mp4"

    log("Synthesizing narration (edge-tts)...")
    _, words = narrate.narrate(script, audio_path)
    log(f"  {len(words)} word timings captured for captions.")

    log("Gathering imagery...")
    images = media.gather_images(topic)
    log(f"  {len(images)} images ready.")

    engine = config.RENDER_ENGINE
    if engine == "remotion":
        try:
            import render_remotion
            if not render_remotion.available():
                raise RuntimeError("remotion/node_modules missing")
            dur = build_video._audio_duration(audio_path)
            log("Rendering video (Remotion motion graphics)...")
            render_remotion.ensure_browser()
            render_remotion.render(
                [str(i) for i in images], str(audio_path),
                topic["title"], words, video_path, dur,
            )
        except Exception as exc:  # noqa: BLE001 - never fail the daily run
            log(f"Remotion unavailable ({exc}); falling back to ffmpeg.")
            engine = "ffmpeg"
    if engine != "remotion":
        use_depth = os.environ.get("EH_USE_DEPTH", "1") != "0"
        log(f"Rendering video (ffmpeg){' + parallax' if use_depth else ''}...")
        build_video.build(
            images, audio_path, topic["title"], video_path,
            words=words, use_depth=use_depth,
        )
    size_mb = video_path.stat().st_size / 1e6
    log(f"Rendered: {video_path}  ({size_mb:.1f} MB)")

    if not no_upload and config.UPLOAD_TARGET == "youtube":
        log("Uploading to YouTube...")
        import upload_youtube
        upload_youtube.upload(video_path, meta)
    else:
        log("Upload target = none (local only). Video saved to output/.")

    return video_path


def main() -> int:
    ap = argparse.ArgumentParser(description="Daily Earth-history video pipeline")
    ap.add_argument("--no-upload", action="store_true", help="render locally only")
    ap.add_argument("--dry-run", action="store_true", help="topic + script only")
    args = ap.parse_args()
    try:
        run(no_upload=args.no_upload, dry_run=args.dry_run)
        return 0
    except Exception as exc:  # noqa: BLE001
        log(f"ERROR: {exc}")
        log(traceback.format_exc())
        return 1


if __name__ == "__main__":
    sys.exit(main())

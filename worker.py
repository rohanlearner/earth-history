"""Local render worker.

Polls the Supabase job queue (filled by the Vercel dashboard), renders the
requested episode on this machine, uploads the finished MP4 to Supabase
Storage, and marks the job done. Run it and leave it running:

    .venv\\Scripts\\python.exe worker.py            # poll forever
    .venv\\Scripts\\python.exe worker.py --once      # drain the queue once and exit

Requires SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY (see .env.example).
"""
from __future__ import annotations

import argparse
import os
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

import requests

import config
import pipeline

ROOT = Path(__file__).resolve().parent
POLL_SECONDS = 15


def _load_env() -> None:
    env = ROOT / ".env"
    if not env.exists():
        return
    for line in env.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())


_load_env()
BASE = os.environ.get("SUPABASE_URL", "").rstrip("/")
KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")
H = {"apikey": KEY, "Authorization": f"Bearer {KEY}"}


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _require_config() -> None:
    if not BASE or not KEY:
        print("ERROR: set SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY in .env")
        sys.exit(1)


def claim_job() -> dict | None:
    r = requests.get(
        f"{BASE}/rest/v1/jobs", headers=H,
        params={"status": "eq.queued", "order": "created_at.asc", "limit": "1"},
        timeout=20,
    )
    r.raise_for_status()
    rows = r.json()
    if not rows:
        return None
    job = rows[0]
    # Atomic claim: only succeeds if the row is still queued.
    r2 = requests.patch(
        f"{BASE}/rest/v1/jobs",
        headers={**H, "Content-Type": "application/json", "Prefer": "return=representation"},
        params={"id": f"eq.{job['id']}", "status": "eq.queued"},
        json={"status": "rendering", "started_at": _now()},
        timeout=20,
    )
    r2.raise_for_status()
    claimed = r2.json()
    return claimed[0] if claimed else None


def upload_video(path: Path, job_id: str) -> str:
    name = f"{job_id}.mp4"
    data = Path(path).read_bytes()
    r = requests.post(
        f"{BASE}/storage/v1/object/videos/{name}",
        headers={**H, "Content-Type": "video/mp4", "x-upsert": "true"},
        data=data, timeout=180,
    )
    r.raise_for_status()
    return f"{BASE}/storage/v1/object/public/videos/{name}"


def finish(job_id: str, **fields) -> None:
    requests.patch(
        f"{BASE}/rest/v1/jobs",
        headers={**H, "Content-Type": "application/json"},
        params={"id": f"eq.{job_id}"},
        json={**fields, "finished_at": _now()}, timeout=20,
    )


def process(job: dict) -> None:
    jid = job["id"]
    print(f"[worker] claimed {jid} -> {job['topic_id']}")
    topic = pipeline.get_topic_by_id(job["topic_id"])
    if not topic:
        finish(jid, status="error", error=f"unknown topic {job['topic_id']}")
        return
    # Per-job overrides (fall back to configured defaults).
    if job.get("voice"):
        config.TTS_VOICE = job["voice"]
    if job.get("engine"):
        config.RENDER_ENGINE = job["engine"]
    try:
        video = pipeline.render_topic(topic, no_upload=True)
        url = upload_video(video, jid)
        finish(jid, status="done", video_url=url)
        print(f"[worker] done {jid}: {url}")
    except Exception as exc:  # noqa: BLE001
        print(f"[worker] FAILED {jid}: {exc}")
        traceback.print_exc()
        finish(jid, status="error", error=str(exc)[:500])


def main() -> int:
    ap = argparse.ArgumentParser(description="Earth-history render worker")
    ap.add_argument("--once", action="store_true", help="drain queue once, then exit")
    args = ap.parse_args()
    _require_config()
    print(f"[worker] polling {BASE} every {POLL_SECONDS}s. Ctrl+C to stop.")
    while True:
        try:
            job = claim_job()
        except Exception as exc:  # noqa: BLE001
            print(f"[worker] poll error: {exc}")
            job = None
        if job:
            process(job)
            continue
        if args.once:
            print("[worker] queue empty; exiting (--once).")
            return 0
        time.sleep(POLL_SECONDS)


if __name__ == "__main__":
    sys.exit(main())

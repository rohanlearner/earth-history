"""Fetch imagery for a topic.

Primary source: Wikimedia Commons (no API key, mostly public-domain / CC).
Optional: Pexels (set EH_PEXELS_KEY).
Fallback: procedurally generated gradient slides so rendering NEVER fails.
"""
from __future__ import annotations

import hashlib
import io
import time
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont, ImageFilter

import config

_SESSION = requests.Session()
_SESSION.headers.update({"User-Agent": config.HTTP_UA})
_COMMONS_API = "https://commons.wikimedia.org/w/api.php"
_PEXELS_API = "https://api.pexels.com/v1/search"


def _commons_urls(keyword: str, limit: int = 20) -> list[str]:
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrsearch": f"{keyword} filetype:bitmap",
        "gsrnamespace": "6",      # File: namespace
        "gsrlimit": str(limit),
        "prop": "imageinfo",
        "iiprop": "url|mime|size",
        "iiurlwidth": str(config.WIDTH),
    }
    try:
        r = _SESSION.get(_COMMONS_API, params=params, timeout=20)
        r.raise_for_status()
        pages = r.json().get("query", {}).get("pages", {})
    except (requests.RequestException, ValueError):
        return []
    urls: list[str] = []
    for page in pages.values():
        for info in page.get("imageinfo", []):
            mime = info.get("mime", "")
            if mime not in ("image/jpeg", "image/png"):
                continue
            # Prefer a pre-scaled thumbnail URL when present.
            urls.append(info.get("thumburl") or info.get("url"))
    return [u for u in urls if u]


def _pexels_urls(keyword: str, limit: int = 10) -> list[str]:
    if not config.PEXELS_KEY:
        return []
    try:
        r = _SESSION.get(
            _PEXELS_API,
            headers={"Authorization": config.PEXELS_KEY},
            params={"query": keyword, "per_page": limit, "orientation": "portrait"},
            timeout=20,
        )
        r.raise_for_status()
        photos = r.json().get("photos", [])
    except (requests.RequestException, ValueError):
        return []
    return [p["src"]["large2x"] for p in photos if p.get("src")]


def _download_normalized(url: str, dest: Path, attempts: int = 3) -> bool:
    """Download, crop/scale to WIDTH x HEIGHT (cover), save as JPEG.

    Retries a few times: Wikimedia thumbnails are sometimes generated on the
    first request and briefly 404 before they are ready.
    """
    for attempt in range(attempts):
        try:
            r = _SESSION.get(url, timeout=25)
            r.raise_for_status()
            img = Image.open(io.BytesIO(r.content)).convert("RGB")
        except Exception:  # noqa: BLE001
            time.sleep(1.2 * (attempt + 1))
            continue
        if img.width < 400 or img.height < 400:
            return False
        img = _cover(img, config.WIDTH, config.HEIGHT)
        img.save(dest, "JPEG", quality=90)
        return True
    return False


def _cover(img: Image.Image, w: int, h: int) -> Image.Image:
    """Scale + center-crop to exactly w x h (like CSS object-fit: cover)."""
    scale = max(w / img.width, h / img.height)
    new = img.resize((max(1, round(img.width * scale)), max(1, round(img.height * scale))))
    left = (new.width - w) // 2
    top = (new.height - h) // 2
    return new.crop((left, top, left + w, top + h))


def _fallback_slide(title: str, index: int, dest: Path) -> None:
    """Generate a tasteful gradient slide with the topic title."""
    w, h = config.WIDTH, config.HEIGHT
    # Deep space-blue gradient, varied per slide.
    top = (12 + index * 7 % 30, 18 + index * 11 % 40, 48 + index * 13 % 60)
    bot = (4, 6, 18)
    base = Image.new("RGB", (w, h), bot)
    grad = Image.new("L", (1, h))
    for y in range(h):
        grad.putpixel((0, y), int(255 * (1 - y / h)))
    grad = grad.resize((w, h))
    layer = Image.new("RGB", (w, h), top)
    base = Image.composite(layer, base, grad)
    # Soft vignette
    base = base.filter(ImageFilter.GaussianBlur(1))

    draw = ImageDraw.Draw(base)
    try:
        font = ImageFont.truetype("arialbd.ttf", 84)
    except OSError:
        font = ImageFont.load_default()
    _draw_wrapped(draw, title, font, w, h)
    dest.parent.mkdir(parents=True, exist_ok=True)
    base.save(dest, "JPEG", quality=90)


def _draw_wrapped(draw, text, font, w, h) -> None:
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= w * 0.82:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    line_h = font.size + 24
    total = line_h * len(lines)
    y = (h - total) // 2
    for line in lines:
        tw = draw.textlength(line, font=font)
        x = (w - tw) // 2
        draw.text((x + 3, y + 3), line, font=font, fill=(0, 0, 0))  # shadow
        draw.text((x, y), line, font=font, fill=(240, 244, 255))
        y += line_h


def gather_images(topic: dict, count: int | None = None) -> list[Path]:
    """Return `count` normalized image paths for the topic (never empty)."""
    count = count or config.IMAGES_PER_VIDEO
    topic_dir = config.CACHE_DIR / topic["id"]
    topic_dir.mkdir(parents=True, exist_ok=True)

    # Collect candidate URLs from all keywords, both sources.
    candidates: list[str] = []
    for kw in topic["keywords"]:
        candidates += _pexels_urls(kw)
        candidates += _commons_urls(kw)
    # De-dup, preserve order.
    seen, ordered = set(), []
    for u in candidates:
        if u not in seen:
            seen.add(u)
            ordered.append(u)

    saved: list[Path] = []
    for url in ordered:
        if len(saved) >= count:
            break
        name = hashlib.md5(url.encode()).hexdigest()[:12] + ".jpg"
        dest = topic_dir / name
        if dest.exists() or _download_normalized(url, dest):
            if dest.exists() and dest not in saved:
                saved.append(dest)

    # Top up with fallback slides if we came up short.
    i = 0
    while len(saved) < count:
        dest = topic_dir / f"fallback_{i}.jpg"
        _fallback_slide(topic["title"], i, dest)
        saved.append(dest)
        i += 1
    return saved[:count]


if __name__ == "__main__":
    from topics import TOPICS

    imgs = gather_images(TOPICS[0], 5)
    print(f"Got {len(imgs)} images:")
    for p in imgs:
        print(" ", p)

# Earth History — Daily Video Pipeline

Automatically creates and (optionally) posts a short vertical video about the
history of Earth, every day. Runs with **zero API keys** out of the box.

```
topic bank ─▶ script ─▶ narration + word timings (Edge TTS) ─▶ images (Wikimedia)
          ─▶ 2.5D parallax (DepthFlow) + animated captions + transitions + music
          ─▶ ffmpeg render ─▶ output/*.mp4 ─▶ (optional) YouTube
```

## Render engines
- **Remotion (default)** — designed motion graphics in React: dramatic title
  intro, drifting starfield, cinematic image motion + vignette, kinetic
  gold-highlight captions, progress bar. Rendered headless via `remotion/`.
- **ffmpeg** — DepthFlow 2.5D parallax / Ken Burns (set `EH_RENDER_ENGINE=ffmpeg`).
  Used automatically if Remotion isn't installed.

## Voice
Default is **en-US-AndrewMultilingualNeural** — warm, natural, documentary
storyteller. Audition alternatives in `assets/voice_samples/` (Andrew, Brian,
Ava, Guy, William-AU). Switch via `EH_TTS_VOICE` in `.env`.

## Dynamic look (Tier 1 upgrades — all free, local)
- **2.5D parallax motion** via DepthFlow: each still gets depth-aware 3D camera
  movement instead of a flat pan. Rendered per-clip in isolated subprocesses on
  your NVIDIA GPU. If DepthFlow/GPU is unavailable it falls back to Ken Burns.
- **Animated karaoke captions**: word-by-word highlight synced to the voice
  (burned-in ASS), the high-retention Shorts style.
- **Cross-dissolve transitions** between shots (ffmpeg xfade; falls back to cuts).
- **Music + auto-ducking**: drop a track in `assets/music/` and it's mixed under
  the narration with sidechain compression. Empty folder = narration only.

Toggle parallax off (faster, Ken Burns only) with `EH_USE_DEPTH=0`.

## How it works

| Stage | Tool | Key needed? |
|-------|------|-------------|
| Pick the day's topic | `content.py` + `topics.py` (30-episode chronological bank) | no |
| Write/polish script | curated text, optionally rewritten by Claude | optional (`ANTHROPIC_API_KEY`) |
| Narration | Microsoft **Edge TTS** neural voice | no (free) |
| Imagery | **Wikimedia Commons** (public domain), optional Pexels | no (Pexels optional) |
| Render | **ffmpeg** — Ken Burns motion, title overlay, 1080×1920 | no |
| Publish | **YouTube Data API v3** | optional |

If images can't be fetched, it falls back to generated title slides, so a render
**never fails**. The topic pointer advances daily and loops after 30 episodes.

## Setup (one time)

```powershell
cd C:\Users\rohan\earth-history
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
ffmpeg must be on PATH (already installed on this machine).

## Run manually

```powershell
.\.venv\Scripts\python.exe pipeline.py --no-upload   # make today's video locally
.\.venv\Scripts\python.exe pipeline.py --dry-run     # just pick topic + script
```
Output lands in `output\YYYY-MM-DD_<topic>.mp4`.

## Automate daily (Windows Task Scheduler)

```powershell
.\register_task.ps1                 # runs every day at 09:00
.\register_task.ps1 -Time "18:30"   # custom time
Start-ScheduledTask -TaskName EarthHistoryDailyVideo   # test it now
.\register_task.ps1 -Unregister     # remove
```

## Enable YouTube posting (optional)

1. In Google Cloud Console: create a project, enable **YouTube Data API v3**,
   create an **OAuth client ID** (type: Desktop app).
2. Download it as `client_secret.json` into this folder.
3. In `.env` set `EH_UPLOAD_TARGET=youtube` (copy `.env.example` → `.env`).
4. First run opens a browser once to authorize; token cached in `yt_token.json`.
   Videos upload as `private` by default — change `EH_YT_PRIVACY` to `public`.

> TikTok / Instagram Reels need approved developer apps + business accounts.
> Add a `upload_tiktok.py` / `upload_instagram.py` the same shape as
> `upload_youtube.py` and route it in `pipeline.py` when you have credentials.

## Web control panel (Vercel + Supabase)

A hosted dashboard lets you queue any episode on demand from anywhere. Because
rendering needs your GPU/ffmpeg/Remotion, the **website is the remote control**
and **your PC does the rendering**:

```
Vercel dashboard ──inserts job──▶ Supabase (queue) ◀──polls── worker.py on your PC
  (earth-history-six.vercel.app)                             renders, uploads MP4 back
```

- **Dashboard** (`dashboard/`, Next.js on Vercel): password login, a card per
  episode with status + a Generate button, voice/style pickers, and inline
  video previews of finished renders. Live: https://earth-history-six.vercel.app
- **Supabase** (project `earth-history`): `jobs` queue + `videos` storage
  bucket. All access is server-side with the service_role key (RLS locks out
  the public).
- **Worker** (`worker.py`): claims queued jobs, renders via the normal
  pipeline, uploads the MP4 to Supabase, marks the job done.

### Finish setup (one time)
1. In Vercel → project **earth-history** → Settings → Environment Variables, add:
   - `ADMIN_PASSWORD` = a password you choose
   - `SUPABASE_SERVICE_ROLE_KEY` = from Supabase → project earth-history →
     Project Settings → API → `service_role` (secret)
   (`SUPABASE_URL` is already set.) Then redeploy: `cd dashboard && vercel --prod`.
2. On your PC: copy `.env.example` → `.env`, fill `SUPABASE_SERVICE_ROLE_KEY`.
3. Start the worker: `.\register_worker.ps1` (runs at logon) then
   `Start-ScheduledTask -TaskName EarthHistoryWorker`. Or run `.\run_worker.ps1`.
4. Open the dashboard, sign in, click **Generate** on any episode — it renders
   on your PC and the video appears in the dashboard.

## Customizing

- **Voice:** `EH_TTS_VOICE` (run `edge-tts --list-voices` for options).
- **Topics:** edit `topics.py` — add dicts with `id`, `title`, `keywords`, `script`.
- **Length/format:** `EH_WIDTH`, `EH_HEIGHT`, `EH_FPS`, `EH_IMAGES_PER_VIDEO`.

Logs: `logs\pipeline.log`.   State (which episode is next): `state.json`.

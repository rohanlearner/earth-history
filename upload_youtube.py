"""Optional: upload the rendered video to YouTube.

Disabled by default (EH_UPLOAD_TARGET=none). To enable:
  1. Create an OAuth client (Desktop app) in Google Cloud Console with the
     YouTube Data API v3 enabled.
  2. Save the credentials JSON as `client_secret.json` in this folder.
  3. Set EH_UPLOAD_TARGET=youtube
The first run opens a browser to authorize; the token is cached in yt_token.json.
"""
from __future__ import annotations

from pathlib import Path

import config

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def _get_service():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    creds = None
    if config.YT_TOKEN.exists():
        creds = Credentials.from_authorized_user_file(str(config.YT_TOKEN), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not config.YT_CLIENT_SECRET.exists():
                raise FileNotFoundError(
                    "client_secret.json not found. See upload_youtube.py header."
                )
            flow = InstalledAppFlow.from_client_secrets_file(
                str(config.YT_CLIENT_SECRET), SCOPES
            )
            creds = flow.run_local_server(port=0)
        config.YT_TOKEN.write_text(creds.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=creds)


def upload(video_path: Path, metadata: dict) -> str:
    from googleapiclient.http import MediaFileUpload

    youtube = _get_service()
    body = {
        "snippet": {
            "title": metadata["title"],
            "description": metadata["description"],
            "tags": metadata["tags"],
            "categoryId": "27",  # Education
        },
        "status": {
            "privacyStatus": config.YT_PRIVACY,
            "selfDeclaredMadeForKids": False,
        },
    }
    media = MediaFileUpload(str(video_path), chunksize=-1, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    response = None
    while response is None:
        _status, response = request.next_chunk()
    vid = response["id"]
    print(f"[youtube] uploaded: https://youtu.be/{vid}")
    return vid

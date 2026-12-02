import os, json
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

meta = json.load(open("meta.json", encoding="utf-8"))
creds = Credentials(
    None,
    refresh_token=os.environ["YT_REFRESH_TOKEN"],
    client_id=os.environ["YT_CLIENT_ID"],
    client_secret=os.environ["YT_CLIENT_SECRET"],
    token_uri="https://oauth2.googleapis.com/token",
)
yt = build("youtube", "v3", credentials=creds)
body = {
    "snippet": {"title": meta["title"][:100], "description": meta["description"],
                "tags": meta["tags"], "categoryId": "24"},
    "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False},
}
yt.videos().insert(part="snippet,status", body=body,
                   media_body=MediaFileUpload("video.mp4")).execute()

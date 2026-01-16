import requests
import os
from dotenv import load_dotenv
load_dotenv()

FREESOUND_API_KEY = os.getenv("FREESOUND_API_KEY")

EMOTION_TAGS = {
    "sadness": "sad piano ambient",
    "joy": "happy upbeat pop",
    "anger": "aggressive rock",
    "calm": "ambient chill",
    "love": "romantic soft",
    "fear": "dark cinematic"
}

def recommend_audio(emotion: str):
    if not FREESOUND_API_KEY:
        raise RuntimeError("FREESOUND_API_KEY not set")

    tags = EMOTION_TAGS.get(emotion, "ambient")

    url = "https://freesound.org/apiv2/search/text/"
    headers = {
        "Authorization": f"Token {FREESOUND_API_KEY}"
    }
    params = {
        "query": tags,
        "filter": "duration:[30 TO 300]",
        "page_size": 1,
        "fields": "id,name,previews,username,tags,license"
    }

    response = requests.get(url, headers=headers, params=params, timeout=10)
    data = response.json()

    if not data.get("results"):
        return None

    sound = data["results"][0]

    return {
        "title": sound["name"],
        "creator": sound["username"],
        "preview": sound["previews"]["preview-hq-mp3"],
        "license": sound["license"],
        "tags": sound["tags"]
    }

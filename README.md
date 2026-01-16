# BUET Mock Hackathon 2026 – OCR → Emotion → Music Recommendation API

A small FastAPI service that:
1) extracts text from an uploaded image (OCR),
2) detects emotions from the extracted text, and
3) recommends a matching audio preview from Freesound.

## Tech Stack
- **API:** FastAPI + Uvicorn
- **OCR:** Tesseract (via `pytesseract`)
- **Emotion model:** `cardiffnlp/twitter-roberta-base-emotion` (Hugging Face Transformers)
- **Audio search:** Freesound API

---

## Prerequisites
- **Python:** 3.10+ recommended
- **macOS dependency:** Tesseract OCR binary
  - Install with Homebrew:
    ```bash
    brew install tesseract
    ```
- **Freesound API key:** create an API key on https://freesound.org/ and set it as an environment variable.

> Note: The first time you run the app, Transformers will download the emotion model from Hugging Face. This can take a while and requires internet access.

---

## Setup
From the project root:

1) Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate
```

2) Install Python dependencies
```bash
pip install -r requirements.txt
```

3) Install the extra runtime dependencies used by the app modules
```bash
pip install requests pillow pytesseract transformers torch
```

4) Configure environment variables
- Copy the example file and fill in your key:
```bash
cp .env.example .env
```
- Edit `.env` and set:
  - `FREESOUND_API_KEY=...`

---

## Run the API
```bash
uvicorn app.main:app --reload --port 8000
```

Open Swagger UI:
- http://127.0.0.1:8000/docs

---

## API Endpoints
### `GET /`
Health check / sample response.

### `POST /recommend`
Upload an image file containing text.

- **Form field:** `file` (multipart)
- **Returns:** extracted text, detected top emotion, and a recommended audio preview (if found)

Example request:
```bash
curl -X POST "http://127.0.0.1:8000/recommend" \
  -F "file=@/path/to/your/image.png"
```

Example response (shape):
```json
{
  "detected_emotion": "joy",
  "text": "...",
  "recommended_audio": {
    "title": "...",
    "creator": "...",
    "preview": "https://...mp3",
    "license": "...",
    "tags": ["..."]
  }
}
```

---

## Troubleshooting
- **`RuntimeError: FREESOUND_API_KEY not set`**
  - Make sure `.env` exists and contains `FREESOUND_API_KEY=...`.

- **OCR issues / `pytesseract` errors**
  - Confirm the Tesseract binary is installed: `tesseract --version`.

- **Model download is slow**
  - First run downloads the emotion model; subsequent runs will be faster.

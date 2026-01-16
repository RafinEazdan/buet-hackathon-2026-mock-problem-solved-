from fastapi import FastAPI, File, HTTPException, UploadFile

from app.music import recommend_audio
from app.ocr import extract_text_from_image
from app.sentiment import analyze_sentiment

app = FastAPI()

@app.get("/")
def root():
    return {"Avengers":"Doomsday"}


@app.post("/recommend")
async def recommend_music(file: UploadFile = File(...)):
    image_bytes = await file.read()
    text = extract_text_from_image(image_bytes)

    emotions = analyze_sentiment(text)

    if not emotions:
        return {"message": "No emotion detected"}

    top_emotion = emotions[0]["emotion"]
    audio = recommend_audio(top_emotion)

    return {
        "detected_emotion": top_emotion,
        "text" : text,
        "recommended_audio": audio
    }
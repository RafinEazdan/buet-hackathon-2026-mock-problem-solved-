from transformers import pipeline

emotion_pipeline = pipeline(
    "text-classification",
    model="cardiffnlp/twitter-roberta-base-emotion",
    return_all_scores=True
)

def analyze_sentiment(text: str, threshold: float = 0.15):
    if not text.strip():
        return []

    results = emotion_pipeline(text[:512])[0]

    emotions = [
        {
            "emotion": r["label"],
            "confidence": round(r["score"], 3)
        }
        for r in results if r["score"] >= threshold
    ]

    emotions.sort(key=lambda x: x["confidence"], reverse=True)
    return emotions

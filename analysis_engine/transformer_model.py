from transformers import pipeline

# Load the AI model only once
classifier = pipeline(
    "text-classification",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)


def predict_threat(text):
    """
    AI Prediction using DistilBERT
    """

    result = classifier(text)[0]

    label = result["label"]
    confidence = round(result["score"] * 100, 2)

    if label == "NEGATIVE":
        threat = "HIGH"
    else:
        threat = "LOW"

    return {
        "label": label,
        "threat": threat,
        "confidence": confidence
    }
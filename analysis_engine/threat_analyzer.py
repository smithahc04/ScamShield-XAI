from analysis_engine.transformer_model import predict_threat
from analysis_engine.url_analyzer import analyze_url
from analysis_engine.email_analyzer import analyze_email
from analysis_engine.whatsapp_analyzer import analyze_whatsapp


def analyze_text(text):

    ai = predict_threat(text)

    reasons = []
    score = 0

    # -----------------------------
    # AI Prediction
    # -----------------------------

    if ai["threat"] == "HIGH":
        score += 45
    elif ai["threat"] == "MEDIUM":
        score += 25
    else:
        score += 10

    reasons.append("🧠 AI model detected suspicious language patterns.")

    # -----------------------------
    # General Scam Keywords
    # -----------------------------

    keywords = [

        "verify",
        "account",
        "login",
        "password",
        "otp",
        "bank",
        "click",
        "suspended",
        "urgent",
        "winner",
        "reward",
        "gift",
        "payment"

    ]

    for word in keywords:

        if word.lower() in text.lower():

            reasons.append(
                f"⚠ Suspicious keyword detected: {word}"
            )

            score += 6

    # -----------------------------
    # URL Analysis
    # -----------------------------

    url_result = analyze_url(text)

    score += url_result["score"]

    reasons.extend(url_result["findings"])

    # -----------------------------
    # Email Analysis
    # -----------------------------

    email_result = analyze_email(text)

    score += email_result["score"]

    reasons.extend(email_result["findings"])

    # -----------------------------
    # WhatsApp Analysis
    # -----------------------------

    whatsapp_result = analyze_whatsapp(text)

    score += whatsapp_result["score"]

    reasons.extend(whatsapp_result["findings"])

    # -----------------------------
    # Final Score
    # -----------------------------

    if score > 100:
        score = 100

    if score >= 70:
        level = "HIGH"
    elif score >= 40:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {

        "level": level,

        "score": score,

        "confidence": ai["confidence"],

        "reasons": reasons

    }
def analyze_whatsapp(text):

    findings = []

    score = 0

    text = text.lower()

    keywords = [

        "whatsapp",
        "forward",
        "gift",
        "winner",
        "prize",
        "family",
        "urgent",
        "money",
        "pay",
        "upi",
        "scan qr",
        "qr code",
        "otp"

    ]

    for word in keywords:

        if word in text:

            findings.append(
                f"WhatsApp scam indicator detected: {word}"
            )

            score += 8

    return {

        "score": score,

        "findings": findings

    }
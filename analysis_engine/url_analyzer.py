import re


def analyze_url(text):

    reasons = []

    score = 0

    text = text.lower()

    urls = re.findall(r'https?://[^\s]+', text)

    if not urls:
        return {
            "score": 0,
            "findings": []
        }

    for url in urls:

        if url.startswith("http://"):
            reasons.append("Uses insecure HTTP protocol")
            score += 15

        if re.search(r"\d+\.\d+\.\d+\.\d+", url):
            reasons.append("Uses IP address instead of domain")
            score += 20

        shorteners = [
            "bit.ly",
            "tinyurl",
            "goo.gl",
            "t.co",
            "rb.gy"
        ]

        for s in shorteners:
            if s in url:
                reasons.append("Uses URL shortener")
                score += 20

        suspicious = [
            "login",
            "verify",
            "update",
            "bank",
            "otp",
            "account",
            "secure",
            "payment"
        ]

        for word in suspicious:
            if word in url:
                reasons.append(
                    f"Suspicious URL detected: {word}"
                )
                score += 10

        if len(url) > 70:
            reasons.append("Very long URL")
            score += 10

        if "@" in url:
            reasons.append("@ symbol detected")
            score += 20

        if "%" in url:
            reasons.append("Encoded characters detected")
            score += 10

    return {
        "score": score,
        "findings": reasons
    }
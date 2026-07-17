import re


def analyze_email(text):

    findings = []

    score = 0

    # Find email addresses
    emails = re.findall(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    if emails:

        findings.append("📧 Email address detected.")

        score += 10

        for email in emails:

            domain = email.split("@")[1].lower()

            suspicious = [

                "xyz",
                "top",
                "click",
                "verify",
                "login",
                "security",
                "account"

            ]

            for word in suspicious:

                if word in domain:

                    findings.append(
                        f"⚠ Suspicious email domain: {domain}"
                    )

                    score += 25

                    break

    # Urgent words
    urgent_words = [

        "urgent",
        "verify",
        "immediately",
        "blocked",
        "suspended",
        "otp",
        "password"

    ]

    for word in urgent_words:

        if word.lower() in text.lower():

            findings.append(
                f"🚨 Urgent keyword detected: {word}"
            )

            score += 8

    return {

        "score": score,

        "findings": findings

    }
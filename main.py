from flask import Flask, render_template, request, send_file
from analysis_engine.threat_analyzer import analyze_text
from analysis_engine.ocr_engine import extract_text
from storage.database import (
    create_database,
    save_result,
    get_history,
    get_statistics
)

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

create_database()

latest_result = None


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/investigate", methods=["GET", "POST"])
def investigate():

    global latest_result

    if request.method == "POST":

        message = request.form.get("message", "")

        uploaded = request.files.get("image")

        if uploaded and uploaded.filename != "":

            filepath = os.path.join(
                UPLOAD_FOLDER,
                uploaded.filename
            )

            uploaded.save(filepath)

            message = extract_text(filepath)

        result = analyze_text(message)

        result["text"] = message

        latest_result = result

        save_result(
            message,
            result["level"],
            result["score"],
            result["confidence"]
        )

        return render_template(
            "dashboard.html",
            result=result
        )

    return render_template("investigate.html")


@app.route("/history")
def history():

    data = get_history()

    return render_template(
        "history.html",
        history=data
    )


@app.route("/analytics")
def analytics():

    stats = get_statistics()

    return render_template(
        "analytics.html",
        stats=stats
    )

@app.route("/knowledge")
def knowledge():
    return render_template("knowledge.html")


@app.route("/download")
def download():

    global latest_result

    if latest_result is None:
        return "No report available."

    os.makedirs("case_reports", exist_ok=True)

    pdf_path = os.path.join(
        "case_reports",
        "Threat_Report.pdf"
    )

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "<b>ScamShield XAI</b>",
            styles["Title"]
        )
    )

    story.append(
        Paragraph(
            "AI Cyber Threat Investigation Report",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph("<br/>", styles["BodyText"])
    )

    story.append(
        Paragraph(
            f"<b>Threat Level:</b> {latest_result['level']}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Risk Score:</b> {latest_result['score']}%",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>AI Confidence:</b> {latest_result['confidence']}%",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph("<br/>", styles["BodyText"])
    )

    story.append(
        Paragraph(
            "<b>Extracted / Submitted Text</b>",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            latest_result["text"],
            styles["Normal"]
        )
    )

    story.append(
        Paragraph("<br/>", styles["BodyText"])
    )

    story.append(
        Paragraph(
            "<b>Why AI Flagged This</b>",
            styles["Heading2"]
        )
    )

    for reason in latest_result["reasons"]:

        story.append(
            Paragraph(
                "• " + reason,
                styles["Normal"]
            )
        )

    story.append(
        Paragraph("<br/>", styles["BodyText"])
    )

    story.append(
        Paragraph(
            "<b>Recommended Actions</b>",
            styles["Heading2"]
        )
    )

    actions = [
        "Do not click suspicious links.",
        "Block the sender.",
        "Never share OTP or passwords.",
        "Report the scam immediately."
    ]

    for action in actions:

        story.append(
            Paragraph(
                "• " + action,
                styles["Normal"]
            )
        )

    doc.build(story)

    return send_file(
        pdf_path,
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(debug=True)
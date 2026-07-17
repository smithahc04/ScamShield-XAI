import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = "ScamShield_XAI_2026"

UPLOAD_FOLDER = os.path.join(BASE_DIR, "evidence")

REPORT_FOLDER = os.path.join(BASE_DIR, "case_reports")

DATABASE = os.path.join(BASE_DIR, "storage", "cyber_cases.db")
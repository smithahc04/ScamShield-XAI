import sqlite3
import os

DB_FOLDER = "storage"
DB_NAME = "storage/scamshield.db"

os.makedirs(DB_FOLDER, exist_ok=True)


def create_database():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS investigations(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        message TEXT,

        threat TEXT,

        score INTEGER,

        confidence INTEGER,

        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()


def save_result(message, threat, score, confidence):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO investigations
    (message,threat,score,confidence)

    VALUES(?,?,?,?)

    """, (

        message,
        threat,
        score,
        confidence

    ))

    conn.commit()
    conn.close()


def get_history():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""

    SELECT *

    FROM investigations

    ORDER BY id DESC

    """)

    data = cursor.fetchall()

    conn.close()

    return data


def get_statistics():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM investigations")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM investigations WHERE threat='HIGH'")
    high = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM investigations WHERE threat='MEDIUM'")
    medium = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM investigations WHERE threat='LOW'")
    low = cursor.fetchone()[0]

    conn.close()

    return {

        "total": total,

        "high": high,

        "medium": medium,

        "low": low

    }
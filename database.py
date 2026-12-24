"""Store the FAQs in a small SQLite database (built into Python)."""
import json
import sqlite3

DB_FILE = "faqs.db"


def create_database(json_file="faqs.json", db_file=DB_FILE):
    """Build the table again from faqs.json, so edits there always show up."""
    with open(json_file, encoding="utf-8") as f:
        faqs = json.load(f)
    connection = sqlite3.connect(db_file)
    connection.execute("DROP TABLE IF EXISTS faqs")
    connection.execute(
        "CREATE TABLE faqs (id INTEGER PRIMARY KEY, question TEXT NOT NULL, answer TEXT NOT NULL)")
    connection.executemany(
        "INSERT INTO faqs (id, question, answer) VALUES (:id, :question, :answer)", faqs)
    connection.commit()
    connection.close()


def get_faqs(db_file=DB_FILE):
    """Return every FAQ as a list of (id, question, answer)."""
    connection = sqlite3.connect(db_file)
    rows = connection.execute("SELECT id, question, answer FROM faqs ORDER BY id").fetchall()
    connection.close()
    return rows

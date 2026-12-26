"""Create the synthetic sample data: 21 mock contracts and a small SQLite database."""
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
DB_PATH = ROOT / "matter_management.db"


def create_documents() -> None:
    DOCS_DIR.mkdir(exist_ok=True)
    for i in range(1, 22):
        (DOCS_DIR / f"contract_{i:03d}.txt").write_text(
            f"Contract Document {i}\n"
            "This is a standard legal agreement.\n"
            "Violation of the Non-Disclosure Agreement (NDA) "
            f"carries a penalty of ${i}0,000.\n"
            f"Client ID: {i}",
            encoding="utf-8",
        )


def create_database() -> None:
    with closing(sqlite3.connect(DB_PATH)) as conn, conn:
        conn.execute("DROP TABLE IF EXISTS Lawyers")
        conn.execute("CREATE TABLE Lawyers (id INTEGER PRIMARY KEY, name TEXT, specialty TEXT)")
        conn.executemany(
            "INSERT INTO Lawyers (name, specialty) VALUES (?, ?)",
            [("Ahmed Youssef", "Corporate Law"), ("Sara Nabil", "Employment Law")],
        )


if __name__ == "__main__":
    create_documents()
    create_database()
    print("Created 21 sample contracts and matter_management.db")

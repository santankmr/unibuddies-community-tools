import os
import sqlite3
from pathlib import Path

DB_PATH = Path(os.getenv("UNIBUDDIES_DB", "resource_engine.db"))

def connect():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def initialise():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS resources (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                subject TEXT DEFAULT '',
                institution TEXT DEFAULT '',
                course TEXT DEFAULT '',
                semester TEXT DEFAULT '',
                source_channel TEXT DEFAULT '',
                url TEXT DEFAULT '',
                filename TEXT DEFAULT '',
                stored_name TEXT DEFAULT '',
                mime_type TEXT DEFAULT '',
                size_bytes INTEGER DEFAULT 0,
                sha256 TEXT DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        db.execute("CREATE INDEX IF NOT EXISTS idx_resources_title ON resources(title)")

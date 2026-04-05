

import sqlite3
import os

DB_PATH = os.environ.get("DB_PATH", "aerdryaDataBase.db")


# Database helpers
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn



def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS numbers_input (
                id      INTEGER PRIMARY KEY AUTOINCREMENT,
                number  INTEGER NOT NULL
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS numbers_words (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                number      INTEGER NOT NULL,
                word_text   TEXT    NOT NULL
            )
        """)
        conn.commit()
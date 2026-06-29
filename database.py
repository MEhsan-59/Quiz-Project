# database.py

import sqlite3
from contextlib import contextmanager


class DatabaseConnection:
    def __init__(self, db_name: str = "quiz_scores.db"):
        self.db_name = db_name

    @contextmanager
    def get_session(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            yield conn
            conn.commit()
        except sqlite3.Error as e:
            conn.rollback()
            print(f"  ⚠️  Database error: {e}")
            raise
        finally:
            conn.close()

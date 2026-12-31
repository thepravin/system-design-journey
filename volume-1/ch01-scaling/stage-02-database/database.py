
import sqlite3

DB_NAME = "products.db"


def init_db():
    conn = sqlite3.connect(DB_NAME)

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price INTEGER NOT NULL CHECK (price >= 0)
            )
        """)

        conn.commit()
    finally:
        conn.close()


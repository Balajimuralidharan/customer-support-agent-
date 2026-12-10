"""Small SQLite database for support tickets."""
import sqlite3
from config import DATABASE_PATH

def get_connection():
    return sqlite3.connect(DATABASE_PATH)

def create_database() -> None:
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT NOT NULL,
                order_id TEXT NOT NULL,
                issue TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'OPEN',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

def save_ticket(customer_name: str, order_id: str, issue: str) -> int:
    with get_connection() as connection:
        cursor = connection.execute(
            """INSERT INTO tickets (customer_name, order_id, issue)
               VALUES (?, ?, ?)""",
            (customer_name, order_id, issue)
        )
        return int(cursor.lastrowid)

def list_tickets(limit: int = 50) -> list[dict]:
    with get_connection() as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            """SELECT id, customer_name, order_id, issue, status, created_at
               FROM tickets ORDER BY id DESC LIMIT ?""",
            (limit,)
        ).fetchall()
        return [dict(row) for row in rows]

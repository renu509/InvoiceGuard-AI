
import sqlite3
import json

DB_NAME = "invoices.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS invoices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                vendor TEXT NOT NULL,
                invoice_number TEXT NOT NULL,
                invoice_date TEXT,
                total REAL,
                currency TEXT,
                invoice_data TEXT,
                UNIQUE(vendor, invoice_number)
            )
        """)


def get_all_invoices():
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT * FROM invoices ORDER BY id DESC"
        ).fetchall()

        return [dict(row) for row in rows]


def save_invoice(invoice):
    try:
        with get_connection() as conn:
            conn.execute("""
                INSERT INTO invoices
                (vendor, invoice_number, invoice_date,
                 total, currency, invoice_data)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                invoice["vendor"],
                invoice["invoice_number"],
                invoice.get("invoice_date"),
                invoice.get("total"),
                invoice.get("currency"),
                json.dumps(invoice)
            ))

        return True

    except sqlite3.IntegrityError:
        return False

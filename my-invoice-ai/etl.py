import os
import sqlite3

FIELDS = ["vendor", "invoice_number", "date", "subtotal", "tax", "total", "status"]


def connect():
    db = sqlite3.connect(os.getenv("DB_PATH", "invoices.db"))
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS invoices (
        vendor TEXT, invoice_number TEXT, date TEXT,
        subtotal REAL, tax REAL, total REAL, status TEXT,
        UNIQUE(vendor, invoice_number))""")
    return db


def transform(data: dict) -> dict:
    data = dict(data, vendor=data["vendor"].strip(),
                invoice_number=data["invoice_number"].strip().upper())
    matches = abs(data["subtotal"] + data["tax"] - data["total"]) < 1
    complete = data["vendor"] and data["invoice_number"] and data["total"] > 0
    data["status"] = "ok" if matches and complete else "needs_review"
    return data


def load(data: dict) -> bool:
    db = connect()
    try:
        with db:
            db.execute("INSERT INTO invoices VALUES (?,?,?,?,?,?,?)",
                       [data[f] for f in FIELDS])
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        db.close()


def all_rows() -> list:
    db = connect()
    try:
        return [dict(r) for r in db.execute("SELECT * FROM invoices")]
    finally:
        db.close()
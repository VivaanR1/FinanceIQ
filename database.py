import sqlite3
import pandas as pd

def initialize_database():
    conn = sqlite3.connect("finance.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            merchant TEXT,
            amount REAL,
            category TEXT
        )
    """)

    conn.commit()
    conn.close()

def save_transactions(transactions):
    conn = sqlite3.connect("finance.db")

    transactions = transactions[
        ["date", "merchant", "amount", "category"]
    ].copy()

    transactions["date"] = transactions["date"].astype(str)

    transactions.to_sql(
        "transactions",
        conn,
        if_exists="append",
        index=False
    )

    conn.close()


def load_transactions():
    conn = sqlite3.connect("finance.db")

    transactions = pd.read_sql_query(
        "SELECT * FROM transactions",
        conn
    )

    conn.close()

    return transactions
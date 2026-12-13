import sqlite3
import json
from pathlib import Path


# Database file location
DATABASE_PATH = Path(__file__).resolve().parent / "salescalculator.db"


def get_db_connection():
    """
    Create and return a SQLite database connection.
    """

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    """
    Create the calculation history table if it does not exist.
    """

    connection = get_db_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS calculation_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                calculator_type TEXT NOT NULL,
                operation TEXT NOT NULL,
                input_data TEXT NOT NULL,
                result_data TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()

    finally:
        connection.close()


def save_calculation(calculator_type, operation, input_data, result_data):
    """
    Save a calculation to the history database.
    """

    connection = get_db_connection()

    try:
        cursor = connection.execute("""
            INSERT INTO calculation_history (
                calculator_type,
                operation,
                input_data,
                result_data
            )
            VALUES (?, ?, ?, ?)
        """, (
            calculator_type,
            operation,
            json.dumps(input_data),
            json.dumps(result_data)
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def get_calculation_history():
    """
    Retrieve all calculations, newest first.
    """

    connection = get_db_connection()

    try:
        rows = connection.execute("""
            SELECT * FROM calculation_history
            ORDER BY created_at DESC, id DESC
        """).fetchall()

        history = []

        for row in rows:
            history.append({
                "id": row["id"],
                "calculator_type": row["calculator_type"],
                "operation": row["operation"],
                "input_data": json.loads(row["input_data"]),
                "result_data": json.loads(row["result_data"]),
                "created_at": row["created_at"]
            })

        return history

    finally:
        connection.close()


def delete_calculation(calculation_id):
    """
    Delete one calculation using its ID.
    """

    connection = get_db_connection()

    try:
        cursor = connection.execute("""
            DELETE FROM calculation_history
            WHERE id = ?
        """, (calculation_id,))

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


def clear_calculation_history():
    """
    Delete all calculation history.
    """

    connection = get_db_connection()

    try:
        connection.execute("DELETE FROM calculation_history")
        connection.commit()

    finally:
        connection.close()
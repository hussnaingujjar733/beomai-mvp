import sqlite3
from datetime import datetime
import pandas as pd

DB = "beomai_mvp.db"


def get_connection():
    return sqlite3.connect(DB, check_same_thread=False)


def init_db():
    conn = get_connection()
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        stage TEXT,
        concern TEXT,
        language TEXT,
        mood TEXT,
        created_at TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS interactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        question TEXT,
        risk TEXT,
        recommendation TEXT,
        journey TEXT,
        created_at TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS bookings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        professional TEXT,
        role TEXT,
        status TEXT,
        created_at TEXT
    )
    """)

    # Migration safety for old database
    for column in ["mood"]:
        try:
            c.execute(f"ALTER TABLE users ADD COLUMN {column} TEXT")
        except sqlite3.OperationalError:
            pass

    for column in ["role"]:
        try:
            c.execute(f"ALTER TABLE bookings ADD COLUMN {column} TEXT")
        except sqlite3.OperationalError:
            pass

    conn.commit()
    conn.close()


def save_user(name, stage, concern, language, mood):
    conn = get_connection()
    c = conn.cursor()

    c.execute(
        """
        INSERT INTO users 
        (name, stage, concern, language, mood, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            name,
            stage,
            concern,
            language,
            mood,
            datetime.now().strftime("%Y-%m-%d %H:%M")
        )
    )

    conn.commit()
    user_id = c.lastrowid
    conn.close()

    return user_id


def save_interaction(user_id, question, risk, recommendation, journey):
    conn = get_connection()
    c = conn.cursor()

    c.execute(
        """
        INSERT INTO interactions
        (user_id, question, risk, recommendation, journey, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            user_id,
            question,
            risk,
            recommendation,
            journey,
            datetime.now().strftime("%Y-%m-%d %H:%M")
        )
    )

    conn.commit()
    conn.close()


def save_booking(user_id, professional, role="Professional"):
    conn = get_connection()
    c = conn.cursor()

    c.execute(
        """
        INSERT INTO bookings
        (user_id, professional, role, status, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            user_id,
            professional,
            role,
            "Requested",
            datetime.now().strftime("%Y-%m-%d %H:%M")
        )
    )

    conn.commit()
    conn.close()


def get_interactions(user_id):
    conn = get_connection()

    df = pd.read_sql_query(
        """
        SELECT 
            question,
            risk,
            recommendation,
            journey,
            created_at
        FROM interactions
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        conn,
        params=(user_id,)
    )

    conn.close()
    return df


def get_bookings(user_id):
    conn = get_connection()

    df = pd.read_sql_query(
        """
        SELECT 
            professional,
            role,
            status,
            created_at
        FROM bookings
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        conn,
        params=(user_id,)
    )

    conn.close()
    return df


def get_user_count():
    conn = get_connection()
    c = conn.cursor()

    c.execute("SELECT COUNT(*) FROM users")
    count = c.fetchone()[0]

    conn.close()
    return count
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "database.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

#таблица
def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS progress (
            user_id INTEGER PRIMARY KEY,
            correct INTEGER DEFAULT 0,
            wrong INTEGER DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()

#Правильный ответ
def add_correct(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO progress (user_id, correct, wrong)
        VALUES (?, 1, 0)
        ON CONFLICT(user_id)
        DO UPDATE SET correct = correct + 1
    """, (user_id,))
    conn.commit()
    conn.close()

#Неправильный ответ
def add_wrong(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO progress (user_id, correct, wrong)
        VALUES (?, 0, 1)
        ON CONFLICT(user_id)
        DO UPDATE SET wrong = wrong + 1
    """, (user_id,))
    conn.commit()
    conn.close()

#Получить статистику
def get_progress(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT correct, wrong
        FROM progress
        WHERE user_id = ?
    """, (user_id,))

    result = cursor.fetchone()
    conn.close()
    return result

init_db()
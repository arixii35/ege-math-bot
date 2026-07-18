import sqlite3
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS progress (
    user_id INTEGER PRIMARY KEY,
    correct INTEGER DEFAULT 0,
    wrong INTEGER DEFAULT 0
)
""")

conn.commit()

def add_correct(user_id):
    cursor.execute("SELECT * FROM progress WHERE user_id=?", (user_id,))
    user = cursor.fetchone()

    if user is None:
        cursor.execute(
            "INSERT INTO progress (user_id, correct, wrong) VALUES (?, 1, 0)",
            (user_id,)
        )
    else:
        cursor.execute(
            "UPDATE progress SET correct = correct + 1 WHERE user_id=?",
            (user_id,)
        )

    conn.commit()

def add_wrong(user_id):
    cursor.execute("SELECT * FROM progress WHERE user_id=?", (user_id,))
    user = cursor.fetchone()

    if user is None:
        cursor.execute(
            "INSERT INTO progress (user_id, correct, wrong) VALUES (?, 0, 1)",
            (user_id,)
        )
    else:
        cursor.execute(
            "UPDATE progress SET wrong = wrong + 1 WHERE user_id=?",
            (user_id,)
        )

    conn.commit()
def get_progress(user_id):
    cursor.execute(
        "SELECT correct, wrong FROM progress WHERE user_id=?",
        (user_id,)
    )
    return cursor.fetchone()
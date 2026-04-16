import sqlite3

# DB yaratish va jadval tayyorlash
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute(
    """
CREATE TABLE IF NOT EXISTS user_messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT,
    last_name TEXT,
    age TEXT,
    phone_number TEXT,
    send_message TEXT
)
"""
)
conn.commit()


# DB ga yozish
def save_user(data: dict):
    cursor.execute(
        """
    INSERT INTO user_messages (first_name, last_name, age, phone_number, send_message)
    VALUES (?, ?, ?, ?, ?)
    """,
        (
            data["first_name"],
            data["last_name"],
            data["age"],
            data["phone_number"],
            data["send_message"],
        ),
    )
    conn.commit()


# DB dan o'qish
def get_all_users():
    cursor.execute("SELECT * FROM user_messages")
    return cursor.fetchall()

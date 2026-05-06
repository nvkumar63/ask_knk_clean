import sqlite3
import hashlib

DB_NAME = "database.db"

# 🔹 Hash password (basic security)
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


# 🔹 Check password
def check_password(input_password: str) -> bool:
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT password FROM auth WHERE id=1")
    result = cursor.fetchone()

    conn.close()

    if not result:
        return False

    stored_password = result[0]

    return hash_password(input_password) == stored_password


# 🔹 Set / Update password (use this once to store hashed password)
def set_password(new_password: str):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    hashed = hash_password(new_password)

    cursor.execute("UPDATE auth SET password=? WHERE id=1", (hashed,))
    conn.commit()

    conn.close()
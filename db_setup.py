import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Public knowledge
cursor.execute("""
CREATE TABLE IF NOT EXISTS knowledge (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT
)
""")

# Private knowledge
cursor.execute("""
CREATE TABLE IF NOT EXISTS private_knowledge (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT
)
""")

conn.commit()
conn.close()

print("Database updated ✅")
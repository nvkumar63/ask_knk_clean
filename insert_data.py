import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

private_text = """
Naveen's salary is confidential.
His phone number is 1234567890.
His personal email is private@example.com.
"""

cursor.execute(
    "INSERT INTO private_knowledge (content) VALUES (?)",
    (private_text,)
)

conn.commit()
conn.close()

print("Private data inserted ✅")
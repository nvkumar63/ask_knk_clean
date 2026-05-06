import sqlite3

def get_answer(question: str):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT content FROM knowledge")
    rows = cursor.fetchall()

    conn.close()

    question = question.lower()

    for (content,) in rows:
        if any(word in content.lower() for word in question.split()):
            return content

    return "No information available. Please contact Naveen."
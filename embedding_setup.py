import sqlite3
import numpy as np
from sentence_transformers import SentenceTransformer
import pickle

# Load AI model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect DB
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Fetch all knowledge
cursor.execute("SELECT id, content FROM knowledge")
rows = cursor.fetchall()

ids = []
texts = []
embeddings = []

for row_id, text in rows:
    ids.append(row_id)
    texts.append(text)
    embeddings.append(model.encode(text))

# Convert to numpy
embeddings = np.array(embeddings)

# Save embeddings locally
with open("embeddings.pkl", "wb") as f:
    pickle.dump((ids, texts, embeddings), f)

conn.close()

print("Embeddings created ✅")
print("QUESTION:", question)
print("BEST SCORE:", best_score)
print("ANSWER:", texts[best_index])
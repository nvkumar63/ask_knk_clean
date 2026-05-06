import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

# Load AI model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load saved embeddings
with open("embeddings.pkl", "rb") as f:
    ids, texts, embeddings = pickle.load(f)


def get_answer(question: str):
    # Convert question into vector
    question_vec = model.encode(question)

    # Compute similarity
    scores = np.dot(embeddings, question_vec) / (
        np.linalg.norm(embeddings, axis=1) * np.linalg.norm(question_vec)
    )

    # Get best match index
    best_index = np.argmax(scores)
    best_score = scores[best_index]

    # Confidence check
    if best_score < 0.4:
        return "No information available. Please contact Naveen."

    return texts[best_index]
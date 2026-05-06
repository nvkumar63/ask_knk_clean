import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("embeddings.pkl", "rb") as f:
    ids, texts, embeddings = pickle.load(f)

def get_answer(question: str, passcode: str = None):
    question_lower = question.lower()

    # 🔐 Check restricted
    if any(word in question_lower for word in RESTRICTED_KEYWORDS):
        if passcode != PASSWORD:
            return "This is restricted information. Please provide passcode."

    # AI logic continues
    question_vec = model.encode(question)

    best_answer = ""
    best_score = -1

    for text in texts:
        sentences = text.split(".")

        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue

            sentence_vec = model.encode(sentence)

            score = np.dot(sentence_vec, question_vec) / (
                np.linalg.norm(sentence_vec) * np.linalg.norm(question_vec)
            )

            if score > best_score:
                best_score = score
                best_answer = sentence

    if best_score < 0.2:
        return "No information available. Please contact Naveen."

    return best_answer

RESTRICTED_KEYWORDS = ["salary", "phone", "email", "password"]
PASSWORD = "1234"
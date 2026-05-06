from fastapi import FastAPI
from semantic_chatbot import get_answer

app = FastAPI()

@app.get("/")
def home():
    return {"message": "OK"}

@app.get("/ask")
def ask(question: str, passcode: str = None):
    return {"response": get_answer(question, passcode)}
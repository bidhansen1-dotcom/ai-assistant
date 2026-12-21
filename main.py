
import os
from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Question Answering Application")

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

class Question(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "AI Application is running"}

@app.post("/ask")
def ask_question(data: Question):

    response = client.chat.completions.create(
        model="gpt-6.3-astra",
        messages=[
            {
                "role": "user",
                "content": data.question
            }
        ]
    )

    return {
        "question": data.question,
        "answer": response.choices[0].message.content
    }

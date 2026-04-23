from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class Pergunta(BaseModel):
    texto: str

@app.get("/")
def home():
    return {"status": "online"}

@app.post("/perguntar")
def perguntar(pergunta: Pergunta):
    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": pergunta.texto}]
    )
    return {"resposta": resposta.choices[0].message.content}

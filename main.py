from fastapi import FastAPI
from pydantic import BaseModel
from agents import Runner
from agent.info import info_agent

app = FastAPI(title="Info - Business Intelligence Agent")


class Question(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "Info is running"}


@app.post("/ask")
async def ask(body: Question):
    result = await Runner.run(info_agent, body.question)
    return {"answer": result.final_output}
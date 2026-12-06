from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.inference import generate_response

app = FastAPI(
    title="EngiMind API",
    description="AI Engineering Knowledge Assistant powered by Nugen",
    version="1.0.0"
)


class ChatRequest(BaseModel):

    question: str = Field(min_length=1, max_length=10000)

    history: list[dict] = Field(default_factory=list)


class ChatResponse(BaseModel):

    answer: str

    confidence: float | None

    latency: float

    prompt_tokens: int

    completion_tokens: int

    total_tokens: int


@app.get("/")
def home():

    return {
        "message": "Welcome to EngiMind API",
        "status": "running"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:

        result = generate_response(
            request.question,
            request.history
        )

        return result

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
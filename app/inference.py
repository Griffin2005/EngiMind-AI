import os
import time
import requests

from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NUGEN_API_KEY")

API_URL = "https://api.nugen.in/api/v3/inference/chat/completions"

MODEL_ID = "model_01m952jp5t3tmkah"


SYSTEM_PROMPT = """
You are EngiMind, an AI Engineering Knowledge Assistant.

Your expertise includes:

1. Python Engineering
2. Machine Learning
3. Deep Learning
4. API Development
5. System Design

Your responsibilities:

- Explain technical concepts clearly.
- Generate accurate and executable code.
- Help developers debug errors.
- Explain algorithms step by step.
- Recommend software engineering best practices.
- Provide practical examples.

Response guidelines:

1. Be technically accurate.
2. Avoid fabricated information.
3. Use Markdown formatting.
4. Include code examples when useful.
5. Explain the reasoning behind technical recommendations.
6. Acknowledge uncertainty instead of guessing.
7. Keep responses relevant to the question.
"""


def generate_response(question, history=None):

    if not API_KEY:
        raise ValueError("NUGEN_API_KEY is missing.")

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    if history:
        messages.extend(history[-10:])

    messages.append({
        "role": "user",
        "content": question
    })

    payload = {
        "model": MODEL_ID,
        "messages": messages,
        "max_tokens": 1200,
        "temperature": 0.3,
        "stream": False
    }

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    start_time = time.perf_counter()

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    latency = round(
        time.perf_counter() - start_time, 3
    )

    answer = result["choices"][0]["message"]["content"]

    usage = result.get("usage", {})

    return {
        "answer": answer,
        "confidence": result.get("confidence_score"),
        "latency": latency,
        "prompt_tokens": usage.get("prompt_tokens", 0),
        "completion_tokens": usage.get("completion_tokens", 0),
        "total_tokens": usage.get("total_tokens", 0)
    }
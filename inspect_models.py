import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NUGEN_API_KEY")

BASE_URL = "https://api.nugen.in/api/v3"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

response = requests.get(
    f"{BASE_URL}/models/base",
    headers=headers
)

response.raise_for_status()

data = response.json()

models = data if isinstance(data, list) else data.get("models", [])

print("\n========== AVAILABLE NUGEN MODELS ==========\n")

for model in models:

    print("Model ID:", model.get("model_id"))
    print("Name:", model.get("model_name"))
    print("Parameters:", model.get("parameters"))
    print("Type:", model.get("type"))
    print("Alignment Ready:", model.get("alignment_ready"))
    print("Inference Ready:", model.get("inference_ready"))
    print("Available on Request:", model.get("available_on_request"))

    print("-" * 50)
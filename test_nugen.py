import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NUGEN_API_KEY")

BASE_URL = "https://api.nugen.in/api/v3"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

response = requests.get(
    f"{BASE_URL}/models/base",
    headers=headers
)

print("Status Code:", response.status_code)
print(response.json())
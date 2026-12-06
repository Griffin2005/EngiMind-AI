import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("NUGEN_API_KEY")

BASE_URL = "https://api.nugen.in/api/v3"

UPLOAD_URL = f"{BASE_URL}/knowledge/upload"

HEADERS = {
    "Authorization": f"Bearer {API_KEY}"
}

DATA_DIR = "data"

documents = [
    {
        "file": "python_engineering.txt",
        "category": "Python Engineering"
    },
    {
        "file": "machine_learning.txt",
        "category": "Machine Learning"
    },
    {
        "file": "deep_learning.txt",
        "category": "Deep Learning"
    },
    {
        "file": "api_engineering.txt",
        "category": "API Development"
    },
    {
        "file": "system_design.txt",
        "category": "System Design"
    }
]

def upload_document(document):

    file_path = os.path.join(DATA_DIR, document["file"])

    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        return

    with open(file_path, "r", encoding="utf-8") as f:

        content = f.read()

        if len(content.split()) < 500:
            print(f"Document must contain at least 500 words: {file_path}")
            return

    with open(file_path, "rb") as f:

        files = {
            "files": (document["file"], f, "text/plain")
        }

        data = {
            "categories": document["category"],
            "names": document["file"]
        }

        response = requests.post(
            UPLOAD_URL,
            headers=HEADERS,
            files=files,
            data=data,
            timeout=120
        )

    print("\nDocument:", document["file"])
    print("Status:", response.status_code)
    print("Response:", response.text)

    response.raise_for_status()

    return response.json()


if __name__ == "__main__":

    for document in documents:
        upload_document(document)
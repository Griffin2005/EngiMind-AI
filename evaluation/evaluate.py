import json
import csv
import time
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.inference import generate_response

BASE_DIR = Path(__file__).resolve().parent

QUESTIONS_FILE = BASE_DIR / "questions.json"

RESULTS_DIR = BASE_DIR / "results"

RESULTS_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = RESULTS_DIR / "evaluation_results.csv"


def run_evaluation():

    with open(QUESTIONS_FILE, "r", encoding="utf-8") as f:
        questions = json.load(f)

    results = []

    for item in questions:

        print("\n" + "=" * 60)

        print(f"Question {item['id']}: {item['domain']}")

        start_time = time.perf_counter()

        result = generate_response(item["question"])

        latency = round(time.perf_counter() - start_time, 3)

        if result is None:
            print("Inference failed.")

            results.append({
                "id": item["id"],
                "domain": item["domain"],
                "question": item["question"],
                "answer": "",
                "confidence": "",
                "prompt_tokens": "",
                "completion_tokens": "",
                "latency_seconds": latency,
                "status": "FAILED"
            })

            continue

        usage = result.get("usage", {})

        print("\nResponse:")
        print(result["answer"])

        print("\nConfidence:", result["confidence"])
        print("Latency:", latency, "seconds")

        results.append({
            "id": item["id"],
            "domain": item["domain"],
            "question": item["question"],
            "answer": result["answer"],
            "confidence": result["confidence"],
            "prompt_tokens": usage.get("prompt_tokens", 0),
            "completion_tokens": usage.get("completion_tokens", 0),
            "latency_seconds": latency,
            "status": "SUCCESS"
        })

    fieldnames = [
        "id",
        "domain",
        "question",
        "answer",
        "confidence",
        "prompt_tokens",
        "completion_tokens",
        "latency_seconds",
        "status"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(f, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(results)

    successful = [r for r in results if r["status"] == "SUCCESS"]

    print("\n" + "=" * 60)

    print("ENGIMIND EVALUATION SUMMARY")

    print("=" * 60)

    print("Total Questions:", len(results))
    print("Successful:", len(successful))
    print("Failed:", len(results) - len(successful))

    if successful:

        confidences = [
            float(r["confidence"])
            for r in successful
            if r["confidence"] != ""
        ]

        if confidences:
            print(
                "Average Confidence:",
                round(sum(confidences) / len(confidences), 2)
            )

        print(
            "Average Latency:",
            round(
                sum(r["latency_seconds"] for r in successful)
                / len(successful),
                3
            ),
            "seconds"
        )

    print("\nResults saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    run_evaluation()

import os
import csv
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"

QUESTIONS = [
    "What is Artificial Intelligence?",
    "Explain Machine Learning in simple words.",
    "What is Generative AI?",
    "What is an LLM?",
    "Explain Python in simple words."
]

os.makedirs("results", exist_ok=True)

results = []

print("\nBASELINE EVALUATION STARTED\n")

for index, question in enumerate(QUESTIONS, start=1):
    print(f"Request {index}/{len(QUESTIONS)}")

    response = client.models.generate_content(
        model=MODEL,
        contents=question
    )

    usage = response.usage_metadata

    input_tokens = usage.prompt_token_count or 0
    output_tokens = usage.candidates_token_count or 0
    total_tokens = usage.total_token_count or 0

    answer = response.text or ""

    results.append({
        "request_id": index,
        "question": question,
        "answer": answer,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens
    })

    print(f"Input tokens: {input_tokens}")
    print(f"Output tokens: {output_tokens}")
    print(f"Total tokens: {total_tokens}\n")

with open("results/baseline_results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

total_input = sum(item["input_tokens"] for item in results)
total_output = sum(item["output_tokens"] for item in results)
total_tokens = sum(item["total_tokens"] for item in results)

print("BASELINE EVALUATION COMPLETED!")
print("Total requests:", len(results))
print("Total input tokens:", total_input)
print("Total output tokens:", total_output)
print("Total tokens:", total_tokens)
print("\nResults saved to results/baseline_results.csv")

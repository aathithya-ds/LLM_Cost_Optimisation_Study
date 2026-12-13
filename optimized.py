
import os
import csv
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env")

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

cache = {}
results = []

total_input = 0
total_output = 0
api_calls = 0
cache_hits = 0

print("\nOPTIMIZED EVALUATION STARTED\n")

for index, question in enumerate(QUESTIONS, start=1):

    print(f"Request {index}/{len(QUESTIONS)}")

    if question in cache:
        answer = cache[question]
        input_tokens = 0
        output_tokens = 0
        cache_hit = True
        cache_hits += 1

        print("CACHE HIT - API call avoided")

    else:
        optimized_prompt = (
    "Answer the question accurately and completely. "
    "Use simple English. Include the key concepts, "
    "important definitions, and one relevant example. "
    "Use concise bullet points. Avoid repetition "
    "and unnecessary explanations.\n\n"
    f"Question: {question}"
)

        response = client.models.generate_content(
            model=MODEL,
            contents=optimized_prompt,
            config=types.GenerateContentConfig(
                max_output_tokens=300,
                temperature=0.2
            )
        )

        answer = response.text or ""
        usage = response.usage_metadata

        input_tokens = usage.prompt_token_count or 0
        output_tokens = usage.candidates_token_count or 0

        cache[question] = answer
        cache_hit = False
        api_calls += 1

    total_input += input_tokens
    total_output += output_tokens

    results.append({
        "request_id": index,
        "question": question,
        "answer": answer,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,
        "cache_hit": cache_hit
    })

    print("Input tokens:", input_tokens)
    print("Output tokens:", output_tokens)
    print("Cache hit:", cache_hit)
    print()

with open(
    "results/optimized_results.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=results[0].keys()
    )
    writer.writeheader()
    writer.writerows(results)

print("OPTIMIZED EVALUATION COMPLETED!")
print("Total requests served:", len(results))
print("Actual API calls:", api_calls)
print("Cache hits:", cache_hits)
print("Total input tokens:", total_input)
print("Total output tokens:", total_output)
print("Total tokens:", total_input + total_output)
print("\nSaved: results/optimized_results.csv")

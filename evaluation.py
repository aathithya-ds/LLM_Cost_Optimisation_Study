
import csv
import os
import re
import matplotlib.pyplot as plt

BASELINE_FILE = "results/baseline_results.csv"
OPTIMIZED_FILE = "results/optimized_results.csv"
OUTPUT_FILE = "results/comparison.csv"

EXPECTED_KEYWORDS = {
    "What is Artificial Intelligence?": [
        "machine", "intelligence", "learning", "problem"
    ],
    "Explain Machine Learning in simple words.": [
        "data", "learn", "pattern", "prediction"
    ],
    "What is Generative AI?": [
        "generate", "content", "text", "image"
    ],
    "What is an LLM?": [
        "large", "language", "model", "text"
    ],
    "Explain Python in simple words.": [
        "programming", "language", "code", "computer"
    ]
}


def load_results(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def keyword_coverage(answer, keywords):
    answer = answer.lower()

    matched = [
        keyword for keyword in keywords
        if re.search(r"\b" + re.escape(keyword) + r"\b", answer)
    ]

    if not keywords:
        return 0, []

    score = (len(matched) / len(keywords)) * 100

    return round(score, 2), matched


def main():

    baseline = load_results(BASELINE_FILE)
    optimized = load_results(OPTIMIZED_FILE)

    if len(baseline) != len(optimized):
        raise ValueError(
            "Baseline and optimized result counts do not match!"
        )

    comparison = []

    print("\n===== QUALITY EVALUATION =====\n")

    for base, opt in zip(baseline, optimized):

        question = base["question"]
        keywords = EXPECTED_KEYWORDS.get(question, [])

        baseline_answer = base["answer"]
        optimized_answer = opt["answer"]

        base_score, base_matched = keyword_coverage(
            baseline_answer, keywords
        )

        opt_score, opt_matched = keyword_coverage(
            optimized_answer, keywords
        )

        base_words = len(baseline_answer.split())
        opt_words = len(optimized_answer.split())

        row = {
            "question": question,
            "baseline_words": base_words,
            "optimized_words": opt_words,
            "baseline_keyword_coverage": base_score,
            "optimized_keyword_coverage": opt_score,
            "baseline_matched_keywords": ", ".join(base_matched),
            "optimized_matched_keywords": ", ".join(opt_matched),
            "baseline_input_tokens": base["input_tokens"],
            "baseline_output_tokens": base["output_tokens"],
            "optimized_input_tokens": opt["input_tokens"],
            "optimized_output_tokens": opt["output_tokens"],
            "manual_correctness_score_optimized": "",
            "manual_relevance_score_optimized": "",
            "manual_completeness_score_optimized": ""
        }

        comparison.append(row)

        print("Question:", question)
        print("Baseline keyword coverage:", base_score, "%")
        print("Optimized keyword coverage:", opt_score, "%")
        print("Baseline words:", base_words)
        print("Optimized words:", opt_words)
        print("-" * 50)

    os.makedirs("results", exist_ok=True)
    os.makedirs("charts", exist_ok=True)

    # Save comparison CSV
    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=comparison[0].keys()
        )

        writer.writeheader()
        writer.writerows(comparison)

    # Calculate average quality
    avg_baseline = sum(
        row["baseline_keyword_coverage"] for row in comparison
    ) / len(comparison)

    avg_optimized = sum(
        row["optimized_keyword_coverage"] for row in comparison
    ) / len(comparison)

    print("\n===== FINAL QUALITY SUMMARY =====")
    print(f"Baseline average keyword coverage: {avg_baseline:.2f}%")
    print(f"Optimized average keyword coverage: {avg_optimized:.2f}%")

    print("\nComparison saved to:", OUTPUT_FILE)

    # Generate quality comparison chart
    labels = ["Baseline", "Optimized"]
    scores = [avg_baseline, avg_optimized]

    plt.figure(figsize=(8, 5))

    bars = plt.bar(labels, scores)

    plt.title("LLM Answer Quality Comparison")
    plt.xlabel("Evaluation Type")
    plt.ylabel("Average Keyword Coverage (%)")
    plt.ylim(0, 110)

    for bar, score in zip(bars, scores):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 2,
            f"{score:.2f}%",
            ha="center",
            va="bottom"
        )

    plt.tight_layout()

    chart_path = "charts/quality_comparison.png"

    plt.savefig(chart_path, dpi=300)
    plt.close()

    print("\n===== QUALITY CHART GENERATED =====")
    print("Saved successfully:", chart_path)


if __name__ == "__main__":
    main()

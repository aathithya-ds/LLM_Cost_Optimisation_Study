
import csv
import os
import matplotlib.pyplot as plt

# Gemini API pricing assumptions (USD per 1 million tokens)
INPUT_PRICE = 0.30
OUTPUT_PRICE = 2.50

# Create charts folder
os.makedirs("charts", exist_ok=True)


def calculate_cost(file_path, report_name):

    # Read CSV results
    with open(file_path, "r", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    if not rows:
        raise ValueError(f"No data found in {file_path}")

    # Calculate token usage
    total_input = sum(int(row["input_tokens"]) for row in rows)
    total_output = sum(int(row["output_tokens"]) for row in rows)
    request_count = len(rows)

    # Calculate API cost
    input_cost = (total_input / 1_000_000) * INPUT_PRICE
    output_cost = (total_output / 1_000_000) * OUTPUT_PRICE

    total_cost = input_cost + output_cost

    # Estimate cost for 1,000 requests
    cost_per_1000 = (total_cost / request_count) * 1000

    # Display report
    print(f"\n===== {report_name} COST REPORT =====")
    print("Requests:", request_count)
    print("Input tokens:", total_input)
    print("Output tokens:", total_output)
    print("Total tokens:", total_input + total_output)

    print(f"Input cost: ${input_cost:.8f}")
    print(f"Output cost: ${output_cost:.8f}")
    print(f"Sample cost: ${total_cost:.8f}")
    print(f"Estimated cost per 1,000 requests: ${cost_per_1000:.6f}")

    return cost_per_1000


# Calculate baseline cost
baseline_cost = calculate_cost(
    "results/baseline_results.csv",
    "BASELINE"
)

# Calculate optimized cost
optimized_cost = calculate_cost(
    "results/optimized_results.csv",
    "OPTIMIZED"
)

# Calculate savings
savings = baseline_cost - optimized_cost

savings_percentage = (
    (savings / baseline_cost) * 100
    if baseline_cost > 0 else 0
)

# Display final comparison
print("\n===== FINAL COST COMPARISON =====")
print(f"Baseline cost per 1,000: ${baseline_cost:.6f}")
print(f"Optimized cost per 1,000: ${optimized_cost:.6f}")
print(f"Estimated savings: ${savings:.6f}")
print(f"Cost reduction: {savings_percentage:.2f}%")


# Create cost comparison chart
labels = ["Baseline", "Optimized"]
costs = [baseline_cost, optimized_cost]

plt.figure(figsize=(8, 5))
bars = plt.bar(labels, costs)

plt.title("LLM Cost Optimization Comparison")
plt.xlabel("Evaluation Type")
plt.ylabel("Estimated Cost per 1,000 Requests")

for bar, value in zip(bars, costs):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"${value:.4f}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

# Save chart
chart_path = "charts/cost_comparison.png"
plt.savefig(chart_path, dpi=300)
plt.close()

print("\n===== CHART GENERATED =====")
print("Saved successfully:", chart_path)

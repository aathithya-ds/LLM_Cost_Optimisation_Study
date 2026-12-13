# LLM Cost Optimisation & Performance Evaluation Study

## 1. Project Overview

This project focuses on reducing the operational cost of Large Language Model (LLM) API requests while maintaining answer quality.

The system compares a baseline LLM implementation with an optimised implementation using prompt optimisation, output token limitation, and response caching.

## 2. Technologies Used

- Python 3.11.9
- Google Gemini API
- Google GenAI SDK
- Python CSV module
- Matplotlib
- Python-dotenv

## 3. Optimisation Techniques

### 3.1 Prompt Optimisation
The original prompts were replaced with concise instructions requesting simple English, key concepts, relevant examples, and bullet points.

### 3.2 Output Token Limitation
The optimised implementation uses a maximum output token limit of 300 to reduce unnecessarily lengthy responses.

### 3.3 Response Caching
An in-memory cache stores previously generated answers. Repeated questions can reuse cached answers without making another API request.

### 3.4 Model Selection
The same Gemini model was used in both baseline and optimised experiments to maintain a controlled comparison. A separate cheaper-model comparison was not conducted.

## 4. Experimental Setup

- Test questions: 5
- Baseline API requests: 5
- Optimised API requests: 5
- Model: gemini-3.5-flash-lite
- Evaluation method: Token usage, estimated API cost, and keyword coverage.

A separate cache demonstration used 6 requests, including one repeated question. It resulted in 5 API calls and 1 cache hit.

## 5. Baseline Results

| Metric | Result |
|---|---:|
| Requests | 5 |
| Input tokens | 35 |
| Output tokens | 2728 |
| Total tokens | 2763 |
| Sample cost | $0.00683050 |
| Estimated cost per 1000 requests | $1.366100 |

## 6. Optimised Results

| Metric | Result |
|---|---:|
| Requests | 5 |
| Input tokens | 225 |
| Output tokens | 928 |
| Total tokens | 1153 |
| Sample cost | $0.00238750 |
| Estimated cost per 1000 requests | $0.477500 |

## 7. Cost Comparison

| Metric | Baseline | Optimised |
|---|---:|---:|
| Input tokens | 35 | 225 |
| Output tokens | 2728 | 928 |
| Total tokens | 2763 | 1153 |
| Estimated cost per 1000 requests | $1.366100 | $0.477500 |

Estimated cost reduction: 65.05%

Estimated savings per 1000 requests: $0.888600

The optimised implementation reduced output token usage significantly. Input token usage increased because the optimised prompts contained additional instructions.

## 8. Quality Evaluation

Keyword coverage was used as an initial automated quality indicator.

| Metric | Baseline | Optimised |
|---|---:|---:|
| Average keyword coverage | 95% | 95% |

The results indicate that the average keyword coverage remained unchanged in this five-question sample.

Note: Keyword coverage is not a complete measure of answer quality. Manual correctness, relevance, and completeness evaluation is still required.

## 9. Cache Evaluation

A separate experiment was conducted using six requests, including one repeated question.

- Total requests served: 6
- Actual API calls: 5
- Cache hits: 1

The repeated question was answered using the stored response, avoiding an additional API call.

## 10. Visual Analysis

The following charts were generated:

- charts/cost_comparison.png
- charts/quality_comparison.png

These charts visually compare the baseline and optimised implementation.

## 11. Limitations

- The experiment used only five unique test questions.
- Cost per 1000 requests is an extrapolation from the measured five-request sample, not a direct measurement of 1000 requests.
- Pricing values configured in the cost calculator are assumptions and should be verified against the applicable official API pricing and billing tier.
- Keyword coverage does not guarantee factual correctness.
- The cache is in-memory and resets when the application restarts.
- A separate model-selection experiment was not performed.

## 12. Conclusion

The experiment demonstrates that prompt optimisation, output token limitation, and response caching can help reduce LLM API usage and estimated costs.

In this five-question experiment, the optimised implementation achieved an estimated 65.05% reduction in cost per 1000 requests compared with the baseline.

The average keyword coverage remained at 95% in both implementations. However, further manual quality evaluation and larger-scale testing are necessary before concluding that answer quality is fully preserved.

Overall, the study demonstrates a practical approach to improving LLM cost efficiency while monitoring response quality.

---
Project: LLM Cost Optimisation & Performance Evaluation Study

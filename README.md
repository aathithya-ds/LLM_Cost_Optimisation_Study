# # 🤖 LLM Cost Optimisation & Performance Evaluation System

<p align="center">

  **Optimise LLM API Costs | Reduce Token Usage | Evaluate AI Performance**

  <img src="https://img.shields.io/badge/Python-3.11-blue?logo=python" />
  <img src="https://img.shields.io/badge/AI-Generative%20AI-purple" />
  <img src="https://img.shields.io/badge/API-Gemini-orange?logo=google" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />

</p>

## 📌 Project Overview

The **LLM Cost Optimisation & Performance Evaluation System** is a Python-based project designed to reduce Large Language Model (LLM) API costs while maintaining useful response quality.

This project uses the Gemini API to measure token consumption, compare baseline and optimised responses, calculate estimated API costs, and evaluate response quality.

An interactive Streamlit dashboard provides visual insights into token usage, cost reduction, quality evaluation, and response caching.

## 🎯 Objectives

- 📉 Reduce LLM API usage costs.
- 🔢 Monitor input and output token consumption.
- ⚡ Implement response caching to avoid repeated API calls.
- ✍️ Optimise prompts for concise AI responses.
- 🎛️ Control output token limits.
- 📊 Compare baseline and optimised performance.
- 🎯 Evaluate response quality using keyword coverage.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Gemini API | AI response generation |
| Google Gen AI SDK | Gemini API integration |
| Streamlit | Interactive dashboard |
| Matplotlib | Data visualisation |
| CSV | Results storage |
| Python-dotenv | Environment variable management |

## ⚙️ Key Features

### 1. 📊 Baseline Performance Measurement
- Sends test questions to the Gemini API.
- Records actual input tokens.
- Records actual output tokens.
- Calculates baseline API cost using configured pricing assumptions.

### 2. ✍️ Prompt Optimisation
- Uses concise and structured prompts.
- Removes unnecessary instructions.
- Encourages simple and relevant responses.
- Reduces unnecessary generated content.

### 3. 🎛️ Output Token Optimisation
- Applies a maximum output token limit.
- Controls response length.
- Reduces unnecessary token generation.

### 4. ⚡ Response Caching
- Stores previously generated answers in memory.
- Checks whether a question already exists.
- Reuses cached answers for repeated questions.
- Avoids unnecessary API calls on cache hits.

### 5. 💰 Cost Analysis
- Calculates input token cost.
- Calculates output token cost.
- Compares baseline and optimised costs.
- Estimates cost per 1,000 requests.
- Displays estimated savings and cost reduction.

### 6. 🎯 Quality Evaluation
- Compares baseline and optimised answers.
- Measures expected keyword coverage.
- Tracks response word counts.
- Generates a quality comparison chart.

### 7. 📈 Interactive Dashboard
- Project overview.
- Token usage comparison.
- Cost analysis.
- Quality evaluation.
- Cache performance.
- AI question-and-answer interface.

## 🏗️ Project Architecture

```text
LLM-Cost-Optimisation-Study/
│
├── app.py
├── baseline.py
├── optimized.py
├── evaluation.py
├── cost_calculator.py
├── test_gemini.py
│
├── data/
│   └── test_questions.csv
│
├── results/
│   ├── baseline_results.csv
│   ├── optimized_results.csv
│   └── comparison.csv
│
├── charts/
│   ├── cost_comparison.png
│   └── quality_comparison.png
│
├── report/
│   └── final_report.md
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 📉 Experimental Results

The project was tested using five questions for baseline and optimised evaluation.

| Metric | Baseline | Optimised |
|---|---:|---:|
| API Requests | 5 | 5 |
| Input Tokens | 35 | 225 |
| Output Tokens | 2,728 | 928 |
| Total Tokens | 2,763 | 1,153 |
| Estimated Cost / 1,000 Requests | $1.3661 | $0.4775 |
| Average Keyword Coverage | 95% | 95% |

### 💡 Key Findings

- 📉 Estimated API cost reduction: **65.05%**
- 🔻 Output token reduction: approximately **66%**
- 🔻 Total token reduction: approximately **58%**
- 🎯 Average keyword coverage remained at **95%** in both evaluations.
- ⚡ A separate repeated-question test demonstrated one cache hit, avoiding one additional API call.

> **Note:** Cost per 1,000 requests is extrapolated from a measured five-request sample, not from an actual 1,000-request billing test. The dollar values use configured pricing assumptions and must be checked against the applicable official Gemini API pricing and billing tier. Keyword coverage is an automated quality indicator, not a complete human quality assessment.

## 📊 Project Visualisations

### 💰 Cost Comparison

![Cost Comparison](charts/cost_comparison.png)

### 🎯 Quality Comparison

![Quality Comparison](charts/quality_comparison.png)

## 🚀 Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/llm-cost-optimisation-study.git
```

### Step 2: Navigate to Project

```bash
cd llm-cost-optimisation-study
```

### Step 3: Create Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure Gemini API Key

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

⚠️ Never upload your actual API key or `.env` file to GitHub.

### Step 7: Run Baseline Evaluation

```bash
python baseline.py
```

### Step 8: Run Optimised Evaluation

```bash
python optimized.py
```

### Step 9: Run Quality Evaluation

```bash
python evaluation.py
```

### Step 10: Run Cost Analysis

```bash
python cost_calculator.py
```

### Step 11: Launch Dashboard

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal.

## 📦 Requirements

- Python 3.11+
- Gemini API key
- Internet connection
- Required Python packages listed in `requirements.txt`

## 🔐 Security

- API keys are stored in environment variables.
- `.env` is excluded from version control.
- Never commit private credentials.
- Use `.env.example` as a configuration template.

## 🔮 Future Enhancements

- 🔄 Persistent caching using Redis or SQLite.
- 🤖 Automated model selection and cost comparison.
- 📊 Larger-scale evaluation with more test questions.
- 🧠 Human-based correctness, relevance, and completeness scoring.
- 📈 Real-time API usage monitoring.
- 🌐 Cloud deployment of the Streamlit dashboard.

## 👩‍💻 Developer

**AATHITHYA G.**

🎓 B.Tech – Artificial Intelligence and Data Science

💡 Aspiring AI Engineer

## 🏁 Conclusion

This project demonstrates practical techniques for optimising Large Language Model applications through prompt optimisation, output token control, response caching, token tracking, and quality evaluation.

It highlights the importance of balancing **AI response quality, performance, and API cost** when developing real-world Generative AI applications.

---

<p align="center">

  **⭐ If you find this project useful, consider giving it a star!**

  Made with ❤️ using Python, Gemini API and Streamlit.

</p>

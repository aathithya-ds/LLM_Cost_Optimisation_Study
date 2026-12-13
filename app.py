
import os
import csv
import html
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LLM Cost Optimisation",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

MODEL = "gemini-3.5-flash-lite"
INPUT_PRICE = 0.30
OUTPUT_PRICE = 2.50

# ==========================================
# DARK THEME - WHITE BOX FIX
# ==========================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #0b1120 !important;
    color: #ffffff !important;
}

/* Header */
[data-testid="stHeader"] {
    background-color: #0b1120 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #172033 !important;
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* Main text */
.stApp p,
.stApp label,
.stApp span,
.stMarkdown {
    color: #f1f5f9 !important;
}

/* Headings */
h1, h2, h3, h4 {
    color: #93c5fd !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #1e293b !important;
    padding: 18px !important;
    border-radius: 12px !important;
    border: 1px solid #475569 !important;
}

[data-testid="stMetricLabel"] {
    color: #cbd5e1 !important;
}

[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

/* Force Streamlit alert containers dark */
[data-testid="stAlert"],
[data-testid="stAlert"] > div,
[data-testid="stAlert"] [role="alert"] {
    background-color: #1e293b !important;
    color: #ffffff !important;
    border-color: #475569 !important;
}

[data-testid="stAlert"] * {
    color: #ffffff !important;
    background-color: transparent !important;
}

/* Buttons */
.stButton > button {
    background-color: #2563eb !important;
    color: #ffffff !important;
    border: 1px solid #3b82f6 !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
}

/* Text inputs */
.stTextArea textarea,
.stTextInput input {
    background-color: #1e293b !important;
    color: #ffffff !important;
    border: 1px solid #64748b !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background-color: #1e293b !important;
    border: 1px solid #475569 !important;
    border-radius: 10px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary * {
    color: #ffffff !important;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    background-color: #1e293b !important;
}

/* Captions */
[data-testid="stCaptionContainer"] * {
    color: #cbd5e1 !important;
}

/* Divider */
hr {
    border-color: #475569 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# CUSTOM DARK MESSAGE BOXES
# ==========================================

def show_message(message, kind="info"):

    styles = {
        "info": ("#1e3a5f", "#93c5fd"),
        "success": ("#123c32", "#86efac"),
        "warning": ("#493817", "#fde68a"),
        "error": ("#4c2028", "#fca5a5")
    }

    background, border = styles.get(
        kind, styles["info"]
    )

    safe_message = html.escape(str(message))

    st.markdown(
        f"""
        <div style="
            background-color:{background};
            color:#ffffff;
            border:1px solid {border};
            border-left:5px solid {border};
            border-radius:10px;
            padding:15px 18px;
            margin:10px 0;
            font-size:15px;
            line-height:1.6;
            ">
            <span style="color:#ffffff !important;">
                {safe_message}
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================
# SESSION STATE
# ==========================================

if "cache" not in st.session_state:
    st.session_state.cache = {}

if "api_calls" not in st.session_state:
    st.session_state.api_calls = 0

if "cache_hits" not in st.session_state:
    st.session_state.cache_hits = 0

if "history" not in st.session_state:
    st.session_state.history = []


# ==========================================
# CSV DATA
# ==========================================

def read_csv(path):

    if not os.path.exists(path):
        return []

    try:
        with open(
            path,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:
            return list(csv.DictReader(file))

    except Exception:
        return []


def token_totals(rows):

    input_tokens = sum(
        int(float(row.get("input_tokens", 0) or 0))
        for row in rows
    )

    output_tokens = sum(
        int(float(row.get("output_tokens", 0) or 0))
        for row in rows
    )

    return input_tokens, output_tokens


baseline = read_csv("results/baseline_results.csv")
optimized = read_csv("results/optimized_results.csv")
comparison = read_csv("results/comparison.csv")

base_input, base_output = token_totals(baseline)
opt_input, opt_output = token_totals(optimized)

base_cost = (
    base_input * INPUT_PRICE / 1_000_000
    + base_output * OUTPUT_PRICE / 1_000_000
)

opt_cost = (
    opt_input * INPUT_PRICE / 1_000_000
    + opt_output * OUTPUT_PRICE / 1_000_000
)

base_per_1000 = (
    base_cost / len(baseline) * 1000
    if baseline else 0
)

opt_per_1000 = (
    opt_cost / len(optimized) * 1000
    if optimized else 0
)

reduction = (
    (base_cost - opt_cost) / base_cost * 100
    if base_cost else 0
)


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🤖 LLM OPTIMISER")
st.sidebar.markdown("---")
st.sidebar.markdown("### NAVIGATION")

page = st.sidebar.radio(
    "Choose a page",
    [
        "Dashboard",
        "Ask AI",
        "Cost Analysis",
        "Quality Evaluation",
        "Cache Performance"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### PROJECT DETAILS")
st.sidebar.write("Model: Gemini Flash Lite")
st.sidebar.write("Language: Python")
st.sidebar.write("Framework: Streamlit")
st.sidebar.markdown("---")
st.sidebar.caption("LLM Cost Optimisation Study")


# ==========================================
# 1. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.title("🤖 LLM Cost Optimisation Dashboard")

    st.write(
        "Performance Evaluation | Token Analysis | Cost Reduction"
    )

    st.divider()

    st.header("📊 Project Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Baseline Requests", len(baseline))
    c2.metric("Optimised Requests", len(optimized))
    c3.metric("Cost Reduction", f"{reduction:.2f}%")
    c4.metric(
        "Optimised Cost / 1000",
        f"${opt_per_1000:.4f}"
    )

    st.divider()

    st.header("📈 Token Usage Comparison")

    st.bar_chart({
        "Baseline": [base_input, base_output],
        "Optimised": [opt_input, opt_output]
    })

    st.caption("Input tokens and output tokens comparison.")

    st.divider()

    st.header("💰 Cost Comparison")

    st.bar_chart({
        "Cost per 1000 requests": [
            base_per_1000,
            opt_per_1000
        ]
    })

    show_message(
        "Cost per 1000 requests is estimated from the measured sample.",
        "info"
    )

    st.divider()

    st.header("📷 Evaluation Charts")

    col1, col2 = st.columns(2)

    with col1:

        if os.path.exists("charts/cost_comparison.png"):

            st.image(
                "charts/cost_comparison.png",
                caption="Cost Comparison",
                use_container_width=True
            )

        else:
            show_message("Cost chart not found.", "warning")

    with col2:

        if os.path.exists("charts/quality_comparison.png"):

            st.image(
                "charts/quality_comparison.png",
                caption="Quality Comparison",
                use_container_width=True
            )

        else:
            show_message("Quality chart not found.", "warning")


# ==========================================
# 2. ASK AI
# ==========================================

elif page == "Ask AI":

    st.title("💬 Ask Gemini AI")

    st.write("Enter a question and receive an AI answer.")

    question = st.text_area(
        "Enter Your Question",
        placeholder="Example: Explain Artificial Intelligence."
    )

    if st.button("🚀 Generate Answer", type="primary"):

        if not question.strip():

            show_message("Please enter a question.", "warning")

        elif not os.getenv("GEMINI_API_KEY"):

            show_message(
                "GEMINI_API_KEY not found. Check your .env file.",
                "error"
            )

        else:

            key = question.strip().lower()
            answer = None

            if key in st.session_state.cache:

                answer = st.session_state.cache[key]
                st.session_state.cache_hits += 1

                show_message(
                    "Cache Hit! Answer retrieved without a new API call.",
                    "success"
                )

            else:

                try:

                    client = genai.Client(
                        api_key=os.getenv("GEMINI_API_KEY")
                    )

                    prompt = (
                        "Answer accurately using simple English. "
                        "Include key concepts and one relevant example. "
                        "Use concise bullet points. Avoid repetition.\n\n"
                        f"Question: {question}"
                    )

                    response = client.models.generate_content(
                        model=MODEL,
                        contents=prompt,
                        config={
                            "max_output_tokens": 300,
                            "temperature": 0.2
                        }
                    )

                    answer = response.text or "No response received."

                    st.session_state.cache[key] = answer
                    st.session_state.api_calls += 1

                    show_message(
                        "Gemini API request completed successfully!",
                        "success"
                    )

                except Exception as error:

                    show_message(f"API Error: {error}", "error")

            if answer:

                st.subheader("🤖 AI Response")
                st.write(answer)

                st.session_state.history.append({
                    "question": question,
                    "answer": answer
                })

    if st.session_state.history:

        st.divider()
        st.subheader("📝 Recent Questions")

        for item in reversed(st.session_state.history[-5:]):

            with st.expander(item["question"]):
                st.write(item["answer"])


# ==========================================
# 3. COST ANALYSIS
# ==========================================

elif page == "Cost Analysis":

    st.title("💰 Cost Analysis")

    c1, c2 = st.columns(2)

    c1.metric(
        "Baseline Cost / 1000",
        f"${base_per_1000:.6f}"
    )

    c2.metric(
        "Optimised Cost / 1000",
        f"${opt_per_1000:.6f}"
    )

    st.divider()

    st.metric(
        "Estimated Cost Reduction",
        f"{reduction:.2f}%"
    )

    st.subheader("Detailed Cost Calculation")

    st.write(f"Baseline sample cost: ${base_cost:.8f}")
    st.write(f"Optimised sample cost: ${opt_cost:.8f}")

    st.write(
        f"Estimated savings per 1000 requests: "
        f"${base_per_1000 - opt_per_1000:.6f}"
    )

    st.divider()

    st.subheader("Pricing Assumptions")

    st.write(f"Input price: ${INPUT_PRICE} per million tokens")
    st.write(f"Output price: ${OUTPUT_PRICE} per million tokens")

    show_message(
        "These configured rates are assumptions. Verify official model pricing and billing tier before treating these estimates as actual API charges.",
        "warning"
    )


# ==========================================
# 4. QUALITY EVALUATION
# ==========================================

elif page == "Quality Evaluation":

    st.title("🎯 Quality Evaluation")

    if comparison:

        st.dataframe(
            comparison,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Keyword Coverage Comparison")

        baseline_scores = []
        optimized_scores = []

        for row in comparison:

            try:

                baseline_scores.append(
                    float(
                        row.get(
                            "baseline_keyword_coverage", 0
                        ) or 0
                    )
                )

                optimized_scores.append(
                    float(
                        row.get(
                            "optimized_keyword_coverage", 0
                        ) or 0
                    )
                )

            except (ValueError, TypeError):
                continue

        if baseline_scores and optimized_scores:

            avg_baseline = (
                sum(baseline_scores) / len(baseline_scores)
            )

            avg_optimized = (
                sum(optimized_scores) / len(optimized_scores)
            )

            c1, c2 = st.columns(2)

            c1.metric(
                "Baseline Average Coverage",
                f"{avg_baseline:.2f}%"
            )

            c2.metric(
                "Optimised Average Coverage",
                f"{avg_optimized:.2f}%"
            )

        if os.path.exists("charts/quality_comparison.png"):

            st.image(
                "charts/quality_comparison.png",
                caption="Quality Comparison",
                use_container_width=True
            )

        show_message(
            "Keyword coverage is an automated indicator, not proof of correctness, relevance or completeness.",
            "info"
        )

    else:

        show_message(
            "Evaluation data not found. Run evaluation.py first.",
            "warning"
        )


# ==========================================
# 5. CACHE PERFORMANCE
# ==========================================

elif page == "Cache Performance":

    st.title("⚡ Cache Performance")

    st.write("Monitor repeated questions and cached responses.")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "API Calls This Session",
        st.session_state.api_calls
    )

    c2.metric(
        "Cache Hits This Session",
        st.session_state.cache_hits
    )

    c3.metric(
        "Cached Questions",
        len(st.session_state.cache)
    )

    st.divider()

    st.subheader("How Response Caching Works")

    st.write("""
    1. User enters a question.
    2. Application checks the cache.
    3. If an answer exists, it is reused.
    4. Otherwise, Gemini API generates a new answer.
    5. The new answer is stored in the cache.
    """)

    if st.session_state.cache:

        st.subheader("Cached Questions")

        for cached_question, cached_answer in st.session_state.cache.items():

            with st.expander(cached_question):
                st.write(cached_answer)

    else:

        show_message(
            "No cached questions yet. Visit Ask AI to try caching.",
            "info"
        )

    show_message(
        "This is an in-memory cache. Cached responses reset when the application restarts.",
        "warning"
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "LLM Cost Optimisation & Performance Evaluation Study "
    "| Python | Gemini API | Streamlit"
)

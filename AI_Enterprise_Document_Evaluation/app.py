
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="AI Enterprise Document Evaluation",
    page_icon="📊",
    layout="wide"
)

st.title("AI Enterprise Document Evaluation Dashboard")
st.write("Evaluation dashboard for the Enterprise RAG system.")

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "data" / "evaluation"


def load_report(filename):
    path = REPORT_DIR / filename

    if not path.exists():
        st.warning(f"Report not found: {filename}")
        return None

    return pd.read_csv(path)


summary_df = load_report("final_evaluation_summary.csv")
comparison_df = load_report("judge_comparison_report.csv")
judge_df = load_report("automatic_llm_judge_report.csv")
rag_df = load_report("qwen_rag_test_report.csv")


st.header("Overall Evaluation Summary")

if summary_df is not None:

    metrics = [
        "Grounding Accuracy",
        "Automatic Judge Correctness",
        "Automatic Judge Faithfulness"
    ]

    cols = st.columns(3)

    for col, metric in zip(cols, metrics):

        data = summary_df[summary_df["evaluation"] == metric]

        with col:
            if not data.empty:
                score = data["score"].iloc[0]
                st.metric(metric, f"{score:.2f}%")
            else:
                st.warning(f"{metric} not found")

    fig = px.bar(
        summary_df,
        x="evaluation",
        y="score",
        color="evaluation",
        text="score",
        title="Evaluation Metrics"
    )

    fig.update_layout(xaxis_tickangle=-35)

    st.plotly_chart(fig, width="stretch")


st.header("Manual vs Automatic Judge")

if comparison_df is not None:

    fig = px.bar(
        comparison_df,
        x="metric",
        y=["manual_score", "automatic_score"],
        barmode="group",
        title="Manual vs Automatic Judge Comparison"
    )

    st.plotly_chart(fig, width="stretch")
    st.dataframe(comparison_df, width="stretch")


st.header("Automatic LLM Judge Results")

if judge_df is not None:

    st.dataframe(judge_df, width="stretch")

    if "verdict" in judge_df.columns:

        counts = (
            judge_df["verdict"]
            .value_counts()
            .reset_index()
        )

        counts.columns = ["verdict", "count"]

        fig = px.pie(
            counts,
            names="verdict",
            values="count",
            title="Answer Verdict Distribution"
        )

        st.plotly_chart(fig, width="stretch")


st.header("Qwen RAG Answer Results")

if rag_df is not None:
    st.dataframe(rag_df, width="stretch")


st.header("Final Evaluation Report")

if summary_df is not None:
    st.dataframe(summary_df, width="stretch")


st.divider()

st.info(
    "Automatic judge scores are model-generated "
    "and should be interpreted alongside manual evaluation."
)

st.success("Dashboard loaded successfully!")

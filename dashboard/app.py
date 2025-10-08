"""Streamlit dashboard for exploring NYC PB topic modeling outputs."""
from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

SUMMARY_DIR = Path("../reports/summary_tables")
RAW_DATA_DEFAULT = Path("../data/nyc_pb_proposals_topics_20240806.xlsx")
SAMPLE_DATA = Path("../data/topic_data_sample.csv")


@st.cache_data
def load_topic_data(path: Path) -> pd.DataFrame:
    if path.suffix.lower() in {".xlsx", ".xls"}:
        df = pd.read_excel(path)
    else:
        df = pd.read_csv(path)
    if "datetime" in df.columns:
        df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")
    return df[df["topic_id"] != -1].copy()


@st.cache_data
def load_summary_table(name: str) -> pd.DataFrame | None:
    file_path = SUMMARY_DIR / f"{name}.csv"
    if file_path.exists():
        df = pd.read_csv(file_path)
        if name == "topic_timeline" and "month" in df.columns:
            df["month"] = pd.to_datetime(df["month"], errors="coerce")
        return df
    return None


def ensure_summary_tables(data: pd.DataFrame) -> dict[str, pd.DataFrame]:
    tables: dict[str, pd.DataFrame] = {}

    top_table = load_summary_table("top_proposals_per_topic")
    borough_table = load_summary_table("borough_coverage")
    timeline_table = load_summary_table("topic_timeline")

    if top_table is None:
        ranked = (
            data.sort_values(["topic_id", "probabilities"], ascending=[True, False])
            .groupby("topic_id")
            .head(5)
            .copy()
        )
        ranked["rank_within_topic"] = (
            ranked.groupby("topic_id")["probabilities"].rank("first", ascending=False).astype(int)
        )
        tables["top_proposals_per_topic"] = ranked[
            [
                "topic_id",
                "openai_topic_name",
                "rank_within_topic",
                "proposal_id",
                "title",
                "borough",
                "neighborhood",
                "probabilities",
                "tags",
                "audience",
            ]
        ]
    else:
        tables["top_proposals_per_topic"] = top_table

    if borough_table is None:
        borough_counts = (
            data.groupby(["openai_topic_name", "topic_id", "borough"]).size().reset_index(name="proposal_count")
        )
        totals = borough_counts.groupby(["openai_topic_name", "topic_id"]) ["proposal_count"].transform("sum")
        borough_counts["share_of_topic"] = borough_counts["proposal_count"] / totals
        tables["borough_coverage"] = borough_counts
    else:
        tables["borough_coverage"] = borough_table

    if timeline_table is None and "datetime" in data.columns:
        timeline = (
            data.dropna(subset=["datetime"])
            .assign(month=lambda d: d["datetime"].dt.to_period("M").dt.to_timestamp())
            .groupby(["month", "openai_topic_name", "topic_id"])
            .size()
            .reset_index(name="proposal_count")
        )
        totals = timeline.groupby("month")["proposal_count"].transform("sum")
        timeline["share_of_month"] = timeline["proposal_count"] / totals
        tables["topic_timeline"] = timeline
    elif timeline_table is not None:
        tables["topic_timeline"] = timeline_table

    return tables


# --- UI ---
st.set_page_config(page_title="NYC PB Topics Dashboard", layout="wide")
st.title("NYC Participatory Budgeting Topics Dashboard")

st.markdown(
    """
This lightweight dashboard summarizes the topic modeling outputs and makes it easy to spotlight representative proposals,
borough coverage, and temporal momentum. Choose a dataset below to begin exploring.
"""
)

default_path = RAW_DATA_DEFAULT if RAW_DATA_DEFAULT.exists() else SAMPLE_DATA
selected_path = st.sidebar.text_input("Topic data path", value=str(default_path))

try:
    topic_df = load_topic_data(Path(selected_path))
except FileNotFoundError:
    st.error("Could not find the provided data file. Please verify the path and try again.")
    st.stop()

summary_tables = ensure_summary_tables(topic_df)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Topics", int(topic_df["openai_topic_name"].nunique()))
with col2:
    st.metric("Proposals", int(topic_df["proposal_id"].nunique()))
with col3:
    avg_conf = topic_df["probabilities"].mean()
    st.metric("Avg. topic confidence", f"{avg_conf:.2f}")

st.sidebar.header("Topic spotlight")
selected_topic = st.sidebar.selectbox(
    "Select a topic",
    sorted(topic_df["openai_topic_name"].unique()),
)

filtered_top = summary_tables["top_proposals_per_topic"]
filtered_top = filtered_top[filtered_top["openai_topic_name"] == selected_topic]

st.subheader("Representative proposals")
st.markdown(
    "High-confidence proposals within the selected topic offer compelling narratives for community storytelling and outreach."
)
st.dataframe(filtered_top.drop(columns=["openai_topic_name", "topic_id"], errors="ignore"))

borough_table = summary_tables["borough_coverage"]
borough_chart = px.bar(
    borough_table,
    x="proposal_count",
    y="openai_topic_name",
    color="borough",
    orientation="h",
    title="Proposal coverage by topic and borough",
    labels={"openai_topic_name": "Topic", "proposal_count": "Proposals"},
)
borough_chart.update_layout(bargap=0.25, legend_title="Borough")
st.subheader("Borough coverage")
st.plotly_chart(borough_chart, use_container_width=True)

if "topic_timeline" in summary_tables:
    timeline_chart = px.line(
        summary_tables["topic_timeline"],
        x="month",
        y="proposal_count",
        color="openai_topic_name",
        markers=True,
        labels={"month": "Submission month", "proposal_count": "Proposals", "openai_topic_name": "Topic"},
        title="Topic momentum over time",
    )
    timeline_chart.update_layout(hovermode="x unified")
    st.subheader("Momentum over time")
    st.plotly_chart(timeline_chart, use_container_width=True)
else:
    st.info("Timeline unavailable—`datetime` column missing from the source data.")

st.markdown(
    """
### How to use this dashboard
- **Spotlight proposals:** Use the table above to identify flagship projects and craft narrative case studies.
- **Check coverage:** Scan the borough chart for gaps that may require additional outreach or translation support.
- **Track momentum:** Align engagement tactics with past spikes in proposal submissions to maintain community energy.
"""
)

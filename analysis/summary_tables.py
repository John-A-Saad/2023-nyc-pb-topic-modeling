"""Generate summary tables from topic modeling proposal data."""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def _load_topic_data(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    if path.suffix.lower() in {".xlsx", ".xls"}:
        df = pd.read_excel(path)
    else:
        df = pd.read_csv(path)

    if "datetime" in df.columns:
        df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")
    return df


def build_top_proposals(df: pd.DataFrame, top_n: int) -> pd.DataFrame:
    ranked = (
        df[df["topic_id"] != -1]
        .sort_values(["topic_id", "probabilities"], ascending=[True, False])
        .groupby("topic_id")
        .head(top_n)
        .copy()
    )
    ranked["rank_within_topic"] = (
        ranked.groupby("topic_id")["probabilities"].rank("dense", ascending=False).astype(int)
    )
    cols = [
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
    return ranked[cols].sort_values(["topic_id", "rank_within_topic", "probabilities"], ascending=[True, True, False])


def build_borough_coverage(df: pd.DataFrame) -> pd.DataFrame:
    valid = df[df["topic_id"] != -1].copy()
    counts = valid.groupby(["openai_topic_name", "topic_id", "borough"])\
        .size().reset_index(name="proposal_count")
    totals = counts.groupby(["openai_topic_name", "topic_id"])\
        ["proposal_count"].transform("sum")
    counts["share_of_topic"] = counts["proposal_count"] / totals
    return counts.sort_values(["openai_topic_name", "proposal_count"], ascending=[True, False])


def build_topic_timeline(df: pd.DataFrame) -> pd.DataFrame:
    if "datetime" not in df.columns:
        raise ValueError("`datetime` column required for timeline table")
    valid = df[df["topic_id"] != -1].copy()
    valid = valid.dropna(subset=["datetime"])
    valid["month"] = valid["datetime"].dt.to_period("M").dt.to_timestamp()
    timeline = (
        valid.groupby(["month", "openai_topic_name", "topic_id"])
        .size()
        .reset_index(name="proposal_count")
        .sort_values(["month", "openai_topic_name"])
    )
    total_by_month = (
        timeline.groupby("month")["proposal_count"].transform("sum")
    )
    timeline["share_of_month"] = timeline["proposal_count"] / total_by_month
    return timeline


def build_summary_tables(df: pd.DataFrame, top_n: int) -> dict[str, pd.DataFrame]:
    return {
        "top_proposals_per_topic": build_top_proposals(df, top_n),
        "borough_coverage": build_borough_coverage(df),
        "topic_timeline": build_topic_timeline(df),
    }


def export_tables(tables: dict[str, pd.DataFrame], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    for name, table in tables.items():
        table.to_csv(output_dir / f"{name}.csv", index=False)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate reporting tables from topic data")
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/nyc_pb_proposals_topics_20240806.xlsx"),
        help="Path to topic_data file (.xlsx or .csv)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("reports/summary_tables"),
        help="Directory to store exported tables",
    )
    parser.add_argument(
        "--top-n",
        type=int,
        default=5,
        help="Number of top proposals to capture per topic",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    df = _load_topic_data(args.input)
    tables = build_summary_tables(df, args.top_n)
    export_tables(tables, args.output_dir)
    print(f"Exported {len(tables)} tables to {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()

# 2023 NYC PB Topic Modeling

This repository contains code and resources for topic modeling on the 2023 New York City (NYC) Participatory Budgeting (PB) data. The goal is to analyze and extract meaningful topics from the PB proposals submitted by NYC residents.

## Contents

- `analysis/`: Scripts for generating reporting tables and other analytics.
- `data/`: Sample and processed datasets used for topic modeling and reporting.
- `dashboard/`: Streamlit app for exploring topic insights interactively.
- `reports/`: Exported summary tables and executive summary materials.
- `scrape/`: Scripts to scrape the 2023 NYC PB data.
- `storytelling/`: Narrative notebook weaving visuals and insights.
- `topic_modeling/`: Jupyter notebooks with data prep and topic modeling steps.
- `viz/`: Visualizations from the topic modeling.

## Getting Started

1. Clone the repository:
    ```bash
    git clone https://github.com/John-A-Saad/2023-nyc-pb-topic-modeling.git
    ```
2. Install the required dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3. Generate updated summary tables (optional sample data included):
    ```bash
    python analysis/summary_tables.py --input data/nyc_pb_proposals_topics_20240806.xlsx
    ```
4. Explore the storytelling notebook in Jupyter:
    ```bash
    jupyter notebook storytelling/topic_storytelling.ipynb
    ```
5. Launch the Streamlit dashboard:
    ```bash
    streamlit run dashboard/app.py
    ```

## Reporting Assets

- `reports/summary_tables/`: CSV exports including top proposals per topic, borough coverage, and monthly timelines.
- `storytelling/topic_storytelling.ipynb`: Notebook blending charts with narrative insights.
- `dashboard/app.py`: Lightweight dashboard for stakeholder exploration.
- `reports/executive_summary.md`: Executive summary detailing methodology, validation, findings, and recommended actions.

## Notes

The repository includes a small `data/topic_data_sample.csv` file for demonstration purposes. Replace it with the full `nyc_pb_proposals_topics_20240806.xlsx` export (or an updated equivalent) to regenerate summary tables and refresh the dashboard visuals.

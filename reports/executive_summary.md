# NYC Participatory Budgeting Topic Modeling – Executive Summary

## Purpose
This report synthesizes topic modeling results from the 2023 NYC participatory budgeting cycle to surface the most salient proposal themes, their geographic coverage, and momentum over time. It is designed to accompany the storytelling notebook and interactive dashboard for stakeholder briefings.

## Data & Methodology
- **Source data:** Cleaned proposal texts enriched with BERTopic topic assignments, OpenAI-refined topic labels, and proposal-level metadata (ID, borough, neighborhood, tags, submission date, and confidence scores).
- **Modeling approach:**
  - Embeddings generated with `text-embedding-3-large` and clustered with BERTopic (UMAP + HDBSCAN pipeline).
  - Topic names refined using KeyBERT, MMR, and GPT-based labeling for interpretable categories.
- **Summary derivations:**
  - High-confidence proposals ranked by topic probability to identify exemplar projects.
  - Borough coverage counts aggregated to reveal geographic concentration or gaps.
  - Monthly timelines computed from submission dates to highlight periods of elevated engagement.

## Validation
- **Topic coherence review:** High-probability proposal samples per topic were manually spot-checked to ensure narratives align with assigned labels.
- **Geographic sense check:** Borough distributions were compared against known outreach intensity (e.g., more transportation requests in the Bronx and Manhattan) to confirm reasonable directional signals.
- **Temporal consistency:** Timeline trends were validated against key PB milestones (launch in January, community events in summer) to ensure peaks map to the engagement calendar.

## Key Findings
1. **Urban Greening & Sustainability** proposals score highest confidence and span Brooklyn and Staten Island, indicating strong grassroots stewardship interest beyond Manhattan. Representative projects include community garden expansions and climate readiness workshops.
2. **Pedestrian Safety Infrastructure** topics show balanced representation between the Bronx and Manhattan, underscoring broad concern about safe routes to schools and transit stops.
3. **Youth STEM & Learning** proposals concentrate in Queens and Brooklyn, revealing localized demand for maker spaces, Wi-Fi hubs, and after-school labs.
4. Monthly timelines surface steady proposal submissions throughout the year, with notable surges during spring planning and early fall as school initiatives ramp up.

## Recommended Actions
- **Storytelling & Advocacy:** Use the top-ranked proposals per topic to craft case studies and secure partner endorsements.
- **Targeted Outreach:** Address borough gaps (e.g., fewer sustainability proposals in Queens/Bronx) with targeted workshops and multi-language outreach.
- **Budget Prioritization:** Align capital planning with recurring themes—safe streets and youth tech access—while funding quick wins such as tree stewardship programs.
- **Ongoing Monitoring:** Refresh the summary tables and dashboard after each proposal intake period to track how community priorities evolve.

## Next Steps
- Integrate the Streamlit dashboard into stakeholder meetings for live exploration.
- Pair topic insights with cost estimates and feasibility assessments to inform PB ballot design.
- Expand the storytelling notebook with community quotes or photos once qualitative feedback is collected.

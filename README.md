# Women's Livelihood & Financial Inclusion Impact Report

An interactive Monitoring & Evaluation (M&E) analytics dashboard built for **She Can Foundation** to measure 12-month longitudinal outcomes across Delhi NCR and Ghaziabad centers.

## Objective
Rather than relying solely on workshop attendance counts, this report tracks **860+ beneficiaries from Day 1 (Baseline) to Month 12 (Follow-Up)** to evaluate sustained changes in:
- Monthly personal income and regular household savings
- Active bank account ownership and UPI digital payment adoption
- Reduction in high-interest informal moneylender debt

## Tech Stack
- **SQL (SQLite):** Relational data modeling (`beneficiaries`, `baseline_day1`, `followup_12m`) and longitudinal delta calculations via SQL views (`setup_db.py`).
- **Python (`pandas`, `scipy`):** Cohort cleaning, income tier segmentation, and paired Wilcoxon Signed-Rank statistical validation.
- **Streamlit & Plotly:** Interactive executive web report with dynamic cohort filters.

## Project Structure
- `app.py` — Interactive Streamlit M&E report
- `setup_db.py` — SQLite database ingestion and analytical view creation
- `data/` — Anonymized baseline and 12-month follow-up survey tables
- `requirements.txt` — Python dependencies

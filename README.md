# Women's Livelihood & Financial Inclusion Analytics

## Overview

Non-profit livelihood programs often rely on workshop attendance counts rather than long-term economic outcomes, making it difficult to verify whether participants sustain financial independence after training ends. Using **950 longitudinal beneficiary records** (with **864 matched 12-month follow-ups**) across **4 Delhi NCR & Ghaziabad centers**, this project evaluates 1-year changes in personal income, monthly savings, digital UPI adoption, and informal debt reliance for **She Can Foundation**.

## Workflow & Tools

- **SQL (`sqlite3`)**: Modeled normalized survey tables (`beneficiaries`, `baseline_day1`, `followup_12m`) inside `ngo_impact.db` via `setup_db.py`, constructing the `vw_longitudinal_impact` view to compute row-level income deltas, savings growth, and banking status transitions.
- **Python (`pandas`, `scipy`)**: Cleaned baseline and 12-month follow-up survey records, segmented beneficiaries into monthly income brackets (`₹0` to `₹6,000+`), and ran a paired **Wilcoxon Signed-Rank Test** (`p < 0.0001`) confirming statistically significant savings growth.
- **Streamlit & Plotly (`streamlit`, `plotly`)**: Built and deployed an interactive Monitoring & Evaluation (M&E) web report (`app.py`) with dynamic cohort filters, 100% income tier distribution breakdowns, program track comparisons, and regional banking access audits.

## Key Findings & Recommendations

- Across 864 tracked participants over 12 months, median monthly personal income rose from **₹2,500 to ₹5,200** (**+₹2,700/month**), while median monthly savings grew from **₹0 to ₹1,250** (`p < 0.0001`).
- **Financial Literacy + Digital** generated the highest monthly income lift (**+₹3,600/month**), outperforming basic classroom-only literacy workshops (**+₹1,700/month**). **Recommendation:** Bundle hands-on UPI and digital payment training into every vocational track rather than running standalone classroom sessions.
- On-ground bank KYC camps brought **39.5%** of previously unbanked women into formal banking, driving active UPI adoption to **70.5%** and cutting high-interest informal moneylender debt from **52.0% to 31.3%**. **Recommendation:** Run targeted KYC onboarding drives in centers with the remaining **7.6%** unbanked women and standardize 12-month outcome metrics for corporate CSR reporting.

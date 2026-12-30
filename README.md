# NGO Women's Training & Financial Impact Analysis (She Can Foundation)

[🔗Live Interactive Dashboard](https://ngo-women-training-impact.streamlit.app/)

## Overview

**She Can Foundation** provides free vocational skill and financial literacy training programs across underserved communities. However, counting workshop attendance does not prove whether participants' household finances actually improve later. Using **950 beneficiary survey records** (**864 matched after 1 year**) from women trained across **4 Delhi NCR & Ghaziabad NGO centers**, this project evaluates 12-month changes in monthly income, savings, UPI adoption, and informal moneylender debt.

## Workflow & Tools

- **SQL (`sqlite3`)**: Joined three normalized NGO survey tables (`beneficiaries`, `baseline_day1`, `followup_12m`) in `ngo_impact.db` via `setup_db.py`, creating the `vw_longitudinal_impact` view with `CASE` statements to compute 1-year `income_gain_inr`, `savings_gain_inr`, and `banking_transition` metrics.
- **Python & Statistical Testing (`pandas`, `scipy`)**: Cleaned baseline and 12-month follow-up survey records, grouped trainees into monthly income brackets (`₹0` to `₹6,000+`), and ran a paired **Wilcoxon Signed-Rank Test** (`p < 0.0001`) confirming that the 1-year savings increase after NGO training is statistically significant.
- **Streamlit & Plotly (`streamlit`, `plotly`)**: Built and deployed an interactive Monitoring & Evaluation (M&E) dashboard (`app.py`) with dynamic sidebar filters, before-and-after income comparisons, program track rankings, and center-wise banking breakdowns for NGO leadership and CSR donors.

## Key Findings & Recommendations

- 12 months after completing the NGO's training programs, median monthly income rose from **₹2,500 to ₹5,200** (**+₹2,700/month**), and median monthly savings grew from **₹0 to ₹1,250** (`p < 0.0001`).
- The NGO's **Financial Literacy + Digital** track brought the highest income jump (**+₹3,600/month**), outperforming classroom-only finance sessions (**+₹1,700/month**). **Recommendation:** Bundle hands-on UPI and digital skills into every NGO training track.
- Bank camps organized alongside the NGO training helped **39.5%** of unbanked women open their first account, lifting UPI usage to **70.5%** and cutting informal moneylender debt from **52.0% to 31.3%**. **Recommendation:** Run bank KYC camps for the remaining **7.6%** unbanked trainees and include these verified 1-year outcome metrics in corporate CSR donor reports.

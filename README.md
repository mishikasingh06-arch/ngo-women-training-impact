# Women's Livelihood & Financial Inclusion Analytics

## Overview

Counting how many women attend training workshops does not show whether their household finances actually improve later. Using **950 survey records** (**864 matched after 1 year**) across **4 Delhi NCR & Ghaziabad centers**, this project tracks 12-month changes in monthly income, savings, UPI usage, and local moneylender debt for **She Can Foundation**.

## Workflow & Tools

- **SQL (`sqlite3`)**: Combined three survey tables (`beneficiaries`, `baseline_day1`, `followup_12m`) in `ngo_impact.db` via `setup_db.py` to calculate each woman's 1-year income gain, savings growth, and bank account status.
- **Python (`pandas`, `scipy`)**: Cleaned the survey data, grouped participants into monthly income brackets (`₹0` to `₹6,000+`), and ran a statistical test (`p < 0.0001`) confirming that the 1-year savings increase is real.
- **Streamlit & Plotly (`streamlit`, `plotly`)**: Built an interactive web report (`app.py`) with simple filters so leadership can compare results across centers, training programs, and age groups.

## Key Findings & Recommendations

- After 12 months, typical monthly income rose from **₹2,500 to ₹5,200** (**+₹2,700/month**), and monthly savings grew from **₹0 to ₹1,250**.
- **Financial Literacy + Digital** brought the highest income jump (**+₹3,600/month**), beating classroom-only finance classes (**+₹1,700/month**). **Recommendation:** Include hands-on UPI and digital skills in every training track.
- On-ground bank camps helped **39.5%** of unbanked women open their first account, lifting UPI usage to **70.5%** and cutting moneylender debt from **52.0% to 31.3%**. **Recommendation:** Run bank KYC camps for the remaining **7.6%** unbanked women and share these 1-year results in CSR donor reports.

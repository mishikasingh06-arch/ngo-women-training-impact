import sqlite3
import pandas as pd
from scipy import stats
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="She Can Foundation | Annual Livelihood Impact Report",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
    html, body, [class*="css"] {
        font-size: 16px !important;
    }
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2.5rem;
        background-color: #FDF8F6;
    }
    section[data-testid="stSidebar"] {
        background-color: #F9EFEA !important;
    }
    section[data-testid="stSidebar"] [data-baseweb="tag"],
    [data-baseweb="tag"] {
        background-color: #9D174D !important;
        color: #FFFFFF !important;
        border-radius: 6px !important;
    }
    section[data-testid="stSidebar"] [data-baseweb="tag"] span {
        color: #FFFFFF !important;
    }
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #F3D8D0;
        border-top: 4px solid #9D174D;
        padding: 18px 20px;
        border-radius: 12px;
        box-shadow: 0 2px 6px rgba(157, 23, 77, 0.06);
    }
    div[data-testid="stMetric"] label {
        font-size: 1rem !important;
        font-weight: 600 !important;
        color: #4B5563 !important;
    }
    div[data-testid="stMetricValue"] {
        font-size: 2rem !important;
        font-weight: 700 !important;
        color: #1F2937 !important;
    }
    .chart-card {
        background-color: #FFFFFF;
        padding: 16px 18px 8px 18px;
        border-radius: 12px;
        border: 1px solid #F3D8D0;
        box-shadow: 0 2px 6px rgba(157, 23, 77, 0.04);
        margin-bottom: 12px;
    }
    .val-note {
        background-color: #FFFBEB;
        border-left: 4px solid #D97706;
        padding: 12px 16px;
        border-radius: 6px;
        font-size: 0.98rem;
        color: #374151;
        margin-top: 8px;
        margin-bottom: 20px;
    }
    .solution-box {
        background-color: #FFFFFF;
        border-left: 6px solid #9D174D;
        border-top: 1px solid #F3D8D0;
        border-right: 1px solid #F3D8D0;
        border-bottom: 1px solid #F3D8D0;
        padding: 20px 24px;
        border-radius: 10px;
        margin-top: 10px;
        font-size: 1.02rem;
        color: #1F2937;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    conn = sqlite3.connect("data/ngo_impact.db")
    df = pd.read_sql_query("SELECT * FROM vw_longitudinal_impact", conn)
    conn.close()
    return df

df = load_data()

st.sidebar.title("Cohort Filters")
st.sidebar.write("Filter 12-month follow-up records across Delhi NCR & Ghaziabad centers.")

selected_cluster = st.sidebar.pills(
    "Center / Area",
    options=sorted(df["cluster"].unique()),
    default=sorted(df["cluster"].unique()),
    selection_mode="multi"
)

selected_track = st.sidebar.pills(
    "Training Program",
    options=sorted(df["program_track"].unique()),
    default=sorted(df["program_track"].unique()),
    selection_mode="multi"
)

selected_age = st.sidebar.pills(
    "Age Group",
    options=sorted(df["age_group"].unique()),
    default=sorted(df["age_group"].unique()),
    selection_mode="multi"
)

filtered_df = df[
    (df["cluster"].isin(selected_cluster)) &
    (df["program_track"].isin(selected_track)) &
    (df["age_group"].isin(selected_age))
]

st.title("She Can Foundation — Annual Livelihood & Financial Inclusion Report")
st.markdown("##### Monitoring & Evaluation (M&E) Study: Day 1 Baseline vs. Month 12 Follow-Up | Delhi NCR & Ghaziabad")
st.divider()

if filtered_df.empty:
    st.warning("No records match your selected filters. Please pick at least one option on the left.")
    st.stop()

n_cohort = len(filtered_df)
med_inc_d1 = filtered_df["day1_income"].median()
med_inc_m12 = filtered_df["m12_income"].median()
inc_diff = med_inc_m12 - med_inc_d1

med_sav_d1 = filtered_df["day1_savings"].median()
med_sav_m12 = filtered_df["m12_savings"].median()
sav_diff = med_sav_m12 - med_sav_d1

upi_d1 = (filtered_df["day1_upi"] == "Yes").mean() * 100
upi_m12 = (filtered_df["m12_upi"] == "Yes").mean() * 100

debt_d1 = (filtered_df["day1_debt"] == "Yes").mean() * 100
debt_m12 = (filtered_df["m12_debt"] == "Yes").mean() * 100

c1, c2, c3, c4 = st.columns(4)
c1.metric("Monthly Income (Month 12)", f"₹{med_inc_m12:,.0f}", f"+₹{inc_diff:,.0f} vs Day 1")
c2.metric("Monthly Savings (Month 12)", f"₹{med_sav_m12:,.0f}", f"+₹{sav_diff:,.0f} vs Day 1")
c3.metric("Active UPI Adoption", f"{upi_m12:.1f}%", f"+{upi_m12 - upi_d1:.1f}% vs Day 1")
c4.metric("Informal Moneylender Debt", f"{debt_m12:.1f}%", f"{debt_m12 - debt_d1:.1f}% vs Day 1", delta_color="inverse")

st.markdown("### 1. Household Income & Savings Growth")
col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown("#### Chart 1: Monthly Income & Savings (Before vs. After)")
    summary_bars = pd.DataFrame({
        "Stage": ["Day 1 (Before)", "Month 12 (After)", "Day 1 (Before)", "Month 12 (After)"],
        "Metric": ["Monthly Income", "Monthly Income", "Monthly Savings", "Monthly Savings"],
        "Amount": [med_inc_d1, med_inc_m12, med_sav_d1, med_sav_m12]
    })
    fig1 = px.bar(
        summary_bars, x="Metric", y="Amount", color="Stage", barmode="group",
        text_auto=".0f", color_discrete_sequence=["#F59E0B", "#9D174D"]
    )
    fig1.update_traces(textfont_size=14, textposition="outside")
    fig1.update_layout(
        plot_bgcolor="white", paper_bgcolor="white", height=370,
        font=dict(size=14, color="#1F2937"),
        margin=dict(t=35, b=20, l=20, r=20),
        yaxis_title="Median Rupees (₹)", xaxis_title="",
        yaxis_range=[0, max(med_inc_m12, med_sav_m12) * 1.2],
        legend=dict(orientation="h", y=1.12, title="")
    )
    st.plotly_chart(fig1, use_container_width=True)

    stat, p_val = stats.wilcoxon(filtered_df["m12_savings"], filtered_df["day1_savings"])
    st.markdown(
        f'<div class="val-note"> Typical monthly savings rose by '
        f'<strong>₹{sav_diff:,.0f}</strong> and income grew by <strong>₹{inc_diff:,.0f}</strong> after 1 year (<em>p = {p_val:.2e}</em>).</div>',
        unsafe_allow_html=True
    )

with col2:
    st.markdown("#### Chart 2: Current Monthly Income Breakdown (After 1 Year)")
    def bucket_income(val):
        if val == 0:
            return "₹0 (No Income)"
        elif val <= 3500:
            return "₹1 – ₹3,500"
        elif val <= 6000:
            return "₹3,501 – ₹6,000"
        else:
            return "₹6,000+"

    tier_order = ["₹6,000+", "₹3,501 – ₹6,000", "₹1 – ₹3,500", "₹0 (No Income)"]
    m12_tiers = filtered_df["m12_income"].apply(bucket_income).value_counts().reindex(tier_order, fill_value=0).reset_index()
    m12_tiers.columns = ["Income Bracket", "Women"]

    fig2 = px.pie(
        m12_tiers, names="Income Bracket", values="Women", hole=0.48,
        color="Income Bracket",
        color_discrete_map={
            "₹6,000+": "#9D174D",
            "₹3,501 – ₹6,000": "#EC4899",
            "₹1 – ₹3,500": "#F59E0B",
            "₹0 (No Income)": "#FDE68A"
        }
    )
    fig2.update_traces(textinfo="percent+label", textfont_size=13)
    fig2.update_layout(
        plot_bgcolor="white", paper_bgcolor="white", height=370,
        font=dict(size=14, color="#1F2937"),
        margin=dict(t=35, b=20, l=20, r=20), showlegend=False
    )
    st.plotly_chart(fig2, use_container_width=True)

    high_m12 = (filtered_df["m12_income"] > 3500).mean() * 100
    st.markdown(
        f'<div class="val-note"> After 12 months, <strong>{high_m12:.0f}%</strong> of women '
        f'now earn above ₹3,500/month independently, showing steady household earning power.</div>',
        unsafe_allow_html=True
    )

st.markdown("### 2. Training Program Impact & Banking Access")
col3, col4 = st.columns(2, gap="large")

with col3:
    st.markdown("#### Chart 3: Extra Monthly Income Earned by Training Program")
    track_summary = (
        filtered_df.groupby("program_track", as_index=False)["income_gain_inr"]
        .median()
        .sort_values("income_gain_inr", ascending=True)
    )
    fig3 = px.bar(
        track_summary, x="income_gain_inr", y="program_track", orientation="h",
        text_auto=".0f", color="income_gain_inr",
        color_continuous_scale=["#FBBF24", "#D97706", "#9D174D"]
    )
    fig3.update_traces(texttemplate="+₹%{x:,.0f}", textfont_size=14, textposition="outside")
    fig3.update_layout(
        plot_bgcolor="white", paper_bgcolor="white", height=370,
        font=dict(size=14, color="#1F2937"),
        margin=dict(t=25, b=20, l=20, r=70),
        xaxis_title="Extra Monthly Income Earned (₹)", yaxis_title="",
        xaxis_range=[0, track_summary["income_gain_inr"].max() * 1.25],
        coloraxis_showscale=False
    )
    st.plotly_chart(fig3, use_container_width=True)

    top_track = track_summary.iloc[-1]["program_track"]
    top_gain = track_summary.iloc[-1]["income_gain_inr"]
    st.markdown(
        f'<div class="val-note"> <em>{top_track}</em> delivered the highest monthly boost '
        f'(<strong>+₹{top_gain:,.0f}/month</strong>), outperforming classroom-only literacy workshops.</div>',
        unsafe_allow_html=True
    )

with col4:
    st.markdown("#### Chart 4: Bank Account Access by Center (100% Breakdown)")
    cluster_inc = (
        filtered_df.groupby("cluster", as_index=False)
        .agg(
            Already_Had_Account=("banking_transition", lambda s: (s == "Already Banked").mean() * 100),
            Opened_New_Account=("banking_transition", lambda s: (s == "Newly Banked").mean() * 100),
            Still_Unbanked=("banking_transition", lambda s: (s == "Unbanked").mean() * 100)
        )
    )
    fig4 = px.bar(
        cluster_inc, y="cluster", x=["Already_Had_Account", "Opened_New_Account", "Still_Unbanked"],
        orientation="h", barmode="stack", text_auto=".0f",
        color_discrete_sequence=["#FBBF24", "#9D174D", "#F3E8E2"],
        labels={"value": "Share of Women (%)", "cluster": "", "variable": "Status"}
    )
    fig4.update_traces(textfont_size=13)
    fig4.update_layout(
        plot_bgcolor="white", paper_bgcolor="white", height=370,
        font=dict(size=14, color="#1F2937"),
        margin=dict(t=35, b=20, l=20, r=20), xaxis_range=[0, 100],
        legend=dict(orientation="h", y=1.15, title="")
    )
    st.plotly_chart(fig4, use_container_width=True)

    newly_banked_pct = (filtered_df["banking_transition"] == "Newly Banked").mean() * 100
    unbanked_pct = (filtered_df["banking_transition"] == "Unbanked").mean() * 100
    st.markdown(
        f'<div class="val-note"> <strong>{newly_banked_pct:.1f}%</strong> of women opened their first bank account '
        f'through field KYC camps, leaving only <strong>{unbanked_pct:.1f}%</strong> still unbanked.</div>',
        unsafe_allow_html=True
    )

st.markdown("### 3. Actionable Recommendations for She Can Foundation")
st.markdown(f"""
<div class="solution-box">
    <strong>Key Takeaways From {n_cohort} Verified 12-Month Beneficiary Records:</strong>
    <ul>
        <li><strong>Combine Digital UPI Training With Every Skill Course:</strong> Women who learned digital payments alongside vocational skills earned noticeably higher monthly income than classroom-only groups.</li>
        <li><strong>Run Targeted KYC Camps for the Remaining {unbanked_pct:.1f}% Unbanked Women:</strong> Helping <strong>{newly_banked_pct:.1f}%</strong> of women open their first bank account already cut moneylender debt from <strong>{debt_d1:.1f}%</strong> down to <strong>{debt_m12:.1f}%</strong>.</li>
        <li><strong>Use 12-Month Outcome Metrics in CSR Proposals:</strong> Share these verified before-and-after income and savings gains with corporate CSR partners across Delhi NCR and Ghaziabad.</li>
    </ul>
</div>
""", unsafe_allow_html=True)

with st.expander("View Anonymized Cohort Survey Records (Day 1 vs. Month 12)"):
    display_cols = [
        "beneficiary_id", "cluster", "program_track",
        "day1_income", "m12_income", "income_gain_inr",
        "day1_savings", "m12_savings", "savings_gain_inr",
        "banking_transition"
    ]
    st.dataframe(filtered_df[display_cols].head(100), use_container_width=True)

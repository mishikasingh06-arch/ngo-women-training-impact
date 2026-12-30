import sqlite3
import pandas as pd

conn = sqlite3.connect("data/ngo_impact.db")

pd.read_csv("data/beneficiaries.csv").to_sql("beneficiaries", conn, if_exists="replace", index=False)
pd.read_csv("data/baseline_day1.csv").to_sql("baseline_day1", conn, if_exists="replace", index=False)
pd.read_csv("data/followup_12m.csv").to_sql("followup_12m", conn, if_exists="replace", index=False)

create_view_sql = """
DROP VIEW IF EXISTS vw_longitudinal_impact;

CREATE VIEW vw_longitudinal_impact AS
SELECT 
    b.beneficiary_id,
    b.age,
    CASE 
        WHEN b.age < 26 THEN '18-25 (Young Adults)'
        WHEN b.age BETWEEN 26 AND 35 THEN '26-35 (Core Workforce)'
        ELSE '36+ (Experienced)'
    END AS age_group,
    b.cluster,
    b.education_level,
    b.program_track,
    b.enrollment_date,
    d1.has_bank_account AS day1_bank,
    d1.uses_upi AS day1_upi,
    d1.monthly_income_inr AS day1_income,
    d1.monthly_savings_inr AS day1_savings,
    d1.has_informal_debt AS day1_debt,
    m12.followup_date,
    m12.has_bank_account AS m12_bank,
    m12.uses_upi AS m12_upi,
    m12.monthly_income_inr AS m12_income,
    m12.monthly_savings_inr AS m12_savings,
    m12.has_informal_debt AS m12_debt,
    (m12.monthly_income_inr - d1.monthly_income_inr) AS income_gain_inr,
    (m12.monthly_savings_inr - d1.monthly_savings_inr) AS savings_gain_inr,
    CASE 
        WHEN d1.has_bank_account = 'No' AND m12.has_bank_account = 'Yes' THEN 'Newly Banked'
        WHEN d1.has_bank_account = 'Yes' AND m12.has_bank_account = 'Yes' THEN 'Already Banked'
        ELSE 'Unbanked'
    END AS banking_transition
FROM beneficiaries b
INNER JOIN baseline_day1 d1 ON b.beneficiary_id = d1.beneficiary_id
INNER JOIN followup_12m m12 ON b.beneficiary_id = m12.beneficiary_id;
"""

conn.executescript(create_view_sql)
conn.commit()
conn.close()

print("Database ready.")
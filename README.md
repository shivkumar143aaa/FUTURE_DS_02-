# FUTURE_DS_02 — Customer Retention & Churn Analysis

**Intern:** Shiv Kumar | **CIN:** FIT/MAY26/DS17882  
**Program:** Data Science & Analytics — Future Interns  
**Duration:** 13 May 2026 → 13 June 2026

---

## 📌 Task Overview

Analyze customer subscription data to identify churn patterns, key retention drivers, and customer lifetime trends — then deliver actionable recommendations for a subscription-based business.

---

## 📊 Dashboard Preview

![Churn Dashboard](churn_dashboard.png)

---

## 🔑 Key Metrics

| Metric | Value |
|---|---|
| Total Customers | 1,500 |
| Churn Rate | 32.2% |
| Retention Rate | 67.8% |
| Avg Customer CLV | ₹222 |
| Avg Active Tenure | 13.3 months |

---

## 🔍 Key Findings

### 1. Plan is the Strongest Churn Predictor
Basic plan customers churn at **43.8%** vs only **16.3%** for Premium. Lower-tier customers are nearly 3× more likely to leave. This suggests price sensitivity and lower perceived value at the entry level.

### 2. Top Churn Reason — "Price Too High"
The #1 reason customers leave is price. This signals an opportunity to introduce flexible pricing tiers or add more value to the Basic plan before customers reach the decision to cancel.

### 3. Churned Customers Leave Early — Avg 6.4 Months
Active customers stay for an average of **13.3 months**, while churned customers leave at **6.4 months**. The first 1–3 months are the most critical window for retention interventions.

### 4. High Support Tickets Correlate with Churn
Churned customers averaged **2× more support tickets** than active ones. Poor support experience is a leading indicator of churn — fast resolution is a retention tool.

### 5. Low Login Frequency = Churn Risk
Churned customers logged in only **1–7 times/month** vs **5–30 times** for active users. Low engagement is the earliest warning signal available.

---

## 💡 Recommendations

1. **Launch an early intervention program** — Flag customers with <5 logins/month in their first 90 days and trigger personalized outreach or onboarding nudges.
2. **Introduce a mid-tier plan** — Create a plan between Basic and Standard to reduce price shock and provide a natural upgrade path.
3. **Improve Basic plan value** — Add 1–2 features currently locked to Standard to reduce "not using enough" churn.
4. **Prioritize support speed** — High ticket volume predicts churn; reducing resolution time directly improves retention.
5. **Run win-back campaigns** — Target churned customers who left due to price with a limited-time discount offer.

---

## 🛠️ Tools Used

- **Python** — pandas, numpy, matplotlib
- **Dataset** — Simulated subscription business data (1,500 customers, 2023–2024)

## 📁 Files

| File | Description |
|---|---|
| `churn_analysis.py` | Full Python analysis + dashboard code |
| `churn_data.csv` | Generated customer dataset |
| `churn_dashboard.png` | Final dashboard image |

---

## ▶️ How to Run

```bash
pip install pandas numpy matplotlib
python churn_analysis.py
```

---

*Submitted as part of the Future Interns Data Science & Analytics Internship — Task 2*

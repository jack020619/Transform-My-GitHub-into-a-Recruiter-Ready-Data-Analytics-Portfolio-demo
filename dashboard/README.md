# Power BI Dashboard

`churn.pbix` (the Power BI report) connects to `data/processed/telco_churn_clean.csv`
and the model's scored output.

Preview:

![Churn dashboard](../assets/dashboard.png)

**Pages**
1. **Executive Summary** — churn rate, revenue at risk, model AUC, retained accounts.
2. **Churn Drivers** — contract type, tenure bands, service add-ons.
3. **At-Risk List** — ranked table the retention team refreshes daily.

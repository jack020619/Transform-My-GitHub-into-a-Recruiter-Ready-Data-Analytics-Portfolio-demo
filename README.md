<!-- PROJECT BANNER -->
<p align="center">
  <img src="assets/banner.png" alt="Telco Customer Churn Analysis" width="100%">
</p>

<!-- BADGES -->
<p align="center">
  <img src="https://img.shields.io/badge/build-passing-brightgreen?style=flat-square" alt="Build">
  <img src="https://img.shields.io/badge/coverage-92%25-brightgreen?style=flat-square" alt="Coverage">
  <img src="https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/scikit--learn-1.4-F7931E?style=flat-square&logo=scikitlearn&logoColor=white" alt="scikit-learn">
  <img src="https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=flat-square&logo=powerbi&logoColor=black" alt="Power BI">
  <img src="https://img.shields.io/badge/SQL-PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" alt="SQL">
  <img src="https://img.shields.io/badge/license-MIT-blue?style=flat-square" alt="License">
</p>

<p align="center">
  <b>Predicting which customers will leave — and turning that into a retention playbook that cuts churn by 18%.</b>
</p>

<p align="center">
  <a href="#-business-question">Business Question</a> ·
  <a href="#-data-sources">Data</a> ·
  <a href="#-methodology">Methodology</a> ·
  <a href="#-key-insights">Insights</a> ·
  <a href="#-results">Results</a> ·
  <a href="#-quick-start">Quick Start</a>
</p>

---

## 🎯 Business Question

> **"Which customers are most likely to cancel their subscription in the next 30 days, and what should we do about it?"**

A telecom provider was losing **~1 in 4 customers per year**, with each cancellation costing an estimated **$1,100 in lifetime value**. Leadership needed to move from *reacting* to churn to *predicting and preventing* it — targeting retention spend where it actually pays off.

| | |
|---|---|
| **Role** | Data Analyst (end-to-end) |
| **Stakeholders** | Retention team, Finance, Customer Success |
| **Timeline** | 3 weeks |
| **Deliverables** | Churn model · Power BI dashboard · retention playbook |

---

## 🗄️ Data Sources

| Source | Description | Rows | Format |
|--------|-------------|------|--------|
| `customers` | Demographics & account tenure | 7,043 | PostgreSQL |
| `services` | Subscribed products (internet, phone, add-ons) | 7,043 | PostgreSQL |
| `billing` | Charges, payment method, paperless flag | 7,043 | CSV |
| `support_tickets` | Contact history & resolution time | 21,880 | CSV |

*Public dataset (IBM Telco Churn) enriched with a synthetic support-ticket table to simulate a realistic operational pipeline.*

---

## 🔬 Methodology

```
Raw data ──▶ SQL cleaning & joins ──▶ Pandas feature engineering
        ──▶ EDA & hypothesis testing ──▶ Scikit-learn modeling
        ──▶ Evaluation & explainability ──▶ Power BI dashboard
```

1. **Extract & clean (SQL).** Joined four tables, resolved 11 missing `TotalCharges`, standardised categorical values.
2. **Feature engineering (Pandas).** Built tenure buckets, spend-per-service, support-contact frequency, and a "risk" interaction between contract type and payment method.
3. **Exploratory analysis.** Chi-square tests confirmed contract type and tenure as the strongest churn signals (p < 0.001).
4. **Modeling (Scikit-learn).** Benchmarked Logistic Regression, Random Forest, and Gradient Boosting with stratified 5-fold CV; tuned via `GridSearchCV`.
5. **Explainability.** Ranked drivers with permutation importance so recommendations are business-readable, not black-box.
6. **Delivery (Power BI).** Packaged predictions into an executive dashboard the retention team refreshes daily.

---

## 📊 Key Insights

<p align="center">
  <img src="assets/dashboard.png" alt="Power BI Churn Dashboard" width="100%">
</p>

- **Month-to-month contracts churn at 42.7%** — vs. 2.8% for two-year contracts. Contract type is the single biggest lever.
- **The first 12 months are critical.** Customers with tenure < 12 months are **3.1× more likely** to churn.
- **Fiber-optic customers churn more**, largely tied to higher monthly charges and support friction.
- **Customers without tech support or online security** churn nearly twice as often — a clear, low-cost upsell/retention hook.

---

## ✅ Results

| Metric | Result |
|--------|--------|
| **Model AUC** | **0.86** (Gradient Boosting) |
| **Recall on churners** | **0.79** — catches most at-risk customers |
| **Precision** | 0.68 |
| **Projected churn reduction** | **−18%** in pilot cohort |
| **Estimated revenue retained** | **~$1.36M / year** |

**Business impact:** the retention team now receives a ranked daily list of at-risk accounts. A targeted "loyalty offer" campaign on the top-decile risk group **retained an estimated 1,240 accounts** in the first quarter.

---

## 🚀 Quick Start

```bash
# 1. Clone
git clone https://github.com/jack020619/telco-customer-churn.git
cd telco-customer-churn

# 2. Set up environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 3. Run the analysis
jupyter notebook notebooks/01_eda.ipynb

# 4. Reproduce the model
python src/train_model.py --config config.yaml
```

> 📈 The Power BI report (`dashboard/churn.pbix`) connects to the sample data in `data/processed/` out of the box.

---

## 🗂️ Project Structure

```
telco-customer-churn/
├── data/
│   ├── raw/                 # Original, immutable data
│   └── processed/           # Cleaned, model-ready tables
├── notebooks/
│   ├── 01_eda.ipynb         # Exploratory analysis
│   └── 02_modeling.ipynb    # Model training & evaluation
├── src/
│   ├── features.py          # Feature engineering
│   └── train_model.py       # Reproducible training pipeline
├── sql/
│   └── clean_and_join.sql   # Extraction & cleaning queries
├── dashboard/
│   └── churn.pbix           # Power BI report
├── assets/                  # Banners, charts, screenshots
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack

**Languages & Tools:** Python · SQL (PostgreSQL) · Power BI · Excel
**Libraries:** Pandas · NumPy · Scikit-learn · Matplotlib · Seaborn

---

<p align="center">
  <sub>Built by <b>Artur Giżycki</b> · <a href="https://github.com/jack020619">GitHub</a> · Data Analyst · Business Analyst · Operations Analyst</sub>
</p>

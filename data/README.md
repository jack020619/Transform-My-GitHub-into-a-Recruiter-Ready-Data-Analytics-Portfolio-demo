# Data

This project uses the public **IBM Telco Customer Churn** dataset (7,043 customers),
enriched with a synthetic `support_tickets` table to simulate a realistic pipeline.

| Folder | Contents |
|--------|----------|
| `raw/` | Original, immutable source files (not tracked in git) |
| `processed/` | Cleaned, model-ready tables produced by `sql/clean_and_join.sql` |

## How to get the data

1. Download the Telco churn CSV from Kaggle: *Telco Customer Churn* (IBM sample).
2. Place it in `data/raw/`.
3. Run the SQL in `sql/clean_and_join.sql` (or the cleaning cells in `notebooks/01_eda.ipynb`)
   to generate `data/processed/telco_churn_clean.csv`.

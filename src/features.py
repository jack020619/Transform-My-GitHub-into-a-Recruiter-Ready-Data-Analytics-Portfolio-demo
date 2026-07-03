"""Feature engineering for the Telco customer-churn model.

Transforms the cleaned customer table into a model-ready feature matrix:
tenure buckets, spend-per-service, support-contact frequency, and a
contract x payment-method risk interaction.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

TENURE_BINS = [0, 12, 24, 48, 72]
TENURE_LABELS = ["0-12m", "12-24m", "24-48m", "48m+"]


def add_tenure_bucket(df: pd.DataFrame) -> pd.DataFrame:
    """Bucket raw tenure (months) into business-friendly bands."""
    df = df.copy()
    df["tenure_bucket"] = pd.cut(
        df["tenure"], bins=TENURE_BINS, labels=TENURE_LABELS, include_lowest=True
    )
    return df


def add_spend_features(df: pd.DataFrame) -> pd.DataFrame:
    """Derive spend-per-service and normalized monthly spend."""
    df = df.copy()
    service_cols = [c for c in df.columns if c.startswith("has_")]
    n_services = df[service_cols].sum(axis=1).replace(0, 1)
    df["spend_per_service"] = df["MonthlyCharges"] / n_services
    df["is_high_spender"] = (df["MonthlyCharges"] > df["MonthlyCharges"].median()).astype(int)
    return df


def add_risk_interaction(df: pd.DataFrame) -> pd.DataFrame:
    """Flag the highest-risk combo: month-to-month + electronic check."""
    df = df.copy()
    df["risk_flag"] = (
        (df["Contract"] == "Month-to-month")
        & (df["PaymentMethod"] == "Electronic check")
    ).astype(int)
    return df


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Full feature pipeline used by both training and inference."""
    return (
        df.pipe(add_tenure_bucket)
        .pipe(add_spend_features)
        .pipe(add_risk_interaction)
    )


if __name__ == "__main__":
    sample = pd.DataFrame(
        {
            "tenure": [2, 40],
            "MonthlyCharges": [85.0, 45.0],
            "Contract": ["Month-to-month", "Two year"],
            "PaymentMethod": ["Electronic check", "Credit card"],
            "has_internet": [1, 1],
            "has_phone": [1, 0],
        }
    )
    print(build_features(sample).T)

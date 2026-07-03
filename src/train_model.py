"""Reproducible training pipeline for the Telco churn model.

Usage:
    python src/train_model.py --config config.yaml
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd
import yaml
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from features import build_features

MODELS = {
    "logistic_regression": LogisticRegression(max_iter=1000),
    "random_forest": RandomForestClassifier(random_state=42),
    "gradient_boosting": GradientBoostingClassifier(random_state=42),
}


def load_config(path: str) -> dict:
    with open(path) as fh:
        return yaml.safe_load(fh)


def build_pipeline(model_name: str, params: dict, cat_cols, num_cols) -> Pipeline:
    pre = ColumnTransformer(
        [
            ("num", StandardScaler(), num_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
        ]
    )
    model = MODELS[model_name].set_params(**params)
    return Pipeline([("pre", pre), ("model", model)])


def main() -> None:
    parser = argparse.ArgumentParser(description="Train the churn model.")
    parser.add_argument("--config", default="config.yaml")
    args = parser.parse_args()

    cfg = load_config(args.config)
    df = pd.read_csv(cfg["data"]["processed_path"])
    df = build_features(df)

    target = cfg["data"]["target"]
    y = (df[target] == "Yes").astype(int)
    X = df.drop(columns=[target])

    cat_cols = X.select_dtypes(include=["object", "category"]).columns.tolist()
    num_cols = X.select_dtypes(include="number").columns.tolist()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=cfg["data"]["test_size"],
        random_state=cfg["data"]["random_state"],
        stratify=y,
    )

    pipe = build_pipeline(
        cfg["model"]["algorithm"], cfg["model"]["params"], cat_cols, num_cols
    )

    cv_auc = cross_val_score(
        pipe, X_train, y_train, cv=cfg["model"]["cv_folds"], scoring="roc_auc"
    ).mean()

    pipe.fit(X_train, y_train)
    test_auc = roc_auc_score(y_test, pipe.predict_proba(X_test)[:, 1])

    metrics = {"cv_auc": round(cv_auc, 3), "test_auc": round(test_auc, 3)}
    print(json.dumps(metrics, indent=2))

    out = Path(cfg["output"]["metrics_path"])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()

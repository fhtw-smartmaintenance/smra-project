"""Feature preparation shared by the notebooks and the dashboard (learned on training data only)."""

from __future__ import annotations

import pandas as pd

TARGET = ("time", "event")


def fit_prepare(train: pd.DataFrame, min_variance: float = 0.01) -> dict:
    """Learn the preprocessing on the training data. Extend this for your dataset!"""
    features = [c for c in train.columns if c not in (*TARGET, "entry") and train[c].nunique() < len(train)]
    categorical = [c for c in features if not pd.api.types.is_numeric_dtype(train[c])]
    numeric = [c for c in features if c not in categorical]
    state = {"numeric": numeric, "categorical": categorical, "medians": train[numeric].median()}
    encoded = _encode(train, state)
    state["columns"] = [c for c in encoded.columns if encoded[c].var() >= min_variance]
    return state


def transform(data: pd.DataFrame, state: dict) -> pd.DataFrame:
    """Apply the learned preprocessing to any data (test, external, dashboard input)."""
    return _encode(data, state).reindex(columns=state["columns"], fill_value=0.0)


def _encode(data: pd.DataFrame, state: dict) -> pd.DataFrame:
    out = data[state["numeric"] + state["categorical"]].copy()
    out[state["numeric"]] = out[state["numeric"]].fillna(state["medians"])
    return pd.get_dummies(out, columns=state["categorical"], drop_first=True, dtype=float)

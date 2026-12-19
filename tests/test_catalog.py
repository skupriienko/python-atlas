"""Offline unit tests for python-atlas catalog."""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent


def test_catalog_csv_schema_and_counts() -> None:
    df = pd.read_csv(ROOT / "Awesome_Python_Learning.csv", sep=";")
    assert list(df.columns) == ["Title", "URL", "Category"]
    assert len(df) >= 1500
    assert df["URL"].dropna().str.startswith("http").all()
    assert df["Category"].nunique() >= 5

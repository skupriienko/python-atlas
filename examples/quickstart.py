"""Runnable offline quickstart for python-atlas."""

from pathlib import Path

import pandas as pd


def load_catalog(csv_path: str | Path) -> pd.DataFrame:
    """Load the semicolon-delimited Python learning resource catalog."""
    return pd.read_csv(csv_path, sep=";")


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    df = load_catalog(root / "Awesome_Python_Learning.csv")
    print(f"Loaded {len(df)} resources across {df['Category'].nunique()} categories.")
    print(df["Category"].value_counts().head(5).to_string())


if __name__ == "__main__":
    main()

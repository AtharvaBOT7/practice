"""
Problem 2 — Deduplication
See README.md for the full task description.

Fill in dedupe() below. Do not change the function name or signature —
the test suite imports it by name.
"""
import pandas as pd


def dedupe(df: pd.DataFrame) -> pd.DataFrame:
    """
    Returns exactly one row per (campaign_name, date), always preferring the
    most complete, most recently ingested version. Use `ingested_at`.
    """
    raise NotImplementedError("TODO: implement dedupe()")


if __name__ == "__main__":
    raw = pd.read_csv("data/performance_with_duplicates.csv")
    out = dedupe(raw)
    print(out.shape)
    print(out.groupby(["campaign_name", "date"]).size().max())  # should print 1

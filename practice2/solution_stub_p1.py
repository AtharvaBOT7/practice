"""
Problem 1 — Schema Consolidation
See README.md for the full task description.

Fill in consolidate() below. Do not change the function name or signature —
the test suite imports it by name.
"""
import pandas as pd


def consolidate(source_a_path: str, source_b_path: str, crosswalk_path: str) -> pd.DataFrame:
    """
    Returns a single unified DataFrame with columns:
        unified_campaign_key, date, source, spend, impressions, clicks
    One row per source per campaign per day (do not aggregate).
    `date` should be a proper datetime (or ISO 'YYYY-MM-DD' string — pick one
    and be consistent).
    `source` should be either "meta" or "tiktok".
    """
    raise NotImplementedError("TODO: implement consolidate()")


if __name__ == "__main__":
    df = consolidate(
        "data/source_a_meta.csv",
        "data/source_b_tiktok.csv",
        "data/campaign_crosswalk.csv",
    )
    print(df.head())
    print(df.shape)

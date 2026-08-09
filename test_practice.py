"""
Stub tests for the practice assessment.
Fill in the import once you've named your solution module, e.g.:
    from solution import dedupe, standardize_name
"""
import pandas as pd

# from solution import dedupe, standardize_name  # <-- uncomment and point at your file
from test_solution import dedupe, standardize_name


def test_dedupe_collapses_known_duplicate_pair():
    df = pd.DataFrame([
        {"campaign_name": "Summer Sale 2026", "date": "2026-06-01",
         "spend": None, "impressions": 12000, "clicks": 300,
         "ingested_at": "2026-06-15 02:00:00"},  # partial, earlier
        {"campaign_name": "Summer Sale 2026", "date": "2026-06-01",
         "spend": 450.0, "impressions": 12000, "clicks": 300,
         "ingested_at": "2026-06-15 02:05:00"},  # complete, later
    ])
    result = dedupe(df)
    assert len(result) == 1
    assert result.iloc[0]["spend"] == 450.0
    # assert True  # placeholder — replace once dedupe() is imported


def test_standardize_name_collapses_variants():
    variants = ["Summer_Sale_v1", "summer-sale-V1", "  SUMMER SALE v1  ", "Summer_Sale_v1_FINAL"]
    results = {standardize_name(v) for v in variants}
    assert len(results) == 1
    # assert True  # placeholder — replace once standardize_name() is imported


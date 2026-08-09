"""
Automated test suite — mirrors the format described in the assessment email.
Run with: pytest test_practice.py -v

These tests check BEHAVIOR (shape, correctness of the numbers, uniqueness),
not exact implementation — there's more than one valid way to pass them.
"""
import pandas as pd
import numpy as np
import sqlite3
import pytest

from solution_stub_p1 import consolidate
from solution_stub_p2 import dedupe
from solution_stub_p3 import standardize_name


# ---------- PROBLEM 1: SCHEMA CONSOLIDATION ----------

@pytest.fixture(scope="module")
def consolidated():
    return consolidate(
        "data/source_a_meta.csv",
        "data/source_b_tiktok.csv",
        "data/campaign_crosswalk.csv",
    )


def test_p1_has_required_columns(consolidated):
    required = {"unified_campaign_key", "date", "source", "spend", "impressions", "clicks"}
    assert required.issubset(set(consolidated.columns))


def test_p1_row_count_matches_both_sources(consolidated):
    a = pd.read_csv("data/source_a_meta.csv")
    b = pd.read_csv("data/source_b_tiktok.csv")
    # one row per source per campaign per day -> no aggregation, no silent drops
    assert len(consolidated) == len(a) + len(b)


def test_p1_source_values_are_clean(consolidated):
    assert set(consolidated["source"].unique()) <= {"meta", "tiktok"}


def test_p1_no_null_unified_key(consolidated):
    assert consolidated["unified_campaign_key"].isna().sum() == 0


def test_p1_tiktok_spend_converted_from_cents(consolidated):
    # spot check: tiktok spend should be in dollars, not cents, after consolidation
    b_raw = pd.read_csv("data/source_b_tiktok.csv")
    expected_dollars = (b_raw["spend_cents"] / 100).round(2)
    tiktok_rows = consolidated[consolidated["source"] == "tiktok"]["spend"].round(2)
    # every tiktok spend value in output should be plausible in dollar range,
    # not in the raw cents range
    assert tiktok_rows.max() < b_raw["spend_cents"].max()
    assert set(tiktok_rows.round(2)).issubset(set(expected_dollars)) or \
        abs(tiktok_rows.sum() - expected_dollars.sum()) < 1.0


# ---------- PROBLEM 2: DEDUPLICATION ----------

@pytest.fixture(scope="module")
def deduped():
    raw = pd.read_csv("data/performance_with_duplicates.csv")
    return dedupe(raw)


def test_p2_exactly_one_row_per_campaign_date(deduped):
    counts = deduped.groupby(["campaign_name", "date"]).size()
    assert counts.max() == 1
    assert counts.min() == 1


def test_p2_no_dropped_pairs(deduped):
    raw = pd.read_csv("data/performance_with_duplicates.csv")
    expected_pairs = raw.groupby(["campaign_name", "date"]).ngroups
    assert len(deduped) == expected_pairs


def test_p2_prefers_complete_rows(deduped):
    # after dedup, impressions/clicks should not be null when a complete
    # duplicate existed for that (campaign, date) pair
    raw = pd.read_csv("data/performance_with_duplicates.csv")
    had_complete_option = raw.dropna(subset=["impressions", "clicks"])
    complete_pairs = set(map(tuple, had_complete_option[["campaign_name", "date"]].values))
    deduped_indexed = deduped.set_index(["campaign_name", "date"])
    for pair in complete_pairs:
        row = deduped_indexed.loc[pair]
        assert not pd.isna(row["impressions"])
        assert not pd.isna(row["clicks"])


# ---------- PROBLEM 3: CREATIVE NAME STANDARDIZATION ----------

def test_p3_collapses_to_five_unique_creatives():
    raw = pd.read_csv("data/creative_names_raw.csv")
    canonical = raw["raw_creative_name"].apply(standardize_name)
    assert canonical.nunique() == 5


def test_p3_is_deterministic_and_lowercase():
    raw = pd.read_csv("data/creative_names_raw.csv")
    canonical = raw["raw_creative_name"].apply(standardize_name)
    assert all(c == c.lower() for c in canonical)
    # same raw name run twice -> same output (pure function, no side effects)
    sample = raw["raw_creative_name"].iloc[0]
    assert standardize_name(sample) == standardize_name(sample)


# ---------- PROBLEM 4: SQL DEBUGGING ----------

def test_p4_fixed_query_matches_true_spend():
    with open("solution_p4.sql") as f:
        fixed_query = f.read()

    conn = sqlite3.connect("data/ads_dashboard.db")
    result = pd.read_sql(fixed_query, conn)

    true_totals = pd.read_sql("""
        SELECT c.campaign_name, ROUND(SUM(p.spend), 2) AS true_spend
        FROM campaigns c
        JOIN ad_performance p ON c.campaign_id = p.campaign_id
        GROUP BY c.campaign_name
    """, conn)
    conn.close()

    result_sorted = result.sort_values("campaign_name").reset_index(drop=True)
    true_sorted = true_totals.sort_values("campaign_name").reset_index(drop=True)

    assert list(result_sorted["campaign_name"]) == list(true_sorted["campaign_name"])
    reported_col = [c for c in result_sorted.columns if c != "campaign_name"][0]
    np.testing.assert_allclose(
        result_sorted[reported_col].values,
        true_sorted["true_spend"].values,
        rtol=1e-6,
    )


# ---------- YOUR OWN TESTS ----------
# The real assessment asks you to write a couple of your own tests too —
# think edge cases: empty input, nulls, type mismatches, a campaign present
# in one source but not the other. Add them below.

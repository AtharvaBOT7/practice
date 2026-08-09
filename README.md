# Practice Assessment — Data Engineer (Ad Performance Data)

Mirrors the format Umbrella Digital described: schema consolidation, dedup,
naming standardization, SQL debugging, plus writing your own tests. Everything
runs locally against the seed data in `data/`. Give yourself **60 minutes**,
timer on, no looking at solutions until you're done or truly stuck.

Suggested budget: ~12 min per coding problem (48 min) + ~12 min for tests.

---

## Problem 1 — Schema Consolidation
Files: `data/source_a_facebook.csv`, `data/source_b_google.csv`, `data/campaign_crosswalk.csv`

Two ad platforms export performance data with different schemas:
- **source_a** (Facebook-style): `campaign_id, campaign_name, spend, impressions, clicks, date` — date as `YYYY-MM-DD`
- **source_b** (Google-style): `camp_id, camp_name, cost_micros, imprs, click_count, report_date` — date as `DD/MM/YYYY`, cost in **micros** (divide by 1,000,000 for dollars), campaign names use spaces instead of underscores

**Task:** Write a function `consolidate(source_a_path, source_b_path, crosswalk_path) -> pd.DataFrame`
that returns a single unified DataFrame with columns:
`unified_campaign_key, date, source, spend, impressions, clicks`
(one row per source per campaign per day — don't aggregate yet, just unify the schema)
using the crosswalk to map both naming conventions to `unified_campaign_key`.

**Watch for:** the two sources don't have identical date ranges/campaigns present every day — don't silently drop unmatched rows without deciding intentionally what to do with them.

---

## Problem 2 — Deduplication
File: `data/performance_with_duplicates.csv`

A pipeline retry bug caused some `(campaign_name, date)` combinations to be
ingested twice. The duplicate isn't always identical to the "real" row — sometimes
it's a partial write (a null metric) that fired before the complete row landed.

**Task:** Write a function `dedupe(df) -> pd.DataFrame` that returns exactly one
row per `(campaign_name, date)`, always preferring the **most complete, most
recently ingested** version. Use the `ingested_at` column.

**Watch for:** "most recent" and "most complete" can disagree on a given pair of duplicate rows — decide a tie-break rule and be able to explain it.

---

## Problem 3 — Creative Name Standardization
File: `data/creative_names_raw.csv`

`raw_creative_name` contains the same underlying creative names in wildly
inconsistent formats (case, delimiters, whitespace, trailing "_FINAL"/"-final" suffixes).

**Task:** Write a function `standardize_name(raw_name: str) -> str` that maps
all variants of the same creative to one canonical form, e.g. all variants of
"Summer Sale v1" (any casing/delimiter/suffix) → `"summer_sale_v1"`.
Apply it to the whole file and report how many unique creatives remain after
standardization.

**Watch for:** don't just `.lower().strip()` — that alone won't collapse `_` vs `-` vs space, or strip the `_FINAL` suffix. Check how many unique names remain; if it doesn't drop meaningfully, your normalization isn't done.

---

## Problem 4 — SQL Debugging
File: `data/ads_dashboard.db` (SQLite), broken query in `broken_report.sql`

The "Spend by Campaign" dashboard tile is reporting numbers that are too high.
`ad_performance` has **one row per campaign per day**. `creatives` has
**multiple rows per campaign** (each campaign runs several creative assets).

**Task:** Run `broken_report.sql` against `data/ads_dashboard.db`, explain in
one or two sentences *why* the numbers are inflated, and write the corrected
query (or corrected pandas equivalent) that reports true spend per campaign.

**Hint (only look if stuck):** compare the row count of a plain `SELECT * FROM ad_performance WHERE campaign_id = 'C3'` against the row count after joining `creatives` for the same campaign.

---

## Problem 5 — Tests
Write at least 2 `pytest` tests total, covering at minimum:
- One test that `dedupe()` collapses a known duplicate pair correctly
- One test that `standardize_name()` collapses at least 3 differently-formatted variants of the same name to the same output

Stub file: `test_practice.py` — fill in the imports once you've named your solution file.

---

## Self-check when you're done
- [ ] Problem 1 output has no unintended row loss (or you can explain the rows you dropped and why)
- [ ] Problem 2 output has exactly one row per `(campaign_name, date)`
- [ ] Problem 3 unique-name count actually dropped substantially from the raw count
- [ ] Problem 4: you can state the fan-out multiplier per campaign and it matches the creative count
- [ ] Tests pass with `pytest test_practice.py -v`

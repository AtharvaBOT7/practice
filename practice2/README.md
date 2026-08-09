# Practice Assessment #2 — Data Engineer (Ad Performance Data)

Mirrors the format Umbrella Digital described: schema consolidation, dedup,
naming standardization, SQL debugging, plus writing your own tests.
Everything runs locally against the seed data in `data/`. Give yourself
**60 minutes**, timer on, no peeking at old chats or old solutions until
you're done or truly stuck.

Suggested budget: ~12 min per coding problem (48 min) + ~12 min for tests.

This is a **fresh** dataset — different platforms, different numbers,
different creative names, different fan-out multiplier than last time. Solve
it cold.

---

## Problem 1 — Schema Consolidation
Files: `data/source_a_meta.csv`, `data/source_b_tiktok.csv`, `data/campaign_crosswalk.csv`

Two ad platforms export performance data with different schemas:
- **source_a** (Meta-style): `campaign_uid, campaign_title, amount_spent, impr_count, click_count, event_date` — date as `MM-DD-YYYY`
- **source_b** (TikTok-style): `id, name, spend_cents, views, taps, dt` — spend in **cents** (divide by 100 for dollars), date as an integer `YYYYMMDD`, campaign names use spaces instead of underscores

**Task:** Implement `consolidate(source_a_path, source_b_path, crosswalk_path) -> pd.DataFrame`
in `solution_stub_p1.py`, returning a single unified DataFrame with columns:
`unified_campaign_key, date, source, spend, impressions, clicks`
(one row per source per campaign per day — don't aggregate yet)
using the crosswalk to map both naming conventions to `unified_campaign_key`.

**Watch for:** the two sources don't have identical date ranges/campaigns present
every day — don't silently drop unmatched rows without deciding intentionally
what to do with them. Also watch the two different date formats and the
cents-vs-dollars mismatch.

---

## Problem 2 — Deduplication
File: `data/performance_with_duplicates.csv`

A pipeline retry bug caused some `(campaign_name, date)` combinations to be
ingested twice. The duplicate isn't always identical to the "real" row —
sometimes it's a partial write (a null metric) that fired before the complete
row landed, and sometimes it's the other way around.

**Task:** Implement `dedupe(df) -> pd.DataFrame` in `solution_stub_p2.py` that
returns exactly one row per `(campaign_name, date)`, always preferring the
**most complete, most recently ingested** version. Use the `ingested_at` column.

**Watch for:** "most recent" and "most complete" can disagree on a given pair
of duplicate rows — decide a tie-break rule and be able to explain it out loud.

---

## Problem 3 — Creative Name Standardization
File: `data/creative_names_raw.csv`

`raw_creative_name` contains the same underlying creative names in wildly
inconsistent formats (case, delimiters, whitespace, trailing "_FINAL" /
"-final" / "_v2" suffixes).

**Task:** Implement `standardize_name(raw_name: str) -> str` in
`solution_stub_p3.py` that maps all variants of the same creative to one
canonical form, e.g. all variants of "Fall Clearance Hero v1" (any
casing/delimiter/suffix) → `"fall_clearance_hero_v1"`. There are **5** true
unique creatives underneath the mess.

**Watch for:** `.lower().strip()` alone won't collapse `_` vs `-` vs space,
or strip trailing suffixes. Check `nunique()` on your output — if it isn't 5,
your normalization isn't done yet.

---

## Problem 4 — SQL Debugging
Files: `data/ads_dashboard.db`, `broken_report.sql`

The "Spend by Campaign" dashboard tile is powered by the query in
`broken_report.sql`. Stakeholders flagged that the numbers look too high
compared to the ad platform's own reporting UI.

**Task:** Find the bug, then write the corrected query into `solution_p4.sql`
(replace the placeholder). The test suite runs `solution_p4.sql` directly
against `data/ads_dashboard.db`.

**Watch for:** how many tables get joined, and whether any of them have more
than one row per campaign. Be ready to explain *why* the numbers were
inflated and by what factor, per campaign — not just that you fixed it.

---

## Writing your own tests
The real assessment asks you to write a couple of your own pytest tests
beyond what's provided. Add them to the bottom of `test_practice.py`.
Think about edge cases: empty input, all-null metrics, a campaign present in
one source but not the other, a creative name that's already canonical.

## Running everything
```bash
pip install pandas pytest
cd practice2
pytest test_practice.py -v
```

## Files
```
practice2/
├── README.md                  (this file)
├── data/
│   ├── source_a_meta.csv
│   ├── source_b_tiktok.csv
│   ├── campaign_crosswalk.csv
│   ├── performance_with_duplicates.csv
│   ├── creative_names_raw.csv
│   └── ads_dashboard.db
├── broken_report.sql           (Problem 4 — the buggy query, read-only reference)
├── solution_p4.sql             (Problem 4 — put your fixed query here)
├── solution_stub_p1.py         (Problem 1 — implement consolidate())
├── solution_stub_p2.py         (Problem 2 — implement dedupe())
├── solution_stub_p3.py         (Problem 3 — implement standardize_name())
└── test_practice.py            (automated grading suite + space for your own tests)
```

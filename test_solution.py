import pandas as pd
import re

def dedupe(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["ingested_at"] = pd.to_datetime(df["ingested_at"])

    # Mark which rows have no missing values in the actual metrics
    df["complete"] = df["spend"].notna() & df["impressions"].notna() & df["clicks"].notna()

    # Sort so the BEST row per (campaign_name, date) key lands LAST:
    # False sorts before True, so incomplete rows come first, complete rows come last.
    # Within the same completeness, earlier ingested_at comes first, later comes last.
    df = df.sort_values(["campaign_name", "date", "complete", "ingested_at"])

    # keep='last' grabs whichever row is at the bottom of each group after sorting —
    # which, because of how we just sorted, is always the complete + most recent one.
    result = df.drop_duplicates(subset=["campaign_name", "date"], keep="last")

    result = result.drop(columns=["complete"]).reset_index(drop=True)
    return result

def standardize_name(raw_name: str) -> str:
    s = raw_name.strip().lower()
    s = re.sub(r"[\s_-]+", "_", s)     # collapse space/underscore/dash into one _
    s = re.sub(r"_final$", "", s)      # strip trailing _final noise
    return s

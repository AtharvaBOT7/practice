"""
Problem 3 — Creative Name Standardization
See README.md for the full task description.

Fill in standardize_name() below. Do not change the function name or
signature — the test suite imports it by name.
"""
import re
import pandas as pd


def standardize_name(raw_name: str) -> str:
    """
    Maps any messy variant of a creative name to one canonical snake_case
    form, e.g. all variants of "Fall Clearance Hero v1" (any casing,
    delimiter, whitespace, or trailing _FINAL/-final/_v2 suffix) should map
    to the same output string.
    """
    raise NotImplementedError("TODO: implement standardize_name()")


if __name__ == "__main__":
    raw = pd.read_csv("data/creative_names_raw.csv")
    raw["canonical"] = raw["raw_creative_name"].apply(standardize_name)
    print("Unique raw names:", raw["raw_creative_name"].nunique())
    print("Unique canonical names:", raw["canonical"].nunique())  # should be 5

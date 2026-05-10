"""
Tests for ap_aging.py — run without Oracle connection.
All tests use sample DataFrames, not live database.
"""

import pandas as pd
from src.ap_aging import aging_summary, holds_summary, top_vendors_by_overdue


def sample_df():
    """Sample DataFrame mimicking Oracle query results."""
    return pd.DataFrame(
        {
            "INVOICE_ID": [
                "AP-2025-00001",
                "AP-2025-00002",
                "AP-2025-00003",
                "AP-2025-00004",
            ],
            "VENDOR_NAME": [
                "Acme Supplies",
                "Global Tech",
                "Delta Components",
                "Acme Supplies",
            ],
            "DUE_DATE": ["2025-01-01", "2025-02-01", "2026-12-01", "2025-01-15"],
            "AMOUNT_USD": [5000.00, 12000.00, 3000.00, 8000.00],
            "HOLD_REASON": ["PRICE_VARIANCE", None, "PO_MISMATCH", None],
            "days_overdue": [90, 60, -30, 85],
            "aging_bucket": ["90+ Days", "31-60 Days", "Current", "61-90 Days"],
        }
    )


def test_aging_summary_columns():
    """aging_summary must return aging_bucket, count, total."""
    result = aging_summary(sample_df())
    assert "aging_bucket" in result.columns
    assert "count" in result.columns
    assert "total" in result.columns


def test_aging_summary_total():
    """Total across all buckets must equal sum of AMOUNT_USD."""
    df = sample_df()
    result = aging_summary(df)
    assert result["total"].sum() == df["AMOUNT_USD"].sum()


def test_holds_summary_excludes_null():
    """holds_summary must only include rows with a HOLD_REASON."""
    result = holds_summary(sample_df())
    assert len(result) == 2  # PRICE_VARIANCE + PO_MISMATCH only


def test_holds_summary_amounts():
    """holds_summary total must equal sum of held invoice amounts."""
    result = holds_summary(sample_df())
    assert result["total"].sum() == 5000.00 + 3000.00


def test_top_vendors():
    """top_vendors_by_overdue must exclude Current bucket."""
    result = top_vendors_by_overdue(sample_df(), n=5)
    # Current bucket (Delta Components, $3000) must be excluded
    vendors = result["VENDOR_NAME"].tolist()
    assert "Delta Components" not in vendors


def test_top_vendors_sorted():
    """Results must be sorted by amount descending."""
    result = top_vendors_by_overdue(sample_df(), n=5)
    amounts = result["AMOUNT_USD"].tolist()
    assert amounts == sorted(amounts, reverse=True)

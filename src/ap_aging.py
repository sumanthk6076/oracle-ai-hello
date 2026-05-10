"""
AP Aging Report — reads Oracle invoices, calculates aging buckets.
"""

import pandas as pd
from src.db_connect import get_connection


def get_aging_report() -> pd.DataFrame:
    """
    Fetches all unpaid invoices from Oracle 23ai.
    Calculates days overdue and assigns aging bucket.

    Returns:
        DataFrame with aging_bucket and days_overdue columns added
    """
    conn = get_connection()
    df = pd.read_sql(
        """
        SELECT
            invoice_id,
            vendor_name,
            invoice_date,
            due_date,
            amount_usd,
            status,
            hold_reason,
            org_id
        FROM ap_invoices
        WHERE status != 'PAID'
        ORDER BY due_date
    """,
        conn,
    )
    conn.close()

    # Calculate days overdue
    # Note: Oracle returns column names in UPPERCASE
    today = pd.Timestamp.today()
    df["days_overdue"] = (today - pd.to_datetime(df["DUE_DATE"])).dt.days

    # Assign aging bucket
    df["aging_bucket"] = df["days_overdue"].apply(_bucket)

    return df


def _bucket(days: int) -> str:
    """Maps days overdue to an aging bucket label."""
    if days <= 0:
        return "Current"
    elif days <= 30:
        return "1-30 Days"
    elif days <= 60:
        return "31-60 Days"
    elif days <= 90:
        return "61-90 Days"
    else:
        return "90+ Days"


def aging_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Summarises aging by bucket — count and total amount.

    Returns:
        DataFrame with aging_bucket, count, total columns
    """
    return (
        df.groupby("aging_bucket")["AMOUNT_USD"]
        .agg(count="count", total="sum")
        .reset_index()
        .sort_values("total", ascending=False)
    )


def holds_summary(df: pd.DataFrame) -> pd.DataFrame:
    """
    Summarises invoices currently on hold by reason.

    Returns:
        DataFrame with hold_reason, count, total columns
    """
    return (
        df[df["HOLD_REASON"].notna()]
        .groupby("HOLD_REASON")["AMOUNT_USD"]
        .agg(count="count", total="sum")
        .reset_index()
        .sort_values("total", ascending=False)
    )


def top_vendors_by_overdue(df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    """
    Returns top N vendors by total overdue amount.
    Excludes Current bucket.
    """
    overdue = df[df["aging_bucket"] != "Current"]
    return (
        overdue.groupby("VENDOR_NAME")["AMOUNT_USD"]
        .sum()
        .sort_values(ascending=False)
        .head(n)
        .reset_index()
    )

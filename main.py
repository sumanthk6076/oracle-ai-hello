"""
oracle-ai-hello — AP Aging Report with AI Narrative
====================================================
Pipeline:
    Oracle 23ai → python-oracledb → pandas → LiteLLM → CFO summary

Usage:
    python main.py

Provider:
    Set MODEL in .env to switch between Ollama, Azure OpenAI, OpenAI.
"""

import time
from src.ap_aging import (
    get_aging_report,
    aging_summary,
    holds_summary,
    top_vendors_by_overdue,
)
from src.ai_summary import summarize_aging, get_provider_info


def main():
    start = time.time()

    # ── STEP 1: Fetch data from Oracle 23ai ──
    print("=" * 55)
    print("oracle-ai-hello — AP Aging Report")
    print("=" * 55)
    print("\n[1/4] Fetching AP invoices from Oracle 23ai...")
    df = get_aging_report()
    print(f"      {len(df)} unpaid invoices loaded")

    # ── STEP 2: Calculate aging ──
    print("\n[2/4] Calculating aging buckets...")
    summary = aging_summary(df)
    holds = holds_summary(df)
    top_vendors = top_vendors_by_overdue(df)

    print("\n── AP AGING SUMMARY ──")
    print(summary.to_string(index=False))

    print("\n── HOLDS BY REASON ──")
    print(holds.to_string(index=False))

    print("\n── TOP 5 VENDORS BY OVERDUE ──")
    print(top_vendors.to_string(index=False))

    # ── STEP 3: Generate AI narrative ──
    print("\n[3/4] Generating CFO narrative...")
    provider = get_provider_info()
    narrative = summarize_aging(summary, holds)

    print("\n── CFO EXECUTIVE SUMMARY ──")
    print(narrative)

    # ── STEP 4: Save outputs ──
    print("\n[4/4] Saving outputs...")
    summary.to_csv("output_aging.csv", index=False)
    holds.to_csv("output_holds.csv", index=False)
    with open("output_summary.txt", "w") as f:
        f.write(f"Provider: {provider['model']}\n\n")
        f.write(narrative)

    elapsed = time.time() - start
    print(f"\n✅ Complete in {elapsed:.1f}s")
    print(f"   Provider: {provider['model']}")
    print(f"   Cost: {provider['cost_per_run']}")
    print("   Outputs: output_aging.csv · output_holds.csv · output_summary.txt")


if __name__ == "__main__":
    main()

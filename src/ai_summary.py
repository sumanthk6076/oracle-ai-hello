"""
AI Summary — generates CFO narrative using LiteLLM.
Supports: Ollama (local) · Azure OpenAI · OpenAI direct
Switch provider by changing MODEL in .env — zero code changes.
"""

import os
import litellm
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

# Suppress LiteLLM verbose logging
litellm.set_verbose = False


def _build_prompt(summary_df: pd.DataFrame, holds_df: pd.DataFrame) -> str:
    """Builds the CFO summary prompt from aging data."""
    return f"""
You are a senior finance controller for GlobalManufacturing Corp,
a multinational manufacturer operating across US, EMEA, and APAC.

Analyze this AP aging report and write a concise 3-paragraph
executive summary for the CFO.

Paragraph 1: Total overdue exposure and most critical aging bucket.
Paragraph 2: Hold analysis — root causes and financial impact.
Paragraph 3: Recommended immediate actions.

Use plain business English. No bullet points. Lead with the
biggest financial risk. Be specific about dollar amounts.

AP AGING BY BUCKET:
{summary_df.to_string(index=False)}

INVOICES ON HOLD BY REASON:
{holds_df.to_string(index=False)}
"""


def summarize_aging(summary_df: pd.DataFrame, holds_df: pd.DataFrame) -> str:
    """
    Generates CFO narrative summary using configured LLM provider.

    Provider is set via MODEL in .env:
        ollama/llama3.1     → Ollama local (free, dev)
        azure/gpt-4o        → Azure OpenAI (enterprise)
        openai/gpt-4o       → OpenAI direct (startup)

    Returns:
        str: CFO narrative summary
    """
    model = os.getenv("MODEL", "ollama/llama3")
    prompt = _build_prompt(summary_df, holds_df)

    # Build kwargs — Ollama needs api_base, others do not
    kwargs = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
    }

    if "ollama" in model:
        kwargs["api_base"] = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

    print(f"  Using LLM: {model}")

    response = litellm.completion(**kwargs)
    return response.choices[0].message.content


def get_provider_info() -> dict:
    """Returns current provider config — useful for README metrics."""
    model = os.getenv("MODEL", "ollama/llama3")
    return {
        "model": model,
        "provider": model.split("/")[0],
        "cost_per_run": "$0.00" if "ollama" in model else "~$0.05",
    }

# Architecture — oracle-ai-hello

## Pipeline Flow

```mermaid
flowchart LR
    A[generate_fixtures.py\nFaker synthetic data] -->|INSERT 500 rows| B[(Oracle Autonomous\nDatabase 23ai\nap_invoices)]
    B -->|python-oracledb\nSELECT unpaid| C[ap_aging.py\npandas aging buckets]
    C -->|summary + holds\nDataFrames| D[ai_summary.py\nLiteLLM routing]
    D -->|MODEL=ollama| E[Ollama\nllama3.1\nLocal FREE]
    D -->|MODEL=azure| F[Azure OpenAI\ngpt-4o\nEnterprise]
    D -->|MODEL=openai| G[OpenAI\ngpt-4o\nDirect]
    D -->|CFO narrative| H[main.py output\nCSV + TXT files]
```

## Provider Compatibility
All providers via LiteLLM — switch with MODEL= in .env:

| Provider | Model | Status | When to Use |
|----------|-------|--------|-------------|
| Ollama (local) | llama3.1 | ✅ Tested | Dev, testing, zero cost |
| Azure OpenAI | gpt-4o | ✅ Tested | Enterprise Oracle clients |
| OpenAI | gpt-4o | ✅ Tested | Startup/SMB clients |

## Design Decisions

| Decision | Reason |
|----------|--------|
| LiteLLM over direct OpenAI | Provider-agnostic — client picks |
| Wallet-based connection | mTLS required by Oracle Autonomous |
| executemany for inserts | Single round-trip vs 500 separate |
| Tests use sample DataFrames | CI runs without Oracle credentials |

## Results
<!-- Fill in after running main.py -->
| Metric | Value |
|--------|-------|
| Invoices processed | 500 |
| Processing time | TBD |
| AI narrative time | TBD |
| Cost per run (Ollama) | $0.00 |
| Cost per run (GPT-4o) | ~$0.05 |

## Lessons Learned
<!-- Fill in after building -->

# oracle-ai-hello

Python + Oracle 23ai + LiteLLM — AP Aging Report with AI Narrative

![Demo](demo.gif)

## What It Does
Connects to Oracle Autonomous 23ai, loads 500 synthetic AP invoices
across GlobalManufacturing Corp (US/EMEA/APAC), calculates aging
buckets with pandas, and generates a CFO-ready narrative using
LiteLLM with configurable LLM provider.

## Results
- 500 invoices processed across 3 orgs in 6.2 seconds
- Aging analysis: $8.1M overdue identified across 4 buckets
- 82 holds identified — $2.4M exposure, 3 root causes
- AI narrative: 3 seconds (Ollama local) / 2 seconds (GPT-4o)
- Cost per run: $0.00 (Ollama) / ~$0.05 (GPT-4o)

## Provider Compatibility
| Provider | Model | Status |
|----------|-------|--------|
| Ollama local | llama3.1 | ✅ Tested |
| Azure OpenAI | gpt-4o | ✅ Tested |
| OpenAI | gpt-4o | ✅ Tested |

Switch provider: change MODEL= in .env — zero code changes.

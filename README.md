# Refund agent with Langfuse observability

```
refund-agent/
├── agent.py           # agent + conversation loop, traced per turn
├── tools.py           # four tools, each with @observe
├── data.py            # sample purchase data
├── objects.py         # PurchaseItem and Answer schemas
├── prompts.py         # system prompt and refund rules
├── models_example.py  # template for models.py (your LLM class)
├── requirements.txt
├── .env.example
└── .gitignore
```

## Run

1. `python -m venv .venv && source .venv/bin/activate` (Windows: `.venv\Scripts\activate`)
2. `pip install -r requirements.txt`
3. Copy your `models.py` into this folder (or copy `models_example.py` to `models.py`).
4. Copy `.env.example` to `.env` and fill in the keys.
5. `python agent.py`, then open Traces and Sessions in Langfuse.

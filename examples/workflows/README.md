# Workflows

Multi-step automation pipelines combining several API calls.

**Save 50%:** `SAAS50` / `MIN50` at [multilogin.com](https://multilogin.com)

| Workflow | Description |
|----------|-------------|
| [`onboarding_check.py`](onboarding_check.py) | Agent + auth + folders + profiles health check |
| [`profile_factory.py`](profile_factory.py) | Bulk-create profiles in a folder |
| [`scrape_and_save.py`](scrape_and_save.py) | Multi-page scrape → JSON output |

## Run

```bash
pip install -r examples/python/requirements.txt
export MLX_EMAIL="your@email.com"
export MLX_PASSWORD="your_password"

python examples/workflows/onboarding_check.py
```

**More scripts:** [t.me/Multilogin_Scripts_Bot](https://t.me/Multilogin_Scripts_Bot)

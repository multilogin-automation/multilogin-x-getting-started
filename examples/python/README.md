# Python Examples

Official-style examples for Multilogin X API automation.

## Setup

```bash
cd examples/python
pip install -r requirements.txt
```

## Sign in

Set credentials via environment variables (never hardcode passwords):

```bash
export MLX_EMAIL="your@email.com"
export MLX_PASSWORD="your_password"
python sign_in.py
```

The script prints:

1. A short-lived sign-in token (~30 minutes)
2. A 24-hour automation token for production workflows

## Next steps

- Read [docs/AUTOMATION.md](../../docs/AUTOMATION.md) for full API workflow
- Use the token to start/stop profiles via the local launcher at `127.0.0.1:45001`

## Official reference

- [Retrieve token with Python (Multilogin)](https://multilogin.com/help/en_US/custom-api-scripts-with-python/retrieve-token-python)

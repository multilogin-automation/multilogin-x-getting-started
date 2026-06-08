# Integrations — CI/CD, Cron, Docker, n8n

Connect Multilogin X automation into your existing infrastructure.

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

---

## Cron / scheduled tasks

```bash
# crontab: daily cookie backup at 2am
0 2 * * * cd /app && MLX_EMAIL=x MLX_PASSWORD=y MLX_PROFILE_ID=z python examples/python/cookie_backup.py
```

Run on a machine with Multilogin Agent always connected.

---

## GitHub Actions (self-hosted runner)

Agent must run on the self-hosted runner machine:

```yaml
name: Multilogin scrape
on:
  schedule:
    - cron: '0 6 * * *'
jobs:
  scrape:
    runs-on: self-hosted
    steps:
      - uses: actions/checkout@v4
      - run: pip install -r examples/python/requirements.txt
      - run: python examples/workflows/scrape_and_save.py
        env:
          MLX_EMAIL: ${{ secrets.MLX_EMAIL }}
          MLX_PASSWORD: ${{ secrets.MLX_PASSWORD }}
          MLX_FOLDER_ID: ${{ secrets.MLX_FOLDER_ID }}
          MLX_PROFILE_ID: ${{ secrets.MLX_PROFILE_ID }}
```

Cloud runners won't work — Agent is local.

---

## Docker note

Multilogin Agent runs on the host OS, not inside typical Docker containers. Pattern:

```
Host: Multilogin Agent + your Python container calling 127.0.0.1:45001
```

Use `network_mode: host` if container must reach agent.

---

## n8n / Make / Zapier

1. **HTTP Request node** → `POST api.multilogin.com/user/signin`
2. **HTTP Request** → start profile via launcher URL
3. **Execute Command** on local machine → your Playwright script
4. **HTTP Request** → stop profile

For no-code start/stop testing, use [Postman](POSTMAN.md) first.

---

## Extend as Python package

```python
# your_project/mlx.py
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent / "vendor/multilogin-x-getting-started/examples/python"))
from mlx_client import *
```

Vendor this repo as submodule:

```bash
git submodule add https://github.com/multilogin-automation/multilogin-x-getting-started.git vendor/mlx
```

---

## TypeScript / Node monorepo

```typescript
import { signIn, startProfile } from "../examples/typescript/mlx_client";
```

See [examples/typescript/](../examples/typescript/).

---

## Monitoring

```bash
# Health check endpoint for your ops dashboard
python examples/workflows/onboarding_check.py | jq '.steps'
```

Alert if `agent` step fails.

[More integration scripts →](https://t.me/Multilogin_Scripts_Bot)

# For Developers — Why This Repo Exists

**Keywords:** multilogin api developer · multilogin python sdk · multilogin automation library · browser automation api · antidetect browser api integration

You found the repo because you need **Multilogin X API integration** that actually runs — not a marketing page. Here's what makes this useful for engineers.

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

---

## What's included

| Asset | Path | Value |
|-------|------|-------|
| **Shared client** | [`mlx_client.py`](../examples/python/mlx_client.py) | 20+ API methods, copy into your project |
| **TypeScript client** | [`mlx_client.ts`](../examples/typescript/mlx_client.ts) | Typed API for Node/Bun/Deno |
| **50+ examples** | [`EXAMPLES-INDEX.md`](EXAMPLES-INDEX.md) | Every endpoint demonstrated |
| **Cheatsheet** | [`API-CHEATSHEET.md`](API-CHEATSHEET.md) | One-page reference |
| **Integrations** | [`INTEGRATIONS.md`](INTEGRATIONS.md) | CI, cron, Docker patterns |

---

## Architecture

```
Your app (Python/JS/TS)
        │
        ▼
  mlx_client (this repo)
        │
   ┌────┴────┐
   ▼         ▼
Cloud API   Local Launcher
api.multilogin.com   127.0.0.1:45001
(sign in, CRUD)      (start/stop browser)
                           │
                           ▼
                    Playwright / Puppeteer / Selenium
```

---

## Integration in 5 minutes

```python
import sys
sys.path.append("path/to/examples/python")
from mlx_client import sign_in, get_automation_token, start_profile, stop_profile

token = get_automation_token(sign_in(email, password))
port = start_profile(token, folder_id, profile_id, automation_type="playwright")
# connect your framework to http://127.0.0.1:{port}
```

---

## Patterns we demonstrate

| Pattern | Script |
|---------|--------|
| Auth + long-lived token | `sign_in.py` |
| CRUD profiles | `create_profile.py`, `clone_profile.py`, `update_profile.py` |
| Launcher lifecycle | `start_stop_profile.py` |
| Cookie persistence | `cookie_backup.py`, `import_cookies.py` |
| Batch / parallel | `batch_launch.py`, `parallel_launch.py` |
| Headless automation | `headless_scrape.py` |
| Health check | `onboarding_check.py` |

---

## Extending the client

Add methods to `mlx_client.py`:

```python
def my_custom_call(token: str, ...) -> dict:
    r = requests.post(f"{MLX_BASE}/your/endpoint", json={...}, headers=auth_headers(token))
    r.raise_for_status()
    return r.json()
```

Follow existing conventions — env vars, JSON stdout, minimal logging.

---

## Production checklist

- [ ] Use **automation token** (not 30-min sign-in token)
- [ ] Store credentials in env / secrets manager
- [ ] Handle 401 with token refresh
- [ ] Never hardcode WebDriver ports
- [ ] Agent must run on same machine as launcher calls
- [ ] Read [BEST-PRACTICES.md](BEST-PRACTICES.md)

---

## Stack compatibility

| Framework | automation_type | Example |
|-----------|-----------------|---------|
| Playwright | `playwright` | `playwright_automation.py` |
| Puppeteer | `puppeteer` | `puppeteer_launch.js` |
| Selenium | `selenium` | `selenium_scrape.py` |
| Postman | — | [POSTMAN.md](POSTMAN.md) |
| cURL | — | [shell/](../examples/shell/) |

[More dev scripts →](https://t.me/Multilogin_Scripts_Bot)

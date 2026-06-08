# Best Practices — Multilogin X Automation

Production patterns for developers and MMO operators.

---

## Authentication

| Do | Don't |
|----|-------|
| Use automation token for scripts > 30 min | Reuse expired sign-in token |
| Store tokens in env / vault | Commit tokens to git |
| Refresh on 401 | Ignore auth errors |

```python
token = get_automation_token(sign_in(email, password), expiration="24h")
```

---

## Agent & launcher

| Do | Don't |
|----|-------|
| Verify agent with `check_agent.py` first | Start profiles when agent is down |
| Use port from API response | Hardcode debugging ports |
| Call `stop_profile` when done | Leave zombie sessions |

---

## Profiles & fingerprints

| Do | Don't |
|----|-------|
| One account per profile | Share profiles across accounts |
| Clone with `clone_profile.py` | Manually copy fingerprints |
| Match proxy geo to account | Random IP every session |

---

## MMO operations

| Do | Don't |
|----|-------|
| Warm up new profiles | Immediate high-risk actions |
| Backup cookies weekly | Lose sessions on profile rebuild |
| Rotate with delays | Launch 50 profiles instantly |
| Use folder organization | Flat list of 100 profiles |

---

## Scraping & automation

| Do | Don't |
|----|-------|
| Respect site ToS and rate limits | Hammer endpoints |
| Use headless for server runs | Run GUI on headless VPS without config |
| Add random delays | Fixed-interval bot patterns |

---

## Team & security

| Do | Don't |
|----|-------|
| Use workspace roles | Share owner password |
| Automation token per integration | One token everywhere |
| Audit profile access | Give everyone admin |

---

## Cost

- Daily automation → SaaS + **`SAAS50`**
- Burst / test → Minutes + **`MIN50`**
- Free community scripts → [Telegram bot](https://t.me/Multilogin_Scripts_Bot)

[BEST-PRACTICES for integrations →](INTEGRATIONS.md)

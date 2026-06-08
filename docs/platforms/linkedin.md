# LinkedIn — Multi-Account & B2B Automation

**Keywords:** linkedin multiple accounts · linkedin automation browser · linkedin antidetect · B2B lead gen multi account · sales navigator multiple accounts

Run multiple LinkedIn accounts for outreach, recruiting, or agency clients without session linking.

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

---

## Use cases

- Sales teams with multiple rep accounts
- Recruiting agencies managing client LinkedIn seats
- B2B lead generation at scale
- Personal brand + company page separation

---

## Profile setup

| Setting | Recommendation |
|---------|----------------|
| Core | **Mimic** (Chromium) |
| OS | Match your real device region |
| Proxy | Residential, stable — same country as account |
| One profile | One LinkedIn login |

---

## Workflow

```bash
# Warm up before sensitive actions
export MLX_FOLDER_ID="..." MLX_PROFILE_ID="..."
python examples/mmo/account_warmup.py

# Automate feed / messaging checks
python examples/python/playwright_automation.py

# End session — backup cookies
python examples/python/cookie_backup.py
```

---

## Ban prevention

- Limit connection requests per day per profile
- Never switch LinkedIn accounts in one browser profile
- Use [profile_rotation.py](../../examples/mmo/profile_rotation.py) with delays ≥ 5 min between accounts
- Keep timezone + language consistent per profile

[MMO Playbook →](../MMO-PLAYBOOK.md) · [Scripts bot →](https://t.me/Multilogin_Scripts_Bot)

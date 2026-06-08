# Amazon Seller — Multiple Accounts with Multilogin X

**Keywords:** amazon seller multiple accounts · amazon seller central automation · multiple amazon stores · antidetect browser amazon · avoid amazon account linking

Run multiple Amazon Seller Central accounts without cross-linking. Each **browser profile** = separate device fingerprint + IP.

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

---

## Why sellers get linked

Amazon detects:
- Shared browser fingerprint (canvas, WebRTC, fonts)
- Same IP across accounts
- Cookie / localStorage leakage between sessions
- Hardware ID patterns

Multilogin X isolates each seller account in its own profile.

---

## Recommended setup

| Setting | Value |
|---------|-------|
| Browser core | **Mimic** (Chromium) |
| OS fingerprint | Match your target marketplace region |
| Proxy | Built-in residential, same country as account |
| One profile | One Seller Central account |

---

## Workflow

```
1. Create profile per seller account     → create_profile.py
2. Assign dedicated proxy + fingerprint
3. Import existing session cookies       → import_cookies.py (if migrating)
4. Launch only one profile at a time per machine (or use team seats)
5. Automate routine checks with Playwright → playwright_automation.py
```

---

## Scripts to use

| Script | Purpose |
|--------|---------|
| [`create_profile.py`](../../examples/python/create_profile.py) | New seller profile |
| [`clone_profile.py`](../../examples/python/clone_profile.py) | Duplicate setup for new marketplace |
| [`cookie_backup.py`](../../examples/python/cookie_backup.py) | Backup Seller Central session |
| [`profile_rotation.py`](../../examples/mmo/profile_rotation.py) | Rotate through seller accounts |
| [`account_warmup.py`](../../examples/mmo/account_warmup.py) | Natural browsing before login |

---

## Best practices

- Never log into two seller accounts in the same profile
- Keep payment/bank info separate per legal entity
- Use consistent timezone + language per profile
- Warm up new profiles before sensitive actions

[MMO Playbook →](../MMO-PLAYBOOK.md) · [More scripts →](https://t.me/Multilogin_Scripts_Bot)

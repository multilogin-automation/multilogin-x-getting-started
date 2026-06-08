# Facebook / Meta — Multi-Account Automation

**Keywords:** facebook multiple accounts · meta business manager multiple accounts · facebook ad account automation · antidetect browser facebook · meta multi accounting

Manage Facebook profiles, Pages, and ad accounts with isolated **antidetect browser** profiles.

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

---

## Common use cases

- Multiple ad accounts for media buying
- Agency managing client Facebook assets
- Page management across brands
- Marketplace / Shop operations

---

## Setup per account

| Component | Recommendation |
|-----------|----------------|
| Core | Mimic or Stealthfox |
| Proxy | Residential, stable, same region as account history |
| Fingerprint | Unique per profile — never reuse |
| Cookies | Export/import for session recovery — [COOKIES.md](../COOKIES.md) |

---

## Automation stack

```bash
# Search existing profiles
python examples/python/search_profiles.py "client-name"

# Launch with Playwright for posting / checking
export MLX_FOLDER_ID="..." MLX_PROFILE_ID="..."
python examples/python/playwright_automation.py
```

For batch operations across many accounts:

```bash
python examples/mmo/profile_rotation.py
```

---

## Ban prevention checklist

- [ ] One Facebook account per browser profile
- [ ] Proxy IP matches account geo history
- [ ] Don't switch profiles mid-session without closing browser
- [ ] Warm up new profiles — [account_warmup.py](../../examples/mmo/account_warmup.py)
- [ ] Backup cookies weekly — [cookie_backup.py](../../examples/python/cookie_backup.py)

[Facebook automation scripts →](https://t.me/Multilogin_Scripts_Bot)

# Twitter / X — Multi-Account Automation

**Keywords:** twitter multiple accounts · X multi account browser · twitter automation antidetect · tweet farming · X account management

Manage multiple Twitter/X accounts for brands, crypto, news, or MMO campaigns with isolated fingerprints.

**Promo:** `MIN50` for Minutes — [multilogin.com](https://multilogin.com)

---

## Architecture

```
Profile 1 + Proxy US  →  @brand_us
Profile 2 + Proxy UK  →  @brand_uk
Profile 3 + Proxy JP  →  @brand_jp
```

---

## Automation entry points

| Task | Script |
|------|--------|
| Open X in isolated session | `start_stop_profile.py` |
| Headless timeline check | `headless_scrape.py` |
| Multi-account rotation | `profile_rotation.py` |
| Bulk profile creation | `profile_factory.py` |

```bash
export MLX_URLS="https://x.com/home,https://x.com/notifications"
python examples/python/headless_scrape.py
```

---

## Agency pattern

1. Folder per client — `create_folder.py`
2. Profiles per X account — `profile_factory.py`
3. VAs get workspace member access — [TEAM-WORKSPACES.md](../TEAM-WORKSPACES.md)

[More X scripts →](https://t.me/Multilogin_Scripts_Bot)

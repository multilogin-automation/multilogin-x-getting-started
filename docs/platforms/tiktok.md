# TikTok — Multi-Account & Automation

**Keywords:** tiktok automation · tiktok multiple accounts · tiktok antidetect browser · tiktok account farming · short video multi account

Scale TikTok operations with isolated browser profiles and API-driven launches.

**Promo:** `MIN50` for Minutes plans — [multilogin.com](https://multilogin.com)

---

## Architecture

```
Profile A (US proxy)  → TikTok account A
Profile B (UK proxy)  → TikTok account B
Profile C (DE proxy)  → TikTok account C
        ↑
   Multilogin API batch launch
```

---

## Quick start

```bash
# Factory: create N profiles in a folder
export MLX_FOLDER_ID="..." MLX_PROFILE_PREFIX="tiktok" MLX_PROFILE_COUNT=10
python examples/workflows/profile_factory.py

# Parallel launch (careful with rate limits)
export MLX_PROFILES='[{"folder_id":"...","profile_id":"..."}]'
python examples/python/parallel_launch.py
```

---

## Mobile vs browser

Multilogin X supports **Android cloud phones** for native app workflows. Browser profiles (Mimic) work for TikTok web and creator tools.

---

## Scripts

| Script | Use |
|--------|-----|
| [`headless_scrape.py`](../../examples/python/headless_scrape.py) | Check pages / stats |
| [`account_warmup.py`](../../examples/mmo/account_warmup.py) | Pre-login browsing |
| [`batch_launch.py`](../../examples/python/batch_launch.py) | Open multiple accounts |

[More TikTok scripts →](https://t.me/Multilogin_Scripts_Bot)

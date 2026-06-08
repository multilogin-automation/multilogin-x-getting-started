# MMO Playbook — Multi-Account Operations with Multilogin X

**Keywords:** MMO multilogin · make money online automation · multi accounting guide · antidetect browser MMO · account farming guide · ban prevention browser

A practical playbook for **make money online (MMO)** operators running multiple accounts across platforms.

**Save 50%:** `SAAS50` (browser) · `MIN50` (minutes) · [multilogin.com](https://multilogin.com)

---

## The MMO stack

```
┌─────────────────────────────────────────────┐
│  Multilogin X Workspace                     │
│  ├── Folder: Amazon                         │
│  │   ├── Profile: seller-us-01               │
│  │   └── Profile: seller-uk-02               │
│  ├── Folder: Social                         │
│  │   ├── Profile: tiktok-01                  │
│  │   └── Profile: facebook-ads-01            │
│  └── Folder: Crypto                         │
│      └── Profile: airdrop-wallet-01          │
└─────────────────────────────────────────────┘
         ↓ API automation (this repo)
   Python / JS / Shell scripts
```

---

## Golden rules (ban prevention)

1. **One account = one profile** — never mix logins
2. **Match proxy to account geo** — IP consistency matters
3. **Warm up new profiles** — [account_warmup.py](../examples/mmo/account_warmup.py)
4. **Backup cookies weekly** — [cookie_backup.py](../examples/python/cookie_backup.py)
5. **Clone instead of rebuild** — [clone_profile.py](../examples/python/clone_profile.py)
6. **Rotate, don't rush** — [profile_rotation.py](../examples/mmo/profile_rotation.py)

---

## Daily operator checklist

```bash
# Morning: health check
python examples/workflows/onboarding_check.py

# Work session: rotate accounts
python examples/mmo/profile_rotation.py

# Evening: backup sessions
python examples/python/cookie_backup.py

# End of day: stop everything
python examples/python/stop_all_profiles.py
```

---

## Platform guides

| Niche | Guide |
|-------|-------|
| Amazon | [amazon-seller.md](platforms/amazon-seller.md) |
| Facebook | [facebook-meta.md](platforms/facebook-meta.md) |
| TikTok | [tiktok.md](platforms/tiktok.md) |
| E-commerce | [ecommerce-dropshipping.md](platforms/ecommerce-dropshipping.md) |
| Affiliate | [affiliate-marketing.md](platforms/affiliate-marketing.md) |
| Google Ads | [google-ads.md](platforms/google-ads.md) |
| Scraping | [web-scraping.md](platforms/web-scraping.md) |
| Crypto | [crypto-airdrop.md](platforms/crypto-airdrop.md) |

---

## Scaling tiers

| Tier | Profiles | Tooling |
|------|----------|---------|
| Solo | 1–10 | Manual + quick scripts |
| Operator | 10–50 | batch_launch, profile_factory |
| Agency | 50+ | parallel_launch, team workspaces, automation token |

---

## Cost optimization

- **Heavy daily use** → SaaS plan + `SAAS50`
- **Burst / testing** → Minutes + `MIN50`
- **Free scripts** → [Telegram bot](https://t.me/Multilogin_Scripts_Bot)

---

## When you get banned anyway

1. Check proxy quality
2. Verify fingerprint wasn't copied wrong
3. Clone profile with fresh fingerprint — don't reuse flagged one
4. Read [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

Comply with platform Terms of Service. This guide covers technical isolation only.

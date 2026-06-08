# Multilogin X — Antidetect Browser Automation Hub

[![Multilogin](https://img.shields.io/badge/Multilogin-X-blue)](https://multilogin.com)
[![Python](https://img.shields.io/badge/Python-API-green)](examples/python/)
[![Playwright](https://img.shields.io/badge/Playwright-automation-purple)](examples/python/playwright_automation.py)
[![Promo](https://img.shields.io/badge/50%25_off-SAAS50-orange)](docs/PROMO-CODES.md)

**The largest open-source Multilogin X starter kit** — 60+ scripts, 15 platform guides, API cheatsheets for **developers**, **automation engineers**, and **MMO operators**.

> Antidetect browser · Multilogin API · Puppeteer · Playwright · Selenium · Python · JavaScript · multi-accounting · browser fingerprint · web scraping · e-commerce automation

**Save 50%:** [`SAAS50`](docs/PROMO-CODES.md) (browser) · [`MIN50`](docs/PROMO-CODES.md) (minutes) · [More scripts on Telegram](https://t.me/Multilogin_Scripts_Bot)

---

## Who is this repo for?

| Audience | What you get |
|----------|--------------|
| **Developers & coders** | Production-ready [`mlx_client`](examples/python/mlx_client.py), 50+ scripts, [API cheatsheet](docs/API-CHEATSHEET.md), [Postman](docs/POSTMAN.md), [TypeScript](examples/typescript/) |
| **MMO / multi-accounting** | [MMO Playbook](docs/MMO-PLAYBOOK.md), [platform guides](docs/platforms/), [MMO scripts](examples/mmo/), cookie backup, profile rotation |
| **Teams & agencies** | [Team workspaces](docs/TEAM-WORKSPACES.md), batch launch, parallel profiles, folder factory |
| **No-code starters** | [Shell/cURL](examples/shell/), [Postman guide](docs/POSTMAN.md), [CLI](docs/CLI.md) |

[→ Full examples index (50+)](docs/EXAMPLES-INDEX.md) · [→ Developer guide](docs/FOR-DEVELOPERS.md) · [→ MMO playbook](docs/MMO-PLAYBOOK.md)

---

## Exclusive Promo Codes — Save 50%

| Product | Code | Discount |
|---------|------|----------|
| **Antidetect Browser** (SaaS) | `SAAS50` | **50% off** |
| **Multilogin Minutes** | `MIN50` | **50% off** |

Apply at checkout on [multilogin.com](https://multilogin.com) · [Scripts & coupons bot →](https://t.me/Multilogin_Scripts_Bot)

---

## Quick Start (3 Steps)

1. **Subscribe** at [multilogin.com](https://multilogin.com) with **`SAAS50`** or **`MIN50`**
2. **Install Agent** — desktop app, wait for Connected status
3. **Run one-command launcher** — `python scripts/auto_everything.py --mode quick --run`

[Detailed guide →](docs/QUICK-START.md) · [Copy-paste recipes →](docs/RECIPES.md) · [Automation launcher →](scripts/README.md)

---

## Platform & MMO Guides

Step-by-step playbooks for real-world multi-accounting workflows:

| Platform / niche | Guide |
|------------------|-------|
| Amazon seller | [amazon-seller.md](docs/platforms/amazon-seller.md) |
| Shopee · Lazada (SEA) | [shopee.md](docs/platforms/shopee.md) · [lazada.md](docs/platforms/lazada.md) |
| Facebook / Meta | [facebook-meta.md](docs/platforms/facebook-meta.md) |
| Instagram | [instagram.md](docs/platforms/instagram.md) |
| TikTok | [tiktok.md](docs/platforms/tiktok.md) |
| Twitter / X | [twitter-x.md](docs/platforms/twitter-x.md) |
| LinkedIn | [linkedin.md](docs/platforms/linkedin.md) |
| Pinterest | [pinterest.md](docs/platforms/pinterest.md) |
| Reddit | [reddit.md](docs/platforms/reddit.md) |
| E-commerce & dropshipping | [ecommerce-dropshipping.md](docs/platforms/ecommerce-dropshipping.md) |
| Affiliate marketing | [affiliate-marketing.md](docs/platforms/affiliate-marketing.md) |
| Google Ads | [google-ads.md](docs/platforms/google-ads.md) |
| Web scraping | [web-scraping.md](docs/platforms/web-scraping.md) |
| Crypto airdrop | [crypto-airdrop.md](docs/platforms/crypto-airdrop.md) |
| Creator agencies | [creator-agency.md](docs/platforms/creator-agency.md) |

[All 15 platform guides →](docs/platforms/README.md) · [vs GoLogin / Dolphin / AdsPower →](docs/COMPARISON.md)

---

## Code Examples — 50+ Scripts

| Stack | Count | Entry point |
|-------|-------|-------------|
| **Python** | 22+ | [`examples/python/`](examples/python/) |
| **JavaScript / Node.js** | 17+ | [`examples/javascript/`](examples/javascript/) |
| **TypeScript** | 3 | [`examples/typescript/`](examples/typescript/) |
| **Shell / cURL** | 6 | [`examples/shell/`](examples/shell/) |
| **MMO workflows** | 5 | [`examples/mmo/`](examples/mmo/) |
| **Pipelines** | 3 | [`examples/workflows/`](examples/workflows/) |

```python
# Start in 30 seconds — Python API client included
from mlx_client import sign_in, start_profile, stop_profile  # SAAS50 @ multilogin.com

token = sign_in(email, password)
port = start_profile(token, folder_id, profile_id, automation_type="playwright")
# connect Playwright / Puppeteer / Selenium to http://127.0.0.1:{port}
stop_profile(token, profile_id)
```

---

## Documentation Map

### For coders
| Doc | Topics |
|-----|--------|
| [FOR-DEVELOPERS.md](docs/FOR-DEVELOPERS.md) | Architecture, patterns, extending the client |
| [ARCHITECTURE.md](docs/ARCHITECTURE.md) | System diagram, deployment patterns |
| [COMPARISON.md](docs/COMPARISON.md) | Multilogin vs GoLogin, Dolphin, AdsPower |
| [API-CHEATSHEET.md](docs/API-CHEATSHEET.md) | Every endpoint, one page |
| [AUTOMATION.md](docs/AUTOMATION.md) | Puppeteer, Playwright, Selenium, Postman |
| [BEST-PRACTICES.md](docs/BEST-PRACTICES.md) | Tokens, proxies, error handling |
| [INTEGRATIONS.md](docs/INTEGRATIONS.md) | CI/CD, n8n, Docker, cron jobs |
| [GLOSSARY.md](docs/GLOSSARY.md) | Antidetect browser, fingerprint, canvas, WebRTC |

### For MMO operators
| Doc | Topics |
|-----|--------|
| [MMO-PLAYBOOK.md](docs/MMO-PLAYBOOK.md) | Multi-accounting strategy, ban prevention |
| [COOKIES.md](docs/COOKIES.md) | Session persistence, backup/restore |
| [Platform guides](docs/platforms/) | Amazon, Facebook, TikTok, affiliate… |
| [MMO scripts](examples/mmo/) | Warmup, rotation, session restore |

### Reference
| Doc | Topics |
|-----|--------|
| [EXAMPLES-INDEX.md](docs/EXAMPLES-INDEX.md) | Every script listed |
| [RECIPES.md](docs/RECIPES.md) | Copy-paste workflows |
| [TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) | 401, agent, WebDriver fixes |
| [FAQ.md](docs/FAQ.md) | Common questions |
| [PROMO-CODES.md](docs/PROMO-CODES.md) | SAAS50 / MIN50 |

---

## Topics & Keywords Covered

This repository helps you with:

**Browser & fingerprint:** antidetect browser · anti-detect browser · browser fingerprint · canvas fingerprint · WebRTC leak · user agent spoofing · Mimic browser · Stealthfox · isolated browser profile

**Automation stack:** Multilogin API · Multilogin X automation · Multilogin Python · Multilogin JavaScript · Multilogin Puppeteer · Multilogin Playwright · Multilogin Selenium · browser automation API · headless browser automation

**Use cases:** multi-accounting · multi accounting browser · multiple accounts same platform · e-commerce automation · dropshipping multiple stores · Amazon seller account · Facebook multiple accounts · TikTok automation · Google Ads accounts · affiliate marketing automation · web scraping antidetect · social media automation · account farming · session management · cookie import export

**Tools:** Postman Multilogin · Multilogin CLI · curl Multilogin API · automation token · residential proxy browser · profile cloning · batch profile launch

[Full keyword index →](docs/KEYWORD-INDEX.md)

---

## Repository Structure

```
multilogin-x-getting-started/
├── examples/
│   ├── python/          # 22+ API & automation scripts
│   ├── javascript/      # 17+ Node.js scripts
│   ├── typescript/      # TypeScript API client
│   ├── mmo/             # MMO-specific workflows
│   ├── workflows/       # Multi-step pipelines
│   ├── shell/           # cURL, zero install
│   └── templates/       # Cookie JSON samples
└── docs/
    ├── platforms/       # 9 platform playbooks
    ├── FOR-DEVELOPERS.md
    ├── MMO-PLAYBOOK.md
    └── …
```

---

## Why bookmark this repo?

- **Copy-paste ready** — not theory slides; runnable scripts with env vars
- **Shared client library** — extend [`mlx_client.py`](examples/python/mlx_client.py) for your product
- **MMO + dev in one place** — platform guides + production API patterns
- **Always growing** — community scripts via [Telegram bot](https://t.me/Multilogin_Scripts_Bot)
- **50% off codes** — `SAAS50` / `MIN50` built into every workflow doc

---

## Quick Links

| | |
|---|---|
| Website | [multilogin.com](https://multilogin.com) |
| Antidetect Browser −50% | **`SAAS50`** |
| Multilogin Minutes −50% | **`MIN50`** |
| Scripts & coupons | [t.me/Multilogin_Scripts_Bot](https://t.me/Multilogin_Scripts_Bot) |
| Official API docs | [multilogin.com/help/api](https://multilogin.com/help/en_US/api) |

---

## Suggested GitHub Topics

Add these topics to your fork for discoverability:

`multilogin` `multilogin-x` `antidetect-browser` `anti-detect-browser` `browser-automation` `multi-accounting` `puppeteer` `playwright` `selenium` `web-scraping` `browser-fingerprint` `python-automation` `javascript-automation` `ecommerce-automation` `affiliate-marketing` `proxy-browser` `mmo` `make-money-online`

---

## Disclaimer

Independent community resource — not affiliated with Multilogin Ltd. Use automation responsibly and comply with platform terms of service. Official support: [multilogin.com/help](https://multilogin.com/help).

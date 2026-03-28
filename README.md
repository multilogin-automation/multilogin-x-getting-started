# Multilogin X — Getting Started Guide

**The fastest path to antidetect browser automation.** Learn how to set up Multilogin X, automate browser profiles, and save **50%** on your subscription with exclusive promo codes.

> Learn the basics of automation in Multilogin. Discover key concepts, benefits, and the best automation method for your needs.

---

## Exclusive Promo Codes — Save 50%

| Product | Promo Code | Discount |
|---------|------------|----------|
| **Antidetect Browser** (SaaS plans) | `SAAS50` | **50% off** |
| **Multilogin Minutes** | `MIN50` | **50% off** |

Apply the code at checkout on [multilogin.com](https://multilogin.com).

[Full promo details →](docs/PROMO-CODES.md)

---

## Scripts Library & Coupon Updates

Get automation scripts, extra coupons, and deal alerts via Telegram:

**👉 [Multilogin Scripts Bot](https://t.me/Multilogin_Scripts_Bot)**

---

## Why Multilogin X?

Multilogin X is a leading **antidetect browser** built for teams and individuals who need to run multiple online identities safely:

- **Isolated browser profiles** — each profile looks like a unique device
- **Fingerprint control** — Mimic (Chromium) and Stealthfox (Firefox) cores
- **Built-in residential proxies** — no third-party setup required
- **Full automation support** — Postman, CLI, Puppeteer, Playwright, Selenium, Python
- **Team collaboration** — roles, permissions, and shared workspaces

---

## Quick Start (3 Steps)

### Step 1 — Sign up & subscribe

1. Create an account at [multilogin.com](https://multilogin.com)
2. Pick a plan that fits your workflow
3. Use **`SAAS50`** or **`MIN50`** at checkout for **50% off**

### Step 2 — Install the Multilogin Agent

The Agent is a background service that launches your browser profiles:

1. Download the **Desktop App** or use the **Web Interface**
2. Log in with your account
3. Do **not** run the legacy agent and desktop app at the same time

### Step 3 — Create your first profile

1. Click **Create profile** in your workspace
2. Configure fingerprint and proxy settings
3. Choose **Mimic** or **Stealthfox**, then **Save & Launch**

[Detailed walkthrough →](docs/QUICK-START.md)

---

## Automation Methods

| Method | Skill level | Best for |
|--------|-------------|----------|
| [Postman](docs/AUTOMATION.md#postman-no-code) | Beginner | Testing API calls without code |
| [CLI](docs/AUTOMATION.md#cli-command-line) | Intermediate | Batch operations from terminal |
| [Script Runner](docs/AUTOMATION.md#script-runner) | Intermediate | Predefined automation scripts |
| [Puppeteer / Playwright / Selenium](docs/AUTOMATION.md#browser-frameworks) | Advanced | Full browser automation |
| [Custom Python](examples/python/) | Advanced | Custom workflows & integrations |

[Full automation guide →](docs/AUTOMATION.md)

---

## Repository Structure

```
multilogin-x-getting-started/
├── README.md                 ← You are here
├── docs/
│   ├── QUICK-START.md        ← Step-by-step onboarding
│   ├── AUTOMATION.md         ← API & automation deep dive
│   ├── PROMO-CODES.md        ← Discount codes & how to apply
│   ├── USE-CASES.md          ← Real-world scenarios
│   └── FAQ.md                ← Common questions
└── examples/
    ├── python/               ← Python API examples
    └── javascript/           ← Node.js / Puppeteer examples
```

---

## Code Examples

### Python — Sign in & get API token

```python
# examples/python/sign_in.py
import hashlib
import requests

MLX_BASE = "https://api.multilogin.com"

def sign_in(email: str, password: str) -> str:
    payload = {
        "email": email,
        "password": hashlib.md5(password.encode()).hexdigest(),
    }
    r = requests.post(f"{MLX_BASE}/user/signin", json=payload)
    r.raise_for_status()
    return r.json()["data"]["token"]
```

See [examples/python/](examples/python/) for the full script.

### JavaScript — Launch profile with Puppeteer

```javascript
// Connect to a running Multilogin profile via remote debugging port
const browser = await puppeteer.connect({
  browserURL: `http://127.0.0.1:${port}`,
  timeout: 10000,
});
```

See [examples/javascript/](examples/javascript/) for the full example.

---

## Official Documentation

| Resource | Link |
|----------|------|
| Quick Start | [multilogin.com/help/start](https://multilogin.com/help/start/multilogin-x-quick-start) |
| Automation FAQ | [multilogin.com/help/automation-faq](https://multilogin.com/help/en_US/automation-faq) |
| API Beginner's Guide | [multilogin.com/help/api-beginners](https://multilogin.com/help/en_US/multilogin-x-api-beginners-guide) |
| API Reference | [multilogin.com/help/api](https://multilogin.com/help/en_US/api) |

---

## Popular Use Cases

- **Multi-accounting** — manage accounts without linking or bans
- **E-commerce & dropshipping** — run multiple stores safely
- **Social media marketing** — scale campaigns across accounts
- **Web scraping** — stable fingerprints for data collection
- **Team workflows** — shared profiles with role-based access

[Explore all use cases →](docs/USE-CASES.md)

---

## Quick Links

| | |
|---|---|
| Website | [multilogin.com](https://multilogin.com) |
| Antidetect Browser −50% | Code **`SAAS50`** |
| Multilogin Minutes −50% | Code **`MIN50`** |
| Scripts & Coupon Bot | [t.me/Multilogin_Scripts_Bot](https://t.me/Multilogin_Scripts_Bot) |

---

## Disclaimer

This repository is an independent community guide. It is not affiliated with Multilogin Ltd. For official support, visit [multilogin.com/help](https://multilogin.com/help).

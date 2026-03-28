# Frequently Asked Questions

---

## General

### What is Multilogin X?

Multilogin X is an antidetect browser platform. It lets you create isolated browser profiles, each with a unique fingerprint, so online platforms treat them as separate users on separate devices.

### Is this repo official?

No. This is an independent community guide. For official support, visit [multilogin.com/help](https://multilogin.com/help).

---

## Promo Codes

### What promo codes are available?

| Code | Product | Discount |
|------|---------|----------|
| `SAAS50` | Antidetect Browser (SaaS) | 50% off |
| `MIN50` | Multilogin Minutes | 50% off |

See [PROMO-CODES.md](PROMO-CODES.md) for details.

### Where do I enter a promo code?

At checkout on [multilogin.com](https://multilogin.com), in the coupon / promo code field.

### Are there more coupons?

Yes — join [Multilogin Scripts Bot](https://t.me/Multilogin_Scripts_Bot) on Telegram for additional deals and scripts.

---

## Setup

### Do I need to install anything?

Yes. Multilogin X requires the **Agent** — a local background service that launches browser profiles. Download it from your Multilogin workspace after subscribing.

### Can I use the web app and desktop app together?

You can use both, but do **not** run the legacy agent and desktop app at the same time.

### What browsers does Multilogin support?

Multilogin provides two custom browser cores:

- **Mimic** — Chromium-based
- **Stealthfox** — Firefox-based

---

## Automation

### Do I need to know how to code?

No. Start with **Postman** (no code) or **CLI** (minimal code). Move to Puppeteer, Playwright, or Python when you need more control.

### Why does my API token expire?

Standard sign-in tokens expire in approximately 30 minutes. For longer sessions, generate an **automation token** with a custom expiration period.

### Can I use local WebDriver?

No. Multilogin requires the **remote WebDriver** provided when you start a profile via the API. Connect to the debugging port returned by the launcher.

### What is the local launcher address?

The Agent runs at `127.0.0.1:45001`. Automation tools send start/stop commands to this endpoint.

---

## Troubleshooting

### I get a 401 Unauthorized error

Your token has expired or is missing. Sign in again via `POST /user/signin` or refresh your automation token.

### My profile won't start

1. Confirm the Agent is running and connected
2. Check that no other agent instance is conflicting
3. Verify your subscription is active
4. Review proxy settings on the profile

### Password not working in API requests

The API expects an **MD5 hash** of your password, not the plain-text password. See [examples/python/sign_in.py](../examples/python/sign_in.py).

---

## Billing

### What's the difference between SaaS plans and Minutes?

- **SaaS plans** — monthly subscription with a set number of profiles and features
- **Minutes** — pay-as-you-go billing based on profile usage time

Use **`SAAS50`** for SaaS plans and **`MIN50`** for Minutes.

---

## Still Need Help?

- Official docs: [multilogin.com/help](https://multilogin.com/help)
- Scripts & coupons: [t.me/Multilogin_Scripts_Bot](https://t.me/Multilogin_Scripts_Bot)

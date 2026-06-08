# Glossary — Antidetect Browser & Multilogin Terms

SEO reference for **browser fingerprinting**, **Multilogin X**, and **multi-accounting** terminology.

---

## A

**Antidetect browser** — Browser software that spoofs or isolates fingerprint signals so each session appears as a unique device. Multilogin X is a leading antidetect browser. [Quick start →](QUICK-START.md)

**Anti-detect browser** — Alternate spelling of antidetect browser.

**Automation token** — Long-lived Multilogin API bearer token with higher rate limits. [Guide →](AUTOMATION.md)

**Agent** — Local Multilogin desktop service at `127.0.0.1:45001` that launches browser profiles.

---

## B

**Browser fingerprint** — Unique combination of canvas, WebGL, fonts, screen size, timezone, and other signals websites use to identify devices.

**Browser profile** — Isolated browser environment in Multilogin with its own fingerprint, cookies, cache, and proxy.

**Batch launch** — Starting multiple profiles programmatically. [Example →](../examples/python/batch_launch.py)

---

## C

**Canvas fingerprint** — HTML5 canvas rendering hash used for device identification. Masked by Multilogin fingerprint flags.

**Cookie import/export** — Moving session cookies between profiles or backups. [Guide →](COOKIES.md)

---

## F

**Fingerprint masking** — Multilogin flags (`audio_masking`, `webrtc_masking`, etc.) that control which signals are spoofed.

---

## H

**Headless automation** — Running browser without visible UI via Playwright/Puppeteer. [Example →](../examples/python/headless_scrape.py)

---

## M

**Mimic** — Multilogin's Chromium-based browser core.

**MMO (Make Money Online)** — Operating multiple online accounts for business. [Playbook →](MMO-PLAYBOOK.md)

**Multi-accounting** — Managing multiple accounts on the same platform without linking. [Use cases →](USE-CASES.md)

**Multilogin API** — REST API at `api.multilogin.com` + local launcher API. [Cheatsheet →](API-CHEATSHEET.md)

**Multilogin Minutes** — Pay-as-you-go billing. Promo: `MIN50`.

---

## P

**Playwright** — Browser automation framework. Connect via `automation_type=playwright`.

**Proxy masking** — Assigning dedicated proxy per profile so IP doesn't leak between accounts.

**Puppeteer** — Node.js Chrome automation. Connect via `automation_type=puppeteer`.

---

## R

**Remote WebDriver** — Required connection mode for Selenium/Puppeteer/Playwright with Multilogin — not local ChromeDriver.

**Residential proxy** — IP from real ISP networks. Multilogin offers built-in residential proxies.

---

## S

**SaaS plan** — Monthly Multilogin subscription. Promo: `SAAS50`.

**Selenium** — Cross-language browser automation. Connect via `automation_type=selenium`.

**Stealthfox** — Multilogin's Firefox-based browser core.

---

## W

**WebRTC leak** — Real IP exposure through WebRTC. Controlled by `webrtc_masking` flag.

**Workspace** — Multilogin cloud container for profiles, folders, and team access.

---

**Save 50%:** `SAAS50` / `MIN50` at [multilogin.com](https://multilogin.com)

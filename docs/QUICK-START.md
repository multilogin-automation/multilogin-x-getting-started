# Multilogin X Quick Start

Get your first browser profile running in three steps.

---

## Prerequisites

- A Multilogin account ([sign up here](https://multilogin.com))
- A supported OS (Windows, macOS, or Linux)
- Stable internet connection

**Tip:** Use promo code **`SAAS50`** or **`MIN50`** at checkout for **50% off**. See [PROMO-CODES.md](PROMO-CODES.md).

---

## Step 1 — Subscribe

1. Visit [multilogin.com/pricing](https://multilogin.com/pricing)
2. Compare plans based on profile count, team size, and automation needs
3. Complete checkout with your promo code
4. Confirm your email if prompted

---

## Step 2 — Install & Connect the Agent

Multilogin X uses a local **Agent** to launch browser profiles. Without it, profiles cannot start.

### Desktop App (recommended)

1. Download the Multilogin desktop app for your OS
2. Install and launch the app
3. Log in with your account credentials
4. Wait until the Agent status shows **Connected**

### Web Interface

1. Open the Multilogin web app in your browser
2. Log in and follow the Agent setup prompts
3. Ensure the legacy agent is **disconnected** if you use the desktop app

> **Important:** Do not run the legacy agent and the desktop app simultaneously.

---

## Step 3 — Create Your First Profile

1. Open your workspace dashboard
2. Click **Create profile**
3. Configure the essentials:

| Setting | Recommendation |
|---------|----------------|
| **Name** | Descriptive label (e.g. `shop-account-01`) |
| **Browser core** | Mimic (Chromium) for most sites; Stealthfox (Firefox) for specific workflows |
| **Proxy** | Built-in residential proxy by location, or your own proxy |
| **OS fingerprint** | Match your target platform expectations |

4. Click **Save**, then **Launch**

Each profile runs in a fully isolated environment. Platforms treat every profile as a separate user on a separate device.

---

## What Happens When You Launch?

```
Your workspace  →  Multilogin Agent  →  Isolated browser session
     (cloud)         (127.0.0.1)         (unique fingerprint + proxy)
```

The Agent listens on `127.0.0.1:45001` for API commands. Automation tools connect through this local endpoint.

---

## Next Steps

| Goal | Go to |
|------|-------|
| Automate with API | [AUTOMATION.md](AUTOMATION.md) |
| Run Python scripts | [examples/python/](../examples/python/) |
| Use Puppeteer | [examples/javascript/](../examples/javascript/) |
| Pick the right workflow | [USE-CASES.md](USE-CASES.md) |
| Troubleshooting | [FAQ.md](FAQ.md) |

---

## Official Resources

- [Multilogin X Quick Start (official)](https://multilogin.com/help/start/multilogin-x-quick-start)
- [System requirements](https://multilogin.com/help/en_US/system-requirements)
- [Creating a profile (official guide)](https://multilogin.com/help/en_US/creating-a-profile)

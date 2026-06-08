# Architecture — Multilogin X Automation System

**Keywords:** multilogin architecture · multilogin api diagram · browser automation architecture · antidetect browser system design

How Multilogin X fits into your automation stack — for developers designing production systems.

---

## System overview

```mermaid
flowchart TB
    subgraph YourApp["Your Application"]
        PY[Python scripts]
        JS[Node.js / TS]
        SH[Shell / cURL]
    end

    subgraph MLXCloud["Multilogin Cloud API"]
        AUTH["/user/signin"]
        CRUD["/profile/create · search · clone"]
        WS["/workspace/folders"]
    end

    subgraph LocalAgent["Local Agent — 127.0.0.1:45001"]
        LAUNCH["/profile/start"]
        STOP["/profile/stop"]
        QUICK["/profile/quick v3"]
        COOK["/cookies/import · export"]
    end

    subgraph Browser["Isolated Browser Session"]
        FP[Unique fingerprint]
        PX[Residential proxy]
        PW[Playwright / Puppeteer / Selenium]
    end

    PY --> AUTH
    JS --> AUTH
    SH --> AUTH
    PY --> CRUD
    PY --> LAUNCH
    JS --> LAUNCH
    LAUNCH --> Browser
    CRUD --> MLXCloud
    AUTH --> MLXCloud
    Browser --> PW
    FP --> Browser
    PX --> Browser
```

---

## Request flow — start profile

```
1. POST api.multilogin.com/user/signin     → bearer token
2. GET  api.multilogin.com/workspace/automation_token  → long-lived token (optional)
3. GET  launcher.../profile/f/{folder}/p/{profile}/start?automation_type=playwright
4. Response: { port: 12345 }
5. playwright.connect_over_cdp("http://127.0.0.1:12345")
6. ... your automation ...
7. GET  launcher.../profile/stop/p/{profile_id}
```

---

## Component responsibilities

| Component | Runs on | Responsibility |
|-----------|---------|----------------|
| Cloud API | Multilogin servers | Auth, profile CRUD, workspace, search |
| Agent | Your machine | Launch/stop browsers, cookies, quick profiles |
| mlx_client | Your code | HTTP wrapper — [mlx_client.py](../examples/python/mlx_client.py) |
| Browser core | Agent | Mimic or Stealthfox isolated session |

---

## Deployment patterns

### Pattern A — Desktop operator (MMO)
```
Windows/Mac laptop
├── Multilogin Desktop App (Agent always on)
└── Python MMO scripts (profile_rotation, warmup)
```

### Pattern B — Developer workstation
```
Dev machine
├── Agent
├── IDE + Playwright tests
└── mlx_client imported as library
```

### Pattern C — Scheduled server (advanced)
```
Self-hosted Linux/Windows server
├── Agent (GUI or headless config)
├── cron / GitHub Actions self-hosted runner
└── headless_scrape.py on schedule
```

See [INTEGRATIONS.md](INTEGRATIONS.md) for CI/cron details.

---

## Data boundaries

| Data | Stays in profile | Syncs to cloud |
|------|------------------|----------------|
| Cookies | ✅ | Via export |
| LocalStorage | ✅ | Profile sync |
| Fingerprint config | ✅ | ✅ |
| Browsing history | ✅ | Optional |
| API tokens | ❌ | Your env vars |

---

## Scaling dimensions

| Scale | Approach |
|-------|----------|
| 1–10 profiles | Manual + basic scripts |
| 10–100 | batch_launch, profile_factory |
| 100+ | parallel_launch, team workspaces, multiple machines |
| Multi-machine | One agent per machine — profiles tied to workspace |

---

## Error handling layers

```
Layer 1: Agent health     → check_agent.py
Layer 2: Auth             → automation token + 401 retry
Layer 3: Profile state    → audit_profiles.py before batch
Layer 4: WebDriver        → dynamic port, never hardcode
```

[BEST-PRACTICES.md](BEST-PRACTICES.md) · [FOR-DEVELOPERS.md](FOR-DEVELOPERS.md)

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

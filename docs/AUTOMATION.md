# Multilogin Automation Guide

Automate browser profiles with the Multilogin API. Choose the method that matches your skill level.

---

## Core Concepts

| Concept | Description |
|---------|-------------|
| **Browser profile** | An isolated browser identity with its own fingerprint, cookies, and proxy |
| **Agent** | Local service (`127.0.0.1:45001`) that starts and stops profiles |
| **API token** | Bearer token for authenticating API requests (expires in ~30 minutes) |
| **Automation token** | Long-lived token with higher rate limits for production workflows |
| **Remote WebDriver** | Required for Selenium, Playwright, and Puppeteer — local WebDriver is not supported |

---

## API Endpoints

| Service | Base URL |
|---------|----------|
| Cloud API | `https://api.multilogin.com` |
| Local launcher | `https://launcher.mlx.yt:45001/api/v2` or `http://127.0.0.1:45001/api/v2` |

### Authentication

```http
POST https://api.multilogin.com/user/signin
Content-Type: application/json

{
  "email": "your@email.com",
  "password": "<md5_hash_of_password>"
}
```

The response contains a `token` in `data.token`. Pass it as:

```http
Authorization: Bearer <token>
```

### Automation token (recommended for production)

```http
GET https://api.multilogin.com/workspace/automation_token?expiration_period=24h
Authorization: Bearer <token>
```

Supported expiration values: `1h`, `3h`, `5h`, `16h`, `24h`, `48h`, `1w`, `2w`, `3w`, `1mo`, `no_exp`.

---

## Postman (No Code)

Best for beginners who want to test API calls visually.

1. Install [Postman](https://www.postman.com/downloads/)
2. Import the official Multilogin API collection
3. Sign in via **POST User Sign In** (password must be MD5-hashed)
4. Save the bearer token to collection variables
5. Test create / start / stop profile requests

[Official Postman setup guide →](https://multilogin.com/help/en_US/getting-started-with-postman)

---

## CLI (Command Line)

Best for scripting repetitive tasks from the terminal.

- Launch profiles in batch
- Manage sessions without a GUI
- Integrate into shell scripts and CI pipelines

[Official CLI guide →](https://multilogin.com/help/en_US/basic-automation-with-cli)

---

## Script Runner

Best for users who want predefined automation without writing full scripts.

Multilogin provides built-in scripts callable through the API. Requires familiarity with available script names but no deep coding knowledge.

[Script runner docs →](https://multilogin.com/help/en_US/script-runner-predefined-scripts)

---

## Browser Frameworks

Best for full browser control and complex workflows.

### Supported frameworks

- **Puppeteer** (Node.js)
- **Playwright** (Node.js / Python)
- **Selenium** (multiple languages)

### Typical flow

```
1. Authenticate  →  get bearer token
2. Start profile →  GET /profile/f/{folder_id}/p/{profile_id}/start?automation_type=puppeteer
3. Connect       →  puppeteer.connect({ browserURL: "http://127.0.0.1:{port}" })
4. Automate      →  navigate, click, scrape, screenshot
5. Stop profile  →  GET /profile/stop
```

> Always use the **remote WebDriver** returned by the launcher. Do not attach a local browser instance.

[Official Puppeteer example →](https://multilogin.com/help/puppeteer-automation-example)

---

## HTTP Status Codes

| Code | Meaning | Action |
|------|---------|--------|
| 200 | Success | Request completed |
| 201 | Created | New resource added |
| 400 | Bad request | Check request body |
| 401 | Unauthorized | Re-authenticate — token expired |
| 403 | Forbidden | Check permissions / workspace access |
| 404 | Not found | Verify profile or folder ID |
| 500 | Server error | Retry or contact support |

---

## Code Examples in This Repo

> **Tip:** Use code `SAAS50` or `MIN50` for 50% off at [multilogin.com](https://multilogin.com). More scripts: [Telegram Bot](https://t.me/Multilogin_Scripts_Bot)

### Python (12 scripts)

| Script | Description |
|--------|-------------|
| [mlx_client.py](../examples/python/mlx_client.py) | Shared API client |
| [check_agent.py](../examples/python/check_agent.py) | Agent health check |
| [sign_in.py](../examples/python/sign_in.py) | Sign in & automation token |
| [list_folders.py](../examples/python/list_folders.py) | List workspace folders |
| [search_profiles.py](../examples/python/search_profiles.py) | Search profiles |
| [create_profile.py](../examples/python/create_profile.py) | Create saved profile |
| [quick_profile.py](../examples/python/quick_profile.py) | One-time quick profile |
| [start_stop_profile.py](../examples/python/start_stop_profile.py) | Start and stop |
| [export_cookies.py](../examples/python/export_cookies.py) | Export cookies |
| [playwright_automation.py](../examples/python/playwright_automation.py) | Playwright |
| [selenium_scrape.py](../examples/python/selenium_scrape.py) | Selenium |
| [batch_launch.py](../examples/python/batch_launch.py) | Batch launcher |

### JavaScript (11 scripts)

| Script | Description |
|--------|-------------|
| [mlx_client.js](../examples/javascript/mlx_client.js) | Shared API client |
| [check_agent.js](../examples/javascript/check_agent.js) | Agent health check |
| [list_folders.js](../examples/javascript/list_folders.js) | List folders |
| [search_profiles.js](../examples/javascript/search_profiles.js) | Search profiles |
| [create_profile.js](../examples/javascript/create_profile.js) | Create profile |
| [quick_profile.js](../examples/javascript/quick_profile.js) | Quick profile |
| [export_cookies.js](../examples/javascript/export_cookies.js) | Export cookies |
| [puppeteer_launch.js](../examples/javascript/puppeteer_launch.js) | Puppeteer |
| [playwright_launch.js](../examples/javascript/playwright_launch.js) | Playwright |
| [stop_profile.js](../examples/javascript/stop_profile.js) | Stop profile |
| [batch_start.js](../examples/javascript/batch_start.js) | Batch launcher |

### Shell

| Script | Description |
|--------|-------------|
| [sign_in.sh](../examples/shell/sign_in.sh) | cURL sign-in |
| [start_profile.sh](../examples/shell/start_profile.sh) | cURL start |
| [quick_profile.sh](../examples/shell/quick_profile.sh) | cURL quick profile |

See also: [API Cheatsheet](API-CHEATSHEET.md) · [Recipes](RECIPES.md) · [Troubleshooting](TROUBLESHOOTING.md)

---

## Security Best Practices

- Never commit credentials or tokens to version control
- Use environment variables for email, password, and tokens
- Prefer automation tokens with appropriate expiration for production
- Rotate tokens regularly
- Restrict API access to team members who need it

---

## Further Reading

- [Automation FAQ (official)](https://multilogin.com/help/en_US/automation-faq)
- [API beginner's guide (official)](https://multilogin.com/help/en_US/multilogin-x-api-beginners-guide)
- [Generate automation tokens with Postman](https://multilogin.com/help/en_US/automation-token)

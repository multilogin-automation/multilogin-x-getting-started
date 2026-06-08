# API Cheatsheet

Quick reference for Multilogin X automation.  
**Save 50%:** `SAAS50` / `MIN50` at [multilogin.com](https://multilogin.com)

---

## Base URLs

| Service | URL |
|---------|-----|
| Cloud API | `https://api.multilogin.com` |
| Launcher v1 | `https://launcher.mlx.yt:45001/api/v1` |
| Launcher v2 | `https://launcher.mlx.yt:45001/api/v2` |
| Launcher v3 | `https://launcher.mlx.yt:45001/api/v3` |
| Local agent | `http://127.0.0.1:45001` |

---

## Authentication

```http
POST /user/signin
{ "email": "you@mail.com", "password": "<md5_hash>" }
→ data.token (expires ~30 min)

GET /workspace/automation_token?expiration_period=24h
Authorization: Bearer <token>
→ data.token (long-lived)
```

---

## Agent

```http
GET /api/v1/version          → check agent is running
```

---

## Workspace

```http
GET  /workspace/folders      → list folders
POST /workspace/folder/create
```

---

## Profiles

```http
POST /profile/search         → find profiles
POST /profile/create         → create saved profile
GET  /api/v2/profile/f/{folder}/p/{profile}/start?automation_type=playwright
GET  /api/v2/profile/stop/p/{profile_id}
POST /api/v3/profile/quick     → one-time profile (not saved)
```

### Automation types

`playwright` · `puppeteer` · `selenium`

---

## Cookies

```http
POST /api/v1/cookies/export  { "profile_id": "..." }
POST /api/v1/cookies/import  { "profile_id": "...", "cookies": [...] }
```

---

## Common Headers

```http
Accept: application/json
Content-Type: application/json
Authorization: Bearer <token>
```

---

## HTTP Codes

| Code | Fix |
|------|-----|
| 401 | Re-sign in or refresh token |
| 400 | Check request body / MD5 password |
| 404 | Verify folder_id / profile_id |
| 500 | Retry; check agent status |

---

## Environment Variables

See [`.env.example`](../.env.example) for full list.

---

## Examples

| Language | Folder |
|----------|--------|
| Python | [examples/python/](../examples/python/) |
| JavaScript | [examples/javascript/](../examples/javascript/) |
| Shell/cURL | [examples/shell/](../examples/shell/) |

**More scripts:** [t.me/Multilogin_Scripts_Bot](https://t.me/Multilogin_Scripts_Bot)

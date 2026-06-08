# Postman Setup Guide

Zero-code API testing with Postman — the easiest way to start Multilogin automation.

**New account?** Use `SAAS50` / `MIN50` for 50% off at [multilogin.com](https://multilogin.com)

---

## Step 1 — Install Postman

Download from [postman.com/downloads](https://www.postman.com/downloads/)

---

## Step 2 — Import API collection

1. Open Postman
2. Import the official **Multilogin API** collection from [multilogin.com/help](https://multilogin.com/help/en_US/getting-started-with-postman)
3. Collections are grouped: Profile Management, Launcher, Profile Access Management

---

## Step 3 — Sign in

1. Go to **Profile Access Management → POST User Sign In**
2. Hash your password with MD5 ([online tool](https://www.md5hashgenerator.com/) or use our [`sign_in.py`](../examples/python/sign_in.py))
3. Send request → copy `data.token`

### Auto-save token (Postman script)

```javascript
const response = pm.response.json();
pm.collectionVariables.set("token", response.data.token);
```

---

## Step 4 — Set bearer auth

Collection → Authorization → Type: **Bearer Token** → Token: `{{token}}`

---

## Step 5 — Try these requests

| Request | Folder | Purpose |
|---------|--------|---------|
| POST Profile Search | Profile Management | Find profile IDs |
| GET Workspace Folders | Workspace | Get folder IDs |
| POST Profile Create | Profile Management | Create profile |
| GET Start Profile | Launcher | Launch browser |
| GET Stop Profile | Launcher | Stop browser |
| POST Quick Profile v3 | Launcher | One-time session |
| GET Automation Token | Profile Access | Long-lived token |

---

## Automation token

For scripts that run hours:

```
GET /workspace/automation_token?expiration_period=24h
```

Values: `1h`, `3h`, `24h`, `48h`, `1w`, `1mo`, `no_exp`

---

## Official guides

- [Set up Postman](https://multilogin.com/help/en_US/getting-started-with-postman)
- [Generate automation tokens](https://multilogin.com/help/en_US/automation-token)
- [Get element IDs](https://multilogin.com/help/get-profile-folder-workspace-ids-postman)

**More scripts:** [t.me/Multilogin_Scripts_Bot](https://t.me/Multilogin_Scripts_Bot)

# Troubleshooting

Common issues when automating Multilogin X.

---

## Agent not reachable

**Symptoms:** Connection refused on `127.0.0.1:45001`, profile won't start.

**Fix:**
1. Open the Multilogin desktop app and wait for **Connected** status
2. Run `python examples/python/check_agent.py` or `node examples/javascript/check_agent.js`
3. Do not run legacy agent and desktop app simultaneously

---

## 401 Unauthorized

**Symptoms:** API returns `401` or "Incorrect JWT token".

**Fix:**
1. Token expired (~30 min) — sign in again
2. Use an [automation token](AUTOMATION.md) for long-running scripts
3. Password must be **MD5-hashed** for sign-in (our examples handle this)

---

## Profile won't start

**Symptoms:** Start request fails or hangs.

**Checklist:**
- [ ] Agent is running (`check_agent.py`)
- [ ] Valid `folder_id` and `profile_id` ([list_folders.py](../examples/python/list_folders.py))
- [ ] Subscription is active
- [ ] Proxy settings on profile are valid
- [ ] Using `/api/v2/profile/.../start` with `automation_type` param

---

## WebDriver / Puppeteer connection fails

**Symptoms:** Script can't connect to browser port.

**Fix:**
1. Always use the **port returned by the API** — never hardcode
2. Use **remote WebDriver** only (not local Chrome)
3. Connect after profile fully starts (add 1–2s delay if needed)
4. Match automation type: `playwright` for Playwright, `puppeteer` for Puppeteer

---

## Wrong password in API

**Symptoms:** Sign-in fails with 400/401.

**Fix:** API expects MD5 hash, not plain text. See [sign_in.py](../examples/python/sign_in.py).

---

## Quick profile closes immediately

Quick profiles are **one-time sessions** — data is not saved after stop. Use [create_profile.py](../examples/python/create_profile.py) for persistent profiles.

---

## Still stuck?

| Resource | Link |
|----------|------|
| Official help | [multilogin.com/help](https://multilogin.com/help) |
| Agent connection fix | [multilogin.com/help](https://multilogin.com/help/en_US/how-to-fix-agent-connection-issues) |
| Scripts & coupons | [t.me/Multilogin_Scripts_Bot](https://t.me/Multilogin_Scripts_Bot) |

**New account?** Use `SAAS50` or `MIN50` for 50% off at [multilogin.com](https://multilogin.com).

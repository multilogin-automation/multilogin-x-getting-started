# Automation Recipes

Copy-paste workflows for common Multilogin X tasks.  
Subscribe with **`SAAS50`** / **`MIN50`** for 50% off at [multilogin.com](https://multilogin.com).

---

## Recipe 1 — First-time API setup

```bash
# 1. Copy env template
cp .env.example .env   # fill in credentials

# 2. Check agent
cd examples/python && pip install -r requirements.txt
python check_agent.py

# 3. Get tokens
python sign_in.py

# 4. Find folder & profile IDs
python list_folders.py
python search_profiles.py
```

---

## Recipe 2 — Screenshot with Playwright

```bash
export MLX_FOLDER_ID="your-folder-uuid"
export MLX_PROFILE_ID="your-profile-uuid"
python playwright_automation.py
# → saves example.png
```

---

## Recipe 3 — Quick test (no saved profile)

```bash
python quick_profile.py
# Opens a one-time Mimic profile — great for testing before subscribing
```

---

## Recipe 4 — Create profile → automate → stop

```bash
export MLX_FOLDER_ID="your-folder-uuid"
export MLX_PROFILE_NAME="shop-01"
python create_profile.py          # copy profile id from response

export MLX_PROFILE_ID="new-profile-uuid"
python start_stop_profile.py
```

---

## Recipe 5 — Batch launch 10 profiles

```bash
export MLX_PROFILES='[
  {"folder_id":"f1","profile_id":"p1"},
  {"folder_id":"f1","profile_id":"p2"}
]'
python batch_launch.py
```

---

## Recipe 6 — Export cookies for backup

```bash
export MLX_PROFILE_ID="profile-uuid"
python export_cookies.py
```

---

## Recipe 7 — cURL only (no Python/Node)

```bash
cd examples/shell
export MLX_EMAIL="you@mail.com"
export MLX_PASSWORD="secret"
bash sign_in.sh                   # copy token

export MLX_TOKEN="bearer-token"
bash quick_profile.sh
```

---

## Recipe 8 — JavaScript Puppeteer pipeline

```bash
cd examples/javascript && npm install
npm run puppeteer
npm run playwright
npm run batch
```

---

## Need more?

- [API Cheatsheet](API-CHEATSHEET.md) — endpoint reference
- [Troubleshooting](TROUBLESHOOTING.md) — fix common errors
- [Telegram Bot](https://t.me/Multilogin_Scripts_Bot) — extra scripts & coupons

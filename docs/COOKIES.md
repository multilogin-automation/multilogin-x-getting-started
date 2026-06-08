# Cookie Management

Import, export, and backup cookies for Multilogin profiles.

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

---

## Export cookies

```bash
export MLX_PROFILE_ID="profile-uuid"
python examples/python/cookie_backup.py
# → cookies_<id>.json
```

Or:

```bash
python examples/python/export_cookies.py
npm run cookies   # JavaScript
```

---

## Import cookies

1. Edit [`examples/templates/cookies.sample.json`](../examples/templates/cookies.sample.json)
2. Run:

```bash
python examples/python/import_cookies.py my_cookies.json
```

API endpoint: `POST /api/v1/cookies/import`

---

## Backup & restore workflow

```bash
# Backup
python examples/python/cookie_backup.py backup.json

# Later — restore to same or cloned profile
export MLX_PROFILE_ID="target-profile-uuid"
python examples/python/import_cookies.py backup.json
```

Clone a profile with cookies included: [`clone_profile.py`](../examples/python/clone_profile.py)

---

## Use cases

- Migrate sessions between profiles
- Share login state across team (carefully)
- Recover after profile recreation

**More scripts:** [t.me/Multilogin_Scripts_Bot](https://t.me/Multilogin_Scripts_Bot)

# Lazada — Multi-Seller Account Management

**Keywords:** lazada multiple seller accounts · lazada seller center automation · lazada antidetect · lazada multi shop · lazada MMO

Manage multiple Lazada seller accounts across Southeast Asia with isolated browser environments.

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

---

## Setup per seller account

1. Create dedicated profile — `create_profile.py`
2. Assign **residential proxy** matching seller registration country
3. Import existing seller session — `import_cookies.py`
4. Never overlap login between shops in same profile

---

## Bulk shop onboarding

```bash
export MLX_FOLDER_ID="lazada-folder-uuid"
export MLX_PROFILE_PREFIX="lazada-shop" MLX_PROFILE_COUNT=8
python examples/workflows/profile_factory.py
```

---

## Daily operator routine

```bash
python examples/workflows/onboarding_check.py
python examples/mmo/audit_profiles.py
python examples/mmo/profile_rotation.py
python examples/python/stop_all_profiles.py
```

[Shopee guide →](shopee.md) · [MMO Playbook →](../MMO-PLAYBOOK.md)

[More Lazada scripts →](https://t.me/Multilogin_Scripts_Bot)

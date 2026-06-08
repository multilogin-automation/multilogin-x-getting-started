# E-commerce & Dropshipping — Multi-Store Automation

**Keywords:** dropshipping multiple stores · shopify multiple accounts · ebay multiple accounts · ecommerce automation browser · etsy seller multiple accounts

Run Shopify, WooCommerce, eBay, Etsy, and marketplace seller accounts from one automation stack.

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

---

## One store = one profile

| Platform | Profile strategy |
|----------|------------------|
| Shopify | 1 profile per store admin |
| eBay | 1 profile per seller account |
| Etsy | 1 profile per shop |
| Amazon | See [amazon-seller.md](amazon-seller.md) |

---

## Bulk store onboarding

```bash
# 1. Create folder for client
export MLX_FOLDER_NAME="client-stores"
python examples/python/create_folder.py

# 2. Create 5 store profiles
export MLX_PROFILE_PREFIX="store" MLX_PROFILE_COUNT=5
python examples/workflows/profile_factory.py

# 3. Clone winning config to new stores
python examples/python/clone_profile.py
```

---

## Order / inventory automation

Connect Playwright or Selenium to Multilogin profiles for:
- Dashboard monitoring
- Price checks
- Listing uploads
- Message center automation

Entry: [`playwright_automation.py`](../../examples/python/playwright_automation.py)

---

## Team workflow

Agencies use [team workspaces](../TEAM-WORKSPACES.md) — assign profiles to VAs without sharing passwords.

[Scripts bot →](https://t.me/Multilogin_Scripts_Bot)

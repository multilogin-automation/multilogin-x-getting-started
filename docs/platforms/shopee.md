# Shopee — Multi-Shop Seller Automation

**Keywords:** shopee multiple shops · shopee seller account · shopee antidetect browser · shopee multi store · southeast asia ecommerce automation

Operate multiple Shopee seller shops across SEA markets without account association.

**Save 50%:** `MIN50` or `SAAS50` — [multilogin.com](https://multilogin.com)

---

## Regional setup

| Market | Proxy | OS fingerprint |
|--------|-------|----------------|
| Vietnam | VN residential | Windows / Android |
| Thailand | TH residential | Windows |
| Indonesia | ID residential | Windows |
| Philippines | PH residential | Windows |

One **Multilogin profile** per Shopee seller account per region.

---

## Seller workflow

```bash
# Folder per market
export MLX_FOLDER_NAME="shopee-vn"
python examples/python/create_folder.py

# Create seller profiles
export MLX_PROFILE_PREFIX="shopee-vn" MLX_PROFILE_COUNT=5
python examples/workflows/profile_factory.py

# Seller Central session backup
python examples/python/cookie_backup.py
```

---

## Automation ideas

- Order notification monitoring — Playwright
- Inventory dashboard checks — `headless_scrape.py`
- Multi-shop rotation — `profile_rotation.py`

Also see: [Lazada guide](lazada.md) · [E-commerce guide](ecommerce-dropshipping.md)

[Shopee scripts →](https://t.me/Multilogin_Scripts_Bot)

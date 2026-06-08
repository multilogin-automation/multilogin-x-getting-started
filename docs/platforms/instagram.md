# Instagram — Multi-Account Management

**Keywords:** instagram multiple accounts · instagram automation browser · instagram antidetect · IG multi accounting · instagram agency accounts

Scale Instagram operations for e-commerce, influencers, and SMM agencies.

**Save 50%:** `SAAS50` at [multilogin.com](https://multilogin.com)

---

## Common workflows

- Multiple brand IG accounts
- Dropshipping product pages
- Influencer outreach accounts
- Reels / content testing accounts

---

## Recommended stack

| Component | Choice |
|-----------|--------|
| Browser | Mimic (mobile web workflows → consider Android cloud phones in Multilogin) |
| Proxy | Residential, geo-stable |
| Session | Cookie backup daily — [COOKIES.md](../COOKIES.md) |

---

## Scripts

```bash
# Create 10 IG profiles in one folder
export MLX_FOLDER_ID="..." MLX_PROFILE_PREFIX="ig" MLX_PROFILE_COUNT=10
python examples/workflows/profile_factory.py

# Warm up before posting
python examples/mmo/account_warmup.py

# Rotate through accounts for engagement
python examples/mmo/profile_rotation.py
```

Related: [Facebook / Meta guide](facebook-meta.md) (Meta ecosystem)

[Instagram scripts →](https://t.me/Multilogin_Scripts_Bot)

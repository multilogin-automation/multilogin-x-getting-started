# Web Scraping with Antidetect Browser

**Keywords:** web scraping antidetect · scrape without getting blocked · headless browser scraping · puppeteer antidetect · playwright scraping multilogin

Collect data at scale using Multilogin X profiles — stable fingerprints, rotating proxies, no local browser leaks.

**Save 50%:** `MIN50` (Minutes) for variable scrape workloads — [multilogin.com](https://multilogin.com)

---

## Why regular headless Chrome fails

Sites detect:
- `navigator.webdriver` flag
- Headless Chrome fingerprint
- Datacenter IP patterns
- Request rate from same fingerprint

Multilogin Mimic/Stealthfox + residential proxy solves fingerprint + IP.

---

## Scraping patterns in this repo

| Script | Pattern |
|--------|---------|
| [`selenium_scrape.py`](../../examples/python/selenium_scrape.py) | Selenium + Remote WebDriver |
| [`headless_scrape.py`](../../examples/python/headless_scrape.py) | Headless Playwright, multi-URL |
| [`parallel_launch.py`](../../examples/python/parallel_launch.py) | Concurrent profile scraping |
| [`scrape_and_save.py`](../../examples/workflows/scrape_and_save.py) | Pipeline → JSON output |

---

## Code pattern

```python
port = start_profile(token, folder_id, profile_id, "playwright", headless=True)
browser = pw.chromium.connect_over_cdp(f"http://127.0.0.1:{port}")
page = browser.contexts[0].new_page()
page.goto(target_url)
data = page.content()
stop_profile(token, profile_id)
```

---

## Best practices

- Rotate profiles, not just IPs
- Respect robots.txt and site ToS
- Add delays — [`account_warmup.py`](../../examples/mmo/account_warmup.py) pattern
- Use automation token for long runs — [AUTOMATION.md](../AUTOMATION.md)

[Scraping scripts →](https://t.me/Multilogin_Scripts_Bot)

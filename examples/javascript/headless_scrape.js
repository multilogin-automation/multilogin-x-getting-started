/**
 * Headless multi-URL scrape with Playwright.
 * Subscribe: SAAS50 at https://multilogin.com
 */

const { chromium } = require("playwright");
const { startProfile, stopProfile, tokenFromEnv } = require("./mlx_client");

async function main() {
  const folderId = process.env.MLX_FOLDER_ID || "";
  const profileId = process.env.MLX_PROFILE_ID || "";
  const urls = (process.env.MLX_URLS || "https://multilogin.com").split(",");
  if (!folderId || !profileId) process.exit(1);

  const token = await tokenFromEnv();
  const port = await startProfile(token, folderId, profileId, "playwright", true);
  const browser = await chromium.connectOverCDP(`http://127.0.0.1:${port}`, { timeout: 10000 });
  const page = await browser.contexts()[0].newPage();
  const results = [];

  for (const url of urls) {
    const u = url.trim();
    if (!u) continue;
    await page.goto(u, { timeout: 30000 });
    results.push({ url: u, title: await page.title() });
  }

  await page.close();
  await browser.close();
  await stopProfile(token, profileId);
  process.stdout.write(JSON.stringify({ pages: results.length, results }, null, 2));
}

main().catch(() => process.exit(1));

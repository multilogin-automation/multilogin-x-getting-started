/**
 * Automate a Mimic profile with Playwright.
 *
 * Promo: MIN50 for Minutes plans — https://multilogin.com
 * More scripts: https://t.me/Multilogin_Scripts_Bot
 *
 * Usage:
 *   set MLX_EMAIL=your@email.com
 *   set MLX_PASSWORD=your_password
 *   set MLX_FOLDER_ID=folder-uuid
 *   set MLX_PROFILE_ID=profile-uuid
 *   node playwright_launch.js
 */

const { chromium } = require("playwright");
const { startProfile, stopProfile, tokenFromEnv } = require("./mlx_client");

async function main() {
  const folderId = process.env.MLX_FOLDER_ID || "";
  const profileId = process.env.MLX_PROFILE_ID || "";
  if (!folderId || !profileId) process.exit(1);

  const token = await tokenFromEnv();
  const port = await startProfile(token, folderId, profileId, "playwright");

  const browser = await chromium.connectOverCDP(`http://127.0.0.1:${port}`, { timeout: 10000 });
  const page = await browser.contexts()[0].newPage();
  await page.goto("https://multilogin.com/");
  await page.screenshot({ path: "example.png" });
  await page.close();
  await browser.close();
  await stopProfile(token, profileId);

  process.stdout.write(JSON.stringify({ status: "ok", screenshot: "example.png" }, null, 2));
}

main().catch(() => process.exit(1));

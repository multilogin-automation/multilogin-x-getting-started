/**
 * Launch a profile and take a screenshot with Puppeteer.
 *
 * Save 50%: SAAS50 at https://multilogin.com
 *
 * Usage:
 *   set MLX_EMAIL=your@email.com
 *   set MLX_PASSWORD=your_password
 *   set MLX_FOLDER_ID=folder-uuid
 *   set MLX_PROFILE_ID=profile-uuid
 *   node puppeteer_launch.js
 */

const puppeteer = require("puppeteer-core");
const { startProfile, stopProfile, tokenFromEnv } = require("./mlx_client");

async function main() {
  const folderId = process.env.MLX_FOLDER_ID || "";
  const profileId = process.env.MLX_PROFILE_ID || "";
  if (!folderId || !profileId) process.exit(1);

  const token = await tokenFromEnv();
  const port = await startProfile(token, folderId, profileId, "puppeteer");

  const browser = await puppeteer.connect({
    browserURL: `http://127.0.0.1:${port}`,
    timeout: 10000,
  });

  const page = await browser.newPage();
  await page.goto("https://multilogin.com/");
  await page.screenshot({ path: "example.png" });
  await page.close();
  await browser.disconnect();
  await stopProfile(token, profileId);

  process.stdout.write(JSON.stringify({ status: "ok", screenshot: "example.png" }, null, 2));
}

main().catch(() => process.exit(1));

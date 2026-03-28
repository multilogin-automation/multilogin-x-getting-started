/**
 * Multilogin X — Start a profile and connect Puppeteer.
 *
 * Based on the official Multilogin Puppeteer example:
 * https://multilogin.com/help/puppeteer-automation-example
 *
 * Prerequisites:
 *   - Multilogin Agent running and connected
 *   - npm install in this directory
 *   - Environment variables set (see below)
 *
 * Usage:
 *   set MLX_EMAIL=your@email.com
 *   set MLX_PASSWORD=your_password
 *   set MLX_FOLDER_ID=your_folder_uuid
 *   set MLX_PROFILE_ID=your_profile_uuid
 *   node puppeteer_launch.js
 */

const crypto = require("crypto");
const axios = require("axios");
const puppeteer = require("puppeteer-core");

const MLX_BASE = "https://api.multilogin.com";
const LAUNCHER = "https://launcher.mlx.yt:45001/api/v2";

const EMAIL = process.env.MLX_EMAIL || "";
const PASSWORD = process.env.MLX_PASSWORD || "";
const FOLDER_ID = process.env.MLX_FOLDER_ID || "";
const PROFILE_ID = process.env.MLX_PROFILE_ID || "";

const HEADERS = { Accept: "application/json" };

function md5(text) {
  return crypto.createHash("md5").update(text).digest("hex");
}

async function getToken() {
  const response = await axios.post(
    `${MLX_BASE}/user/signin`,
    { email: EMAIL, password: md5(PASSWORD) },
    { headers: HEADERS }
  );
  return response.data.data.token;
}

async function startProfile(token) {
  const url =
    `${LAUNCHER}/profile/f/${FOLDER_ID}/p/${PROFILE_ID}/start` +
    `?automation_type=puppeteer&headless_mode=false`;

  const response = await axios.get(url, {
    headers: { ...HEADERS, Authorization: `Bearer ${token}` },
  });
  return response.data.data.port;
}

async function main() {
  if (!EMAIL || !PASSWORD || !FOLDER_ID || !PROFILE_ID) {
    process.exit(1);
  }

  const token = await getToken();
  const port = await startProfile(token);

  const browser = await puppeteer.connect({
    browserURL: `http://127.0.0.1:${port}`,
    timeout: 10000,
  });

  const page = await browser.newPage();
  await page.goto("https://multilogin.com/");
  await page.screenshot({ path: "example.png" });

  await page.close();
  await browser.disconnect();
}

main().catch(() => process.exit(1));

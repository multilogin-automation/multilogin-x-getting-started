/**
 * Clone a profile. Save 50%: SAAS50 — https://multilogin.com
 */

const { cloneProfile, tokenFromEnv } = require("./mlx_client");

async function main() {
  const src = process.env.MLX_PROFILE_ID || "";
  const folder = process.env.MLX_FOLDER_ID || "";
  const name = process.env.MLX_PROFILE_NAME || "cloned-profile";
  if (!src || !folder) process.exit(1);

  const result = await cloneProfile(await tokenFromEnv(), src, name, folder);
  process.stdout.write(JSON.stringify(result, null, 2));
}

main().catch(() => process.exit(1));

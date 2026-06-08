/**
 * Create a browser profile via API.
 * Save 50%: SAAS50 at https://multilogin.com
 */

const { createProfile, tokenFromEnv } = require("./mlx_client");

async function main() {
  const folderId = process.env.MLX_FOLDER_ID || "";
  const name = process.env.MLX_PROFILE_NAME || "api-profile";
  if (!folderId) process.exit(1);

  const result = await createProfile(await tokenFromEnv(), name, folderId);
  process.stdout.write(JSON.stringify(result, null, 2));
}

main().catch(() => process.exit(1));

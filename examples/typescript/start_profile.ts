/**
 * Start & stop profile — TypeScript example
 * Save 50%: SAAS50 — https://multilogin.com
 */

import { startProfile, stopProfile, tokenFromEnv } from "./mlx_client";

async function main() {
  const folderId = process.env.MLX_FOLDER_ID ?? "";
  const profileId = process.env.MLX_PROFILE_ID ?? "";
  if (!folderId || !profileId) process.exit(1);

  const token = await tokenFromEnv();
  const port = await startProfile(token, folderId, profileId);
  await new Promise((r) => setTimeout(r, 3000));
  await stopProfile(token, profileId);
  console.log(JSON.stringify({ status: "ok", port, profile_id: profileId }, null, 2));
}

main().catch(() => process.exit(1));

/**
 * Sign in — TypeScript example
 * More scripts: https://t.me/Multilogin_Scripts_Bot
 */

import { getAutomationToken, signIn } from "./mlx_client";

async function main() {
  const email = process.env.MLX_EMAIL ?? "";
  const password = process.env.MLX_PASSWORD ?? "";
  if (!email || !password) process.exit(1);

  const token = await signIn(email, password);
  const auto = await getAutomationToken(token);
  console.log(JSON.stringify({ sign_in_token: token, automation_token: auto }, null, 2));
}

main().catch(() => process.exit(1));

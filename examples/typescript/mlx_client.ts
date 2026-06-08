/**
 * Multilogin X API client — TypeScript
 * Save 50%: SAAS50 / MIN50 — https://multilogin.com
 */

import crypto from "crypto";

export const MLX_BASE = "https://api.multilogin.com";
export const MLX_LAUNCHER_V1 = "https://launcher.mlx.yt:45001/api/v1";
export const MLX_LAUNCHER = "https://launcher.mlx.yt:45001/api/v2";
export const MLX_LAUNCHER_V3 = "https://launcher.mlx.yt:45001/api/v3";

const HEADERS = { Accept: "application/json", "Content-Type": "application/json" };

function md5(text: string): string {
  return crypto.createHash("md5").update(text).digest("hex");
}

function bearer(token: string) {
  return { ...HEADERS, Authorization: `Bearer ${token}` };
}

export async function signIn(email: string, password: string): Promise<string> {
  const res = await fetch(`${MLX_BASE}/user/signin`, {
    method: "POST",
    headers: HEADERS,
    body: JSON.stringify({ email, password: md5(password) }),
  });
  if (!res.ok) throw new Error(`Sign-in failed: ${res.status}`);
  const data = await res.json();
  return data.data.token;
}

export async function getAutomationToken(bearerToken: string, expiration = "24h"): Promise<string> {
  const url = new URL(`${MLX_BASE}/workspace/automation_token`);
  url.searchParams.set("expiration_period", expiration);
  const res = await fetch(url, { headers: bearer(bearerToken) });
  if (!res.ok) throw new Error(`Automation token failed: ${res.status}`);
  const data = await res.json();
  return data.data.token;
}

export async function searchProfiles(token: string, searchText = "", limit = 10) {
  const res = await fetch(`${MLX_BASE}/profile/search`, {
    method: "POST",
    headers: bearer(token),
    body: JSON.stringify({
      is_removed: false,
      limit,
      offset: 0,
      search_text: searchText,
      storage_type: "all",
      order_by: "created_at",
      sort: "desc",
    }),
  });
  if (!res.ok) throw new Error(`Search failed: ${res.status}`);
  return res.json();
}

export async function startProfile(
  token: string,
  folderId: string,
  profileId: string,
  automationType = "playwright",
  headless = false
): Promise<number> {
  const url =
    `${MLX_LAUNCHER}/profile/f/${folderId}/p/${profileId}/start` +
    `?automation_type=${automationType}&headless_mode=${headless}`;
  const res = await fetch(url, { headers: bearer(token) });
  if (!res.ok) throw new Error(`Start failed: ${res.status}`);
  const data = await res.json();
  return data.data.port;
}

export async function stopProfile(token: string, profileId: string): Promise<void> {
  const res = await fetch(`${MLX_LAUNCHER}/profile/stop/p/${profileId}`, {
    headers: bearer(token),
  });
  if (!res.ok) throw new Error(`Stop failed: ${res.status}`);
}

export async function tokenFromEnv(): Promise<string> {
  const email = process.env.MLX_EMAIL ?? "";
  const password = process.env.MLX_PASSWORD ?? "";
  if (process.env.MLX_TOKEN) return process.env.MLX_TOKEN;
  if (!email || !password) throw new Error("Set MLX_EMAIL and MLX_PASSWORD");
  return getAutomationToken(await signIn(email, password));
}

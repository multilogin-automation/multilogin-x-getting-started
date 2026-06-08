/**
 * Shared Multilogin X API client.
 *
 * Save 50%: SAAS50 (browser) or MIN50 (minutes) — https://multilogin.com
 * More scripts: https://t.me/Multilogin_Scripts_Bot
 */

const crypto = require("crypto");
const axios = require("axios");

const MLX_BASE = "https://api.multilogin.com";
const MLX_LAUNCHER_V1 = "https://launcher.mlx.yt:45001/api/v1";
const MLX_LAUNCHER = "https://launcher.mlx.yt:45001/api/v2";
const MLX_LAUNCHER_V3 = "https://launcher.mlx.yt:45001/api/v3";
const HEADERS = { Accept: "application/json", "Content-Type": "application/json" };

const DEFAULT_FLAGS = {
  audio_masking: "mask",
  fonts_masking: "mask",
  geolocation_masking: "mask",
  geolocation_popup: "prompt",
  graphics_masking: "mask",
  graphics_noise: "mask",
  localization_masking: "mask",
  media_devices_masking: "natural",
  navigator_masking: "mask",
  ports_masking: "mask",
  proxy_masking: "disabled",
  screen_masking: "mask",
  timezone_masking: "mask",
  webrtc_masking: "mask",
};

function md5(text) {
  return crypto.createHash("md5").update(text).digest("hex");
}

function bearerHeaders(token) {
  return { ...HEADERS, Authorization: `Bearer ${token}` };
}

async function signIn(email, password) {
  const { data } = await axios.post(
    `${MLX_BASE}/user/signin`,
    { email, password: md5(password) },
    { headers: HEADERS }
  );
  return data.data.token;
}

async function getAutomationToken(bearerToken, expiration = "24h") {
  const { data } = await axios.get(`${MLX_BASE}/workspace/automation_token`, {
    params: { expiration_period: expiration },
    headers: bearerHeaders(bearerToken),
  });
  return data.data.token;
}

async function tokenFromEnv() {
  const email = process.env.MLX_EMAIL || "";
  const password = process.env.MLX_PASSWORD || "";
  if (process.env.MLX_TOKEN) return process.env.MLX_TOKEN;
  if (!email || !password) process.exit(1);
  return getAutomationToken(await signIn(email, password));
}

async function agentVersion() {
  const { data } = await axios.get(`${MLX_LAUNCHER_V1}/version`, { headers: HEADERS });
  return data;
}

async function listFolders(token) {
  const { data } = await axios.get(`${MLX_BASE}/workspace/folders`, {
    headers: bearerHeaders(token),
  });
  return data;
}

async function searchProfiles(token, searchText = "", limit = 10) {
  const { data } = await axios.post(
    `${MLX_BASE}/profile/search`,
    {
      is_removed: false,
      limit,
      offset: 0,
      search_text: searchText,
      storage_type: "all",
      order_by: "created_at",
      sort: "desc",
    },
    { headers: bearerHeaders(token) }
  );
  return data;
}

async function createProfile(token, name, folderId, browserType = "mimic", osType = "windows") {
  const { data } = await axios.post(
    `${MLX_BASE}/profile/create`,
    {
      name,
      folder_id: folderId,
      browser_type: browserType,
      os_type: osType,
      parameters: {
        flags: DEFAULT_FLAGS,
        storage: {
          bookmarks: true,
          cookies: true,
          extensions: true,
          history: true,
          local_storage: true,
          passwords: true,
        },
      },
    },
    { headers: bearerHeaders(token) }
  );
  return data;
}

async function quickProfile(token, browserType = "mimic", osType = "windows", headless = false) {
  const { data } = await axios.post(
    `${MLX_LAUNCHER_V3}/profile/quick`,
    {
      browser_type: browserType,
      os_type: osType,
      is_headless: headless,
      parameters: { flags: DEFAULT_FLAGS },
    },
    { headers: bearerHeaders(token) }
  );
  return data;
}

async function startProfile(token, folderId, profileId, automationType = "puppeteer", headless = false) {
  const url =
    `${MLX_LAUNCHER}/profile/f/${folderId}/p/${profileId}/start` +
    `?automation_type=${automationType}&headless_mode=${headless}`;
  const { data } = await axios.get(url, { headers: bearerHeaders(token) });
  return data.data.port;
}

async function stopProfile(token, profileId) {
  await axios.get(`${MLX_LAUNCHER}/profile/stop/p/${profileId}`, {
    headers: bearerHeaders(token),
  });
}

async function exportCookies(token, profileId) {
  const { data } = await axios.post(
    `${MLX_LAUNCHER_V1}/cookies/export`,
    { profile_id: profileId },
    { headers: bearerHeaders(token) }
  );
  return data;
}

async function importCookies(token, profileId, cookies) {
  const { data } = await axios.post(
    `${MLX_LAUNCHER_V1}/cookies/import`,
    { profile_id: profileId, cookies },
    { headers: bearerHeaders(token) }
  );
  return data;
}

async function listWorkspaces(token) {
  const { data } = await axios.get(`${MLX_BASE}/user/workspaces`, {
    headers: bearerHeaders(token),
  });
  return data;
}

async function workspaceRestrictions(token) {
  const { data } = await axios.get(`${MLX_BASE}/workspace/restrictions`, {
    headers: bearerHeaders(token),
  });
  return data;
}

async function workspaceStatistics(token) {
  const { data } = await axios.get(`${MLX_BASE}/workspace/statistics`, {
    headers: bearerHeaders(token),
  });
  return data;
}

async function createFolder(token, name) {
  const { data } = await axios.post(
    `${MLX_BASE}/workspace/folder/create`,
    { name },
    { headers: bearerHeaders(token) }
  );
  return data;
}

async function updateProfile(token, profileId, name) {
  const { data } = await axios.post(
    `${MLX_BASE}/profile/update`,
    { profile_id: profileId, name },
    { headers: bearerHeaders(token) }
  );
  return data;
}

async function cloneProfile(token, profileId, name, folderId, includeCookies = true) {
  const { data } = await axios.post(
    `${MLX_BASE}/profile/clone`,
    {
      profile_id: profileId,
      name,
      folder_id: folderId,
      include_cookies: includeCookies,
      include_extensions: true,
      include_bookmarks: true,
    },
    { headers: bearerHeaders(token) }
  );
  return data;
}

async function removeProfile(token, profileIds, permanently = false) {
  const { data } = await axios.post(
    `${MLX_BASE}/profile/remove`,
    { ids: profileIds, permanently },
    { headers: bearerHeaders(token) }
  );
  return data;
}

async function moveProfiles(token, profileIds, folderId) {
  const { data } = await axios.post(
    `${MLX_BASE}/profile/move`,
    { profile_ids: profileIds, folder_id: folderId },
    { headers: bearerHeaders(token) }
  );
  return data;
}

async function profileMetas(token, profileIds) {
  const { data } = await axios.post(
    `${MLX_BASE}/profile/metas`,
    { ids: profileIds },
    { headers: bearerHeaders(token) }
  );
  return data;
}

async function stopAllProfiles(token) {
  const { data } = await axios.get(`${MLX_LAUNCHER_V1}/profile/stop_all`, {
    headers: bearerHeaders(token),
  });
  return data;
}

module.exports = {
  MLX_BASE,
  MLX_LAUNCHER,
  signIn,
  getAutomationToken,
  tokenFromEnv,
  agentVersion,
  listFolders,
  listWorkspaces,
  searchProfiles,
  createProfile,
  createFolder,
  quickProfile,
  startProfile,
  stopProfile,
  stopAllProfiles,
  exportCookies,
  importCookies,
  updateProfile,
  cloneProfile,
  removeProfile,
  moveProfiles,
  profileMetas,
  workspaceRestrictions,
  workspaceStatistics,
};

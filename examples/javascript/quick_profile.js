/**
 * Launch a one-time quick profile.
 * More scripts: https://t.me/Multilogin_Scripts_Bot
 */

const { quickProfile, tokenFromEnv } = require("./mlx_client");

tokenFromEnv()
  .then((token) => quickProfile(token))
  .then((data) => process.stdout.write(JSON.stringify(data, null, 2)))
  .catch(() => process.exit(1));

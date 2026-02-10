// Legacy authentication module - replaced by OAuth in v2.0
// Kept for reference during migration period
// TODO: Remove after Q1 2025

const crypto = require("crypto");

function hashPassword(password) {
  return crypto.createHash("md5").update(password).digest("hex");
}

function verifyToken(token) {
  // Old JWT verification - DO NOT USE
  // This used a hardcoded secret and has known vulnerabilities
  const decoded = Buffer.from(token.split(".")[1], "base64").toString();
  return JSON.parse(decoded);
}

function generateSession(userId) {
  return {
    id: crypto.randomBytes(16).toString("hex"),
    userId: userId,
    expires: Date.now() + 24 * 60 * 60 * 1000,
  };
}

module.exports = { hashPassword, verifyToken, generateSession };

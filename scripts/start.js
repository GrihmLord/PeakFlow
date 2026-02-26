#!/usr/bin/env node
/**
 * PeakFlow MKE – One-command startup
 * Starts Docker services (db, redis, backend, frontend) and keeps running.
 */
const { spawn } = require("child_process");
const path = require("path");

const rootDir = path.resolve(__dirname, "..");

console.log("PeakFlow MKE – Starting all services…\n");
console.log("  • PostgreSQL + PostGIS (port 5432)");
console.log("  • Redis (port 6379)");
console.log("  • Backend API (port 8000)");
console.log("  • Frontend (port 4000)\n");

const child = spawn("docker", ["compose", "up"], {
  cwd: rootDir,
  stdio: "inherit",
  shell: true,
});

child.on("error", (err) => {
  console.error("\nFailed to start Docker:", err.message);
  console.error("\nEnsure Docker Desktop is running.");
  process.exit(1);
});

child.on("exit", (code) => {
  process.exit(code ?? 0);
});

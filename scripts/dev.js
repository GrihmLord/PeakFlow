#!/usr/bin/env node
/**
 * PeakFlow MKE – Hybrid dev mode (fast)
 * 1. Start db + redis in Docker
 * 2. Wait for readiness
 * 3. Run backend + frontend natively in parallel
 */
const { spawn } = require("child_process");
const path = require("path");
const fs = require("fs");

const rootDir = path.resolve(__dirname, "..");

console.log("PeakFlow MKE – Hybrid dev (fast mode)\n");
console.log("  1. Starting PostgreSQL + Redis (Docker)…\n");

// Step 1: Start db and redis
const compose = spawn("docker", ["compose", "up", "-d", "db", "redis"], {
  cwd: rootDir,
  stdio: "inherit",
  shell: true,
});

compose.on("exit", (code) => {
  if (code !== 0) {
    console.error("\nFailed to start Docker services. Ensure Docker Desktop is running.");
    process.exit(code ?? 1);
  }

  console.log("\n  2. Waiting for PostgreSQL & Redis…\n");

  // Step 2: Wait for ports (simple polling)
  const checkPort = (host, port) => {
    return new Promise((resolve) => {
      const net = require("net");
      const socket = new net.Socket();
      socket.setTimeout(500);
      socket.on("connect", () => {
        socket.destroy();
        resolve(true);
      });
      socket.on("error", () => resolve(false));
      socket.on("timeout", () => {
        socket.destroy();
        resolve(false);
      });
      socket.connect(port, host);
    });
  };

  const waitForServices = async () => {
    const maxAttempts = 30;
    for (let i = 0; i < maxAttempts; i++) {
      const [pg, redis] = await Promise.all([
        checkPort("127.0.0.1", 5432),
        checkPort("127.0.0.1", 6379),
      ]);
      if (pg && redis) return true;
      await new Promise((r) => setTimeout(r, 1000));
    }
    return false;
  };

  waitForServices().then((ready) => {
    if (!ready) {
      console.error("Timed out waiting for db/redis. Check Docker.");
      process.exit(1);
    }

    console.log("  ✓ PostgreSQL & Redis ready\n");
    console.log("  3. Starting backend (8000) + frontend (4000)…\n");
    console.log("  → Frontend: http://localhost:4000");
    console.log("  → API docs: http://localhost:8000/docs\n");

    // Load .env into process for backend
    const envPath = path.join(rootDir, ".env");
    if (fs.existsSync(envPath)) {
      const env = require("dotenv").parse(fs.readFileSync(envPath, "utf8"));
      Object.assign(process.env, env);
    }
    process.env.DATABASE_URL =
      process.env.DATABASE_URL ||
      "postgresql+asyncpg://admin:password@localhost:5432/peakflow";
    process.env.REDIS_URL = process.env.REDIS_URL || "redis://localhost:6379/0";

    // Remove stale Next.js dev lock (fixes "Unable to acquire lock" after crash)
    const lockPath = path.join(rootDir, "frontend", ".next", "dev", "lock");
    if (fs.existsSync(lockPath)) {
      try {
        fs.unlinkSync(lockPath);
      } catch (_) {}
    }

    // Step 3: Run backend + frontend with concurrently CLI
    const conc = spawn(
      "npx",
      [
        "concurrently",
        "--kill-others",
        "--names", "backend,frontend",
        "--prefix-colors", "blue,green",
        '"cd backend && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000"',
        '"cd frontend && npm run dev -- -p 4000"',
      ],
      {
        cwd: rootDir,
        stdio: "inherit",
        shell: true,
        env: { ...process.env, NEXT_PUBLIC_API_URL: "http://localhost:8000" },
      }
    );
    conc.on("exit", (c) => process.exit(c ?? 0));
  });
});

compose.on("error", (err) => {
  console.error("\nFailed to run Docker:", err.message);
  console.error("Ensure Docker Desktop is running.");
  process.exit(1);
});

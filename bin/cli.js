#!/usr/bin/env node
"use strict";

const fs = require("fs");
const os = require("os");
const path = require("path");
const { spawnSync } = require("child_process");

const PKG_ROOT = path.resolve(__dirname, "..");
const SOURCE_SKILL = path.join(PKG_ROOT, "skills", "advanced-seo-writer");
const VALIDATOR = path.join(SOURCE_SKILL, "scripts", "validate_skill.py");
const SKILL_NAME = "advanced-seo-writer";
const PKG_JSON = JSON.parse(fs.readFileSync(path.join(PKG_ROOT, "package.json"), "utf8"));

const VALID_TARGETS = new Set(["all", "antigravity", "claude", "codex", "cursor", "copilot", "agents"]);

function printHelp() {
  console.log([
    `${PKG_JSON.name} v${PKG_JSON.version}`,
    "",
    "Usage:",
    "  advanced-seo-writer install [--target all|antigravity|claude|codex|cursor|copilot|agents] [--project-dir <dir>] [--dry-run]",
    "  advanced-seo-writer uninstall [--target all|antigravity|claude|codex|cursor|copilot|agents] [--project-dir <dir>] [--no-backup] [--dry-run]",
    "  advanced-seo-writer path",
    "  advanced-seo-writer --version",
    "  advanced-seo-writer --help",
  ].join("\n"));
}

function parseArgs(argv) {
  const opts = { command: null, target: "all", projectDir: "", dryRun: false, noBackup: false };
  const args = argv.slice(2);
  if (args.length === 0 || args[0] === "--help" || args[0] === "-h") {
    opts.command = "help";
    return opts;
  }
  if (args[0] === "--version" || args[0] === "-v") {
    opts.command = "version";
    return opts;
  }
  opts.command = args[0];
  for (let i = 1; i < args.length; i++) {
    const a = args[i];
    if (a === "--target" && i + 1 < args.length) {
      opts.target = args[++i].toLowerCase();
    } else if (a === "--project-dir" && i + 1 < args.length) {
      opts.projectDir = args[++i];
    } else if (a === "--dry-run") {
      opts.dryRun = true;
    } else if (a === "--no-backup") {
      opts.noBackup = true;
    } else if (a === "--help" || a === "-h") {
      opts.command = "help";
      return opts;
    } else {
      throw new Error(`Unknown option: ${a}`);
    }
  }
  if (!VALID_TARGETS.has(opts.target)) {
    throw new Error(`Invalid target '${opts.target}'. Expected one of: ${Array.from(VALID_TARGETS).join(", ")}`);
  }
  return opts;
}

function timestamp() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}-${pad(d.getHours())}${pad(d.getMinutes())}${pad(d.getSeconds())}`;
}

function getTargets(selected, projectDir) {
  if (projectDir) {
    const ws = path.resolve(projectDir);
    const map = {
      agents: { agent: "workspace:agents", root: path.join(ws, ".agents", "skills") },
      antigravity: { agent: "workspace:antigravity", root: path.join(ws, ".agents", "skills") },
      codex: { agent: "workspace:codex", root: path.join(ws, ".agents", "skills") },
      claude: { agent: "workspace:claude", root: path.join(ws, ".claude", "skills") },
      cursor: { agent: "workspace:cursor", root: path.join(ws, ".cursor", "skills") },
      copilot: { agent: "workspace:copilot", root: path.join(ws, ".github", "skills") },
    };
    if (selected === "all") {
      return [map.agents, map.claude, map.cursor, map.copilot];
    }
    return [map[selected]];
  }

  const home = os.homedir();
  const candidates = [
    { key: "antigravity", agent: "Antigravity (config)", detect: path.join(home, ".gemini", "config"), root: path.join(home, ".gemini", "config", "skills") },
    { key: "antigravity", agent: "Antigravity (global)", detect: path.join(home, ".gemini", "antigravity"), root: path.join(home, ".gemini", "antigravity", "skills") },
    { key: "agents", agent: "Universal (.agents)", detect: path.join(home, ".agents"), root: path.join(home, ".agents", "skills") },
    { key: "claude", agent: "Claude Code", detect: path.join(home, ".claude"), root: path.join(home, ".claude", "skills") },
    { key: "codex", agent: "OpenAI Codex", detect: path.join(home, ".codex"), root: path.join(home, ".codex", "skills") },
    { key: "cursor", agent: "Cursor", detect: path.join(home, ".cursor"), root: path.join(home, ".cursor", "skills") },
    { key: "copilot", agent: "GitHub Copilot", detect: path.join(home, ".copilot"), root: path.join(home, ".copilot", "skills") },
  ];
  return candidates
    .filter((c) => (selected === "all" || selected === c.key) && fs.existsSync(c.detect))
    .map((c) => ({ agent: c.agent, root: c.root }));
}

function findPython() {
  for (const cmd of ["python3", "python"]) {
    const res = spawnSync(cmd, ["--version"], { stdio: "ignore" });
    if (res.status === 0) return cmd;
  }
  return null;
}

function copyDir(src, dest) {
  fs.cpSync(src, dest, { recursive: true, force: true });
}

function runInstall(opts) {
  if (!fs.existsSync(SOURCE_SKILL)) {
    throw new Error(`Source skill directory not found: ${SOURCE_SKILL}`);
  }
  const targets = getTargets(opts.target, opts.projectDir);
  if (targets.length === 0) {
    console.log(`No matching agent directories detected for target='${opts.target}'.`);
    return 0;
  }
  const backupRoot = path.join(os.homedir(), ".skill-backups", `${SKILL_NAME}-${timestamp()}`);
  const py = findPython();
  let failed = 0;

  for (const t of targets) {
    const dest = path.join(t.root, SKILL_NAME);
    if (opts.dryRun) {
      console.log(`[DRY_RUN] ${t.agent} -> ${dest}`);
      continue;
    }
    fs.mkdirSync(t.root, { recursive: true });
    let status = "installed";
    if (fs.existsSync(dest)) {
      const safe = t.agent.replace(/[^a-zA-Z0-9_-]/g, "_");
      const bakDest = path.join(backupRoot, safe, SKILL_NAME);
      fs.mkdirSync(path.dirname(bakDest), { recursive: true });
      copyDir(dest, bakDest);
      fs.rmSync(dest, { recursive: true, force: true });
      status = "upgraded (backup created)";
    }
    copyDir(SOURCE_SKILL, dest);
    let valStatus = "SKIPPED (python not found)";
    if (py) {
      const v = spawnSync(py, [VALIDATOR, "--skill-dir", dest], { stdio: "ignore" });
      if (v.status === 0) {
        valStatus = "PASS";
      } else {
        valStatus = "FAIL";
        failed++;
      }
    }
    console.log(`[${status}] ${t.agent} -> ${dest} | Validation: ${valStatus}`);
  }
  if (!opts.dryRun && fs.existsSync(backupRoot)) {
    console.log(`Existing installations backed up to: ${backupRoot}`);
  }
  return failed > 0 ? 1 : 0;
}

function runUninstall(opts) {
  const targets = getTargets(opts.target, opts.projectDir);
  const backupRoot = path.join(os.homedir(), ".skill-backups", `uninstall-${SKILL_NAME}-${timestamp()}`);
  let count = 0;

  for (const t of targets) {
    const dest = path.join(t.root, SKILL_NAME);
    if (!fs.existsSync(dest)) continue;
    count++;
    if (opts.dryRun) {
      console.log(`[DRY_RUN] would remove ${t.agent} (${dest})`);
      continue;
    }
    if (!opts.noBackup) {
      const safe = t.agent.replace(/[^a-zA-Z0-9_-]/g, "_");
      const bakDest = path.join(backupRoot, safe, SKILL_NAME);
      fs.mkdirSync(path.dirname(bakDest), { recursive: true });
      copyDir(dest, bakDest);
    }
    fs.rmSync(dest, { recursive: true, force: true });
    console.log(`[removed] ${t.agent} (${dest})`);
  }
  if (count === 0) {
    console.log(`No installed copies of ${SKILL_NAME} found for target='${opts.target}'.`);
  } else if (!opts.dryRun && !opts.noBackup && fs.existsSync(backupRoot)) {
    console.log(`Backups saved to: ${backupRoot}`);
  }
  return 0;
}

function main() {
  try {
    const opts = parseArgs(process.argv);
    if (opts.command === "help") {
      printHelp();
      process.exit(0);
    }
    if (opts.command === "version") {
      console.log(PKG_JSON.version);
      process.exit(0);
    }
    if (opts.command === "path") {
      console.log(SOURCE_SKILL);
      process.exit(0);
    }
    if (opts.command === "install") {
      process.exit(runInstall(opts));
    }
    if (opts.command === "uninstall") {
      process.exit(runUninstall(opts));
    }
    throw new Error(`Unknown command: ${opts.command}. Run with --help for usage.`);
  } catch (err) {
    console.error(`ERROR: ${err.message}`);
    process.exit(1);
  }
}

main();

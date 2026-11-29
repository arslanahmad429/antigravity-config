#!/usr/bin/env node
/**
 * gstack-project-mode.mjs — Idempotent per-project toggle for gstack organization mode.
 *
 * State file: ~/.gstack/disabled-projects.json
 * Format: { "c:/path/to/project": { "disabled": true, "updatedAt": "ISO-8601" } }
 *
 * Usage:
 *   node gstack-project-mode.mjs deactivate [workspacePath]
 *   node gstack-project-mode.mjs activate [workspacePath]
 *   node gstack-project-mode.mjs status [workspacePath]
 *   node gstack-project-mode.mjs list
 */

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const STATE_DIR = path.join(os.homedir(), '.gstack');
const STATE_FILE = path.join(STATE_DIR, 'disabled-projects.json');

export function normalizeProjectKey(p) {
  const resolved = path.resolve(p || process.cwd()).replace(/\\/g, '/').replace(/\/+$/, '');
  return process.platform === 'win32' ? resolved.toLowerCase() : resolved;
}

export function loadState() {
  try {
    if (!fs.existsSync(STATE_FILE)) return {};
    const parsed = JSON.parse(fs.readFileSync(STATE_FILE, 'utf8'));
    return parsed && typeof parsed === 'object' && !Array.isArray(parsed) ? parsed : {};
  } catch {
    return {};
  }
}

export function saveState(state) {
  fs.mkdirSync(STATE_DIR, { recursive: true });
  const tmp = `${STATE_FILE}.${process.pid}.tmp`;
  fs.writeFileSync(tmp, JSON.stringify(state, null, 2) + '\n', 'utf8');
  fs.renameSync(tmp, STATE_FILE);
}

export function findMatchingKey(state, targetPath) {
  const key = normalizeProjectKey(targetPath);
  if (state[key]?.disabled) return key;
  // Also match if cwd is a subdirectory of a deactivated workspace root
  for (const existing of Object.keys(state)) {
    if (!state[existing]?.disabled) continue;
    if (key === existing || key.startsWith(existing + '/')) {
      return existing;
    }
  }
  return null;
}

function main() {
  const [action = 'status', targetArg] = process.argv.slice(2);
  const targetPath = targetArg || process.cwd();
  const key = normalizeProjectKey(targetPath);
  const state = loadState();

  if (action === 'deactivate') {
    state[key] = { disabled: true, path: path.resolve(targetPath), updatedAt: new Date().toISOString() };
    saveState(state);
    console.log(
      JSON.stringify({
        status: 'DEACTIVATED',
        project: path.resolve(targetPath),
        key,
        stateFile: STATE_FILE,
        message: 'gstack organization automation is now DEACTIVATED for this project until /activate-gstack is called.',
      })
    );
    return;
  }

  if (action === 'activate') {
    const matched = findMatchingKey(state, targetPath);
    let removed = false;
    if (matched && state[matched]) {
      delete state[matched];
      removed = true;
    }
    if (state[key]) {
      delete state[key];
      removed = true;
    }
    if (removed) saveState(state);
    console.log(
      JSON.stringify({
        status: 'ACTIVATED',
        project: path.resolve(targetPath),
        key,
        wasDeactivated: removed,
        stateFile: STATE_FILE,
        message: 'gstack organization automation is now ACTIVE for this project.',
      })
    );
    return;
  }

  if (action === 'list') {
    console.log(JSON.stringify({ stateFile: STATE_FILE, deactivatedProjects: Object.values(state) }, null, 2));
    return;
  }

  if (action === 'status') {
    const matched = findMatchingKey(state, targetPath);
    console.log(
      JSON.stringify({
        status: matched ? 'DEACTIVATED' : 'ACTIVATED',
        project: path.resolve(targetPath),
        matchedKey: matched,
        stateFile: STATE_FILE,
      })
    );
    return;
  }

  console.error(`Unknown action "${action}". Expected: deactivate | activate | status | list`);
  process.exit(2);
}

// Run CLI only when invoked directly
const invokedAsCli =
  process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url));
if (invokedAsCli) {
  main();
}

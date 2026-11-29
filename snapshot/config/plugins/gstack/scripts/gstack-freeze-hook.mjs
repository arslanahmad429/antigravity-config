#!/usr/bin/env node
/**
 * gstack-freeze-hook.mjs — Native Antigravity PreToolUse directory edit lock.
 *
 * Reads ~/.gstack/freeze-dir.txt (set by /gstack-freeze or /gstack-guard; cleared by /gstack-unfreeze).
 * - If no freeze file exists or it is empty: returns {"decision": "allow"} immediately.
 * - If active: resolves the target file path for write_file / edit_file and returns
 *   {"decision": "deny", "reason": "..."} whenever the file lies outside the frozen directory.
 * - Fails CLOSED (denies) if a freeze file IS active but the target payload cannot be parsed.
 */

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const FREEZE_FILE = path.join(os.homedir(), '.gstack', 'freeze-dir.txt');
const IS_WIN = process.platform === 'win32';

function respond(obj) {
  process.stdout.write(JSON.stringify(obj) + '\n');
  process.exit(0);
}

function normalizeForCompare(p, cwd) {
  const resolved = path.isAbsolute(p) ? path.resolve(p) : path.resolve(cwd || process.cwd(), p);
  return IS_WIN ? resolved.toLowerCase() : resolved;
}

function isInsideDir(targetPath, boundaryDir) {
  const rel = path.relative(boundaryDir, targetPath);
  if (rel === '') return true;
  return !rel.startsWith('..') && !path.isAbsolute(rel);
}

try {
  if (!fs.existsSync(FREEZE_FILE)) {
    respond({ decision: 'allow' });
  }

  const freezeRaw = fs.readFileSync(FREEZE_FILE, 'utf8').trim();
  if (!freezeRaw) {
    respond({ decision: 'allow' });
  }

  const raw = fs.readFileSync(0, 'utf8').trim();
  if (!raw) {
    respond({
      decision: 'deny',
      reason: '[gstack-freeze] Freeze boundary is active, but hook received an empty payload (fail-closed). Run /gstack-unfreeze to unlock.',
    });
  }

  let payload;
  try {
    payload = JSON.parse(raw);
  } catch {
    respond({
      decision: 'deny',
      reason: '[gstack-freeze] Freeze boundary is active, but hook payload JSON could not be parsed (fail-closed). Run /gstack-unfreeze to unlock.',
    });
  }

  const args = payload?.toolCall?.args || {};
  const target = args.Path ?? args.TargetFile ?? args.file_path ?? args.path ?? '';
  if (typeof target !== 'string' || !target.trim()) {
    respond({ decision: 'allow' });
  }

  const cwd = typeof payload?.cwd === 'string' && payload.cwd ? payload.cwd : process.cwd();
  const boundaryNorm = normalizeForCompare(freezeRaw, cwd);
  const targetNorm = normalizeForCompare(target, cwd);

  if (isInsideDir(targetNorm, boundaryNorm)) {
    respond({ decision: 'allow' });
  }

  respond({
    decision: 'deny',
    reason: `[gstack-freeze] Blocked edit to "${target}" — edits are currently locked to "${freezeRaw}". Run /gstack-unfreeze to lift this boundary.`,
  });
} catch (err) {
  respond({
    decision: 'deny',
    reason: `[gstack-freeze] Freeze check failed unexpectedly (${err?.message || 'unknown'}) — blocked (fail-closed). Run /gstack-unfreeze to unlock.`,
  });
}

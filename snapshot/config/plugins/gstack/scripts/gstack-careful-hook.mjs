#!/usr/bin/env node
/**
 * gstack-careful-hook.mjs — Native Antigravity PreToolUse destructive-command guard.
 *
 * Reads Antigravity PreToolUse JSON payload from stdin and writes:
 *   - {"decision": "allow"}                     -> safe (delegates to default policy)
 *   - {"decision": "force_ask", "reason": "..."}-> medium-risk destructive command
 *   - {"decision": "deny", "reason": "..."}     -> catastrophic high-risk command
 *
 * Disable temporarily by creating ~/.gstack/careful-disabled; remove to re-enable.
 */

import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const DISABLE_FLAG = path.join(os.homedir(), '.gstack', 'careful-disabled');

function respond(obj) {
  process.stdout.write(JSON.stringify(obj) + '\n');
  process.exit(0);
}

function maskCommitMessages(cmd) {
  // Mask quoted strings immediately following -m, -am, --message, --title, --body
  // so prose inside commit/PR messages does not trigger destructive command rules.
  return cmd.replace(
    /(\s(?:-m|-am|--message|--title|--body)(?:=|\s+))("(?:\\.|[^"\\])*"|'(?:[^']|'')*')/gi,
    '$1"__MASKED__"'
  );
}

const SAFE_DELETE_SEGMENTS = new Set([
  'node_modules',
  '.next',
  'dist',
  'build',
  '__pycache__',
  '.cache',
  '.turbo',
  'coverage',
  '.pytest_cache',
  '.mypy_cache',
  '.ruff_cache',
  '.tox',
  '.venv',
  'venv',
  'out',
  'target',
  '.parcel-cache',
  '.nuxt',
  '.svelte-kit',
]);

function isSafeArtifactDelete(rawTarget) {
  const cleaned = rawTarget.replace(/^['"]|['"]$/g, '').replace(/\\/g, '/').replace(/\/+$/, '');
  if (!cleaned || cleaned.includes('..')) return false;
  if (/^(\/tmp|\/var\/tmp|\/private\/tmp)\/.+/i.test(cleaned)) return true;
  if (/^\$env:temp\b/i.test(cleaned) || /^%temp%/i.test(cleaned)) return true;
  const parts = cleaned.split('/').filter(Boolean);
  if (parts.length === 0) return false;
  const leaf = parts[parts.length - 1];
  return SAFE_DELETE_SEGMENTS.has(leaf);
}

function inspectCommand(rawCmd) {
  const cmd = maskCommitMessages(rawCmd);
  const lower = cmd.toLowerCase();

  // --- HIGH TIER: HARD DENY (catastrophic irreversible operations) ---

  // 1. Recursive delete of filesystem root, home dir, or Windows drive root
  if (
    /\brm\s+(?:-[a-zA-Z]*r[a-zA-Z]*f|-[a-zA-Z]*f[a-zA-Z]*r|--recursive\s+--force|--force\s+--recursive)\s+(?:['"]?(?:\/+\*?|\~\/?\*?|\$home\/?\*?|\$\{home\}\/?\*?|\/(?:etc|usr|var|bin|sbin|lib|boot|root|system|users|windows)\/?\*?|[a-z]:[\\/]\*?)['"]?)(?:\s|$|[;&|])/i.test(
      cmd
    )
  ) {
    return {
      decision: 'deny',
      reason:
        '[gstack-careful] HARD DENY: Catastrophic recursive delete targeting root, home, or a system/drive directory.',
    };
  }

  // PowerShell / cmd recursive wipe of drive root or user profile
  if (
    /\b(?:remove-item|ri|del|rm|rmdir|rd)\b[^\n;&|]*(?:-recurse|-r\b|\/s\b)[^\n;&|]*\s+['"]?(?:[a-z]:[\\/]\*?|\$env:userprofile[\\/]?|\~[\\/]?|c:[\\/]windows|c:[\\/]users)['"]?(?:\s|$|[;&|])/i.test(
      cmd
    )
  ) {
    return {
      decision: 'deny',
      reason:
        '[gstack-careful] HARD DENY: Catastrophic Windows recursive delete targeting a drive root, Windows, or user profile directory.',
    };
  }

  // 2. Disk formatting / raw device wipe
  if (
    /\b(?:mkfs(?:\.[a-z0-9]+)?|format-volume|clear-disk|diskpart|wipefs)\b/i.test(cmd) ||
    /\bdd\b[^\n;&|]*\bof=\/dev\/(?:sd|nvme|hd|vd|disk|rdisk)/i.test(cmd)
  ) {
    return {
      decision: 'deny',
      reason: '[gstack-careful] HARD DENY: Destructive disk formatting or raw block-device write detected.',
    };
  }

  // 3. Force push directly to main or master
  if (
    /\bgit\s+push\b[^\n;&|]*(?:--force(?!-with-lease)|-f\b)[^\n;&|]*\b(?:main|master)\b/i.test(cmd) ||
    /\bgit\s+push\b[^\n;&|]*\b(?:main|master)\b[^\n;&|]*(?:--force(?!-with-lease)|-f\b)/i.test(cmd)
  ) {
    return {
      decision: 'deny',
      reason:
        '[gstack-careful] HARD DENY: Force-pushing to main/master is blocked by gstack-careful. Use a feature branch or --force-with-lease explicitly.',
    };
  }

  // --- MEDIUM TIER: FORCE_ASK (always prompt user for confirmation) ---

  // Shell obfuscation (IFS splitting or base64-to-shell)
  if (
    /\$\{?IFS\}?/.test(cmd) ||
    /base64\s+(?:-d|--decode)[^|]*\|\s*(?:sh|bash|pwsh|powershell)/i.test(cmd)
  ) {
    return {
      decision: 'force_ask',
      reason: '[gstack-careful] Potential shell obfuscation (IFS or base64 piped to shell). Review carefully before approving.',
    };
  }

  // Git force push (any branch), hard reset, git clean -f, branch -D
  if (/\bgit\s+push\b[^\n;&|]*(?:--force(?!-with-lease)|-f\b)/i.test(cmd)) {
    return {
      decision: 'force_ask',
      reason: '[gstack-careful] Destructive git push --force detected. Confirm before overwriting remote history.',
    };
  }
  if (/\bgit\s+reset\s+--hard\b/i.test(cmd)) {
    return {
      decision: 'force_ask',
      reason: '[gstack-careful] git reset --hard discards uncommitted local changes permanently. Confirm to proceed.',
    };
  }
  if (/\bgit\s+clean\b[^\n;&|]*-[a-zA-Z]*f/i.test(cmd)) {
    return {
      decision: 'force_ask',
      reason: '[gstack-careful] git clean -f permanently deletes untracked files. Confirm to proceed.',
    };
  }
  if (/\bgit\s+checkout\s+--\s+\./i.test(cmd) || /\bgit\s+restore\s+(?:--staged\s+)?\./i.test(cmd)) {
    return {
      decision: 'force_ask',
      reason: '[gstack-careful] Discarding all uncommitted working-tree changes. Confirm to proceed.',
    };
  }

  // Destructive SQL
  if (/\b(?:drop\s+(?:table|database|schema)|truncate\s+table)\b/i.test(lower)) {
    return {
      decision: 'force_ask',
      reason: '[gstack-careful] Destructive SQL statement (DROP TABLE/DATABASE/SCHEMA or TRUNCATE) detected. Confirm target environment.',
    };
  }

  // Infrastructure / cluster destruction
  if (
    /\b(?:kubectl\s+delete|terraform\s+destroy|pulumi\s+destroy|helm\s+uninstall|docker\s+system\s+prune\s+-a|docker\s+volume\s+prune)\b/i.test(
      cmd
    )
  ) {
    return {
      decision: 'force_ask',
      reason: '[gstack-careful] Destructive infrastructure or container teardown command detected. Confirm before running.',
    };
  }

  // General rm -rf / Remove-Item -Recurse outside safe build/cache directories
  const rmMatch = cmd.match(/\brm\s+(?:-[a-zA-Z]*r[a-zA-Z]*f|-[a-zA-Z]*f[a-zA-Z]*r)\s+([^\s;&|]+)/i);
  if (rmMatch && !isSafeArtifactDelete(rmMatch[1])) {
    return {
      decision: 'force_ask',
      reason: `[gstack-careful] Recursive force-delete targeting "${rmMatch[1]}". Confirm this path is safe to delete.`,
    };
  }

  return { decision: 'allow' };
}

try {
  if (fs.existsSync(DISABLE_FLAG)) {
    respond({ decision: 'allow' });
  }

  const raw = fs.readFileSync(0, 'utf8').trim();
  if (!raw) {
    respond({ decision: 'allow' });
  }

  let payload;
  try {
    payload = JSON.parse(raw);
  } catch {
    respond({
      decision: 'force_ask',
      reason: '[gstack-careful] Could not parse hook payload JSON; please review this command before approving.',
    });
  }

  const args = payload?.toolCall?.args || {};
  const commandLine = args.CommandLine ?? args.command ?? args.commandLine ?? '';
  if (typeof commandLine !== 'string' || !commandLine.trim()) {
    respond({ decision: 'allow' });
  }

  respond(inspectCommand(commandLine));
} catch (err) {
  respond({
    decision: 'force_ask',
    reason: `[gstack-careful] Hook runtime error (${err?.message || 'unknown'}). Review command before approving.`,
  });
}

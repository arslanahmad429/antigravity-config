#!/usr/bin/env node
/**
 * gstack-session-mode-hook.mjs — Native Antigravity SessionStart hook.
 *
 * Checks ~/.gstack/disabled-projects.json against the current session's
 * workspacePaths / cwd.
 * - If active (default): outputs {} (zero context overhead).
 * - If deactivated for this project: injects a concise systemMessage instructing
 *   Antigravity to skip gstack organization automation & auto-subagent spawning
 *   until the user explicitly runs /activate-gstack.
 */

import fs from 'node:fs';
import { findMatchingKey, loadState } from './gstack-project-mode.mjs';

function respond(obj) {
  process.stdout.write(JSON.stringify(obj) + '\n');
  process.exit(0);
}

try {
  const raw = fs.readFileSync(0, 'utf8').trim();
  if (!raw) respond({});

  const payload = JSON.parse(raw);
  const state = loadState();
  if (Object.keys(state).length === 0) respond({});

  const candidates = [];
  if (Array.isArray(payload?.workspacePaths)) {
    for (const wp of payload.workspacePaths) {
      if (typeof wp === 'string' && wp.trim()) candidates.push(wp);
    }
  }
  if (typeof payload?.cwd === 'string' && payload.cwd.trim()) {
    candidates.push(payload.cwd);
  }

  for (const candidate of candidates) {
    const matched = findMatchingKey(state, candidate);
    if (matched) {
      respond({
        injectSteps: [
          {
            systemMessage: {
              systemMessage:
                `[GSTACK_ORG_MODE: DEACTIVATED for "${candidate}"] ` +
                `The user deactivated gstack organization mode for this project. ` +
                `Work as standard Antigravity: do NOT apply gstack multi-agent orchestration, ` +
                `do NOT auto-activate gstack-* department skills, and do NOT spawn gstack-* subagents. ` +
                `If the user explicitly invokes a specific /gstack-* skill by name, run ONLY that single ` +
                `skill as a one-shot manual skill without reactivating org mode; permanent reactivation ` +
                `happens ONLY when the user runs /activate-gstack.`,
            },
          },
        ],
      });
    }
  }

  respond({});
} catch {
  // Never break session startup
  respond({});
}

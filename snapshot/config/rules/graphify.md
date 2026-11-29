---
trigger: always_on
description: Consult the graphify knowledge graph at graphify-out/ for codebase and architecture questions.
---

# Graphify Code Intelligence & Knowledge Graph

Antigravity has the `graphify` knowledge graph tool installed globally.

## Rules:
- For codebase or architecture questions, when `graphify-out/graph.json` exists in the workspace:
  - First run `graphify query "<question>"` (CLI).
  - Use `graphify path "<A>" "<B>"` for relationships and shortest path between components.
  - Use `graphify explain "<concept>"` for focused concept summaries.
  - These return a scoped subgraph, saving massive token context compared to grep or raw file dumps.
- If `graphify-out/wiki/index.md` exists, navigate it for structural documentation.
- Read `graphify-out/GRAPH_REPORT.md` only for broad high-level architecture review or when query/path/explain do not surface enough context.
- When working on a codebase without a graph, or when the user invokes `/graphify`, run `graphify .` to build the graph.
- After modifying code files in a session, run `graphify update .` to keep the graph current (AST-only, instant, zero LLM cost).
- Full reference manual and capabilities are available in the global skill: `skills/graphify/SKILL.md`.

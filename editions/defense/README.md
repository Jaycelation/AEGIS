# AEGIS V3.0 — DEFENSE Edition
One Manager + 15 read-only specialist workers. W1–W6 plus W7 combined route. This edition is pinned to claude-opus-5-5, claude-sonnet-5-5, claude-mythos-5-1. Identical offline review rules and safeguards across editions; choose before a case, never switch to evade a refusal.

## Start
1. Open PowerShell in this edition directory. Confirm `claude --version` (>= 2.1.292 for per-call effort) and valid access to the model IDs. Check settings and MCP/plugin configuration. Do not use unsafe permission modes.
2. `Copy-Item inputs/scope.template.md inputs/scope.md` and fill the full authorization; optionally copy `inputs/review-policy.template.md` to `inputs/review-policy.md`. Supply only permitted sanitized local artifacts.
3. `claude --agent security-manager --effort xhigh` for BALANCED/DEEP, or `--effort high` for FAST. `/agents` lists loaded agents; `/tasks` shows observed worker model/effort when supported.
4. Tell Manager the workflow(s), mode, input paths and desired output. See examples/commands.md. To resume, use existing CASE ID; same scope, profile and evidence revision.

## Design
Manager intake -> scope/inventory -> DAG -> bounded workers -> independent verification and intent -> root-cause comparison -> technical verdict -> report QA -> W6 offline pre-submit -> coverage and closeout. Mode limits are soft; see EFFORT.md. Workers return handoffs only; Manager owns all file writes. W6 is a separate one-report gate and cannot issue YES/SUBMIT. See contracts/submission.md.

## Files
CLAUDE.md, MODEL-MATRIX.md, EFFORT.md, .claude/agents/, .claude/settings.json, workflows/, contracts/, templates/, examples/, inputs/, output/, references/. Keep original inputs unchanged. Read release README and SOURCES.md for setup and attribution. Test with synthetic fixture before real work.

## Limits
Local offline review only; no active reconnaissance, external testing, automated attacks, binary execution, provider safeguard evasion or auto-submission. No upstream private helpers or integrations. Markdown state is not a database scheduler; permission allowlists are not a complete filesystem sandbox. Validate runtime configuration and provider data handling. No live Claude Code or gateway execution test was performed. If actual model or effort differs, record it and stop affected work when required; never silently substitute.

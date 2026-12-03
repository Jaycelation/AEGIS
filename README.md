# AEGIS V1.0 | Multi-Agent Security Research Framework

One release, two independent workspaces for Claude Code. A Security Manager leads each case, coordinates the specialist workers and keeps the ledger. V1.0 combines the pre-release AEGIS (internal draft V2) with the evidence-first, phase handoff and pre-submission review principles from the two mdpsec repositories (see SOURCES.md).

## Getting started on Windows PowerShell
Clone the repository or extract the ZIP into its own directory. Choose **one** edition from the start, according to your valid model access and budget. Do not use the other edition as a fallback when a task is refused.

```powershell
cd .\AEGIS\editions\defense
claude --version
Copy-Item inputs/scope.template.md inputs/scope.md
Copy-Item inputs/review-policy.template.md inputs/review-policy.md
# Fill in scope.md and place the permitted, sanitized artifacts under inputs/.
claude --agent security-manager --effort xhigh
```

Or choose `editions/standard` instead of `editions/defense`. If the terminal is already in the AEGIS root directory, use `cd .\editions\defense`. Claude Code >= 2.1.292 is required for per-call worker effort; check `/agents`, `/tasks` and the actual model. Read the edition README. Do not mix the `.claude/agents/` of the two editions. Do not enable a permission-bypass mode. Do not use an unapproved gateway for private material.

## Modes
- FAST: processes many short reports without skipping quality gates.
- BALANCED: the default; Manager xhigh, specialists high/xhigh, native and white-box max by default when the difficulty warrants it.
- DEEP: hard offline analyses; in-depth workers at max, Manager manages coverage and the independent verifier.

## Workflows
W1 Triage & Reconstruction; W2 Report Writing; W3 Black/Grey-box Evidence Review; W4 Android/Software Reverse Review; W5 White-box Source Review; W6 Should I Submit (offline gate). W7 is a shortcut that combines W1/W2/W6 after an optional W3-W5 workstream, not an automated attack workflow.

## Example requests
`W1 + W2 + W6; mode BALANCED; read inputs/; keep original titles; output Full Log, Valid Only and Submission Queue.`

`W5; mode DEEP; review the authorized local source; partition by module; record coverage and independent cross-checking.`

`W6; review exactly one package report.md + brief.md; do not edit the original; assess only the existing evidence.`

## Configuration check (optional, run by the user)
From the repository root: `py -3 tools/check_bundle.py` (Python 3.9+; no third-party libraries). It checks configuration files, parity and structure offline; it does not call Claude or access the network. Create a manifest for a sanitized report with `py -3 tools/preflight_package.py <package-path>` (run by the user; it checks structure and hashes only and does not confirm that the content is safe). See `tests/ACCEPTANCE.md` for a smoke test with synthetic data. This release has not been run against a real Claude Code installation or API gateway.

## Scope
This bundle is an orchestration system for **defensive security review of local artifacts**, not an autonomous live pentest or scanner. It does not execute binaries, run automated recon or probing, replay tokens, collect real data, create exploits or submit on its own. It does not import upstream helpers, private infrastructure or attack phases. Report review uses recorded evidence and does not simulate live validation. Tool allowlists and Markdown rules are not a hard sandbox; local, global and managed configuration, MCP and plugins must be checked. The user must grant the correct scope, protect the data and is responsible for the final disclosure decision.

## License
MIT; see LICENSE. Upstream attribution is in SOURCES.md.

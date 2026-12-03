# Source and adaptation notes | 2026-12-03

Pre-release AEGIS Defense / Standard (internal draft V2): local baseline supplied in the prior conversation. V1.0 retains the manager/worker contract, offline permissions and the original 13 roles. New material is an independently written adaptation; no original upstream hunting prompts or private helpers are redistributed or executed.

## mdpsec/bug-bounty-hunting-prompts (MIT; original repository)
- https://github.com/mdpsec/bug-bounty-hunting-prompts
- https://github.com/mdpsec/bug-bounty-hunting-prompts/blob/main/ADAPTATION.md
- https://github.com/mdpsec/bug-bounty-hunting-prompts/blob/main/phases/phase-06-triage.md
- https://github.com/mdpsec/bug-bounty-hunting-prompts/blob/main/phases/phase-10-self-duplicate-check.md

Adapted: staged review, immutable inputs, scope as a prerequisite, idempotent intake, phase logs as provenance, reconciliation, root-cause/remediation comparison, and explicit unresolved/blocked results. The public README describes phases 00–10; the AEGIS phase map explains which concepts are represented locally. No live recon, access automation, active sweep, browser automation, critical-impact hunting, escalation, attack commands, private integrations or live gate copied. Upstream states the pack requires environment-specific integrations, which are absent here.

## mdpsec/should-i-submit (MIT; original repository)
- https://github.com/mdpsec/should-i-submit
- https://github.com/mdpsec/should-i-submit/blob/main/start-here.md
- https://github.com/mdpsec/should-i-submit/blob/main/prompt.md
- https://github.com/mdpsec/should-i-submit/blob/main/review-policy.example.md

Adapted: single-finding review package, full original scope/brief, evidence inventory, independent skeptical review, technical validity vs eligibility vs personal preferences, intended behavior, short verdict and detailed audit, one bounded next action and immutable package revision. Upstream YES requires successful safe live validation. AEGIS performs no live validation and therefore never emits upstream YES/SUBMIT; it uses READY FOR HUMAN REVIEW for a complete offline package. NOT YET, NO and CANNOT DECIDE SAFELY have local definitions in the submission contract. This is not an upstream-compatible execution of start-here.md or prompt.md.

## Claude Code references
- https://code.claude.com/docs/en/sub-agents — project subagent Markdown, tool lists, named Agent allowlist, full model ID, effort, version requirement and environment precedence.
- https://platform.claude.com/docs/en/build-with-claude/effort — supported effort levels and model-dependent calibration.

Original repo names and phase labels are attributed for traceability. New AEGIS policies are local design choices, not representations of the upstream author's endorsement. No claim of upstream commit pinning; reviewed public main pages on 2026-12-03.

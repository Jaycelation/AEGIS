# Adaptive effort policy

Choose an edition and a mode before dispatch. Model IDs are pinned to each named role; effort is the only adjustable reasoning parameter, never a change in permission, authorization or provider safety. The Manager must not use effort, model switching, rephrasing, or other agents to retry a refusal. Mark affected tasks BLOCKED and stop that branch.

| Role group | FAST | BALANCED | DEEP |
|---|---|---|---|
| Manager (session) | high | xhigh | xhigh |
| Scope / inventory / report writer / QA | medium | high | high |
| Triage / reconstruction | high | xhigh | xhigh |
| Black/grey evidence / managed reverse | high | xhigh | xhigh |
| Native reverse / white-box | high | max | max |
| Dedup / intent / coverage | high | high | xhigh |
| Independent verifier / submission reviewer | high | xhigh | max when justified, otherwise xhigh |

Frontmatter encodes BALANCED. The Manager may pass a supported `effort` argument on a non-fork Agent invocation (Claude Code >= 2.1.292) only as planned below; omit `model` to retain exact pinned ID. On earlier versions or if per-call override is absent, do not invent parameters: use frontmatter and log limitation. `CLAUDE_CODE_EFFORT_LEVEL` overrides worker effort; a forced global subagent model can override model pins. Check current runtime settings and `/tasks`; do not expose secret environment values. Do not change environment or authorization to overcome safeguards. Set session Manager effort at launch or through the user's explicit session controls; Manager cannot guarantee a session-level change by prompt.

Before dispatch record requested effort and why. Start from the selected mode. Use higher effort for genuinely complex authorized local source reasoning, conflicting evidence, cross-module semantics or a difficult independent review. Lower effort for routine organization. Do not re-run a finished task just to increase effort; a second pass requires a concrete open question, original artifact paths, available budget, and no policy refusal. Record actual runtime effort or UNKNOWN. Never infer usage from configured values.

Default case limits: FAST 12 dispatches / 3 concurrent; BALANCED 24 / 3 concurrent; DEEP 32 / 2 concurrent. The project also sets the documented runtime subagent concurrency limit to 3 and spawn depth to 1; external configuration or other features may affect enforcement. Mode budgets and DEEP concurrency are soft planning limits, not hard spend caps. Reserve capacity for final independent review, coverage, report QA and W6 when requested. If unable to complete within budget, checkpoint and report missing work. No autonomous unbounded loop. Max reasoning is not inherently more accurate, and may cost more. Evaluate against own known reports, not assumed performance.

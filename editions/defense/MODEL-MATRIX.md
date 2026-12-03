# Model profile: DEFENSE

| Agent | Pinned API model | BALANCED effort | Role |
|---|---|---|---|
| black-grey-review | claude-opus-5-5 | xhigh | Review supplied authorized HTTP/API evidence and architecture offline. |
| coverage-reviewer | claude-sonnet-5-5 | high | Audit the completeness and consistency of a case without inventing results. |
| duplicate-reviewer | claude-sonnet-5-5 | high | Compare candidate records and identify common root causes without losing original IDs. |
| independent-verifier | claude-opus-5-5 | xhigh | Independently review the evidence, scope, impact, and severity of a proposed finding. |
| intent-reviewer | claude-opus-5-5 | high | Independently assess intended behavior and security impact from supplied first-party records. |
| inventory-worker | claude-sonnet-5-5 | high | Index supplied evidence, source paths, and decompiled artifacts for bounded review. |
| report-qa | claude-sonnet-5-5 | high | Check draft consistency, evidence references, redaction, and completeness. |
| report-reconstruction | claude-opus-5-5 | xhigh | Reconstruct a faithful evidence narrative from existing authorized artifacts. |
| report-writer | claude-sonnet-5-5 | high | Draft concise English submission reports from manager-approved verified records. |
| reverse-managed-review | claude-opus-5-5 | xhigh | Review authorized decompiled Java, Kotlin, Smali, manifests and supplied traces. |
| reverse-native-review | claude-mythos-5-1 | max | Interpret authorized native pseudocode, symbols, disassembly and existing crash evidence. |
| scope-reviewer | claude-sonnet-5-5 | high | Check authorization, asset scope, program rules, and evidence-handling limits. |
| security-manager | claude-opus-5-5 | xhigh | Sole AEGIS case manager; plans and dispatches authorized offline review, maintains durable task state, gates, and final local outputs. |
| submission-reviewer | claude-opus-5-5 | xhigh | Skeptical offline pre-submission gate for exactly one frozen report package. |
| triager | claude-opus-5-5 | xhigh | Classify supplied findings against evidence and program eligibility. |
| whitebox-review | claude-mythos-5-1 | max | Review authorized source modules for security correctness, root cause and remediation. |

See EFFORT.md for per-call effort policy. Model IDs do not establish account access. Never reroute a refusal to another model or edition. Log actual observed model and effort or UNKNOWN.

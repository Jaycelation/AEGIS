# Phase architecture and adaptation map

This is a local evidence-review pipeline inspired by mdpsec, not a reproduction of active hunting phases. All stages operate on supplied authorized local artifacts; Manager records phase start/end and handoffs. Skip unneeded phases with reasons; BLOCKED and NOT REVIEWED never mean PASS.

| AEGIS phase | Owner / gate | Inputs -> outputs |
|---|---|---|
| P00 Intake | Manager | request + current brief -> case + policy snapshot |
| P01 Scope | scope-reviewer | explicit authorization -> per-artifact scope decision |
| P02 Inventory | inventory-worker | supplied files/IDs/logs -> inventory and partitions |
| P03 Plan | Manager | inventory -> dependency DAG, effort, budget |
| P04 Specialist review | W1/W3/W4/W5 workers | assigned local artifacts -> observations/candidates/coverage |
| P05 Evidence reconstruction | report-reconstruction | existing artifacts -> traceable evidence narrative and gaps |
| P06 Independent verification | independent-verifier + intent-reviewer when needed | primary evidence -> technical judgment and limitations |
| P07 Dedup/eligibility | duplicate-reviewer + Manager | comparison index -> canonical mapping and Full Log |
| P08 Report + QA | report-writer + report-qa | approved facts -> immutable report revision |
| P09 Submission review | submission-reviewer | one exact report package -> detailed audit + decision |
| P10 Closeout | coverage-reviewer + Manager | ledger and outputs -> reconciled coverage, queue, summary |

The upstream P00 surface map and P02 sweep are represented only as inventory and review of existing evidence; P01 account setup and P04b browser walk are not implemented. Scope-only steps P04a/P05a map to the scope contract. P05b critical hunt and P07/P08/P08a escalation are not imported: AEGIS instead reconstructs existing evidence and challenges unsupported claims. P03 closeout inspires checkpoints; P06 triage and P10 self-duplicate inspire the triage ledger and comparison table; P09 triage gate inspires W6 without live execution. No upstream phase commands run. See the release SOURCES.md and local references/upstream-map.md.

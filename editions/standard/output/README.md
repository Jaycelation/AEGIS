# Output layout (Manager only)
`output/<case-id>/state/{case,plan,tasks,phases,inventory,decisions}.md`, `handoffs/Txxx.md`, `full-log.md`, `valid-only.md`, `duplicate-map.md`, `coverage.md`, `evidence-gaps.md`, `reports/<finding-id>/report.md`, `submission/<finding-id>/<revision-id>/review.md`, `submission-queue.md`, `summary.md`.
Only write requested case outputs; do not overwrite originals or unrelated cases. Keep revisions and old audits separate. Missing outputs and blockers belong in summary. Do not store unredacted private evidence. Do not commit case output.

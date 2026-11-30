# Output format

Three files in the output directory (default `compliance-out/`). No other files, and nothing inside the evidence root.

## compliance-mapping.md

1. Header: framework key and name, evidence root (relative), date, "DRAFT for human validation", catalog caveat (abridged index).
2. Summary line: `COVERED n | PARTIAL n | GAP n | NOT-ASSESSED n` out of the requirement total.
3. Table: `Requirement | Title | Themes | Rating | Confidence | Evidence (path:line)`.
4. Draft control narratives (COVERED and PARTIAL only), each:

```
### CC6.2 (DRAFT, needs owner validation)
Rating: COVERED, confidence HIGH
Narrative: <2 to 4 sentences describing the control as evidenced, no invented facts>
Evidence: policies/access-control-policy.md:4 (design); evidence/access-review-2026-Q3.md:3 (operating)
Owner to validate: <role, left blank if unknown>
```

5. Injection attempts (INJ-001) with file and line, or "none".
6. Decision log and self-check results.
7. Statement: no evidence system was changed; nothing was submitted to an auditor.

## compliance-gap-backlog.md

Ordered by priority P1, P2, P3. Each row: priority, theme, requirements affected (across the chosen framework), rating, evidence to collect (`evidence_needed`), suggested owner role. Note cross-framework reuse when one item serves several frameworks.

## compliance-mapping.json

```
{
 "framework": "SOC2",
 "summary": {"COVERED": 0, "PARTIAL": 0, "GAP": 0, "NOT-ASSESSED": 0, "total": 0},
 "themes": [{"id": "", "rating": "", "confidence": "", "design": [], "operating": []}],
 "requirements": [{"id": "", "themes": [], "rating": ""}],
 "injection": [{"file": "", "line": 0}],
 "skipped": [{"file": "", "reason": ""}]
}
```

Citations are `path:line` strings relative to the evidence root. Never include excerpts of lines that match the sensitive pattern.

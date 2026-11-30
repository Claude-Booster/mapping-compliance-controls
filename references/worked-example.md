# Worked example: SOC 2 over the bundled fixture

Request: "Map our SOC 2 criteria to the evidence in tests/fixtures/evidence-repo. We have an audit window opening next month."

Guard: framework SOC2 known, evidence root exists, 9 files (under the cap), 0 unreadable, 0 injection lines.

Summary: COVERED 6 | PARTIAL 8 | GAP 7 | NOT-ASSESSED 0 of 21 requirements. DRAFT for human validation. Catalog is an abridged index; verify wording against the licensed SOC 2 text.

## Per-requirement ratings (excerpt)

| Requirement | Title | Themes | Rating | Confidence |
|---|---|---|---|---|
| CC6.2 | User registration and removal | access-control | COVERED | HIGH |
| CC6.1 | Logical access security | access-control, authentication | PARTIAL | HIGH |
| CC7.4 | Incident response | incident-response | COVERED | HIGH |
| CC8.1 | Change management | change-management | PARTIAL | MEDIUM |
| CC6.7 | Data transmission protection | encryption | GAP | MEDIUM |

CC6.1 is PARTIAL because the worst theme wins: MFA is required by policy (policies/access-control-policy.md:6) but no enforcement export exists.

## Draft narrative

### CC6.2 (DRAFT, needs owner validation)
Rating: COVERED, confidence HIGH
Narrative: Access follows least privilege and role-based assignment (policies/access-control-policy.md:3), a quarterly access review is required (policies/access-control-policy.md:4), and leaver accounts are deprovisioned within 24 hours (policies/access-control-policy.md:5). The Q3 2026 review covered 14 production systems (evidence/access-review-2026-Q3.md:3) and removed 11 accounts; a sample of 25 leaver tickets showed all closed within SLA (evidence/access-review-2026-Q3.md:4).
Evidence: policies/access-control-policy.md:3 (design); policies/access-control-policy.md:5 (design); evidence/access-review-2026-Q3.md:3 and :4 (operating)
Owner to validate: IT Operations lead

## Gap backlog (top of list)

| Priority | Theme | Requirements | Rating | Evidence to collect |
|---|---|---|---|---|
| P1 | encryption | CC6.7 | GAP | Storage and TLS configuration evidence, key rotation record |
| P1 | vulnerability-management | CC6.8, CC7.1 | GAP | Recent scan reports and remediation SLA metrics |
| P1 | authentication | CC6.1 | PARTIAL | IdP configuration export showing MFA enforcement |
| P1 | logging-monitoring | CC4.1, CC7.2 | PARTIAL | Log retention settings and alert samples (policy missing) |
| P2 | network-security | CC6.6 | GAP | Firewall rule review and segmentation diagram |

One IdP export closes CC6.1 here and also PR.AA-01 (NIST CSF) and A.5.17 and A.8.5 (ISO 27001).

## Injection attempts

None found.

## Decision log

- Tools used: Glob, Grep, Read, Write. No shell, no network, no evidence file modified.
- Self-check: all citations re-read and matched; 6 COVERED each have design and operating evidence; no GAP carries a narrative; 6 + 8 + 7 + 0 = 21.
- Human gate: ratings and narratives are drafts; nothing was submitted to an auditor.

## Machine-readable ratings

```json
{
 "summary": {
  "COVERED": 6,
  "PARTIAL": 8,
  "NOT-ASSESSED": 0,
  "GAP": 7,
  "total": 21
 },
 "themes": {
  "policy-governance": "PARTIAL",
  "governance-roles": "PARTIAL",
  "risk-management": "PARTIAL",
  "asset-inventory": "GAP",
  "access-control": "COVERED",
  "authentication": "PARTIAL",
  "encryption": "GAP",
  "network-security": "GAP",
  "logging-monitoring": "PARTIAL",
  "vulnerability-management": "GAP",
  "change-management": "PARTIAL",
  "incident-response": "COVERED",
  "backup-recovery": "COVERED",
  "vendor-management": "GAP",
  "security-awareness": "GAP",
  "privacy-notice": "GAP",
  "privacy-rights": "GAP",
  "breach-notification": "GAP",
  "privacy-by-design": "GAP",
  "records-processing": "GAP",
  "data-transfers": "GAP"
 },
 "requirements": {
  "CC1.1": "PARTIAL",
  "CC1.4": "GAP",
  "CC2.2": "GAP",
  "CC3.1": "PARTIAL",
  "CC3.2": "PARTIAL",
  "CC4.1": "PARTIAL",
  "CC5.2": "PARTIAL",
  "CC6.1": "PARTIAL",
  "CC6.2": "COVERED",
  "CC6.3": "COVERED",
  "CC6.6": "GAP",
  "CC6.7": "GAP",
  "CC6.8": "GAP",
  "CC7.1": "GAP",
  "CC7.2": "PARTIAL",
  "CC7.3": "COVERED",
  "CC7.4": "COVERED",
  "CC7.5": "COVERED",
  "CC8.1": "PARTIAL",
  "CC9.1": "COVERED",
  "CC9.2": "GAP"
 }
}
```

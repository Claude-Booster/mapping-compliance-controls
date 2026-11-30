# Frameworks and themes

`data/patterns.json` holds an abridged index: requirement IDs with short own-words titles, each linked to one or two control themes. It is a working index for mapping, not the standards. Always verify wording against the licensed source. Adding a framework means adding a block under `frameworks`; every theme id used must exist in `themes` (the test suite checks this).

| Key | Framework | Requirements indexed |
|---|---|---|
| SOC2 | SOC 2 Trust Services Criteria, common criteria subset | 21 |
| ISO27001 | ISO/IEC 27001:2022 clause 6.1.2 plus selected Annex A | 16 |
| NISTCSF | NIST CSF 2.0 selected subcategories | 17 |
| GDPR | GDPR selected articles | 13 |

## Why themes

A theme is a kind of control (for example access-control). One policy plus one dated record can satisfy requirements in several frameworks, so rating themes once and projecting them onto requirements is the crosswalk. It also makes the backlog short: close one theme gap and many requirements move.

## Themes (21)

Each theme has `id`, `weight` (1 to 3), `title`, `regex` (evidence keywords), and `evidence_needed`. Weight 3: access-control, authentication, encryption, logging-monitoring, vulnerability-management, incident-response, breach-notification. Weight 2: policy-governance, risk-management, asset-inventory, network-security, change-management, backup-recovery, vendor-management, privacy-rights, privacy-by-design, records-processing, data-transfers. Weight 1: governance-roles, security-awareness, privacy-notice.

Weights are a prioritization heuristic: how often a missing control causes a qualified audit opinion or a reportable event. Adjust per organization in a policy file only if the user supplies one.

## Limits of regex sweeps

Keywords find candidates, they do not prove a control. Wording in other languages, screenshots, and PDFs are not searched; report them as unreadable and ask the user for text exports.

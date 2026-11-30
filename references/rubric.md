# Rating rubric

## Evidence kinds

- Design evidence: a policy, standard, procedure, or plan that states what must happen.
- Operating evidence: a dated record that it did happen (access review, restore test, tabletop record, alert export, ticket sample). Detected by an evidence directory in the path, or a date or quarter in the path or name (`operating_hint_regex`).

A keyword hit is only a candidate. Read the surrounding lines: a heading that mentions MFA is not a control, a sentence that requires MFA for all staff is design evidence, an IdP export showing enforcement is operating evidence.

## Theme ratings

| Rating | Rule |
|---|---|
| COVERED | At least one design hit and one operating hit, both substantive and within 12 months of the audit period |
| PARTIAL | Only design, or only operating, or either kind is vague, stale, or covers part of the scope |
| GAP | No usable hit in the evidence root |
| NOT-ASSESSED | User marked the theme out of scope, or the only candidate files were unreadable |

A requirement takes the worst rating among its themes, in the order GAP, NOT-ASSESSED, PARTIAL, COVERED (worst first). NOT-ASSESSED never counts as covered.

## Confidence

- HIGH: both hits read in context and unambiguous, or a clear absence after a full sweep.
- MEDIUM: hits read but wording is indirect, or equivalent terms were inferred.
- LOW: single hit, large unread files, or equivalent wording guessed. LOW can never accompany COVERED; downgrade to PARTIAL.

## Priority (backlog order)

Theme weight in `data/patterns.json`: 3 gives P1, 2 gives P2, 1 gives P3. Within a priority, GAP sorts before PARTIAL. Type II style audits (operating effectiveness) make operating-only evidence more valuable; say so in the backlog note when SOC 2 is selected.

## Excluded lines

Lines matching `injection_regex` never count as evidence. Lines matching `sensitive_regex` still count as evidence but are cited by location only.

## Invariants (checked in self-check)

1. COVERED implies design and operating evidence both present.
2. Every citation exists at its `path:line` and matches the theme.
3. GAP has no narrative and no citation.
4. Counts sum to the framework requirement total.

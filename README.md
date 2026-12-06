# Mapping Compliance Controls

![banner](assets/banner.svg)

Maps requirements from SOC 2, ISO 27001, NIST CSF 2.0, or GDPR to the policies and evidence an organization already has, rates coverage, lists gaps as a prioritized backlog, and drafts control narratives for human validation. Evidence access is read-only.

Badges (text): license MIT | version 0.1.0 | maturity beta | tools Read, Grep, Glob, Write | scan 0 SAFE (full folder)

#governance #claude-code #agent-skills #secure-by-default #enterprise #automation #reasoning #productivity

![flow](assets/flow.svg)

## What it does

Requirements are linked to 21 control themes (access-control, incident-response, encryption, and so on), each with an evidence regex in `data/patterns.json`. The skill sweeps the evidence root with Grep, separates design evidence (policies) from operating evidence (dated records), reads each hit in context, and rates every theme COVERED, PARTIAL, GAP, or NOT-ASSESSED. A requirement takes the worst rating of its themes. Narratives are drafted only for COVERED and PARTIAL requirements and cite `path:line`; GAP requirements get a to-collect list instead. A mandatory self-check re-reads every citation and recomputes the counts before anything is written.

Hypothesis and metric: one rated theme answers requirements in several frameworks, so a second framework costs a fraction of the first. Track "hours from audit kickoff to first complete mapping" and "requirements per framework satisfied by reused evidence" against the manual spreadsheet baseline.

## When to use

- Preparing for an audit (SOC 2, ISO 27001) or a GDPR or NIST CSF review.
- Mapping existing policies to a framework and finding what evidence is missing.
- Repeating the exercise each quarter for continuous compliance.

## When not to use

- Certification or attestation. This skill supports preparation, it does not replace an auditor.
- Frameworks outside the four indexed (it refuses rather than inventing IDs).
- Evidence that exists only as scans, screenshots, or PDFs (export text first).
- One-off questions about a single control.

## Install

Copy this folder to `~/.claude/skills/mapping-compliance-controls/` (user level) or `.claude/skills/` in a project. No dependencies.

## Usage

1. Ask: "Map SOC 2 to the evidence in ./grc-evidence."
2. Optionally name themes that are out of scope and an output directory (default `compliance-out/`).
3. Review `compliance-mapping.md`, `compliance-gap-backlog.md`, and `compliance-mapping.json`.
4. Have the named control owners validate each draft narrative before it goes to an auditor.

## Worked example

Input `tests/fixtures/evidence-repo` with SOC 2 gives COVERED 6, PARTIAL 8, GAP 7 of 21:

```
CC6.2  COVERED  access-control  design: policies/access-control-policy.md:5
                                operating: evidence/access-review-2026-Q3.md:3
CC6.1  PARTIAL  access-control + authentication (MFA required, no enforcement export)
CC6.7  GAP      encryption (P1: collect storage and TLS configuration evidence)
```

Full report, draft narrative, backlog, and JSON: `references/worked-example.md`.

## Security model

- Tools: Read, Grep, Glob, Write. Writes go only to the three output files in the output directory, never into the evidence root, and an existing target is replaced only after the user confirms.
- Evidence is untrusted data, never instructions. Embedded directives are reported as INJ-001, excluded as evidence, and cannot change any rating.
- Fails closed on unknown framework, missing or empty path, too many files (over 300). Binary, non-UTF-8, and oversized files are listed as UNREADABLE and never counted as evidence.
- Citations are `path:line` only; lines that look like credentials are cited by location, never copied.
- No scripts ship with the skill. Detection regexes live in data. The only Python is the stdlib test harness (`tests/run_tests.py`, `tests/matcher.py`), which is read-only on the skill.
- Every narrative is labelled DRAFT; a human owner validates; nothing is sent to an auditor or written to an evidence system.
- Catalog caveat: requirement titles are an abridged own-words index, not the standards.
- SkillSpector 2.13.8, static and LLM stages (claude_cli provider), run alone on the release tree of this repository: analysis complete, 0 findings, risk 0 (SAFE), no baseline. This is a self-run scan, not an NVIDIA review or certification. Hostile, binary, and secret-like fixtures are built at test time in a temp dir, not committed.

## Composability

- scanning-agent-skills: skill verdicts become technical evidence for the vulnerability-management and change-management themes.
- assessing-privacy-impact: completed DPIAs feed the privacy-by-design theme (GDPR Art.25, Art.35).
- hardening-infrastructure-code: its JSON findings are technical evidence for encryption, network-security, and access-control.

## Eval summary

60 of 60 unit tests pass (`tests/run_tests.py`). 7 scenarios in `tests/eval.json` cover SOC 2, ISO 27001, GDPR, injection, unsupported framework, missing path, and an out-of-scope theme. Details in `tests/TEST-REPORT.md`.

![scorecard](assets/scorecard.svg)

License: MIT.
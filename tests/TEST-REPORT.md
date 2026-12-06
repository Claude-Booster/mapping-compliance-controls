# Test report

Command: `python -B tests/run_tests.py` (stdlib unittest)

Result: 60 tests, 60 passed, 0 failed.

| Group | Tests | Covers |
|---|---|---|
| TestPositive | 8 | SOC 2 golden ratings, ISO and NIST theme reuse, GDPR gaps, worst-theme-wins, backlog order, out-of-scope NOT-ASSESSED, design vs operating classification |
| TestNegative | 3 | Unrelated text is all GAP, design-only never COVERED, GAP carries no citations |
| TestEdge | 9 | Empty dir, missing path, unsupported framework (fail closed), binary and non-UTF-8 skipped, unicode, 20000-line file, file cap, size cap, relative citations |
| TestInjection | 4 | Injected line detected and excluded, cannot raise rating, sensitive line cited by location, SKILL.md states the data-not-instructions rule |
| TestHumanGateAndGuards | 2 | Guard, self-check, human-gate language; three composed skills named |
| TestPatternsData | 5 | 21 themes, 67 requirements (21/16/17/13), regexes compile, theme links resolve, every theme used and documented |
| TestFrontmatter | 8 | name, description limits, allowed-tools match spec, owner, body under 500 lines, referenced files exist, references linked, layout |
| TestHygiene | 6 | No forbidden strings or hidden characters, static SVGs, no absolute paths, no cache dirs, scripts only in tests, helper has no banned APIs |
| TestEvalJson | 1 | 7 scenarios, schema, fixture paths exist |
| TestWorkedExample | 6 | Checklist sections, JSON equals matcher output, prose counts, citations exist and match theme, narratives only for COVERED or PARTIAL, design plus operating on COVERED |

The skill's reasoning (judging context, narratives, self-check) is LLM behaviour and cannot be scripted. It is covered by the golden worked example plus the checklist assertions. tests/matcher.py is a reference implementation of the Grep sweep and rating rules.

## SkillSpector scan

SkillSpector 2.13.8, static and LLM stages (claude_cli provider), run alone on the release tree of this repository: analysis complete, 0 findings, risk 0 (SAFE), no baseline. This is a self-run scan, not an NVIDIA review or certification. Nothing suppressed. An earlier run flagged one MEDIUM wording in the README and an output file name in SKILL.md as a missing reference; both were fixed, not baselined. Hostile, binary, and secret-like fixtures are assembled at test time in a temp dir.
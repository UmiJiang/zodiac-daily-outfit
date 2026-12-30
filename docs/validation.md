# Validation status / 验证状态

Release candidate: 0.7.4-rc1, updated 2026-12-30.

| Check | Status |
|---|---|
| Local package validator | Passed: structure, links, private paths, ranking metadata |
| Validator regression tests | 8/8 passed: null ranking, missing reference, private path, unverified ranking, reversed ranking, valid candidate, weekly-theme scope, required runtime channels |
| Offline selection | 6/6 passed, including seven distinct families with sufficient simulated evidence, cross-year week, invalid month, same-family collisions channel progression and display names across clothing preferences |
| Live spot check | Dec 29 Aries daily colors found in TVBS and RSK. Dec 30 weekly coverage found at Shiitake. Partial observations only, no complete multi-host replay. |
| Everyday items | Manual replay of four previous reminders in two clothing directions, including comparison with non-decorative items. Conditional examples are suggestions, not known user habits. No automated styling or independent agent verification. |
| Official skill-creator validator | Not run successfully: current Python lacks PyYAML |
| Fresh installation into another agent | Not tested for this candidate |
| Live daily/weekly color selection | Ranking metadata published; rolling-page/dated-source observations documented; independent live cross-agent test pending |
| Text/image behavioral cases | Acceptance cases documented; independent runs pending |
| Image visual inspection | No image generated for this candidate |
| GitHub publication | Public preview repository: UmiJiang/zodiac-daily-outfit; not a validated stable release |

Earlier Cue results revealed source, date, mode and small-item failures. They are problem evidence, not a passing compatibility test for this release. No screenshots or private transcripts are bundled.

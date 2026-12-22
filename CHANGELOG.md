# Changelog

## 1.1.0 (2026-12-22)
- PDF: `--check` command, readable Chromium errors, HTML fallback, `DESIGNLENS_CHROMIUM`, docs/INSTALL.md.
- Arabic reports: Latin runs isolated so punctuation and links read correctly.
- Sources: added WCAG 2.4.7, 2.4.11, 1.4.1, 1.4.4/1.4.10, 1.4.12 and an Arabic typography file based on W3C alreq.
- Contrast: region sweep, measured/estimate labels, borderline and inconclusive verdicts, optional text finder.
- Validator: requires `basis`, recomputes contrast ratios, limits confidence, blocks behaviour claims. Findings files from 1.0 need the new field.
- Annotation: collision-free placement with leader lines; transparency and colour profile kept.
- New compare.py for recheck and comparison.
- Tests: third-party CSS with axe-core as contrast oracle, collisions, workflows, failure cases.

## 1.0.0 (2026-12-22)
- First release: skill, knowledge base, validator, report generator, annotator, contrast tool, tests.

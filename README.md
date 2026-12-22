# DesignLens AI

**See Beyond the Design. Understand Every Detail.**

A Claude Skill that audits graphic design and UI/UX images and returns findings with severity, confidence, location, sources and fixes.

## Objectives
Detect, explain, reference, recommend and improve, while keeping errors apart from preferences.

## Features
- Graphic audit: composition, hierarchy, typography, colour, communication, production.
- UI/UX audit: Nielsen heuristics, selected Laws of UX, WCAG checks, component consistency.
- Markdown, HTML and PDF reports (English or Arabic labels), annotated PNG, contrast measurement.
- A validator that rejects unregistered sources, free URLs, Low-confidence Critical issues and preferences rated above Suggestion.

## Knowledge base
`references/` holds one file per area. Each principle lists definition, category, good practice, violations, detection, importance, fix, source and URL. `verified-sources.md` separates checked URLs from unverified reading.

## Report structure
Executive summary, evaluation, issue statistics, findings, roadmap, items that require testing.

## Commands
/audit, /graphic-audit, /uiux-audit, /quick-review, /deep-review, /compare, /recheck, /references. These are phrases the skill recognises, not registered app commands. Plain Arabic or English requests work too.

## Accuracy controls
- Contrast sweep of every text region; measured values are labelled apart from pixel estimates.
- Borderline and unreliable estimates are not reported as confirmed failures.
- The validator recomputes ratios and rejects behaviour claims a screenshot cannot show.

## Workflows
    python scripts/compare.py recheck old.json new.json --out recheck.md
    python scripts/compare.py compare a.json b.json --out comparison.md

## Installation and troubleshooting
See `docs/INSTALL.md`.

## Testing
Run `for t in tests/test-*.py; do python "$t"; done`. Results and known misses: `tests/test-results.md`.

## Architecture
SKILL.md (workflow), references/, templates/, scripts/, docs/, examples/, tests/.

## Limitations
- Static images only: no interaction, keyboard, screen reader or responsive testing.
- Pixel contrast estimates read thin small text lower than it is, and are unreliable on photos and gradients.
- The optional text finder is not exhaustive and was tested in English only.
- Marker positions depend on the boxes the model gives; view the annotated image.
- Scores are a judgment aid.
- Visual audit accuracy has not been measured by a blind or independent reviewer.
- The listed books and several sites were not read, so nothing is attributed to them.
- W3C Arabic layout requirements are a work-in-progress note, not a standard, and give no line height numbers.
- Print production needs source files and the printer's specification.

## Third-party test material
`tests/real-world/` contains TodoMVC app CSS 2.4.3 (CC BY 4.0, TodoMVC project, unmodified) and Bootstrap 5.3.3 CSS (MIT), with their licence files. The test pages that use them were written for this project.

## Credits
Developer: Mohamed Abbas. GitHub profile: https://github.com/Designer-Mohamed-Abbas

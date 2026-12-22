# Test results (2026-12-22, version 1.1.0)

## Automated
Six files, run one at a time: structure, validation, report and PDF generation, contrast accuracy, annotation, workflows. All passed on Linux at packaging time. They test the scripts, not the quality of a model's design judgment.

## Contrast estimator against an independent tool
axe-core 4.10.2 computed ratios from the DOM of pages styled with TodoMVC and Bootstrap CSS; the estimator read only screenshots. Raw data: real-world/oracle-results.json.

| Measure | Result |
|---|---|
| Elements with a reference ratio | 27 (7 are the Arabic page, using the English page's ratios for the same CSS classes) |
| Estimator decided pass or fail | 16, all agreed with the reference |
| Estimator said borderline | 11, left undecided |
| Within 0.1 of the reference | 22 |

Weaknesses seen:
- Thin small text reads low (TodoMVC footnote: reference 7.75, estimate 3.96). The borderline band stopped a false failure here, but the band is not a guarantee.
- Real failures near 4.5 (.text-black-50 at 3.94, .btn-light at 4.44) came out borderline, not confirmed. Source colours are needed.
- A box that missed the text first reported a failure (1.09:1). Ratios under 1.15 are now inconclusive.
- axe-core does not test placeholder colour: its ratio for the input is the typed text colour, while the screenshot shows the placeholder.
- axe-core returned no result for most Arabic elements; the cause was not investigated.

## Visual audits
Performed by the same Claude model that built the skill and, for the synthetic cases, drew the images. **Not blind and not independent.**

| Material | Outcome |
|---|---|
| 8 synthetic cases | Planted problems reported. In 1.0 two contrast failures were missed on the first pass (placeholder 2.85:1, green button 3.43:1) and added after review |
| Valid unconventional poster | No error reported, one Suggestion |
| No-context mark | No findings, context requested |
| TodoMVC page (third-party CSS) | Faint placeholder and tiny footnote reported. Completed-item and footnote contrast estimates were borderline and not reported: possible misses |
| Revised cases 2, 3, 4 | Recheck and compare run end to end. Case 3: one fixed, one not fixed. Case 4: one item "Cannot verify" (hit area) |

No false positive was identified, but nobody independent looked, so that is not evidence of none.

## Annotation
Markers were inspected by eye on cases 1, 3, 4, 5, 6 and the TodoMVC page. Two loose boxes (dashboard buttons, TodoMVC footnote) were corrected. Collision handling is tested with 25 identical boxes.

## PDF
English and Arabic PDFs generated. All Arabic pages were inspected by eye for direction, punctuation and links. English pages were not inspected page by page in this version.

## Not tested
Upload and triggering in claude.ai, the slash phrases in a live chat, Windows and macOS, Chromium download from a clean machine, photos and gradients, Arabic text finding, real client designs.

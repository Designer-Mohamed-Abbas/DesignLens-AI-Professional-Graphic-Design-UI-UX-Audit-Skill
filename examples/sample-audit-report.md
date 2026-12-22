# DesignLens AI: Case 4: delete account screen

## Executive summary

- **Design type:** Mobile app screen
- **Purpose:** Assumed from the visible content
- **Scope:** Single static image
- **Overall assessment:** The destructive choice is easy to hit by mistake and the error is unreadable in meaning.

### Priority issues

- DL-001: Delete and Keep look identical (Critical)
- DL-002: Error message is a code (Major)
- DL-003: Placeholders act as labels (Major)

## Evaluation

No numeric score: fewer than 4 criteria could be rated.

- usability: not rated. 
- visual: not rated. 
- accessibility: not rated. 
- navigation: not rated. 
- consistency: not rated. 
- interaction: not rated. 

Method: equal-weight average of rated criteria (0-5), scaled to 100. A judgment aid, not a scientific measurement.

## Issue statistics

- Critical: 1
- Major: 4
- Minor: 1
- Suggestion: 0

## Detailed findings

### DL-001: Delete and Keep look identical

- **Category:** Error prevention
- **Type:** usability
- **Severity:** Critical
- **Confidence:** High
- **Location:** Bottom buttons
- **Observed problem:** Both buttons are the same red, size and weight, side by side.
- **Why it matters:** Someone can delete the account by mistake.
- **Principle:** Error prevention
- **Impact:** Someone can delete the account by mistake.
- **Solution:** Make Keep a neutral outline button, separate them, and confirm deletion.
- **Steps:** (1) Make Keep a neutral outline button, separate them, and confirm deletion. (2) Re-run /recheck on the revised file.
- **Basis:** visible
- **Reference:** [Nielsen Norman Group: 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)
- **Verification:** Re-run /recheck on the revised file.

### DL-002: Error message is a code

- **Category:** Error recovery
- **Type:** usability
- **Severity:** Major
- **Confidence:** High
- **Location:** Under the fields
- **Observed problem:** 'Error 0x80 occurred' with no cause or next step.
- **Why it matters:** The user cannot recover.
- **Principle:** Error recovery
- **Impact:** The user cannot recover.
- **Solution:** State what failed and what to do, next to the field.
- **Steps:** (1) State what failed and what to do, next to the field. (2) Re-run /recheck on the revised file.
- **Basis:** visible
- **Reference:** [Nielsen Norman Group: 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)
- **Verification:** Re-run /recheck on the revised file.

### DL-003: Placeholders act as labels

- **Category:** Forms
- **Type:** usability
- **Severity:** Major
- **Confidence:** High
- **Location:** Both fields
- **Observed problem:** No visible labels outside the fields.
- **Why it matters:** The prompt disappears once typing starts.
- **Principle:** Recognition rather than recall
- **Impact:** The prompt disappears once typing starts.
- **Solution:** Add a persistent label above each field.
- **Steps:** (1) Add a persistent label above each field. (2) Re-run /recheck on the revised file.
- **Basis:** visible
- **Reference:** [Nielsen Norman Group: 10 Usability Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/)
- **Verification:** Re-run /recheck on the revised file.

### DL-004: Field borders almost invisible

- **Category:** Accessibility
- **Type:** accessibility
- **Severity:** Major
- **Confidence:** High
- **Location:** Both fields
- **Observed problem:** #eeeeee border on white, about 1.16:1.
- **Why it matters:** Users may not see where to type.
- **Principle:** Non-text contrast 1.4.11
- **Impact:** Users may not see where to type.
- **Solution:** Use a border of #767676 or darker.
- **Steps:** (1) Use a border of #767676 or darker. (2) contrast.py on border and background; expect 3:1.
- **Basis:** measured: #eeeeee / #ffffff = 1.16:1
- **Reference:** [W3C WAI: Understanding SC 1.4.11 (WCAG 2.2)](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast)
- **Verification:** contrast.py on border and background; expect 3:1.

### DL-006: Placeholder text fails contrast

- **Category:** Accessibility
- **Type:** accessibility
- **Severity:** Major
- **Confidence:** High
- **Location:** Both fields
- **Observed problem:** #999999 on white, 2.85:1.
- **Why it matters:** The only prompt is faint.
- **Principle:** Text contrast 1.4.3
- **Impact:** The only prompt is faint.
- **Solution:** Use #595959 (7:1).
- **Steps:** (1) Use #595959 (7:1). (2) contrast.py; expect at least 4.5:1.
- **Basis:** measured: #999999 / #ffffff = 2.85:1
- **Reference:** [W3C WAI: Understanding SC 1.4.3 (WCAG 2.1)](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum)
- **Verification:** contrast.py; expect at least 4.5:1.

### DL-005: Close control looks very small

- **Category:** Accessibility
- **Type:** accessibility
- **Severity:** Minor
- **Confidence:** Low
- **Location:** Top right
- **Observed problem:** A small 'x' glyph; its hit area is not visible.
- **Why it matters:** It may be hard to tap.
- **Principle:** Target size 2.5.8
- **Impact:** It may be hard to tap.
- **Solution:** Give it a hit area of at least 24 by 24 CSS px.
- **Steps:** (1) Give it a hit area of at least 24 by 24 CSS px. (2) Inspect the hit area in the design file.
- **Basis:** visible
- **Reference:** [W3C WAI: What's New in WCAG 2.2](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/)
- **Verification:** Inspect the hit area in the design file.

## Roadmap

### Priority 1: Critical fixes

Blocks the main purpose, so it goes first.

- DL-001: Make Keep a neutral outline button, separate them, and confirm deletion.

### Priority 2: Major improvements

Clear harm to quality or use.

- DL-002: State what failed and what to do, next to the field.
- DL-003: Add a persistent label above each field.
- DL-004: Use a border of #767676 or darker.
- DL-006: Use #595959 (7:1).

### Priority 3: Minor refinements

Polish once the above is done.

- DL-005: Give it a hit area of at least 24 by 24 CSS px.

## Requires testing

- Actual hit areas
- Whether a confirmation step follows Delete
- Keyboard and screen reader behaviour

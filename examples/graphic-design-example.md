# DesignLens AI: Case 1: social ad

## Executive summary

- **Design type:** Social media advertisement
- **Purpose:** Assumed from the visible content
- **Scope:** Single static image
- **Overall assessment:** The offer is cut off and the action is nearly invisible.

### Priority issues

- DL-001: Offer line is clipped (Critical)
- DL-002: Body copy is tiny and repetitive (Major)
- DL-003: Call to action barely visible (Major)

## Evaluation

**Score: 30/100**

- composition: 1/5. Clipped line, large empty lower half
- typography: 1/5. Mixed families, tiny body
- color: 4/5. Dark on cream reads well
- hierarchy: 1/5. Offer and action not dominant
- communication: 1/5. Offer incomplete
- consistency: 1/5. Two unrelated styles

Method: equal-weight average of rated criteria (0-5), scaled to 100. A judgment aid, not a scientific measurement.

## Issue statistics

- Critical: 1
- Major: 2
- Minor: 1
- Suggestion: 0

## Detailed findings

### DL-001: Offer line is clipped

- **Category:** Layout
- **Type:** error
- **Severity:** Critical
- **Confidence:** High
- **Location:** Upper right
- **Observed problem:** The offer line runs past the right edge; the last word is incomplete.
- **Why it matters:** The main offer cannot be read in full.
- **Principle:** Margins and safe area
- **Impact:** The main offer cannot be read in full.
- **Solution:** Break the line into two and keep at least 40 px side margins.
- **Steps:** (1) Break the line into two and keep at least 40 px side margins. (2) Re-run /recheck on the revised file.
- **Basis:** visible
- **Reference:** Professional judgment, no external source
- **Verification:** Re-run /recheck on the revised file.

### DL-002: Body copy is tiny and repetitive

- **Category:** Typography
- **Type:** usability
- **Severity:** Major
- **Confidence:** Medium
- **Location:** Middle
- **Observed problem:** Four identical small lines form a dense block.
- **Why it matters:** Likely unreadable on a phone; repetition adds nothing.
- **Principle:** Body text size
- **Impact:** Likely unreadable on a phone; repetition adds nothing.
- **Solution:** Keep one sentence and set it at 28 px or more on this 800 px canvas.
- **Steps:** (1) Keep one sentence and set it at 28 px or more on this 800 px canvas. (2) Re-run /recheck on the revised file.
- **Basis:** visible
- **Reference:** [Butterick's Practical Typography: Summary of key rules](https://practicaltypography.com/summary-of-key-rules.html)
- **Verification:** Re-run /recheck on the revised file.

### DL-003: Call to action barely visible

- **Category:** Hierarchy
- **Type:** usability
- **Severity:** Major
- **Confidence:** High
- **Location:** Bottom right
- **Observed problem:** 'Shop now' is small plain text.
- **Why it matters:** Readers do not know what to do next.
- **Principle:** Contrast as emphasis
- **Impact:** Readers do not know what to do next.
- **Solution:** Make it a filled button with text of 28 px or more, near the offer.
- **Steps:** (1) Make it a filled button with text of 28 px or more, near the offer. (2) Re-run /recheck on the revised file.
- **Basis:** visible
- **Reference:** [Nielsen Norman Group: 5 Principles of Visual Design](https://www.nngroup.com/articles/principles-visual-design/)
- **Verification:** Re-run /recheck on the revised file.

### DL-004: Unrelated typefaces and no shared axis

- **Category:** Typography
- **Type:** inconsistency
- **Severity:** Minor
- **Confidence:** High
- **Location:** Headline and offer
- **Observed problem:** A serif headline and a monospace offer start at different left positions.
- **Why it matters:** The pieces read as unrelated.
- **Principle:** Typographic hierarchy
- **Impact:** The pieces read as unrelated.
- **Solution:** Use one family in two weights and align both to a 40 px left margin.
- **Steps:** (1) Use one family in two weights and align both to a 40 px left margin. (2) Re-run /recheck on the revised file.
- **Basis:** visible
- **Reference:** [Nielsen Norman Group: 5 Principles of Visual Design](https://www.nngroup.com/articles/principles-visual-design/)
- **Verification:** Re-run /recheck on the revised file.

## Roadmap

### Priority 1: Critical fixes

Blocks the main purpose, so it goes first.

- DL-001: Break the line into two and keep at least 40 px side margins.

### Priority 2: Major improvements

Clear harm to quality or use.

- DL-002: Keep one sentence and set it at 28 px or more on this 800 px canvas.
- DL-003: Make it a filled button with text of 28 px or more, near the offer.

### Priority 3: Minor refinements

Polish once the above is done.

- DL-004: Use one family in two weights and align both to a 40 px left margin.

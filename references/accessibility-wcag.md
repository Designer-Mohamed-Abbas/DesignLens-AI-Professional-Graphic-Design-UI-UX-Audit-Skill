# Accessibility (WCAG)

## Text contrast 1.4.3 (AA)

- **Definition:** Luminance contrast between text and its background.
- **Design category:** Accessibility
- **Good implementation:** At least 4.5:1, or 3:1 for large text (18 pt, or 14 pt bold). Logos are treated separately.
- **Common violations:** Light grey on white; text over busy photos.
- **How to detect:** Measure with scripts/contrast.py from source colours. Pixel sampling is an estimate. Thresholds are not rounded.
- **Why it matters:** People with low vision cannot read faint text.
- **Recommended fix:** Darken or lighten one colour, or add a solid backing.
- **Relevant source:** W3C WAI: Understanding SC 1.4.3 (WCAG 2.1) [W3C-CONTRAST], official-standard guidance
- **Source URL:** https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum

## Non-text contrast 1.4.11 (AA)

- **Definition:** Contrast of controls, states and meaningful graphics against adjacent colours.
- **Design category:** Accessibility
- **Good implementation:** At least 3:1. Inactive controls are exempt.
- **Common violations:** Pale input borders, faint icons, weak chart series.
- **How to detect:** Sample the cue needed to identify the control.
- **Why it matters:** Controls become invisible to some users.
- **Recommended fix:** Strengthen the border, fill or icon.
- **Relevant source:** W3C WAI: Understanding SC 1.4.11 (WCAG 2.2) [W3C-NONTEXT], official-standard guidance
- **Source URL:** https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast

## Target size 2.5.8 (AA)

- **Definition:** Size of pointer targets.
- **Design category:** Accessibility
- **Good implementation:** At least 24 by 24 CSS px, with listed exceptions such as spacing and inline links.
- **Common violations:** Tiny close icons packed together.
- **How to detect:** Needs CSS pixel scale. A screenshot with unknown density gives Low confidence.
- **Why it matters:** Mis-taps.
- **Recommended fix:** Enlarge the hit area or add spacing.
- **Relevant source:** W3C WAI: What's New in WCAG 2.2 [W3C-NEW22], official-standard guidance
- **Source URL:** https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/

## Focus visible 2.4.7 (AA)

- **Definition:** Keyboard operable interfaces have a mode where focus is visible.
- **Design category:** Accessibility
- **Good implementation:** A clear, lasting focus indicator.
- **Common violations:** No focus style, or one that disappears.
- **How to detect:** Cannot be seen in a static image unless the focused state is shown. Always requires testing.
- **Why it matters:** Keyboard users lose their place.
- **Recommended fix:** Add a clear outline and test with the keyboard.
- **Relevant source:** W3C WAI: Understanding SC 2.4.7 Focus Visible, level AA [W3C-FOCUSVIS], official-standard guidance
- **Source URL:** https://www.w3.org/WAI/WCAG22/Understanding/focus-visible

## Focus appearance 2.4.13 (AAA)

- **Definition:** Size and contrast of the focus indicator.
- **Design category:** Accessibility
- **Good implementation:** At least the area of a 2 CSS px perimeter with sufficient change of contrast.
- **Common violations:** Hairline or faint outline.
- **How to detect:** Needs the focused state. AAA: never report as an AA failure.
- **Why it matters:** A faint indicator is easy to miss.
- **Recommended fix:** Use a solid 2 px or thicker outline.
- **Relevant source:** W3C WAI: Understanding SC 2.4.13, level AAA (WCAG 2.2) [W3C-FOCUS], official-standard guidance
- **Source URL:** https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance

## Focus not obscured 2.4.11 (AA)

- **Definition:** A focused component is not entirely hidden by author content.
- **Design category:** Accessibility
- **Good implementation:** Sticky bars never cover the focused control.
- **Common violations:** Fixed footer hiding focused fields.
- **How to detect:** Requires interaction testing.
- **Why it matters:** Keyboard users cannot see where they are.
- **Recommended fix:** Offset scrolling or resize overlays.
- **Relevant source:** W3C: Web Content Accessibility Guidelines 2.2 [W3C-WCAG22], official standard
- **Source URL:** https://www.w3.org/TR/WCAG22/

## Use of color 1.4.1 (A)

- **Definition:** Colour is not the only visual way to convey information.
- **Design category:** Accessibility
- **Good implementation:** Errors and states also use text, icon or shape.
- **Common violations:** Red border alone marks an error.
- **How to detect:** Ask what remains in greyscale.
- **Why it matters:** Some users cannot perceive the difference.
- **Recommended fix:** Add a label, icon or pattern.
- **Relevant source:** W3C: Web Content Accessibility Guidelines 2.2 [W3C-WCAG22], official standard
- **Source URL:** https://www.w3.org/TR/WCAG22/

## Resize text 1.4.4 and reflow 1.4.10 (AA)

- **Definition:** Text can be enlarged and content reflows without loss.
- **Design category:** Accessibility
- **Good implementation:** Layout survives enlargement.
- **Common violations:** Clipping after zoom.
- **How to detect:** Cannot be judged from a screenshot. Requires testing.
- **Why it matters:** Low vision users lose content.
- **Recommended fix:** Use flexible units and test.
- **Relevant source:** W3C: Web Content Accessibility Guidelines 2.2 [W3C-WCAG22], official standard
- **Source URL:** https://www.w3.org/TR/WCAG22/

## Text spacing 1.4.12 (AA)

- **Definition:** No loss of content when users increase spacing (line height to 1.5 and others).
- **Design category:** Accessibility
- **Good implementation:** Containers grow with text.
- **Common violations:** Clipped labels after overrides.
- **How to detect:** A user override test. It does NOT require designs to ship with 1.5 line height. Some spacing properties do not apply to every script.
- **Why it matters:** Readers who adjust spacing lose text.
- **Recommended fix:** Avoid fixed height text boxes.
- **Relevant source:** W3C WAI: Understanding SC 1.4.12 Text Spacing, level AA [W3C-SPACING], official-standard guidance
- **Source URL:** https://www.w3.org/WAI/WCAG22/Understanding/text-spacing

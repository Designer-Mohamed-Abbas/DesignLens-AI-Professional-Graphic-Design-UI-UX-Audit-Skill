# Typography

## Body text size

- **Definition:** Size of running text on its output medium.
- **Design category:** Typography
- **Good implementation:** Web body text around 15-25 px; print around 10-12 pt.
- **Common violations:** Tiny body copy or legal text carrying important information.
- **How to detect:** Needs real output size. From a screenshot without scale, mark confidence Medium or Low.
- **Why it matters:** Small text is slow or impossible to read.
- **Recommended fix:** Raise size at the real viewing size.
- **Relevant source:** Butterick's Practical Typography: Summary of key rules [BUTTERICK], professional recommendation
- **Source URL:** https://practicaltypography.com/summary-of-key-rules.html

## Line spacing

- **Definition:** Vertical distance between lines of body text.
- **Design category:** Typography
- **Good implementation:** About 120-145% of point size for body text.
- **Common violations:** Colliding lines or lines so far apart they stop reading as a paragraph.
- **How to detect:** Compare baseline gap with text size. Arabic script often needs more; treat ratios as Latin guidance.
- **Why it matters:** Affects tracking from line to line.
- **Recommended fix:** Adjust leading, then re-check the block.
- **Relevant source:** Butterick's Practical Typography: Summary of key rules [BUTTERICK], professional recommendation
- **Source URL:** https://practicaltypography.com/summary-of-key-rules.html

## Line length

- **Definition:** Average characters per line.
- **Design category:** Typography
- **Good implementation:** About 45-90 characters including spaces.
- **Common violations:** Full width paragraphs or one or two words per line in body copy.
- **How to detect:** Count characters in a typical line. Does not apply to headlines.
- **Why it matters:** Long lines make the next line hard to find.
- **Recommended fix:** Change column width or size.
- **Relevant source:** Butterick's Practical Typography: Line length [BUTTERICK-LINE], professional recommendation
- **Source URL:** https://practicaltypography.com/line-length.html

## Typographic hierarchy

- **Definition:** Heading, subheading and body are told apart at a glance.
- **Design category:** Typography
- **Good implementation:** Consistent, distinct treatment per level.
- **Common violations:** Headline and body nearly identical; more than 2-3 competing families.
- **How to detect:** List styles in use and assign each a role.
- **Why it matters:** Readers cannot scan.
- **Recommended fix:** Define a small type scale and apply it consistently.
- **Relevant source:** Nielsen Norman Group: 5 Principles of Visual Design [NNG-VISUAL], professional recommendation
- **Source URL:** https://www.nngroup.com/articles/principles-visual-design/

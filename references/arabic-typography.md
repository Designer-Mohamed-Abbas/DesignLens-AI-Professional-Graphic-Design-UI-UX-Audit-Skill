# Arabic typography and RTL

## Letter joining and shaping

- **Definition:** Arabic is cursive; letters take isolated, initial, medial or final forms and join where they can.
- **Design category:** Arabic typography
- **Good implementation:** Connected words with correct contextual forms.
- **Common violations:** Detached letters, or letters in reverse order, typical of software without Arabic shaping.
- **How to detect:** Read each Arabic word at full size. If unsure of a word, say so.
- **Why it matters:** Broken shaping makes text wrong, not just ugly.
- **Recommended fix:** Set the text in software with Arabic shaping and a font that supports it, then proofread.
- **Relevant source:** W3C: Arabic & Persian Layout Requirements [W3C-ALREQ], Group Draft Note (work in progress, not a standard)
- **Source URL:** https://www.w3.org/TR/alreq/

## Lam-alef ligature

- **Definition:** Lam followed by alef takes a special joined shape.
- **Design category:** Arabic typography
- **Good implementation:** The ligature appears.
- **Common violations:** Separate lam and alef shapes.
- **How to detect:** Look for every lam plus alef pair.
- **Why it matters:** The source calls rendering without it incorrect.
- **Recommended fix:** Enable shaping or change font.
- **Relevant source:** W3C: Arabic & Persian Layout Requirements [W3C-ALREQ], Group Draft Note (work in progress, not a standard)
- **Source URL:** https://www.w3.org/TR/alreq/

## Right to left direction

- **Definition:** Arabic runs right to left while numbers and Latin run left to right; page structure follows the main script.
- **Design category:** Arabic typography
- **Good implementation:** Right aligned text, mirrored structure, punctuation on the correct side.
- **Common violations:** Full stop at the wrong end, left aligned Arabic paragraphs, scrambled mixed text.
- **How to detect:** Check punctuation, brackets, list markers and mixed Arabic and Latin lines.
- **Why it matters:** Wrong direction changes reading order.
- **Recommended fix:** Set paragraph direction to RTL and isolate Latin runs.
- **Relevant source:** W3C: Arabic & Persian Layout Requirements [W3C-ALREQ], Group Draft Note (work in progress, not a standard)
- **Source URL:** https://www.w3.org/TR/alreq/

## Spacing between letters

- **Definition:** Stretching Arabic is not the same as letter-spacing in non-cursive scripts.
- **Design category:** Arabic typography
- **Good implementation:** No tracking applied to Arabic; elongation is deliberate and limited.
- **Common violations:** Tracking that opens gaps inside words.
- **How to detect:** Look for breaks between letters that should join.
- **Why it matters:** Words fall apart.
- **Recommended fix:** Set tracking to 0 for Arabic.
- **Relevant source:** W3C: Arabic & Persian Layout Requirements [W3C-ALREQ], Group Draft Note (work in progress, not a standard)
- **Source URL:** https://www.w3.org/TR/alreq/

## Line height

- **Definition:** Arabic ascenders and descenders extend much further than Latin ones.
- **Design category:** Arabic typography
- **Good implementation:** Lines and diacritics never collide, mixed scripts align.
- **Common violations:** Touching or clipped dots and marks.
- **How to detect:** Zoom on line boundaries. The source gives no numeric ratio.
- **Why it matters:** Collisions damage legibility.
- **Recommended fix:** Increase line height until marks are clear.
- **Relevant source:** W3C: Arabic & Persian Layout Requirements [W3C-ALREQ], Group Draft Note (work in progress, not a standard)
- **Source URL:** https://www.w3.org/TR/alreq/

## Justification and kashida

- **Definition:** Justification can use spaces, alternate shapes, ligatures and kashida, each with limits.
- **Design category:** Arabic typography
- **Good implementation:** Even texture.
- **Common violations:** Many long kashidas or wide rivers of space.
- **How to detect:** Look at the overall texture of the paragraph.
- **Why it matters:** Uneven colour slows reading.
- **Recommended fix:** Reduce kashida or right align.
- **Relevant source:** W3C: Arabic & Persian Layout Requirements [W3C-ALREQ], Group Draft Note (work in progress, not a standard)
- **Source URL:** https://www.w3.org/TR/alreq/

## Numerals

- **Definition:** Arabic-script regions use different digit families.
- **Design category:** Arabic typography
- **Good implementation:** One family chosen for the audience and used consistently.
- **Common violations:** Mixed digit families in one design.
- **How to detect:** Compare all numbers.
- **Why it matters:** Inconsistency looks like an error and can confuse.
- **Recommended fix:** Pick one; the brief decides which.
- **Relevant source:** W3C: Arabic & Persian Layout Requirements [W3C-ALREQ], Group Draft Note (work in progress, not a standard)
- **Source URL:** https://www.w3.org/TR/alreq/

## Arabic readability

- **Definition:** Comfortable reading of Arabic at the output size.
- **Design category:** Arabic typography
- **Good implementation:** Open shapes, adequate size, calm display fonts for titles only.
- **Common violations:** Decorative fonts for long or small text.
- **How to detect:** Judgment. Latin size and measure numbers do not transfer directly.
- **Why it matters:** Small or ornate Arabic is hard to read.
- **Recommended fix:** Use a plain text face and increase size.
- **Relevant source:** Professional judgment (no verified source; never cite as a standard)
- **Source URL:** none

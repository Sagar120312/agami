# Recipes

Each recipe: what it is good for, the beats, and the core code. Keep its taste rules; change the subject.

## 1. Line draws itself, number counts with the tip

**For:** growth, progress, a stat with a story. One line, one number.
**Beats:** axis fades in (0-0.3 s) → line draws (0.3-2.3 s) while the number follows the value under the tip → lands on the final value, small pulse → hold.
```js
const path = svg.querySelector('path'); path.setAttribute('pathLength', 1);
path.style.strokeDasharray = 1;
function render(t) {
  const k = easeOut(range(t, .3, 2.3));
  path.style.strokeDashoffset = 1 - k;
  const i = k * (values.length - 1), a = Math.floor(i), b = Math.min(a + 1, values.length - 1);
  num.textContent = fmt.format(lerp(values[a], values[b], i - a));
  num.style.transform = `scale(${1 + .06 * Math.sin(Math.PI * range(t, 2.3, 2.6))})`;
}
```
Taste: real numbers only; if only start and end exist, say the curve is illustrative. No "83x!" chips.

## 2. Exploded view with leader lines

**For:** what's inside a product (phone, battery pack, shoe sole, machine).
**Beats:** object turns slowly → layers lift apart in order, top first, 80-120 ms apart → a leader line draws from each part to its label → labels fade in, numbered top to bottom → hold.
- Each layer: `y = base + spread * index * easeOut(range(t, start + i*0.1, start + i*0.1 + .8))`.
- Labels are HTML positioned by projecting the part's anchor: `v.copy(anchor).project(camera)` → screen x/y; lines in an SVG overlay. Keep labels on one side, never over the object.
- Accent colour on numbers and one highlighted part only.

## 3. Route draws, pin drops, card lands

**For:** journeys, delivery, "from A to B", store locator.
**Beats:** map settles (0-0.5 s) → route draws while the camera follows the moving dot → pin drops with overshoot (`backOut`) → ETA or distance counts → destination card fades in → camera pulls back.
- Route as a tube or line with a `drawRange` (3D) or `stroke-dashoffset` (SVG) driven by `k`.
- Camera target = point on the route at `k`, looking ahead to `k + .05`.
- One route, one pin, no extra arrows.

## 4. Build-up, piece by piece

**For:** "how it's made", features adding up, assembling a product, stacking value.
**Beats:** base appears → pieces drop in, each with a tiny settle → the last piece is the payoff (a light turns on, the roof lands) → hold.
- Piece `i` starts at `t0 + i * gap * (1 - i/n * .4)` (slightly accelerating).
- Drop: `y = kf(local, [[0, 1.2], [.35, 0]], easeOut)` plus a 2-4% squash on contact.

## 5. Drop-in labels and tags

**For:** comparisons to scale, spec callouts, planets, sizes.
**Beats:** items slide or drop in one at a time with their label → the hero tag pops at the payoff with `backOut` and a small pulse.
- Rounded pill labels, one bright colour each at most; one hero tag.

## 6. Text swap: setup line → turn line

**For:** quiet statement animations, section intros.
- Line one fades in → at the turn it blurs/fades out up 8 px while line two rises in.
- Lowercase or sentence case, under ~30 characters, no exclamation marks.

## 7. Pulse ring and light-up

**For:** the payoff moment, a live status that really is live.
- Ring: scale 0.6 → 1.6, opacity .6 → 0, 600-900 ms, once (or every few seconds only if it is genuinely live).
- Light-up: emissive intensity 0 → 1.5 with ease-out; tips/cells light in a fast stagger from the root outwards.

## 8. Scroll story (web)

**For:** product pages that explain several features.
- Fixed canvas, one HTML section per beat (min-height 100vh), one GSAP timeline scrubbed by scroll, one keyframe state per section.
- A progress signature (altitude, distance, depth, time) counts with scroll progress.
- Under reduced motion: sections jump to their state on enter.
- See `3d-motion.md` §4 for the camera side.

## 9. Minimal line art

**For:** calm ideas (habits, compounding, choices).
- Pure black or white ground, hairline strokes, one solid dot that moves, one line of text. Steps rise and the dot climbs, or a tree splits at every level and its tips light up.

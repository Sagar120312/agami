# Review, critique and audit

Check the rendered result (1440 and 390 wide, keyboard only, reduced motion, 200% zoom), not just the source.

## 1. Audit output format

Group by file, one terse finding per line, VS Code clickable, worst first:

```text
## src/components/Button.tsx
src/components/Button.tsx:42 - P0 icon button missing aria-label
src/components/Button.tsx:67 - P2 transition: all -> list properties

## src/app/page.tsx
src/app/page.tsx:18 - P1 hero CTA below the fold at 1280x800
✓ src/components/Card.tsx pass
```
Explain only when the fix is not obvious. No preamble.

## 2. Critique format

1. One-line verdict.
2. What works (keep it).
3. Heuristic scores (`ux-flows.md` §3) with evidence.
4. Cognitive load checklist result.
5. Findings ranked P0-P3, each with a concrete fix and exact values.
6. The template tells present (§4).
Change nothing until the user asks.

## 3. Checklist

**Direction**
- [ ] Direction written; mode chosen; every layer follows it
- [ ] Mirror test passes (a competitor's name would not fit)

**Visual**
- [ ] Tokens at :root; no stray colours or fonts
- [ ] One tinted neutral ramp, three text roles, one accent with 4.5:1
- [ ] 4px spacing grid; equal things equal size; icons, labels, numbers aligned
- [ ] Two families max, weights 400-600, sentence case, tabular figures, no negative tracking on small text
- [ ] Nested radii add up; buttons share one radius
- [ ] One icon set, one size and stroke, no emoji
- [ ] Browser surfaces themed (selection, caret, scrollbar, focus)

**Layout and content**
- [ ] Hero headline, sentence and action visible at 1280x800
- [ ] No dead empty band on the first screen; no horizontal scroll at 390
- [ ] Real or plausible content; no invented claims; slots labelled
- [ ] Copy: specific, no hype, no exclamation marks, buttons are verbs

**Phone (360 and 390 with touch emulation)**
- [ ] No horizontal scroll; nothing cut or overlapping
- [ ] Sticky header never hides an anchored heading; bottom bar never covers content, the form or the footer
- [ ] One primary action visible at a time
- [ ] Inputs 16px+, all form controls the same height and style; keyboard never hides the focused field
- [ ] Targets 44px+; hover-only effects have a tap path

**Interaction**
- [ ] Eight states on every control, each with felt feedback (press, focus, selection, validation, success); loading, empty, error, long-content states
- [ ] Form controls normalised with the form kit: same height, radius, border, focus ring
- [ ] Semantic elements; keyboard path works end to end; focus visible
- [ ] Forms: labels, types, autocomplete, inline errors, paste allowed
- [ ] Destructive actions confirm or undo
- [ ] URL reflects state

**SEO**
- [ ] SSR/SSG HTML holds the content; unique title, meta description, canonical, OG image
- [ ] One h1, ordered headings, landmarks, real links with descriptive text
- [ ] JSON-LD for the page type, valid and matching visible content
- [ ] robots.txt, sitemap.xml, real 404, favicon set and manifest
- [ ] Staging noindex; app screens behind login noindex

**Performance (Core Web Vitals on mobile: LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1)**
- [ ] Images sized, AVIF/WebP with srcset, lazy below the fold; hero image `fetchpriority="high"`
- [ ] Fonts preloaded with `font-display: swap`
- [ ] Heavy components lazy-loaded (dynamic import); long lists virtualised
- [ ] No layout reads during render; animations on transform/opacity

**Accessibility**
- [ ] Contrast, alt text, aria-labels, aria-live for async updates
- [ ] Heading order; skip link; zoom not disabled
- [ ] Reduced motion path; content visible without JS

## 4. AI-template tells (remove on sight)

- Purple-to-blue or any hue-to-hue gradient on surfaces; gradient text; gradient wordmark or sparkle logo tile
- Glowing orbs, blobs, nebulas, floating cubes, holographic brains, robots as decoration
- Coloured glows and shadows, neon borders, grain as decoration
- Glass over a flat colour (nothing behind it to frost), glass that drops text below 4.5:1, or blur layers stacked on phones
- Emoji as icons or in labels; "New ✨", "Beta 🚀", "PRO" badges
- Tracked-uppercase eyebrow labels; "01 / 02 / 03" numbering with no real sequence
- Identical icon + heading + text card grids as the page; cards inside cards
- Hero-metric template (huge number, small label, three stats) with unproven numbers
- A one-sided coloured bar on a rounded card; hard offset shadows outside a brutalist world
- Middle-dot meta strings, arrows glued to link text, decorative status dots, pulsing or pinging non-live elements
- Sparklines and progress rings filling stat cards
- `transition: all`, bouncy hover scale, everything fading in from different sides
- Hand-drawn fake browser or OS window frames
- Mono font as a "technical" costume; system display faces as brand type
- Copy: "Welcome back! 👋", "Supercharge your workflow", "Seamless", "Unlock", exclamation marks, "Loved by 10,000+ teams" without proof
- Everything centred and stacked; every section the same composition

## 4b. Theme and clutter checks

- [ ] Light and dark both designed; toggle works, remembers, follows the system; no flash on load; theme-color updates
- [ ] Every screen passes contrast in both themes (glass, images, gradients included)
- [ ] Clutter: one idea per section, one primary action per screen, ≤3 cards per row, ≤5 facts per card, a calm area on every screen

## 5. Dull test (run when the energy is balanced or vivid)

- [ ] At least two elevation levels are visible on the first two screens (cards are not flat on the page)
- [ ] Every primary button visibly answers a tap on a phone (press, ripple or both) and a hover on desktop
- [ ] Each section has its own colour field or atmosphere; the page is not one flat background top to bottom
- [ ] Sections reveal as they scroll in; the hero has an authored moment
- [ ] Selected and hovered tiles lift and glow; nothing important looks disabled or grey
- [ ] Squint test: the page has a clear light/dark and colour rhythm, not an even grey

## 6. Final tests

- **Mirror:** would it fit a competitor? Push harder.
- **Removal:** remove each effect. Missed? Keep it. Not missed? Cut it.
- **Device:** smooth and usable on a mid-range phone?
- **Context:** right for this audience and brand?

## 7. Report

Direction; a few lines per layer on what changed; rules waived and why; checks not run in this environment; claims needing confirmation; the one piece of real material that would most improve it.

## Realism audit

Before this review, run `realism-audit.md` on the finished build and include its table in the report: every visible layer, its grade (real, styled on purpose, fake-real), what changed, and what is still simplified. A review that only looked at the hero is not done.

# The page around the canvas

The 3D is the moment. The HTML around it should read as designed at the energy the brand needs (see agami-ui direction.md §8): depth, colour fields and responsive buttons for vivid consumer pages; deliberate values and honest copy always.

## 1. Tokens

Every colour and font goes through a CSS custom property declared once at `:root`. No literal colours past the token block.

**Neutral ramp tinted toward the world** (pick one, keep saturation low):

| Role (dark) | Graphite | Warm | Ink |
|---|---|---|---|
| Page | #141415 | #161513 | #0b0d14 |
| Card | #19191b | #1c1a18 | #11141c |
| Raised | #232325 | #262421 | #1a1e28 |
| Text primary | #ededed | #efe9de | #eef0f5 |
| Text secondary | #a1a1a6 | #aaa398 | #a3a9b8 |
| Text muted | #85858b | #8a847a | #7a8296 |

Light: page #fafafa / #f7f4ee / #f5f7fa; text #171717 / #1f1b16 / #111827. Hairlines: primary text at 6 to 10% opacity.

- Three text roles only. One accent, a few percent of the screen (primary action, selection, one key figure). Text on the accent reaches 4.5:1.
- Accent from a real brand colour, or from the world (amber/coral for warm, cobalt/teal for cool, moss/sage for natural).
- On dark themes, depth comes from surface steps and hairlines, not glowing shadows.

## 2. Spacing

4px grid: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128. Space inside a group smaller than space between groups. Same thing, same size. No one-off values like `13px`.

## 3. Type

- One interface family plus at most one partner (a display face for big headlines, or a mono for figures).
- Character pairings: technical (Geist, Inter, IBM Plex + a mono), warm (Instrument Sans, DM Sans, Figtree + Instrument Serif/Newsreader for headlines), editorial (Newsreader, Fraunces headlines), playful (Space Grotesk, Bricolage Grotesque).
- Hero headline 56 to 72px desktop, 36 to 44 mobile, line height about 1.05; subhead 18 to 20, max 36rem wide; body 16px or more, measure 65 to 75ch.
- Weights 400 and 500, 600 at most. Hierarchy from size and colour.
- Sentence case. No tracked uppercase labels, no eyebrow above headings, no single italic word in a heading.
- Display text may tighten to -0.02 to -0.03em; small text never gets negative tracking.
- `tabular-nums` for figures; `text-wrap: balance` on headings; `…` and curly quotes.
- Self-host or preload the fonts with `font-display: swap`.

## 4. Layout

- Hero: headline (7 words or fewer), one sentence (12 words or fewer), one primary and at most one secondary action, all visible at 1280x800 without scrolling.
- Headline sits on calm empty space the 3D leaves for it. Long headlines align left. Prefer an asymmetric split (text one side, 3D at least half) or text over a full-bleed scene.
- Container capped and centred; at very wide screens the gutters grow, not the grid.
- `overflow-x: clip` on html and body (not `hidden`, never `100vw` widths). Grid tracks with images use `minmax(0, 1fr)`.
- About 80 words per screen. Fullness comes from scale and the 3D, not more text.
- Nav: logo, existing links, one button. Log in as a quiet text link.
- Nested radius: inner = outer - padding, never below 4. Controls 8 to 10, cards 12 to 16.

## 5. Motion in the DOM

| Use | Duration |
|---|---|
| Press, toggle, colour | 120 to 180ms |
| Hover, menu, tooltip | 160 to 220ms |
| Modal, sheet, reveal | 300 to 500ms |
| One authored focal entrance | 500 to 800ms |
| Stagger | 40 to 60ms, at most six items, once |

- One easing for arrivals, e.g. `cubic-bezier(0.22, 1, 0.36, 1)`; exits at 60 to 75% of the entrance; no bounce on UI state.
- Transition named properties (`transition: opacity 200ms, transform 200ms`). Never `transition: all`.
- Hover never moves the element out from under the pointer: move a child.
- At most one reveal on load; content visible by default if scripts fail.
- No parallax on text, custom cursor followers, infinite pulses, shimmer on headings, or `hover:scale` on cards.

## 6. CSS scroll choreography (one pattern per page, never on body text)

When the 3D sits in a pinned section, the HTML beside it can step through with no JavaScript:

```css
.chapter { min-height: 280vh; }
.chapter__pin { position: sticky; top: 4rem; }
@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) and (min-width: 40rem) {
    .chapter { view-timeline: --chapter block; }
    .chapter__steps li { animation: step linear both; animation-timeline: --chapter; }
    .chapter__steps li:nth-child(1) { animation-range: contain 5% contain 30%; }
    .chapter__steps li:nth-child(2) { animation-range: contain 30% contain 55%; }
    .chapter__steps li:nth-child(3) { animation-range: contain 55% contain 80%; }
    @keyframes step { from { opacity: .2; transform: translateY(8px); } to { opacity: 1; transform: none; } }
  }
}
```
Declare `animation-timeline` after the `animation` shorthand (the shorthand resets it). Use `linear` for scrubbing. Base CSS shows the finished state.

## 7. Copy

- Headlines say what this product does for whom, using the prompt's own nouns. Swap test: if it fits a competitor, rewrite it.
- Section heads say what the visitor will see, not "Features" or "Why us".
- No hype words (seamless, unlock, supercharge, revolutionize, game-changing), no exclamation marks, no "Welcome back! 👋", no "It's not just X, it's Y".
- Buttons name the action ("Configure yours"). Errors say what happened and what to do.
- Unverifiable claims ("10x faster", "loved by 10,000 teams") stay out unless the user confirms them.

## 8. States and browser surfaces

- Every control: rest, hover, focus-visible, active, disabled, loading. Plus empty and error states.
- Theme the parts nobody draws: `::selection`, caret colour, scrollbar, focus ring, link underline offset.
- `color-scheme: dark` and a matching `<meta name="theme-color">` on dark pages.
- Images have width and height; below-fold images `loading="lazy"`; the poster gets `fetchpriority="high"`.
- Icons from one set (the project's, else lucide), one size and stroke, coloured like their text. Never emoji as icons.

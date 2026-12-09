# Phones first

Most visitors arrive on a phone. Design and check the phone layout as its own design, not a squeezed desktop. A page is not done until it has been checked at 360 and 390 px wide with touch emulation.

## 1. Viewport and units

- `<meta name="viewport" content="width=device-width, initial-scale=1">`; never disable zoom.
- Use `100svh` for "one screen" sections (stable when the address bar shows), `100dvh` only for things that must track the bar, never plain `100vh` for layout on phones.
- `env(safe-area-inset-*)` on anything fixed to an edge; add `viewport-fit=cover` only together with that padding.
- `overflow-x: clip` on html and body; check `document.documentElement.scrollWidth === innerWidth` at 360.
- Test widths: 360, 375, 390, 414, 430; landscape 844x390 once.

## 2. Layout on small screens

- One column; reading order equals visual order; the primary action within the first screen.
- Side gutters 16-20 px; section spacing 48-64 px (not desktop's 120).
- Type: body 16-17 px, h1 36-44 px, h2 28-32 px; line length ~35-45 characters is fine on phones.
- Tables become stacked cards or scroll inside their own container; long numbers never wrap.
- Images and media keep aspect ratio with `aspect-ratio`; no fixed heights that crop faces or products.
- Content inside cards keeps at least 16 px padding.

## 3. Fixed and sticky elements

The most common phone bug is a sticky element covering content.

- Every fixed or sticky bar **reserves its space**: `scroll-padding-top` on `html` equal to the sticky header height (+8 px), and `padding-bottom` on the last content (or `body`) equal to a bottom bar's height plus `env(safe-area-inset-bottom)`.
- A bottom action bar **hides** when the hero action is on screen, when the form it points to is on screen, when the footer is on screen, and while the on-screen keyboard is open (`visualViewport.height < innerHeight * .75`). Never two identical actions visible at once (a header CTA and a bottom-bar CTA): on phones keep one.
- Anchored headings land below the sticky header (`scroll-margin-top` or `scroll-padding-top`).
- `position: fixed` + `backdrop-filter` is expensive on low-end phones; prefer a solid 94-96% background.

## 4. Touch

- Targets at least 44x44 (48 preferred), 8 px apart. Expand small icons with a pseudo-element hit area.
- Primary actions in the thumb zone (lower half) on long pages; destructive actions out of easy reach.
- Hover-only effects need a tap or always-visible equivalent; wrap hover styles in `@media (hover: hover)`.
- `touch-action: manipulation` on controls; `pan-y` on horizontally draggable areas so vertical scrolling still works.
- Swipe carousels use native scroll snap with visible next/previous buttons.

## 5. Forms on phones

- Inputs 16 px font minimum (iOS zooms on smaller), 48-52 px tall, full width, one column.
- Right keyboard: `type="email|tel|url|number"`, `inputmode="numeric|decimal"`, `autocomplete`, `enterkeyhint="next|done|send"`.
- The field in focus stays visible above the keyboard: `scroll-margin-block: 96px` on inputs; do not put forms inside fixed containers.
- Native date, select and range controls look different on iOS, Android and desktop: normalise them with the form kit in `interaction-and-states.md` §3.
- Submit button full width at the end of the form, not hidden behind a bottom bar.

## 6. Performance on phones

- Test with CPU throttled 4x and "Fast 4G". Mid-range Android is the target, not the latest iPhone.
- Lazy-load below-the-fold images, heavy widgets and 3D; ship less JavaScript.
- No large `filter: blur()` or `backdrop-filter` layers that repaint on scroll.
- Reduce motion distance and particle counts on small screens.

## 7. Phone checklist

- [ ] 360 and 390 wide: no horizontal scroll, nothing cut, nothing overlapping
- [ ] Sticky header never hides an anchored heading; bottom bar never covers content, footer or form
- [ ] One primary action visible at a time
- [ ] All controls 44px+, inputs 16px+ font and the same height
- [ ] Keyboard opens the right layout and never covers the focused field
- [ ] Hover-only effects have a tap path
- [ ] Safe areas respected on notched phones
- [ ] Smooth with CPU 4x throttling

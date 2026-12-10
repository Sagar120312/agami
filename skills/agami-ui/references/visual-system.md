# Visual system

Starting values. If the project has a good system, keep its values and fix how they are used.

## 1. Tokens

Declare once at `:root` (or the theme), use everywhere:
```css
:root {
  --bg: #141415; --surface: #19191b; --raised: #232325;
  --text: #ededed; --text-2: #a1a1a6; --text-3: #85858b;
  --line: color-mix(in srgb, var(--text) 8%, transparent);
  --accent: #e8833a; --on-accent: #141415;
  --font-ui: "Geist", system-ui, sans-serif; --font-mono: "Geist Mono", ui-monospace, monospace;
  --ease: cubic-bezier(0.22, 1, 0.36, 1);
}
```

## 2. Colour

**One neutral ramp, tinted toward the world** (low saturation, a surface never reads as a colour):

| Role | Dark graphite | Dark warm | Dark ink | Light graphite | Light warm | Light ink |
|---|---|---|---|---|---|---|
| Deepest (sidebar) | #0f0f10 | #12110f | #07080d | - | - | - |
| Page | #141415 | #161513 | #0b0d14 | #fafafa | #f7f4ee | #f5f7fa |
| Card | #19191b | #1c1a18 | #11141c | #ffffff | #fdfbf7 | #ffffff |
| Raised / input | #232325 | #262421 | #1a1e28 | #f4f4f5 | #efe9df | #eceff4 |
| Text primary | #ededed | #efe9de | #eef0f5 | #171717 | #1f1b16 | #111827 |
| Text secondary | #a1a1a6 | #aaa398 | #a3a9b8 | #525252 | #5e554a | #4b5565 |
| Text muted | #85858b | #8a847a | #7a8296 | #737373 | #7b7266 | #6b7487 |

Hairline borders: primary text at 6-10% opacity.

- Apps and dashboards keep surfaces neutral; content carries colour. Landing pages may tint further toward the world.
- **Three text roles** only. Muted is for meta and captions.
- **One accent**, a few percent of the screen: primary action, selection, the one figure that matters. Text on it reaches 4.5:1.
- Accent from the real brand, else the world: amber, coral, ember (warm); cobalt, teal, sky (cool); moss, sage (natural). Avoid the purple-blue family unless the brand is purple.
- Semantic colours carry meaning only, toned down: positive #4cc38a dark / #16a34a light; negative #e5484d dark / #dc2626 light. Never colour alone; pair with text or an icon.
- Banned on surfaces: hue-to-hue gradients, gradient text, coloured glows and shadows, radial colour blobs, neon borders. A gradient may only be a small tone shift inside one neutral.
- On coloured surfaces, tint secondary text from that hue, never plain grey.
- Dark mode: `color-scheme: dark`, matching `<meta name="theme-color">`, explicit colours on native `<select>`.

## 3. Depth and elevation

Use an elevation scale, not one-off shadows. Shadows are layered (a tight contact shadow plus a soft ambient one), tinted slightly toward the page's warm or cool cast, never pure black.

```css
:root{
  --sh-1:0 1px 2px rgb(30 20 10/.06),0 2px 6px rgb(30 20 10/.06);                 /* resting card, input */
  --sh-2:0 2px 4px rgb(30 20 10/.06),0 12px 28px -8px rgb(30 20 10/.16);          /* raised card, panel */
  --sh-3:0 4px 10px rgb(30 20 10/.08),0 28px 56px -16px rgb(30 20 10/.28);        /* hover, selected, modal */
  --sh-accent:0 10px 24px -10px color-mix(in srgb,var(--accent) 70%,transparent); /* primary button */
}
```
- Calm energy: hairlines and `--sh-1` at most. Balanced: `--sh-1` and `--sh-2`. Vivid: all three, plus lift on hover/press (`translateY(-4px)` with `--sh-3`).
- Dark themes: shadows barely show, so raise surfaces one step lighter and add a 1 px top highlight (`inset 0 1px 0 rgb(255 255 255/.06)`).
- A primary button may carry a soft accent-tinted shadow (with offset and blur). Zero-offset neon halos stay banned.
- No hard offset shadows (`4px 4px 0`) unless the world is genuinely neo-brutalist.

## 4. Spacing

Scale: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128 (any multiple of 4 is fine; 2px for nudges in small controls).

- Inside a control 4-12; related items 2-8; between groups 12-24; sections 32-64; landing sections 80-128.
- Space inside a group is smaller than space between groups. More space above a heading than below.
- Same thing, same size: rows share one height, cards in a row share one padding.
- Things line up: icons in one column, labels on one line, numbers right-aligned.
- Remove one-offs like `mt-[13px]`.

## 5. Type

| Character | Interface family | Optional partner |
|---|---|---|
| Precise, technical | Geist, Inter, IBM Plex Sans | Geist Mono, JetBrains Mono for figures |
| Warm, human | Instrument Sans, DM Sans, Figtree | Instrument Serif, Newsreader for big headlines |
| Editorial | Inter, Instrument Sans | Newsreader, Fraunces headlines |
| Playful, bold | Space Grotesk, Bricolage Grotesque | a mono for small labels |

| Use | Size / line height | Weight |
|---|---|---|
| Meta, counts | 12 / 16 | 400 |
| Captions | 13-14 / 20 | 400 |
| Body (app) | 14-15 / 20-22 | 400-500 |
| Body (content, marketing) | 16-18 / 1.5-1.6 | 400 |
| Hero subhead | 18-20 / 28-30, max 36rem | 400 |
| Card figures | 28-32 / 1, tabular | 500 |
| Page title | 28-36 / 1.15 | 400-500 |
| Hero headline | 56-72 desktop, 36-44 mobile / 1.02-1.08 | 400-500 |

- Two families at most. Product UIs are often best with one, on a fixed rem scale (ratio 1.125-1.2), not fluid type.
- Hierarchy from size and colour, not heavy weights; no 700-900 headings.
- Sentence case. No tracked uppercase labels, no eyebrows above headings, no italic for emphasis, no single italic word in a roman heading.
- Tracking 0 under 16px; display from 40px may go to -0.02em, from 56px -0.03em; never below -0.04em.
- `font-variant-numeric: tabular-nums` and one number format per screen.
- `text-wrap: balance` on headings, `pretty` on paragraphs. Measure 65-75ch.
- Typography marks: `…`, curly quotes, non-breaking space in `10 MB` and `⌘ K`.
- Self-host or preload fonts with `font-display: swap`. Never a system display face (Impact, Arial Black) as a brand voice.
- Mono only for code, data and measurement, never as a "technical" costume.

## 6. Radius

Keycap/tag 4-6; button/input/row 8-10; card 12-16; panel 14-20. Nested: inner = outer - padding, never below 4. Not everything is a pill. Buttons share one radius.

## 7. Icons

One set (project's, else lucide), one size (16 or 18), one stroke (1.5), coloured like their text role, fixed 8-10px gap to labels, same icon box width in every row. No emoji or Unicode glyphs as icons. Drop icons that add nothing.

## 8. Browser surfaces

Theme what nobody draws: `::selection`, `caret-color`, scrollbars, focus ring, `text-underline-offset`, `accent-color` on native checkboxes. The cheapest sign a page was built, not assembled.

## 9. Surface materials: flat, tactile, glass

Choose one material family per page with the energy dial (`direction.md` §8). Vivid consumer pages usually want tactile controls on glass surfaces.

| Material | Looks like | Use |
|---|---|---|
| Flat | Fills and hairlines | Calm tools, docs, dense data |
| Tactile (3D) | Fields are recessed wells; keys, thumbs and toggles are raised and glossy; light comes from above | Forms, sliders, selectors on persuasive and consumer pages |
| Glass | Frosted, translucent panels with a bright top edge over a meaningful backdrop | Cards and panels floating over a scene, sky, photo, map or pattern |

**Tactile rules:** one light direction (top) for everything; recessed = inner shadow at the top + 1 px light line at the bottom; raised = light top inner edge + soft drop shadow; pressed = flatten (less shadow, scale .97). Never mix raised and recessed for the same kind of control.

```css
:root{
 --well:inset 0 2px 5px rgb(40 22 8/.16),inset 0 1px 1px rgb(40 22 8/.14),0 1px 0 rgb(255 255 255/.9);
 --raised:inset 0 1px 0 rgb(255 255 255/.95),inset 0 -2px 0 rgb(40 22 8/.07),0 2px 3px rgb(40 22 8/.14),0 10px 20px -8px rgb(40 22 8/.32);
 --glass:rgb(255 255 255/.56);--glass-bd:rgb(255 255 255/.75);
 --glass-hi:inset 0 1px 0 rgb(255 255 255/.95),inset 0 -1px 0 rgb(255 255 255/.3)}
.glass{background:var(--glass);-webkit-backdrop-filter:blur(18px) saturate(1.6);backdrop-filter:blur(18px) saturate(1.6);border:1px solid var(--glass-bd);box-shadow:var(--glass-hi),var(--sh-3)}
@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))){.glass{background:var(--panel)}}
```

**Glass rules:**
- Glass needs something real behind it: the 3D scene, a sky, a photo, a map, or a pattern from the world (contour lines, fabric weave). Glass over a flat colour is just grey; that is the AI-template version.
- Text on glass reaches 4.5:1 against the busiest part behind it; raise the glass opacity (to .7-.85) or blur until it does.
- At most about three blurred layers on screen at once on phones; use 12-14 px blur there. Never animate the blur radius.
- Always a fallback without `backdrop-filter`.
- Dark themes: dark glass (`rgb(28 32 36/.55)`) with a faint white top edge.

## 10. Light and dark modes (always both)

Every UI ships a light and a dark mode.

- Default to the system setting (`prefers-color-scheme`); add a visible toggle (sun/moon icon button, 44 px, `aria-pressed`, label that says what it switches to) that saves the choice (`localStorage`, wrapped in try/catch) and otherwise follows system changes.
- Prevent the flash: a tiny inline script in `<head>` sets `data-theme` on `<html>` before first paint.
- Tokens use `light-dark()` (with `color-scheme`) or `[data-theme=dark]` overrides; anything hard-coded (gradients, glass, shadows, images on coloured backgrounds, SVG icons in data URIs) needs its dark version.
- Dark is designed, not inverted: lift surfaces in steps, soften pure white text to ~#ecebe6, keep the accent but adjust it for 4.5:1, use dark glass and stronger shadows, and give scenes a night version (sky, lighting, glow).
- Update `<meta name="theme-color">` when the theme changes.
- Check every screen in both themes, on phone and desktop.

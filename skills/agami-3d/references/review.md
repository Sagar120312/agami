# Review

Run before handing back, and when asked to audit existing code. Check the rendered page (desktop 1440, phone 390, reduced motion on, WebGL off), not just the source.

## 1. Output format for audits

Group by file, one terse finding per line, VS Code clickable:

```text
## src/main.js
src/main.js:14 - setPixelRatio uncapped -> Math.min(devicePixelRatio, 2)
src/main.js:88 - OrbitControls on full-screen canvas traps mobile scroll

## src/style.css
src/style.css:40 - transition: all -> list properties
✓ index.html pass
```
State the issue and location; explain only when the fix is not obvious.

## 2. 3D checks

- [ ] One hero moment; the 3D has a job (removal test)
- [ ] DPR capped; motion uses dt; loop pauses off-screen and when hidden
- [ ] Budgets met (file, triangles, draw calls, textures, shadow lights)
- [ ] Environment + tone mapping set; colour spaces right
- [ ] No full-screen OrbitControls on a scrolling page; scroll never locked
- [ ] Interactions: at most two kinds; every hover has a tap path; every 3D action has an HTML equivalent
- [ ] Poster shows first; WebGL-off and reduced-motion paths work
- [ ] Canvas has role="img" and aria-label
- [ ] Models compressed; licences recorded and credited where required
- [ ] Disposes resources on unmount (SPA)

## 3. SEO checks (see `seo.md`)

- [ ] Text, prices, links in HTML; nothing important only in the canvas
- [ ] SSG/SSR page; 3D client-only and lazy; works with WebGL and JS off
- [ ] Poster is LCP; canvas box reserved; INP good during model load
- [ ] Unique title, description, canonical, one h1; scenes with distinct content have their own URLs
- [ ] JSON-LD (Product / Organization / 3DModel) validated; OG image is a still of the scene

## 4. Page checks

- [ ] Tokens at :root; one neutral ramp, three text roles, one accent with 4.5:1 contrast
- [ ] 4px spacing grid; equal things equal size
- [ ] Hero headline, sentence and action visible at 1280x800
- [ ] Type: two families max, weights 400-600, sentence case, tabular figures
- [ ] Every control has hover, focus-visible, active, disabled, loading; empty/error states exist
- [ ] Forms: labels, correct input types, autocomplete, inline errors, paste allowed
- [ ] Icon-only buttons have aria-label; semantic buttons and links (no div onClick)
- [ ] Images have width/height; lazy below the fold
- [ ] Zoom not disabled; `overflow-x: clip`, no horizontal scroll at 390px
- [ ] Open Graph image, title, meta description, real headings

## 5. AI-template tells (remove on sight)

- Purple-to-blue or any hue-to-hue gradient on surfaces; gradient text
- Glowing orbs, blobs, nebulas, floating cubes, holographic brains as filler
- Coloured glows and coloured shadows; neon borders
- Emoji as icons or in labels; "New ✨", "Beta 🚀" badges
- Tracked-uppercase eyebrow labels above headings; numbered "01 / 02 / 03" sections with no real sequence
- Identical icon + heading + text card grids as the page structure; cards inside cards
- Hero-metric template (big number, small label, three stats) with invented numbers
- Middle-dot meta strings, arrows glued to link text, decorative status dots
- Pulsing, shimmering or breathing elements that are not live; `transition: all`; bouncy hover scale
- Glassmorphism and grain used as decoration rather than meaning
- A one-sided coloured bar on a rounded card
- Hype copy, greetings with emoji, exclamation marks, unverifiable claims
- A drawn fake browser/OS window around a screenshot

## 6. Final tests

- **Mirror test:** swap in a competitor's name. Still fits? Push the direction harder.
- **Removal test:** remove the 3D. Nobody notices? It had no job.
- **Device test:** smooth on a mid-range phone in power saving?
- **Context test:** right for this brand and audience?

## 7. Report

Direction (five lines), what was built, rules waived and why, checks that could not be run in this environment, and the one piece of real material (model, photo, number, quote) that would most improve the page.

## 8. Pre-launch

`npm run build` then `npm run preview`. Test iPhone Safari, Android Chrome and an older phone; throttle to Fast 4G; Lighthouse with the poster as the Largest Contentful Paint. Deploy to Vercel, Netlify (drop `dist`) or Cloudflare Pages (build `npm run build`, output `dist`). Screen-record 15 seconds for socials.

## Realism audit

Before this review, run `realism-audit.md` on the finished build and include its table in the report: every visible layer, its grade (real, styled on purpose, fake-real), what changed, and what is still simplified. A review that only looked at the hero is not done.

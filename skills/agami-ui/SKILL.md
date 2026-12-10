---
name: agami-ui
description: Use to design, build, redesign, critique or audit a web or app interface (landing pages, dashboards, app screens, forms, components, flows) so it looks designed rather than AI-generated and is usable, accessible, SEO-friendly and production-ready.
license: MIT (adapted parts keep their own licenses, see CREDITS.md)
---

# Agami UI

Design interfaces that a real designer would sign: a clear point of view, deliberate values, honest content, every state handled, at the right energy (calm tools, vivid consumer pages), never flat and never generic.

This file is the workflow and the hard floor. Load references only when the task needs them:

| Need | Read |
|---|---|
| Setting a direction for new work or a redesign; studio restraint (§9) | `references/direction.md` |
| Colour, type, spacing, radius, icons, tokens | `references/visual-system.md` |
| Page structure, landing pages, app shells, dashboards, responsive | `references/layout.md` |
| Phone layout, sticky bars, touch, keyboards, mobile forms | `references/mobile.md` (every page) |
| Controls, forms (matched form kit), microinteractions, modals, loading and empty states; controls that always work (§13) | `references/interaction-and-states.md` |
| Prove every control works by touch, mouse and keyboard | `scripts/interaction_check.py` |
| Flows, onboarding, cognitive load, UX copy, edge cases, i18n | `references/ux-flows.md` |
| Animation and transitions | `references/motion.md` |
| Search and AI-search visibility, metadata, structured data, Core Web Vitals | `references/seo.md` (every public page) |
| Realism audit of every visible layer (after building) | `references/realism-audit.md` |
| Final check, critique, or audit of existing code | `references/review.md` |

## Workflow

1. **Read the project first.** `package.json`, framework, Tailwind config, `:root` tokens, fonts, `DESIGN.md`, existing components. A real brand and a working system win over your taste.
2. **Name the job.** New surface, redesign (replace the look, keep content and function), refinement (keep the identity, fix what is asked), critique or audit (report only, change nothing until asked).
3. **Pick the surface mode and the energy** (`direction.md` §1 and §8): Persuade, Operate, Read or Experience; calm, balanced or vivid. Consumer Persuade pages default to vivid. If the user calls the result dull, move every layer one step up.
4. **Ask once, in one message** (skip if the prompt answers it, or nobody is there): real material available (screenshots, photos, numbers, quotes, logos), the audience, the one action the screen should drive, the tone as concrete words. On "go ahead", infer and state the guesses in one line.
5. **Write the direction** (five lines) for new work and redesigns. For bold or risky ideas, offer 2 or 3 directions with trade-offs and let the user choose.
6. **Build in order:** structure and real copy, then spacing, colour, icons, type, layout, details, states, motion. Finish one layer across the whole screen before the next.
7. **Verify by looking and by using, phone first, in both themes.** Run `scripts/interaction_check.py` (every control hit-tested, every slider dragged by touch and mouse, keyboard checked) and fix until it passes. Render at 360 and 390 wide with touch emulation (`is_mobile`, `has_touch`, DPR 2-3), then 1440, each in light and dark (`color_scheme`). Scroll the whole page on the phone and screenshot every section, the form with the keyboard open, and the footer. Also keyboard-only, reduced motion, and Lighthouse on mobile. One look, one batch of fixes, one confirming look.
8. **SEO pass** for every public page with `seo.md`: server-rendered HTML, head tags, one h1, structured data, sitemap, Core Web Vitals. Pages behind a login get `noindex` instead.
9. **Realism audit** with `realism-audit.md` after everything is built: screenshot every section (phone and desktop, light and dark), list every visible layer back to front, grade each real, styled on purpose or fake-real, and fix every fake-real layer before handing over.
10. **Review and report** with `review.md`: direction, what changed, waived rules with reasons, checks that could not run, and the one piece of real material that would most improve it.

## The Floor (never waived)

1. **Tokens:** every colour and font comes from a variable declared once (`:root` or the project's theme). No stray hex values or font stacks.
2. **Accessible by default:** text contrast 4.5:1 (large 3:1); every interactive element is a real `<button>`/`<a>`/input, reachable by keyboard, with an instant `:focus-visible` ring; icon-only buttons have `aria-label`; images have `alt`; zoom is never disabled.
3. **Every state, felt:** controls have default, hover, focus, active, disabled, loading, error, and each change gives visible feedback (press, focus ring, selection, validation, success) from the microinteraction table. Screens have loading, empty, error and long-content states.
3c. **Light and dark modes:** every UI ships both, following the system setting with a visible toggle that remembers the choice, no flash on load, and each screen checked in both (`visual-system.md` §10).
3d. **Not cluttered:** one idea per section, one primary action per screen, generous spacing, few facts per card (`layout.md` §7).
3b. **Forms match:** every input, select, date, number, slider, segmented choice and button in a form shares one height (48-52 px on phones), radius, border, font (16 px+) and focus ring, using the form kit; native controls are normalised, never left in their browser default look.
3e. **Every control works, every time:** anything that looks clickable is a real control and anything clickable looks it; custom drags use pointer events with capture (never an invisible range as the touch surface); global control styles can't shrink a component's hit area; intros and autoplay stop on the first touch; targets are 44×44 and uncovered. `scripts/interaction_check.py` passes on phone and desktop (`interaction-and-states.md` §13).
4. **Motion is cheap and optional:** animate transform and opacity; never `transition: all`; never animate width, height, top, left; everything has a `prefers-reduced-motion` path; content is visible if scripts fail.
5. **Layout holds on phones:** designed for 360-430 px first; no horizontal scroll at 360px; sticky and fixed bars never cover content, headings or the footer (`scroll-padding-top`, reserved bottom padding, bottom bars hide near forms and the footer); one primary action visible at a time; `min-width: 0` on flex/grid children with text; images have width and height; the container is capped and centred.
6. **Honest content:** never invent metrics, testimonials, logos, reviews or features. Missing material becomes a labelled slot.
7. **Not dull, not slop:** depth from an elevation scale (`--sh-1..3`), buttons that visibly answer taps, colour fields and atmosphere from the product's world, at the energy chosen. Still no AI-template tells: no purple-to-blue gradients, gradient text, glowing blobs, emoji as icons, tracked-uppercase eyebrows above headings, cards inside cards, identical icon-card grids as the whole page, pulsing dots that are not live, hype copy. Full list in `review.md`.
8. **Hero discipline (Persuade pages):** headline, one supporting sentence and the primary action visible at 1280x800 without scrolling; one primary action, at most one secondary.
9. **Findable:** public pages ship server-rendered or static HTML with the main content, a unique title and meta description, a canonical URL, one `<h1>` and ordered headings, real `<a href>` links, alt text, and Core Web Vitals in the good range (LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1). No keyword stuffing, hidden text or near-duplicate pages.
10. **Refinement preserves:** when refining, keep features, content, section order and brand; change only what was asked. Ask before replacing factual copy.
11. **Realism audit done:** after implementing everything, every visible layer (backgrounds, scenery, imagery, shadows, glass, controls, icons, both themes) has been checked with `realism-audit.md`. Nothing ships that pretends to be real and fails; it is replaced, restyled as an honest graphic, or removed, and the table is reported.

## Defaults when nothing else decides

- Spacing on a 4px grid. One neutral ramp tinted toward the product's world, three text roles, one accent; colour fields from the world for vivid pages.
- Elevation: `--sh-1/2/3` layered shadows; buttons from the button motion kit (`interaction-and-states.md` §11).
- Vivid pages: tactile controls (recessed fields, raised glossy slider beads and selector keys) and glass cards over a real backdrop (`visual-system.md` §9, `interaction-and-states.md` §12).
- One interface typeface (plus at most one partner), weights 400 to 600, sentence case, body 16px+.
- Icons from the project's set, else lucide, 16 to 18px, 1.5 stroke.
- Easing `cubic-bezier(0.22, 1, 0.36, 1)`; 120 to 180ms feedback, 300 to 500ms entrances.
- Light or dark chosen from where and how the product is used, not from the category.
- Rendering: static generation or SSR for public pages; client-only rendering just for logged-in app screens.
- Work in the project's stack: Tailwind tokens in its theme config (`@theme` in v4), CSS variables otherwise; the project's component library before new components.

## Related skill

For pages with an interactive 3D scene (Three.js, React Three Fiber, Spline), also use `agami-3d`; for authored animation (hero sequences, scroll stories, animated charts), also use `agami-motion`, if installed.

## Working with other AI tools

Plain Markdown, so any agent that reads skill or instruction files can use it. `agents/openai.yaml` registers it for Codex-style tools. If a tool cannot render screenshots, review the code against `review.md` and say which visual checks could not be run.

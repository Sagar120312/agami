---
name: agami-3d
description: Use when building, polishing or reviewing an interactive 3D website, hero scene, product viewer, configurator or scroll story (Three.js, React Three Fiber, Spline, model-viewer), and the fast, SEO-friendly page around it.
license: MIT (adapted parts keep their own licenses, see CREDITS.md)
---

# Agami 3D

Build 3D web pages that feel alive, look designed rather than generated, and run smoothly on an average phone. The 3D is one strong moment. The page around it is quiet, fast, accessible and honest.

This file is the workflow and the hard floor. Load reference files only when the task needs them:

| Need | Read |
|---|---|
| Setting a direction before building | `references/direction.md` |
| Writing Three.js / R3F / Spline / model-viewer code | `references/threejs-core.md` |
| Models, lighting, materials, building a model in code, the polish pass | `references/models-and-look.md` |
| Offline path-traced renders with Blender Cycles (headless script) | `references/realism.md` §7 and `scripts/cycles_render.py` |
| Photoreal results: choosing the route (pre-rendered, real-time PBR, baked, Gaussian splats), real assets, HDRI, physics, path-traced stills | `references/realism.md` |
| Speed, mobile, fallbacks, WebGPU | `references/performance-and-fallbacks.md` |
| Phone composition, quality tiers, touch, scroll stories on phones | `references/mobile-3d.md` (every page) |
| The HTML/CSS page around the canvas | `references/page-craft.md` (use the `agami-ui` skill too when it is installed) |
| Search visibility, Core Web Vitals, structured data for 3D pages | `references/seo.md` |
| Animating the scene: scroll stories, camera moves, reveals | the `agami-motion` skill when installed, else `threejs-core.md` §5 |
| Realism audit of every layer: sky, terrain, ground, model, light, atmosphere, images, UI (after building) | `references/realism-audit.md` |
| A real model from an AI image-to-3D tool (Tripo, Meshy, Rodin): reference image, prompt, intake, compression, loading, QA | `references/realism.md` §2b, `scripts/glb_intake.py` |
| Rendered sky and mountain backdrops (day, golden, dusk, night) | `scripts/terrain_backdrop.py` and `realism-audit.md` §3 |
| Studio craft from Lusion and the three.js examples: bake vs live, backdrop and object agreeing, scroll sync, restraint, which example to reach for | `references/studio-craft.md` |
| Baked contact shadow under a product | `scripts/bake_contact_shadow.py` |
| Prove every control over or around the scene works by touch, mouse and keyboard | `scripts/interaction_check.py` |
| Something looks wrong | `references/debugging.md` |
| Final review or an audit of existing code | `references/review.md` |

## Workflow

1. **Read the project first.** Check `package.json`, framework, existing tokens, fonts, colours, any `DESIGN.md`. A real brand and an existing system win over your taste.
2. **Ask once, briefly** (skip when the prompt already answers, or nobody is there to ask):
   - What is the one object or idea the 3D shows, and do real assets exist (GLB, photos, brand colours)?
   - What should the visitor do (buy, book, explore, sign up)?
   - Which stack is the site on?
   - The tone, as concrete words ("calm, exact, warm"), not "clean and modern".
   If skipped, infer, and state the inferences in one line.
3. **Pick the surface mode** (see `direction.md`): Persuade (landing, product), Experience (portfolio, showcase), Operate (app, configurator tool), Read (docs, story). The mode sets how loud the 3D may be.
4. **Write the direction** in five lines (product, character, world, moment, signature) before any code. For big or risky effects, offer 2 to 3 directions with their cost and let the user pick.
5. **Choose the stack** (`threejs-core.md` §1).
6. **Build in this order:** server-rendered (SSG/SSR) page skeleton in HTML with real text, headings, links and metadata, then the baseline scene, then at most two interaction patterns, then lighting and material polish, then motion, then fallbacks.
7. **Polish pass** (`models-and-look.md` §8): rim light, contact shadow, one glow, an entrance, idle life, atmosphere, detail at the closest camera.
7b. **Verify by looking and by using, phone first.** Run `scripts/interaction_check.py` so hotspots, sliders, swatches and buttons over the scene are proven to work by touch and mouse; layers over the canvas have `pointer-events:none` unless they are controls. Render at 360 and 390 with touch emulation, then 1440, at every story beat, normal and reduced motion and batch fixes: one look, one fix batch, one confirming look.
8. **SEO pass** with `seo.md`: poster as LCP, 3D lazy and client-only, distinct scenes on their own URLs, structured data, OG still.
8b. **Realism audit** with `realism-audit.md` after everything is built: every story beat, phone and desktop, light and dark; every layer back to front (sky, stars, terrain, ground, model, materials, light, shadows, atmosphere, glow, motion, images, UI over the scene) graded real, styled on purpose or fake-real; every fake-real layer fixed, then re-shot.
9. **Review** with `review.md` and report: direction, what was built, any waived rule with its reason, and the material the user should supply to make it better (real model, photos, numbers).

## The Floor (never waived)

1. **One hero moment.** One main 3D object or scene per page. Never several competing effects.
2. **Real text stays HTML.** Headings, copy and buttons are never painted inside the canvas.
3. **Never trap scrolling.** No full-screen OrbitControls on a scrolling page; no scroll hijacking or locking.
4. **Pixel ratio capped at 2** (1.5 on small screens). Motion is multiplied by delta time.
5. **Reduced motion respected:** no auto-rotate, parallax or scroll tweens (or about 20% strength) under `prefers-reduced-motion`. Every non-essential loop stops off-screen.
6. **Fallbacks exist:** a poster image shows first and stays when WebGL is missing; content is readable with scripts off. The canvas has `role="img"` and an `aria-label`.
7. **Budgets met:** hero model under about 3 MB compressed, under 300k triangles, under 100 draw calls, textures 1 to 2K, at most one shadow-casting light.
8. **Hover has a tap equivalent;** every interactive control has a visible `:focus-visible` state. Controls over or beside the scene pass `scripts/interaction_check.py`.
9. **Animate only cheap properties in the DOM:** transform and opacity (filters and clip-path only when smooth). Never `transition: all`; never animate width, height, top, left.
10. **No invented facts:** no made-up metrics, testimonials, logos or reviews. Missing material becomes a labelled slot for the user to fill.
11. **No AI-template tells:** no purple-to-blue gradients, gradient text, glowing blobs or orbs as filler, emoji as icons, tracked-uppercase eyebrow labels, cards inside cards, pulsing dots that are not live. (Full list in `review.md`.)
12. **Findable:** search engines cannot read a canvas. All text, prices and links are HTML; the page is server-rendered or static; a poster image is the LCP element; the canvas box is reserved (no layout shift); the 3D loads after the page is interactive; Core Web Vitals stay good (LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1).
12b. **Day and night:** the scene has a light-mode and a dark-mode version (sky, environment intensity, key light colour, emissive lights and glow) that follows the page theme and transitions smoothly.
13. **Phones are designed, not shrunk:** the subject is framed per aspect ratio (top half on portrait), text panels stay readable, vertical scroll works from the canvas, and a quality tier keeps it smooth on mid-range phones.
14. **Realism is honest:** when the user asks for realistic or photoreal, follow `realism.md`: fix the asset first, use real HDRI light, real shadows, PBR micro detail and physics-driven motion; use pre-rendered frames or path-traced stills where live rendering cannot reach; say plainly which parts are still simplified.
14b. **Not basic:** procedural models get bevels, three levels of detail and real materials; every scene gets the polish pass.
14c. **Realism audit done:** after implementing everything, every visible layer has passed `realism-audit.md`, not just the hero. No CSS-gradient skies, drawn zigzag mountains, uniform dot stars or sprite smudges behind a realistic subject: render them (`scripts/terrain_backdrop.py`), use licensed photos, or restyle them as honest graphics. The audit table is reported.
15. **Licences checked** for every downloaded model, HDRI and font.

## Defaults when nothing else decides

- Stack: Vite + Three.js. React project: R3F + drei. Just a spinnable product: `<model-viewer>`.
- Camera FOV 35 (25 to 40 for products), slightly above eye level.
- Tone mapping ACESFilmic (AgX or Neutral when brand colours must stay exact).
- Lighting: studio environment map + one directional key light + a soft contact or blob shadow.
- Easing for UI: `cubic-bezier(0.22, 1, 0.36, 1)`; 3D easing: `THREE.MathUtils.damp`.
- Durations: 120 to 180ms feedback, 300 to 500ms entrances, exits faster than entrances.

## Working with other AI tools

The skill is plain Markdown and works in any agent that reads skill or instruction files. `agents/openai.yaml` registers it for Codex-style harnesses. If a harness cannot run scripts or take screenshots, do the checks by reading the code against `review.md` and say which checks could not be run.

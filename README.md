# Agami

*Agami (आगामी): "what is coming".*

Three design skills for AI coding agents (Claude, Codex, Cursor, Gemini CLI, OpenCode and others that read skill files):

| Skill | What it does |
|---|---|
| **agami-ui** | Designs, redesigns, critiques and audits web and app interfaces: landing pages, dashboards, app screens, forms, components, flows. Makes them look made, not generated, and usable, accessible, SEO-friendly and production-ready. |
| **agami-motion** | Plans and builds authored animation: hero sequences, scroll stories, animated charts and counters, exploded views, route and build-up animations, camera moves, and exports them as stills or video for reels. |
| **agami-3d** | Builds interactive 3D websites with Three.js, React Three Fiber, Spline or model-viewer: product viewers, 3D heroes, configurators, scroll stories that look premium, run at 60fps on an average phone and still rank in search. |

They work alone or together. For a 3D landing page, agami-3d builds the scene, agami-motion choreographs it and agami-ui designs the page around it.

## Install

### Any agent (recommended)

```bash
npx skills add Sagar120312/agami
```
Add `-g` to install for every project instead of just the current one. The CLI asks which agents to install into (Claude Code, Codex, Cursor, Gemini CLI, OpenCode and more). Needs Node 18+.

Install just one skill:
```bash
npx skills add Sagar120312/agami --skill agami-ui
npx skills add Sagar120312/agami --skill agami-3d
npx skills add Sagar120312/agami --skill agami-motion
```

### Claude Code plugin

```text
/plugin marketplace add Sagar120312/agami
/plugin install agami@agami
```

### Claude app (claude.ai, desktop, mobile)

Download `agami-ui.skill`, `agami-3d.skill` and/or `agami-motion.skill` from the [`dist/`](dist) folder (or the latest Release) and upload them as skills in Claude's settings. Your plan and organization must allow custom skills.

### Manual

Copy a folder from `skills/` into your agent's skills folder, for example:
```bash
git clone https://github.com/Sagar120312/agami.git
cp -r agami/skills/agami-ui agami/skills/agami-3d agami/skills/agami-motion ~/.claude/skills/
```
For agents without skill support, point them at `AGENTS.md`, which tells them where the instructions live.

## Use

The skills trigger on their own when you ask for design or 3D work. You can also name them:

```text
Use agami-ui to design a pricing page for my invoicing app
Use agami-ui to critique src/app/dashboard/page.tsx
Use agami-ui to audit this project for accessibility and UX
Use agami-3d to build a landing page with a 3D sneaker hero (I have sneaker.glb)
Use agami-3d to review src/scene.js for mobile performance
Use agami-motion to turn our product page into a scroll story
Use agami-motion to animate 0 to 100K followers as a reel
```

## What is inside

```
skills/
  agami-ui/
    SKILL.md                      workflow + the hard floor
    references/direction.md       surface modes, five-line direction, mirror test
    references/visual-system.md   tokens, colour ramps, type, spacing, radius, icons
    references/layout.md          landing pages, app shells, dashboards, responsive
    references/interaction-and-states.md  eight states, forms, overlays, empty/loading
    references/ux-flows.md        cognitive load, heuristics, onboarding, hardening, UX copy
    references/mobile.md          phone layout, sticky bars, touch, keyboards, mobile forms
    references/motion.md          motion thesis, timing, properties, reduced motion
    references/seo.md             rendering, head tags, structured data, Core Web Vitals, AI search
    references/realism-audit.md   every visible layer graded real, styled or fake-real, after building
    scripts/interaction_check.py  proves every control works: hit test, target size, fake buttons, real touch and mouse drags
    references/review.md          audit format, checklist, AI-template tells
  agami-3d/
    SKILL.md                      workflow + the hard floor for 3D
    references/direction.md       what the 3D is for
    references/threejs-core.md    stack choice, baseline scene, 4 interaction patterns, R3F, Spline, WebGPU
    references/models-and-look.md GLB pipeline, compression, lighting, materials, shadows
    references/performance-and-fallbacks.md  budgets, lazy loading, reduced motion, a11y, mobile
    references/page-craft.md      the HTML page around the canvas
    references/mobile-3d.md       phone composition, quality tiers, touch, scroll stories on phones
    references/realism.md         photoreal routes, real assets, HDRI, physics, Cycles renders, before/after
    references/realism-audit.md   layer-by-layer realism audit: sky, terrain, ground, model, light, motion, UI
    scripts/cycles_render.py      headless Blender Cycles renderer for product shots (studio, night, cut-out)
    scripts/terrain_backdrop.py   path-traced sky + mountain backdrops at day, golden hour, dusk and night
    scripts/glb_intake.py         cleans an AI-generated or downloaded GLB: orient, scale, name parts, decimate
    scripts/bake_contact_shadow.py bakes the soft ground occlusion under a model (as in three.js's car example)
    references/studio-craft.md    lessons from Lusion and the three.js examples: bake vs live, scroll sync, restraint
    references/seo.md             SEO for canvas pages: HTML-first, poster as LCP, per-scene URLs
    references/debugging.md       symptom -> fix table
    references/review.md          checks, tells, pre-launch
  agami-motion/
    SKILL.md                      workflow + the hard floor for animation
    references/choreography.md    beats, staging, timing, easing, payoff
    references/timeline.md        time-driven code, GSAP, ScrollTrigger, CSS, WAAPI, R3F
    references/recipes.md         line draw + count-up, exploded view, route + pin, build-up, labels
    references/3d-motion.md       camera moves, part animation, scroll story pattern
    references/styles.md          animation styles and their rules
    references/export-and-check.md stills, contact sheets, safe areas, video export
    references/realism-audit.md   mass, inertia, wheels, light and atmosphere checked after building
```

Each skill loads only the reference files a task needs, so it stays light on context.

## Principles

- **The right energy.** Calm for tools, vivid for consumer pages: depth, colour fields, buttons that answer every tap. If it feels dull, turn every layer up a step.
- **Direction before pixels.** Product, character, world, moment and signature are written down before any code.
- **A floor that is never waived:** accessibility, every state, honest content, no AI-template tells.
- **Built to be found.** Server-rendered HTML, clean metadata, structured data and good Core Web Vitals (LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1) on every public page, following Google's current Search and AI-features guidance, with no keyword stuffing or tricks.
- **Phones first, both themes.** Every page, form and 3D scene ships light and dark modes and is checked at 360 and 390 px with touch before desktop.
- **Real light.** Photoreal results come from real HDRI lighting, physics-driven motion and path-traced renders, shown honestly.
- **Every control works, every time.** A test script taps, drags and keys through every control on a phone and on desktop, and catches things that look clickable but aren't, covered targets, small targets and animations that fight the visitor.
- **Realism audit, every layer.** After building, every visible layer (sky, terrain, ground, model, materials, light, shadows, atmosphere, images, UI, motion) is graded real, styled on purpose or fake-real, on phone and desktop in both themes. Nothing ships that pretends to be real and fails.
- **Studio craft.** Lessons from Lusion (award-winning WebGL studio) and the official three.js examples: bake what doesn't need to be live, make a pre-rendered world and a live object agree, keep WebGL in sync with native scroll, and hold effects back.
- **Real models in minutes.** A reference image and prompt for AI image-to-3D tools (Tripo, Meshy, Rodin), then an intake script that orients, scales, names and compresses the model for the web.
- **Room to breathe.** Vivid, never cluttered: one idea per section and one main action per screen.
- **Feels responsive.** Every tap, choice and entry gets visible feedback; forms use one matched control kit.
- **Verify by looking.** Render it on phone and desktop, with reduced motion, and fix in batches.

## Built with Agami

- [Sopiora](https://sopiora.com): school and college management software (ERP). Its website and web app are designed with these skills.

## Credits

Agami builds on ideas from [claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) by Artem Novitckii (MIT), [impeccable](https://github.com/pbakaus/impeccable) (Apache 2.0), [hallmark](https://github.com/Nutlope/hallmark) (MIT), [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky (CC BY 4.0), [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) (MIT) and the free guide *Build 3D Websites That Actually Feel Alive* by Designed by Russ. All text is rewritten; see each skill's `CREDITS.md` for exactly what came from where.

## Licence

[MIT](LICENSE) © 2026 Sagar. Free to use, copy, modify and share, including commercially; keep the licence notice. Parts adapted from other projects keep their own licences, listed in each skill's `CREDITS.md` (see [NOTICE](NOTICE)).

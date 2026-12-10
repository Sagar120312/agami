---
name: agami-motion
description: Use to plan and build authored animation for websites and 3D scenes (hero sequences, scroll stories, animated charts and counters, exploded views, route and build-up animations, camera moves) and to export them as stills or short videos for reels.
license: MIT (adapted parts keep their own licenses, see CREDITS.md)
---

# Agami Motion

Make animation that explains something and lands one moment people remember. Every animation is a short story with a setup, a turn and a payoff, driven by time (or scroll), checked frame by frame, and kind to people who prefer less motion.

Small UI motion (button press, focus, validation, selection, number tweens, menus) lives in `agami-ui` `references/interaction-and-states.md` §10 and `references/motion.md`; every page needs it as well as the authored moments here. 3D scenes, models and performance live in `agami-3d`. This skill is for the authored moments.

| Need | Read |
|---|---|
| Planning the sequence: beats, timing, easing, staging | `references/choreography.md` |
| Code: keyframes, timelines, scroll scrubbing, GSAP, CSS, R3F | `references/timeline.md` |
| Ready patterns: line draw + count-up, exploded view, route + pin, build-up, drop-in labels, text swap, pulse | `references/recipes.md` |
| Camera moves, scroll stories and part animation in 3D | `references/3d-motion.md` |
| Visual styles for animated graphics | `references/styles.md` |
| Checking frames, safe areas, exporting video for reels | `references/export-and-check.md` |
| Realism audit of everything that moves (after building) | `references/realism-audit.md` |
| Studio craft: scroll sync without scroll-jacking, scroll-speed input, baked simulations, seamless sections | `references/3d-motion.md` §10 |

## Workflow

1. **Find the job.** What should the viewer understand or feel at the end? Motion must explain a change, a relationship, a sequence or a scale, or carry one authored moment. If removing it loses nothing, don't add it.
2. **Write the spec** before code, in a few lines:
   - **Beats:** setup, turn, payoff, each with a time (or scroll range) and what changes.
   - **Subject:** the one thing that moves most. Everything else moves less or not at all.
   - **Words:** the few on-screen lines, synced to beats (one line at a time).
   - **Surface:** page load, scroll-scrubbed, on interaction, looping, or video (and its aspect ratio).
   - **Budget:** what is expensive and on which devices it must stay smooth.
   For anything ambitious, offer 2 or 3 directions with cost and let the user choose.
3. **Build it as a function of time.** State at time `t` (or scroll progress `p`) is computed from keyframes, never accumulated frame to frame, so it can scrub backwards, jump to any point, render stills and export video (`timeline.md`).
4. **Choreograph** (`choreography.md`): stage one thing at a time, ease everything, small overshoot only on arrivals that deserve it, the payoff gets a pause and a small pulse.
5. **Check stills, phone first:** every beat and the payoff at 360 and 390 wide with touch emulation, then desktop, then watch it in motion once (`export-and-check.md`). Fix in one batch.
6. **Reduced motion and fallbacks:** the end state must make sense without the animation.
6b. **Realism audit** with `realism-audit.md` after everything is built: camera, subject, parts, wheels, suspension, light and time of day, atmosphere, contact and UI each graded real, styled on purpose or fake-real; fix every fake-real mover.
7. **Report** the spec, what moves when, and any trade-off made for performance.

## The Floor (never waived)

1. **Deterministic:** state depends only on `t` or `p`. No `+=` per frame for anything the timeline owns. Time-based loops use delta time.
2. **Content first:** text, numbers and links are visible and correct in the final state without the animation, and readable with scripts off.
3. **`prefers-reduced-motion`:** no scrubbed camera flights, parallax, spins or long sequences. Jump to the state for each section, keep fades and meaningful colour changes.
4. **Never hijack scrolling.** Scroll drives the animation; the animation never locks, snaps or slows the scroll.
5. **Cheap properties:** DOM motion uses transform, opacity, clip-path and stroke-dashoffset; never layout properties. 3D motion changes transforms, material uniforms and camera, not geometry every frame.
6. **One subject, one idea per beat.** Never two competing animations at once.
7. **Honest data:** a chart or counter animates real numbers. If the curve is illustrative, say so on screen.
8. **Stops when unseen:** loops pause off-screen and in hidden tabs; anything over 5 seconds that loops has a pause control.
9. **Checked:** stills at each beat were looked at, on a phone-sized screen as well as desktop, before handing over.
9b. **Both themes:** every beat is checked in light and dark mode; glows, shadows and colour changes are tuned for each.
10. **Designed for phones:** each beat has a phone composition (subject top, words bottom), shorter travel, fewer movers, and tap replacements for hover.
11. **Alive, not static:** a 3D or hero scene has an entrance, idle life during holds and a response to input (see `3d-motion.md` §7), all within the performance tier.

12. **Realism audit done:** after implementing everything, every mover has passed `realism-audit.md`: mass and inertia on heavy things, wheels matched to speed, sky, light and shadows changing together, atmosphere that drifts rather than pops. The table is reported.
13. **Animation yields to the visitor:** an intro, wiggle, autoplay or carousel timer on an interactive element stops for good on the first `pointerdown`, `keydown`, `focus` or `input`; reveals around controls take 0.5 s or less and move 12 px or less, so taps land.

## Defaults

- Arrivals `cubic-bezier(0.22, 1, 0.36, 1)` (GSAP `power3.out`), exits `power2.in` at 60-75% of the entrance time, scrubbing `none`/`linear`.
- Beats 0.4-0.8 s each on page load; a whole intro under 2.5 s; a reel 4-10 s for a single idea.
- Stagger 40-80 ms, at most six items, once.
- Overshoot only on drops and pops (`back.out(1.6)`), never on text or UI state.
- GSAP + ScrollTrigger for timelines and scroll; CSS scroll-driven animations for simple scrubs; Web Animations API for small one-offs; R3F `useFrame` reading a timeline in React.

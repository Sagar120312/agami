# Motion

Motion explains state, relationship and hierarchy, or creates one authored moment the surface has earned. Decoration without purpose is animation debt.

## 1. Motion thesis (write before animating)

- **Focal moment:** the one sequence that deserves authorship, if any, specific to this product.
- **Continuity:** which state, layout or navigation changes need explaining.
- **Feedback:** which controls and outcomes need acknowledgement.
- **Budget:** which effects are expensive and how often they run.

By mode: Persuade and Experience may carry voice with one rehearsed sequence. Operate and Read use motion for feedback and continuity only, 150-250ms, no page-load choreography.

## 2. Timing

| Use | Duration |
|---|---|
| Press, toggle, colour change | 100-180ms |
| Hover, menu, tooltip, routine state | 150-300ms |
| Modal, drawer, layout, view transition | 300-500ms |
| One authored focal entrance | 500-800ms |
| Stagger | 30-60ms per item, at most six, once, total under ~500ms |

Exits are 60-75% of the entrance. One easing for arrivals, e.g. `cubic-bezier(0.22, 1, 0.36, 1)` or `cubic-bezier(0.16, 1, 0.3, 1)`; ease-in for exits; `linear` only for progress and scroll scrubbing. No bounce or elastic by reflex; no overshoot on UI state.

## 3. Properties

- Transform and opacity are the base. Blur, filter, clip-path, mask and shadow are allowed when they stay smooth on an isolated element.
- Never `transition: all`; name the properties. Never animate width, height, top, left, margin or padding; use FLIP, transforms or grid tricks.
- `will-change` only during a known animation, never on a whole class.
- Set `transform-origin` correctly (menus grow from their trigger). SVG: transform a `<g>` with `transform-box: fill-box`.
- Animations are interruptible and respond to input mid-way.

## 4. Patterns

- **Hover:** keep the element still, move a child (`.card:hover .card-surface { transform: translateY(-2px) }`). Delay optional previews on enter only.
- **Menus and popovers:** fade and rise 4-8px from where they open.
- **Numbers:** tween changed figures.
- **Entrances:** at most one reveal on load, short fade and rise (6-12px), content visible by default (only hide behind a `.js` class).
- **Continuity:** View Transitions API (same-document works everywhere modern) for a list item expanding into detail or a button morphing into a dialog. `@starting-style` to animate from `display: none`.
- **Scroll:** IntersectionObserver for reveal-once; CSS `animation-timeline: view()` inside `@supports` for one scroll pattern per page, never on body text; base CSS shows the finished state.

## 5. Never

Parallax on text, cursor followers, custom cursors, infinite pulses or pings on things that are not live, shimmer on headings, breathing glows, floating elements, `hover:scale` on cards, marquees that cannot pause, loops longer than 5s without a pause control, sound without opt-in, the same entrance on every section.

## 6. Reduced motion

Every animation has a `prefers-reduced-motion: reduce` path. Remove spatial movement; keep opacity and colour changes that confirm actions. Non-essential loops stop when reduced, off-screen, or the tab is hidden.

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
}
```
Use the blanket rule as a safety net, then design intentional reduced variants for anything meaningful.

## 7. Verify

Watch it, don't trust the code: record or step through frames at normal and reduced motion, on a mid-range phone. Removal test: if removing an animation loses nothing, remove it.

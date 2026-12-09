# Timeline code

## 1. Time is the input

Compute every animated value from `t` (seconds) or `p` (scroll progress 0-1). Then the same code can play, scrub, jump, render stills and export video.

```js
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, k) => a + (b - a) * k;
const range = (t, a, b) => clamp((t - a) / (b - a));          // 0..1 inside [a, b]
const smooth = k => (k = clamp(k), k * k * (3 - 2 * k));
const easeOut = k => 1 - (1 - clamp(k)) ** 3;
const backOut = (k, s = 1.7) => (k = clamp(k) - 1, 1 + (s + 1) * k ** 3 + s * k ** 2);

// keyframes: [[time, number | number[]], ...]
function kf(t, keys, ease = smooth) {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 0; i < keys.length - 1; i++) {
    const [t0, v0] = keys[i], [t1, v1] = keys[i + 1];
    if (t <= t1) {
      const k = ease((t - t0) / (t1 - t0));
      return Array.isArray(v0) ? v0.map((x, j) => lerp(x, v1[j], k)) : lerp(v0, v1, k);
    }
  }
  return keys.at(-1)[1];
}

function render(t) {                       // pure: same t, same frame
  car.position.y = kf(t, [[0, 0], [1.2, 0.4], [2, 0]]);
  label.style.opacity = range(t, 1.4, 1.8);
}
```
Never `value += speed` for anything the timeline owns. Idle loops that are not part of the story (a slow turntable) use delta time.

## 2. GSAP timeline as the source of truth

Tween a plain state object, then apply it in one place:
```js
const S = { camX: 6, camY: 2, camZ: 7, lift: 0, glow: 0 };
const tl = gsap.timeline({ paused: true, defaults: { ease: 'power2.inOut', duration: 1 } });
tl.to(S, { camX: 1, camZ: 8, lift: 0.9 }, 0)     // beat 1
  .to(S, { glow: 1, ease: 'power3.out' }, 0.6)
  .to(S, { camX: -6, lift: 0 }, 1);               // beat 2
function apply() { camera.position.set(S.camX, S.camY, S.camZ); body.position.y = S.lift; cells.material.emissiveIntensity = S.glow; }
```
Play it (`tl.play()`), scrub it (`tl.progress(p)`), or seek it (`tl.seek(t)`) for stills and video.

**From an array of keyframe states** (one per section) build the timeline in a loop, so reduced motion can jump to the same states:
```js
const KEYS = [{camX: 6, lift: 0}, {camX: 1, lift: .9}, {camX: -6, lift: 0}];
Object.assign(S, KEYS[0]);
KEYS.slice(1).forEach((k, i) => tl.to(S, k, i));
```

## 3. Scroll scrubbing

```js
gsap.registerPlugin(ScrollTrigger);
const tl = gsap.timeline({ defaults: { ease: 'none', duration: 1 },
  scrollTrigger: { trigger: '.story', start: 'top top', end: 'bottom bottom', scrub: 1,
                   onUpdate: self => altitude.textContent = Math.round(self.progress * 4550) } });
```
- The canvas is `position: fixed` behind normal HTML sections; text stays HTML.
- One timeline per story; positions (0, 1, 2…) map to sections.
- Use `markers: true` while building.
- Never `pin` with scroll-jacking that slows scrolling; pinning a section is fine if scrolling speed is unchanged.
- Refresh after fonts and images load: `ScrollTrigger.refresh()`.

**Reduced motion or no GSAP:** skip the timeline; an IntersectionObserver on each section copies `KEYS[i]` into `S` directly (with a short fade at most).

## 4. CSS-only options

- `animation-timeline: view()` / `scroll()` inside `@supports` for simple reveals, wipes and progress bars; declare it after the `animation` shorthand; linear easing.
- `@starting-style` for entry animations from `display: none`.
- View Transitions for state-to-state morphs.
- Stroke drawing: `stroke-dasharray: L; stroke-dashoffset: L → 0` with `pathLength="1"` to avoid measuring.

## 5. Web Animations API

For small sequences without a library:
```js
el.animate([{ opacity: 0, transform: 'translateY(10px)' }, { opacity: 1, transform: 'none' }],
  { duration: 500, easing: 'cubic-bezier(.22,1,.36,1)', fill: 'both', delay: i * 60 });
```
Animations are interruptible and can be `.currentTime`-seeked.

## 6. React and R3F

- Keep the timeline in a ref; read it in `useFrame((state, delta) => apply(S))`. Never set React state per frame.
- drei `<ScrollControls>` + `useScroll()` gives `scroll.offset` as `p`; compute from it with `kf`.
- Framer Motion / Motion for DOM: `useScroll` + `useTransform` for scrubbed values; `layout` for shared transitions.

## 7. Loading order

Content HTML first; GSAP and three.js after first paint (`defer`, dynamic `import()`, or after `load` in `requestIdleCallback`). The page must work if they never arrive.

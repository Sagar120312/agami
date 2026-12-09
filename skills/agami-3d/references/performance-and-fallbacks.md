# Performance and fallbacks

A beautiful scene at 20fps feels worse than a simple one at 60. Target 60fps on a 3 to 4 year old Android in power-saving mode; if it drops under 50, simplify.

## 1. Budgets

| Item | Comfortable | Too much |
|---|---|---|
| Hero model file | < 3 MB | 8 MB+ |
| Scene triangles | < 300k | 1M+ |
| Texture size | 1-2K | 4K (a 2K texture is ~16 MB of GPU memory) |
| Draw calls | < 100 | 300+ |
| Shadow-casting lights | 0-1 | 3+ |

## 2. Fixes by impact

1. Cap DPR at 2 (1.5 on small screens).
2. Fewer draw calls: join meshes, share materials, `InstancedMesh` for repeats.
3. Bake or fake shadows.
4. Smaller, reused textures.
5. Pause rendering off-screen and when the tab is hidden.
6. Lazy-load: show the page and a poster first; load three.js and the model when the canvas nears the viewport (dynamic `import()`, or `next/dynamic` with `ssr: false`).
7. Dispose geometry, materials, textures and the renderer when a SPA route unmounts.
8. Move heavy work off the main thread (Web Workers, OffscreenCanvas) when needed.

```js
new IntersectionObserver(([e]) => renderer.setAnimationLoop(e.isIntersecting ? tick : null)).observe(canvas);
document.addEventListener('visibilitychange', () => renderer.setAnimationLoop(document.hidden ? null : tick));
console.log(renderer.info.render.calls, 'calls', renderer.info.render.triangles, 'tris');
```
Measure with stats.js or r3f-perf.

## 3. Progressive enhancement (non-negotiable)

Every effect must degrade to something that still looks good.

```js
function hasWebGL() {
  try { return !!document.createElement('canvas').getContext('webgl2'); } catch { return false; }
}
if (!hasWebGL()) document.documentElement.classList.add('no-webgl');
```
```css
.poster { display: block; }               /* visible by default */
.webgl-ready .poster { opacity: 0; transition: opacity 400ms; }
.no-webgl #webgl { display: none; }
```
WebGPU: try only after `'gpu' in navigator && await navigator.gpu.requestAdapter()`; otherwise WebGL2; otherwise the poster.

CSS scroll-driven animation lives inside `@supports (animation-timeline: view())`; the base CSS already shows the finished layout.

## 4. Reduced motion

```js
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
if (reduce) { controls.autoRotate = false; /* skip parallax and scroll tweens, or cut to ~20% */ }
```
Reduced motion means less movement, not no feedback: colour and opacity changes that confirm an action can stay.

## 5. Accessibility

- `<canvas role="img" aria-label="3D model of ...">`.
- Every action available in 3D also exists as a real HTML link or button.
- Hover effects have a tap equivalent; drag has a button or keyboard alternative.
- Content is visible with JavaScript off.
- A loop longer than 5 seconds has a pause control; sound only with explicit opt-in.

## 6. Mobile

- Simpler scene: fewer objects, no real-time shadows, DPR 1.5.
- Never trap scroll; no full-screen OrbitControls.
- Reframe for portrait.
- Poster visible within 1 second; the 3D fades in when ready.
- Safe areas on full-bleed layouts: `env(safe-area-inset-*)`.
- `touch-action: manipulation` on controls; `overscroll-behavior: contain` in sheets and drawers.

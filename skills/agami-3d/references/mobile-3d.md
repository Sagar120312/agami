# 3D on phones

Design the phone version of a 3D page as its own composition. Most visitors see it in a 360-430 px wide, tall screen, with a thumb on the glass and a mid-range GPU.

## 1. Composition for tall screens

- Split the screen: the 3D subject in the top 45-55%, text in a panel in the bottom part. Never full text over a busy 3D subject.
- Frame by aspect, not by fixed distance: horizontal fit `dist = halfWidth / (tan(fov/2) * aspect)`, vertical fit `dist = halfHeight / tan(fov/2)`, take the larger, add 5-10%.
- Move the subject on screen with `camera.setViewOffset(W, H, offX, offY, W, H)` (positive `offY` moves it up), not by moving the model away from its pivot. Desktop shifts it sideways next to the text; phones shift it up above the panel.
- Wider FOV (35-45) on portrait screens so the subject is not tiny; keep 25-35 on desktop for product shots.
- On the first screen the headline and action must stay readable: the subject sits below or beside them, never under the letters.

## 2. Scroll stories on phones

- Text panels sit at the bottom with a solid 92-96% background (no heavy `backdrop-filter`), 16-20 px padding, and never taller than about 45% of the screen.
- Phone users scroll fast: use `scrub: 1` (or 0.6) smoothing and keep each section at least 100svh so each beat has time.
- Use `100svh`/`100lvh` for section heights so the address bar does not jump the canvas; the fixed canvas uses `inset: 0` and resizes with a ResizeObserver.
- Never pin with scroll-speed changes; never trap vertical scroll in the canvas (`touch-action: pan-y`).

## 3. Quality tiers

Pick a tier once at start; drop a tier if the frame rate falls.

| Tier | When | Settings |
|---|---|---|
| High | Desktop, pointer fine, `hardwareConcurrency >= 8` | DPR 2, bloom on emissive parts, 2048 shadow map, full particles |
| Medium | Most phones | DPR 1.5, no post-processing, baked/blob shadows, half particles |
| Low | `deviceMemory <= 4`, Save-Data on, or FPS < 40 for 2 s | DPR 1, no particles, no transparency tricks, simpler materials |

```js
const low = (navigator.deviceMemory || 8) <= 4 || navigator.connection?.saveData;
let dpr = Math.min(devicePixelRatio, innerWidth < 760 ? 1.5 : 2, low ? 1 : 2);
// adaptive: measure average frame time over 60 frames; if > 25 ms, dpr = Math.max(1, dpr - .25); renderer.setPixelRatio(dpr)
```

## 4. Touch

- Horizontal drag turns the model; vertical drag scrolls the page (lock direction after 6 px).
- Tap replaces hover: tap a part to highlight it and show its label; tap elsewhere to clear.
- On-screen buttons (rotate left/right, next part) for people who do not discover gestures.
- No pinch-zoom on the canvas unless it is a dedicated viewer section.

## 5. Phone checklist

- [ ] Subject framed in the top half; text panel readable over it at 360 and 390
- [ ] First screen: headline and action readable, subject not under the letters
- [ ] Page scrolls normally when the thumb starts on the canvas
- [ ] 30-60 fps with CPU 4x throttling; tier drops if not
- [ ] Canvas resizes cleanly when the address bar shows and hides
- [ ] Poster image looks right on a tall screen

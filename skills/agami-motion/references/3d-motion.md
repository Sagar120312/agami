# 3D motion

## 1. Animate state, apply once

Keep one state object (camera position and target, part offsets, material values) and apply it in the render loop. Tween the state with GSAP or `kf`; never tween three.js objects from several places.

```js
const S = { cx: 5.6, cy: 1.6, cz: 6.8, tx: 0, ty: .8, tz: 0, rotY: -.5, lift: 0, fade: 1, glow: 0, spin: 0 };
function apply() {
  camera.position.set(S.cx, S.cy, S.cz); camera.lookAt(S.tx, S.ty, S.tz);
  car.rotation.y = S.rotY; body.position.y = S.lift;
  bodyMat.opacity = S.fade; cells.material.emissiveIntensity = S.glow;
  wheels.forEach(w => w.rotation.z = -S.spin);
}
```

## 2. Camera moves

- Move position and target together; ease-in-out between beats; never roll unless it means something.
- Keep the subject on a third line when text sits beside it: offset the target (or the model) toward the empty side. On narrow screens centre it and pull the camera back (`dist *= max(1, 1.5 / aspect)`).
- Close-ups: narrow FOV (25-35) rather than moving the camera inside the object.
- Small idle drift (a few millimetres, slow sines) only on still holds, off under reduced motion.

## 3. Part animation

| Effect | How |
|---|---|
| Lift / explode a part | position offset along its axis, staggered by part order |
| See-through reveal | `transparent: true`, animate `opacity` 1 → 0.1; set `depthWrite: false` while faded |
| Light up | `emissiveIntensity` 0 → 1.5; InstancedMesh cells light in a stagger by index |
| Wheels | `spin = distance / radius`; tie distance to the same `t`/`p` as the move |
| Suspension / pitch | rotate the body group around the rear axle for a climb; wheels stay on the ground |
| Paint change | lerp `material.color` toward the target colour with damp, not a jump |
| Drop with settle | `y = kf(k, [[0, h], [.7, 0], [.85, .03], [1, 0]])` |

## 4. Scroll story pattern

1. HTML: `.story` wrapper with one `section` per beat; canvas fixed behind; text panels on one side with enough contrast.
2. `KEYS`: one state per section (camera, model offset, part values).
3. Timeline: `KEYS.slice(1).forEach((k, i) => tl.to(S, k, i))`, `ease: 'none'`, `scrub: 1`, trigger `.story`.
4. A progress signature (altitude, depth, distance) from `self.progress`.
5. Pause rendering when `.story` is off-screen; the canvas fades out after the story so sales sections sit on a plain background.
6. Reduced motion or missing GSAP: IntersectionObserver per section sets `S = KEYS[i]`.
7. Hero gets cursor parallax only (small tilt with `damp`), disabled during the story and on touch.

## 5. Interaction in 3D

- Drag to turn: horizontal drag only on touch (`touch-action: pan-y`) so the page still scrolls.
- Hover: raycast, emissive glow on the hovered part, cursor pointer; a tap does the same.
- Every 3D action has an HTML button too.

## 6. Performance

- Animate uniforms and transforms; never rebuild geometry per frame.
- One timeline, one `requestAnimationFrame` (renderer.setAnimationLoop).
- Render on demand when nothing moves (after the scrub settles) if battery matters.
- Keep draw calls low: merge static parts, InstancedMesh for repeated cells.

## 7. Repertoire that makes 3D feel alive

| Moment | Technique |
|---|---|
| **Entrance** | The subject arrives: a car drives in from off-screen with wheels turning (`spin = x / r`) and settles on its suspension (`y` overshoot 2-3 cm); a product rises and rotates into its hero angle; parts assemble. 1.2-2 s, once, after the poster fades. |
| **Light-up** | Emissive strips power on with a quick double flicker (0 → .6 → .2 → 1.4) over 600 ms; bloom catches them on the high tier. |
| **Idle life** | During holds: a slow turntable (0.08-0.15 rad/s), a breathing light (sine, 4-6 s period), a 1-2 cm float for products. Stops under reduced motion. |
| **Energy flow** | Points or short dashes moving along a curve (`curve.getPointAt((t*speed + i/n) % 1)`) for charging, data or airflow. |
| **Wave across cells** | InstancedMesh cells light by index with a moving front: `on = i/n < fill`, colour lerp per instance, `instanceColor.needsUpdate = true`. |
| **Particles for atmosphere** | Dust kicked up on a climb, snow, sparks: 50-200 `Points` with a soft round sprite, lifetime-based opacity, wind drift. Half on phones, none on the low tier. |
| **Suspension and weight** | Body pitches under acceleration, rolls slightly in turns, dips then recovers on landing. Small angles (2-6°). |
| **Camera life** | Ease between beats; on holds, a tiny drift (sine, 1-2 cm). Never shake except for impacts. |
| **Paint change** | Lerp colour over 400-600 ms with a quick sweep of a highlight across the body (move a spotlight or env rotation briefly). |
| **Tap feedback** | Tapped part glows (emissive .3 for 300 ms) and its label appears. |

Use one or two of these per beat; the story stays the subject.

## 8. Secondary motion with springs (realism)

Realistic objects lag, settle and lean. Drive them with a spring-damper from the primary motion, not with hand-made keyframes:
```js
// per frame: v = dx/dt, a = dv/dt, yawRate = dYaw/dt
const targetPitch = clamp(a * 0.004, -0.055, 0.055);    // squat on launch, dive on braking
pitchVel += (-90 * (pitch - targetPitch) - 10 * pitchVel) * dt; pitch += pitchVel * dt;
const targetRoll = clamp(-yawRate * 0.05, -0.05, 0.05);  // lean in turns
rollVel += (-80 * (roll - targetRoll) - 9 * rollVel) * dt; roll += rollVel * dt;
body.rotation.z = pitch; body.rotation.x = roll;           // body moves, wheels stay planted
steer = damp(steer, clamp(yawRate * 0.6, -0.4, 0.4), 8, dt); frontWheels.forEach(w => w.rotation.y = steer);
```
Clamp `dt` (≤ 0.05 s) for stability. Off under reduced motion.

## 9. Pre-rendered frame sequences

For film-quality motion (path-traced light, real reflections), render frames offline and scrub them with scroll; see `agami-3d` `references/realism.md` §4. Combine with live accents (labels, glows) drawn on top.

## 10. Studio motion craft (after Lusion)

- **Keep WebGL attached to the page without scroll-jacking.** A fixed canvas lags DOM elements during fast native scrolls because scroll runs off the rAF thread. Make the canvas `position: absolute`, render 25% extra above and below, and translate it to `scrollY` every frame; between frames it travels with the page. Hide objects outside the rendered band.
- **Scroll speed as a physical input.** `strength = strength*Math.exp(-10*dt) + Math.min(Math.abs(dScroll)*10/innerHeight, 5)`, clamped to 1. Drive things that would really react to speed with it: dust, wind on fabric, a touch of motion blur. Not glitches for their own sake.
- **Play simulations, don't run them.** Cloth, tearing, settling and crumpling are simulated offline (Blender, Houdini) and played back from vertex animation textures, a few keyframes interpolated. The motion is richer than anything a phone can solve live, and it is deterministic.
- **Seamless sections.** Each chapter hands its subject to the next (the camera keeps moving through the cut, the object carries over), rather than fading out and starting again. Allow one expressive transition on a page; keep the others quiet.
- **Reward dwelling.** A small reveal for someone who stays (a detail that appears after a few seconds on an extreme close-up) makes a scene feel inhabited. It must never hide information.
- **Loops without seams.** Anything that repeats (a texture scrolling past, an idle sway) uses periodic noise so the end matches the start in position and in normals.
- **Hold effects back.** Pace with timing, composition and camera, not added effects.

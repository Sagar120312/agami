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

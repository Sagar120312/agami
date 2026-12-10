# Studio craft: lessons from Lusion and the three.js examples

What award-level WebGL studios do that generated 3D pages don't, written as rules you can apply. Sources: Lusion's case studies and open-source code (credited in `CREDITS.md`), and the official three.js examples. Use the ideas; don't copy a studio's look.

## 1. Bake what doesn't need to be live (Lusion's asset-first rule)

Not everything has to run in real time. The browser's frame budget goes to what the visitor touches; everything else is computed offline and shipped as images or buffers.

- **Lighting:** bake ambient occlusion, thickness and diffuse light into textures in Blender or Houdini; at runtime blend between two baked lighting states instead of computing them. Lusion's translucent bust used baked normal, AO and thickness maps with two matcaps.
- **Contact shadow:** bake a soft occlusion texture under the product and multiply-blend it onto a plane (`scripts/bake_contact_shadow.py`), as three.js's own car example ships `ferrari_ao.png`. It costs one texture and fixes the floating look that a shadow map alone leaves.
- **Simulation:** cloth, crumpling, settling, explosions are simulated offline and stored as vertex animation textures (one texture of positions, one of normals; the shader picks the frame). Keep only a few keyframes and interpolate (Lusion stored 11 keys for a 66-frame move), quantise to 16-bit with a divisor, and pack in PNG without lossy optimisation. Ship fewer vertices to phones (Lusion: about 4× fewer, a quarter of the bytes).
- **Placement:** let a rigid-body simulation drop small props so they settle naturally, then freeze the result. Hand-placed clutter looks placed.
- **Backdrops:** pre-render the world (sky, terrain, a room) as an image or video and run only the hero object live (`scripts/terrain_backdrop.py`).

## 2. A pre-rendered world and a live object must agree

- **Same sun.** One sun direction drives the backdrop render (`SUN_AZ`), the environment map rotation, the key light and UI shadow offsets. Work it out once, relative to the hero camera.
- **Same environment.** Light and reflect the live object with a panorama rendered from the same world (`terrain_backdrop.py PANO=1` writes a linear `.hdr`). A studio HDRI behind a mountain backdrop puts the wrong world in the paint.
- **Limited look-around.** A flat backdrop is only right from one direction. Lusion let the camera turn about 1.7° over their pre-rendered video so the baked light still matched. Keep pointer parallax and camera yaw small over a flat backdrop, or render the backdrop as a panorama strip and pan it with the camera's yaw.
- **Lighting read from the backdrop.** For video backdrops Lusion projected the camera onto simplified scene geometry to pull light from each video frame, and synced frames with an encoded frame counter because `video.currentTime` drifts. Use it only when the backdrop moves.

## 3. Scroll and the canvas

- **No scroll-jacking needed to stay in sync.** Native scroll runs off the rAF thread, so a fixed canvas lags DOM elements during fast scrolls. Lusion's fix (MIT, `lusionltd/WebGL-Scroll-Sync`): make the canvas `position: absolute`, render it taller than the viewport (25% padding top and bottom), and translate it to `scrollY` each frame; between frames it scrolls with the page, so objects stay attached to their DOM boxes. Hide meshes outside the canvas band.
- **One canvas, many DOM anchors.** Track `getBoundingClientRect()` of the DOM elements a 3D object belongs to and place the object from that, rather than creating a WebGL context per element.
- **Scroll velocity as a signal.** `strength = strength·e^(−10·dt) + min(|Δscroll|·10/viewportH, 5)`, clamped to 1, gives a smooth 0–1 "speed" for shaders and motion. Use it where something physical would react to speed (dust, motion blur, wind), not for decoration.

## 4. Restraint is the craft

From Lusion's Oryzo write-up: the guiding principle was to hold effects back, not add more.

- One technique rarely covers a whole scene. Lusion's first all-Gaussian-splat desk (about 900k splats) broke on wood grain and fine lines; the shipped hybrid used splats only for props and reflections (about 78k on desktop, 45k on phones) and plain textures for the rest.
- Spend texture resolution where the camera looks: they warped UVs so the central half of the desk got about 90% of the texture detail.
- Train splats from an even spherical spread of cameras, not from the scroll path (eased motion gives many near-duplicate frames).
- A real environment beats an isolated product render: their hero was a believable lived-in desk, not a floating object.
- AI imagery was used only for quick yes/no composition tests on their own renders, never as finished assets.

## 5. three.js examples worth reaching for

Check the version's `examples/files.json`; names below are from r17x–r18x.

| Need | Example | Notes |
|---|---|---|
| Car paint, glass, spinning wheels, baked contact AO | `webgl_materials_car` | metalness 1 + clearcoat paint, transmission glass, AO texture with `MultiplyBlending` |
| Live contact shadow for moving objects | `webgl_shadow_contact`, `webgpu_shadow_contact` | depth render from below, blurred; use when the object moves off its baked AO |
| Ambient occlusion | `webgl_postprocessing_gtao`, `webgpu_postprocessing_ao` | GTAO for creases and contact; desktop tier only |
| Screen-space reflections, global illumination | `webgpu_postprocessing_ssr_*`, `webgpu_postprocessing_ssgi` | WebGPU; check support and keep a fallback |
| Anti-aliasing that holds on fine edges | `webgl_postprocessing_taa`, `webgpu_postprocessing_traa`, `webgl_postprocessing_smaa` | TAA/TRAA for static shots, SMAA for moving ones |
| Bloom on real light sources only | `webgl_postprocessing_unreal_bloom_selective`, `webgpu_postprocessing_bloom_emissive` | never bloom the whole frame |
| Depth of field | `webgl_postprocessing_dof2`, `webgpu_postprocessing_dof` | macro and product close-ups; subtle |
| Physical sky, fog with height, volumetric light | `webgl_shaders_sky`, `webgpu_fog_height`, `webgpu_volume_lighting` | real-time alternative to a rendered backdrop |
| Gaussian splats | `webgpu_gaussian_splat` (or Spark) | captured or rendered scenes; hybrid as in §4 |
| GPU particles and water | `webgl_gpgpu_water`, `webgl_gpgpu_birds` | precomputed is cheaper when interaction is not needed |
| Compressed textures | `webgl_loader_texture_ktx2` | KTX2/Basis for large textures on phones |

## 6. Before shipping

Run `realism-audit.md`. Then ask the studio question for each effect: does it make the product more believable, or is it there because it was possible? Cut the second kind.

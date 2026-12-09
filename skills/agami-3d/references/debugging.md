# Debugging

Open the browser console first, then match the symptom.

| Symptom | Usual cause | Fix |
|---|---|---|
| Blank or black screen | Camera inside the object or at 0,0,0 | `camera.position.z = 6`; read console errors |
| Black silhouette | No environment, no lights | Add `scene.environment` |
| Model missing | Model 100x too big or small | Auto-fit code (`models-and-look.md`) |
| Washed-out colours | Texture colour space | `tex.colorSpace = THREE.SRGBColorSpace` |
| Stretched | Aspect not updated | Resize handler |
| Blurry on phones | No pixel ratio | `setPixelRatio(Math.min(devicePixelRatio, 2))` |
| Jagged edges | No antialias, or lost in post | `antialias: true`, or an SMAA/FXAA pass |
| Flickering surfaces | Overlapping faces, tiny near plane | near 0.1; fix the mesh |
| Glass looks wrong | Transparency sorting | Use `transmission`, or `depthWrite: false` |
| Striped shadows | Shadow acne | `shadow.bias = -0.0005` |
| Model 404 / CORS | Wrong path or file:// | File in `public/`, path `/models/x.glb`, run the dev server |
| Phone page won't scroll | Controls grabbed touch | Remove full-screen OrbitControls |
| Speed differs per screen | No delta time | Multiply motion by `dt` |
| GSAP and loop fight | Both set the same rotation | Animate it in one place only |
| Hover lights every mesh | Shared material | `mesh.material = mesh.material.clone()` |
| Click hits wrong object | Hit a child mesh | Walk up `.parent` to the object with userData |
| Nothing in R3F | Canvas parent has no height | `#root { height: 100vh }` |
| Memory grows on route change | No dispose | Dispose geometry, material, texture, renderer |

**Toolkit:** lil-gui (tune live, then hardcode), stats.js / r3f-perf (FPS), Spector.js (every draw call), threejs.org/editor (drop in a model), gltf.report (inspect GLB), `scene.add(new THREE.AxesHelper(2))` (see the axes).

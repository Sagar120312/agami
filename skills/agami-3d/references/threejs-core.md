# Three.js core

## 1. Choose the stack

| Situation | Use |
|---|---|
| Only a product people spin, maybe AR | `<model-viewer>` |
| No code, needs it live this week, Framer/Webflow | Spline embed |
| Site is React / Next.js | React Three Fiber + drei |
| Custom behaviour, scroll story, best performance | Vanilla Three.js |
| Svelte / Vue | Threlte / TresJS |

Prototype the look in Spline if useful; build anything custom in code.

```html
<script type="module" src="https://cdn.jsdelivr.net/npm/@google/model-viewer@4.0.0/dist/model-viewer.min.js"></script>
<model-viewer src="/models/product.glb" alt="Describe the object" camera-controls auto-rotate shadow-intensity="1" ar style="width:100%;height:500px"></model-viewer>
```

## 2. Mental model

Scene, geometry, material, light/environment, camera, renderer. Mesh = geometry + material. 1 unit = 1 metre; rotations in radians. Every frame: change numbers, render. Interactivity = input changes a number, the loop redraws. Budget per frame: 16.7ms at 60Hz, 8.3ms at 120Hz.

## 3. Setup

```bash
npm create vite@latest my-3d-site -- --template vanilla
cd my-3d-site && npm install && npm install three
npm run dev
```
Models in `public/models/`, loaded as `'/models/x.glb'`. Never open the HTML via file:// (CORS blocks models).

```css
#webgl { position: fixed; inset: 0; width: 100%; height: 100%; display: block; }
```

## 4. Baseline scene

```js
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const canvas = document.querySelector('#webgl');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setSize(innerWidth, innerHeight);
renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
renderer.toneMapping = THREE.ACESFilmicToneMapping;

const scene = new THREE.Scene();
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;

const camera = new THREE.PerspectiveCamera(35, innerWidth / innerHeight, 0.1, 100);
camera.position.set(0, 0, 6);

const key = new THREE.DirectionalLight('#ffffff', 2);
key.position.set(3, 4, 5);
scene.add(key);

addEventListener('resize', () => {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
});

let last = 0;
function tick(time) {
  const dt = Math.min((time - last) / 1000, 0.1); last = time;
  // update using dt
  renderer.render(scene, camera);
}
renderer.setAnimationLoop(tick);
```
Why: DPR cap avoids 9x pixels on 3x phones; near 0.1 avoids flicker; the environment map prevents black models; filmic tone mapping rolls off highlights.

## 5. Interaction patterns (one or two per page)

**A. Drag (OrbitControls), locked down**
```js
controls.enableDamping = true; controls.dampingFactor = 0.05;
controls.enablePan = false; controls.enableZoom = false;
controls.minPolarAngle = Math.PI * 0.25; controls.maxPolarAngle = Math.PI * 0.6;
controls.autoRotate = true; controls.autoRotateSpeed = 0.8;
// controls.update() every frame
```
Only on a contained section, never a full-screen canvas on a scrolling page. Show a small "drag to rotate" hint.

**B. Cursor parallax.** Wrap the object in a Group, map the pointer to -1..1, ease toward it:
```js
const { damp } = THREE.MathUtils;
rig.rotation.y = damp(rig.rotation.y, pointer.x * 0.5, 4, dt);
rig.rotation.x = damp(rig.rotation.x, -pointer.y * 0.3, 4, dt);
```
Keep tilt 0.2 to 0.5 rad. Gliding feels expensive; snapping feels cheap.

**C. Hover and click.** Raycaster from the camera through the pointer, test only a `clickables` array, store links in `userData`. Loaded models hit a child mesh, so walk up `.parent` to find the userData. Clone shared materials before changing emissive. Use `canvas.getBoundingClientRect()` when the canvas is not full-screen. Raycast on `pointerdown` too so taps work. Mirror every 3D clickable with a real HTML link or button for keyboard users.

**D. Scroll-driven.** Canvas fixed behind HTML sections (`pointer-events: none`), content `position: relative; z-index: 1`, sections `min-height: 100vh`.
```js
import gsap from 'gsap'; import { ScrollTrigger } from 'gsap/ScrollTrigger';
gsap.registerPlugin(ScrollTrigger);
const tl = gsap.timeline({ defaults: { ease: 'none' },
  scrollTrigger: { trigger: '.content', start: 'top top', end: 'bottom bottom', scrub: 1 } });
tl.to(model.position, { x: 1.6 }, 0)
  .to(model.rotation, { y: Math.PI }, 0)
  .to(camera.position, { z: 4.5 }, 0);
// loop: camera.lookAt(0, 0, 0)
```
Do not also rotate that object in the loop. `ease: 'none'` is right for scrubbing: scroll maps to progress one to one. Lenis is optional for smooth scrolling. Never lock scrolling. Use `markers: true` while building.

## 6. React Three Fiber

```bash
npm install three @react-three/fiber @react-three/drei
```
`<Canvas camera={{ position: [0, 0, 6], fov: 35 }} dpr={[1, 2]}>` with `<Environment preset="studio" />`, `useGLTF`, `useFrame((state, delta) => ...)`, `<PresentationControls>`, `<Float>`, `<ContactShadows>`. Events are props (`onClick`, `onPointerOver`). The Canvas parent needs a height. In Next.js load the 3D component with `next/dynamic` and `ssr: false` so it does not block first paint. Measure with r3f-perf.

## 7. Spline

Design, add States (Base/Hover) and Events (hover, click, scroll, follow, look at), export as a URL embed or with `@splinetool/react-spline` (`onLoad(app)`, `app.findObjectByName`). Keep it fast: fewer segments and lights, shadows only where needed, avoid stacked glass/blur/noise, compress images, show a static image first. When logic or speed outgrows it, export the GLB and rebuild interactions in code.

## 8. WebGPU

`WebGPURenderer` with TSL is worth trying once basics are solid. Detect support with `'gpu' in navigator` plus a non-null `navigator.gpu.requestAdapter()`, and fall back to WebGL2. WebGLRenderer stays the stable default.

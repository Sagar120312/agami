# Models and the expensive look

## 1. Models

Use `.glb`. Convert fbx/obj in Blender first. `.usdz` is Apple AR only.

| Source | Good for | Watch |
|---|---|---|
| Blender (own) | anything custom | learning curve |
| Spline export | stylised forms | clean up dense scenes |
| Poly Haven, Poly Pizza | free CC0 models, HDRIs | smaller library |
| Sketchfab / Fab | huge library | licences vary, big files |
| AI generators | props, concepts | messy topology, commercial terms |
| Client CAD | real products | millions of triangles, decimate |

Licences: CC0 any use; CC-BY needs credit on the page; non-commercial never on client work. Save a screenshot of the licence.

**Blender export:** apply all transforms; origin at the pivot (usually bottom centre); Principled BSDF only; delete hidden and unused; Decimate dense meshes; bake complex lighting into textures; export glTF Binary, +Y Up, Apply Modifiers.

**Compress every time:**
```bash
npx @gltf-transform/cli optimize in.glb out.glb --compress draco --texture-compress webp --texture-size 2048
npx @gltf-transform/cli inspect out.glb
```

**Load with auto-fit and a progress bar:**
```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';
const manager = new THREE.LoadingManager();
manager.onProgress = (url, loaded, total) => { bar.style.width = `${(loaded / total) * 100}%`; };
manager.onLoad = () => loader.classList.add('done');
const draco = new DRACOLoader();
draco.setDecoderPath('https://www.gstatic.com/draco/versioned/decoders/1.5.7/');
const gltfLoader = new GLTFLoader(manager); gltfLoader.setDRACOLoader(draco);
gltfLoader.load('/models/product.glb', (gltf) => {
  const model = gltf.scene;
  const box = new THREE.Box3().setFromObject(model);
  const size = box.getSize(new THREE.Vector3()).length();
  model.position.sub(box.getCenter(new THREE.Vector3()));
  const wrapper = new THREE.Group(); wrapper.add(model);
  wrapper.scale.setScalar(3 / size); scene.add(wrapper);
  if (gltf.animations.length) { mixer = new THREE.AnimationMixer(model); mixer.clipAction(gltf.animations[0]).play(); }
});
// loop: if (mixer) mixer.update(dt)
```

## 2. Light first, then materials

Order: environment (HDRI) -> tone mapping -> one key light -> grounding shadow -> materials. The gap between amateur and pro is rarely the model.

```js
import { HDRLoader } from 'three/addons/loaders/HDRLoader.js'; // older three: RGBELoader
renderer.toneMapping = THREE.AgXToneMapping; renderer.toneMappingExposure = 1.1;
new HDRLoader().load('/studio_small_1k.hdr', (hdr) => {
  hdr.mapping = THREE.EquirectangularReflectionMapping;
  scene.environment = hdr; scene.environmentIntensity = 1;
});
```
Textures you load yourself need `tex.colorSpace = THREE.SRGBColorSpace`.

## 3. Materials

MeshStandardMaterial by default; MeshPhysicalMaterial only for the extras.

| Look | Settings |
|---|---|
| Matte plastic | metalness 0, roughness 0.6 |
| Brushed metal | metalness 1, roughness 0.35 |
| Chrome | metalness 1, roughness 0.05 (needs an env map) |
| Car paint | clearcoat 1, clearcoatRoughness 0.1 |
| Glass | transmission 1, thickness 0.5, roughness 0.05, ior 1.5 |
| Holographic | iridescence 1 |
| Fabric | sheen 1, sheenColor |
| Glow | emissive + emissiveIntensity 2, with bloom |

Use 2 or 3 materials, coloured from the brand palette. The 3D object is where rich colour lives; the page chrome stays neutral.

## 4. Shadows, cheapest first

1. Baked into a floor texture in Blender.
2. Fake blob: a plane with a soft radial-gradient PNG, or drei `<ContactShadows>`.
3. Real-time, one light only:
```js
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
key.castShadow = true; key.shadow.mapSize.set(1024, 1024); key.shadow.bias = -0.0005;
```

## 5. Post-processing

Bloom, depth of field and grain each reprocess every pixel. Add one, test on a phone, then decide.

## 6. Framing

Product FOV 25 to 40, camera slightly above eye level, leave calm empty space where the headline sits. On portrait screens pull the camera back or move the object above the text.

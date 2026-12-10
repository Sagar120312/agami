# Photoreal 3D on the web

"Make it realistic" is two problems: the **asset** (is the model itself real-looking?) and the **rendering** (light, materials, camera). No renderer fixes a crude model. Fix the asset first.

## 1. Pick the route (often combine two)

What the most realistic-looking sites actually do: AI rendering products (ReRender, mnml, ImagineArt, Luw) and home-render tools (Coohom) run **no live 3D on the page**. Realism comes from photographic images rendered offline (AI image models or a server path tracer), shown as stills, before/after comparisons, galleries and looping video. Live 3D is for interaction; photographs are for realism. Use both.

| Route | Realism | Interactivity | Phones | Use for |
|---|---|---|---|---|
| **Pre-rendered sequence** (offline path-traced frames or video, scrubbed by scroll) | Highest, film quality | Low: fixed camera path; colour change = re-render | Cheap to display, heavy to download | Hero reveal, scroll story beats |
| **Real-time PBR** (three.js WebGL/WebGPU, HDRI, baked AO) | Good to very good | Full: orbit, recolour, configure | Needs a tier system | Configurators, colour pickers, drag-to-turn |
| **Baked-lighting hybrid** (lightmaps + AO baked in Blender, real-time view) | Very good, static light | High | Good | Showrooms, interiors, products under fixed light |
| **Gaussian splats** (3DGS captures; Spark for three.js, SuperSplat/PlayCanvas) | Photographic for captured real things | View only, limited relighting | Good with LOD streaming | Real places and real objects scanned from photos |
| **Pixel streaming** (Unreal on a server) | Highest live | Full | Needs a GPU server per viewer | Only with a big budget |

Default plan for a premium product page: pre-rendered frames for the hero and story beats + a real-time three.js configurator for colours/trims + rendered stills for cards and share images.

## 2. Getting a real asset

1. Client CAD or a modelled GLB (best). Decimate and bake (see `models-and-look.md`).
2. Licensed models (Sketchfab, Fab, CGTrader): check commercial licence; never a real brand's product on another brand's page.
3. AI image-to-3D (Rodin/Hyper3D, Tripo, Meshy, Hunyuan3D, TRELLIS) from a concept image: good for props and concepts; hard surfaces like cars still need cleanup (topology, panel gaps, glass as separate mesh, PBR maps checked).
4. Photogrammetry or splats of real objects and places.
5. Procedural models in code: fine for stylised or demo work; say so honestly, never call it photoreal.

## 3. Real-time realism ladder (do in order)

1. **HDRI lighting** (`scene.environment` from a real HDRI). Free CC0 HDRIs: Poly Haven (also mirrored in the three.js repo `examples/textures/equirectangular`, including gain-map `.hdr.jpg` files that load with `UltraHDRLoader` and are small enough for the web). Rotate the environment so the sun matches the key light.
2. **Real shadows on a ground**: one shadow-casting key light aligned with the HDRI sun, PCF soft shadows, a ground that receives them (fading out at the edges) plus a contact/AO blob.
3. **Physically based materials with micro detail**: car paint = metal flake normal map under a smooth clear coat; tyres with tread bump; rough plastics; tinted glass with env reflection; brake calipers, panel gaps, badges.
4. **Light that follows the story**: environment and key intensity/colour change with time of day; headlights (spot lights) turn on at dusk.
5. **Secondary motion from physics**: spring-damper suspension (pitch on acceleration/braking, roll on yaw rate), front wheels steer, wheels spin by distance (`agami-motion` `3d-motion.md` §8).
6. **Post-processing on the high tier only**: three.js `WebGPURenderer` with TSL nodes (`ssr()`, `ao()`/GTAO, `traa()`, `bloom()`, `dof()`), or `postprocessing`/N8AO on WebGL. Off on phones.
7. **Progressive path tracing for stills**: `three-gpu-pathtracer` renders the same three.js scene with global illumination; use it for poster, card and share images (accumulate 200-1000 samples), not live on phones.

## 4. Pre-rendered sequences (the Apple technique)

- Render 90-240 frames along the camera path in Blender Cycles (or path-traced three.js), 1600-2000 px wide for desktop and ~800 px for phones, WebP/AVIF at q70-80.
- Draw frames to a `<canvas>` sticky inside a tall section; scroll progress → frame index; preload progressively, show frame 0 as the poster immediately.
- Never scroll-jack; small screens and Save-Data get fewer frames or a short MP4 scrubbed by `currentTime`.
- Overlay real-time accents (glows, labels, a live configurator) on top of the baked frames when needed.

## 5. Renders as images

Product photos for cards, posters and share images can come from the same 3D scene: render at fixed angles with a transparent background and a shadow-only floor (`ShadowMaterial`), crop to the object, export WebP. They make the poster image the LCP element and keep the page fast and indexable.

## 6. Honesty

Tell the user which route was used and what limits remain (for example "procedural model: lighting is real, the car body is simplified"). Ask for or recommend the real asset when photorealism is the goal.

## 7. Offline path tracing with Blender Cycles (headless)

Works in a plain Linux shell with no GPU (CPU path tracing with denoising; ~15 s for 800x450 at 32 spp, ~2 min for 1600x900 at 64 spp on 2 cores).

1. `pip install bpy` (Blender as a Python module; needs a matching Python version).
2. Export the model: from three.js with `GLTFExporter` (`binary: true`, `onlyVisible: true`; hide sprites, lights, particles and helpers first), or use the source GLB.
3. Render with `scripts/cycles_render.py` (JSON shot spec in the `SHOT` env var): imports the GLB, retunes paint (metallic flake + clear coat), glass, rubber and emissive lamps, sets an HDRI world, a camera converted from three.js coordinates (`(x, y, z)` → `(x, -z, y)`, vertical FOV), Cycles + OpenImageDenoise, AgX view transform, exposure.
4. Rigs that read as real photography:
   - **Product cut-out:** shadow-catcher floor + transparent film → PNG with real soft shadow, composited on the page background.
   - **Studio:** glossy near-black floor (roughness .15), dim world, a large top softbox, a side softbox and a cool rim light, shallow depth of field.
   - **Night:** asphalt floor with noise bump, very dim world, emissive lamps + two spot lights from the headlamps, a soft moonlight area light.
   - **Daylight:** real HDRI (Poly Haven, CC0) rotated so the sun rakes the body; lower exposure (-0.5) so paint keeps its colour.
5. Convert to WebP (q 80-86), crop, and set width/height on the `<img>`.

## 8. Presenting renders like the best rendering sites

- **Before/after slider:** "Live 3D" vs "Studio render" (or sketch vs render) at the same camera; a draggable handle with a keyboard-operable range input underneath, labelled sides, starting at 50%.
- **Gallery:** 3-6 large renders, one idea per frame (studio, night, profile, detail), generous spacing, a lightbox on tap.
- **Looping video or frame sequence** of a camera move for the hero when budget allows.
- Label honestly: "Rendered from our 3D model" for renders; never present renders as photographs of a real product.

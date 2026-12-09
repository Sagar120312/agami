# SEO for 3D pages

Search engines and AI search read HTML, not pixels drawn on a canvas. A 3D site ranks when everything important also exists as real, fast HTML. If the `agami-ui` skill is installed, also follow its `references/seo.md` for the full checklist (head tags, structured data, sitemaps, hreflang).

## 1. The canvas is invisible to search

- Nothing inside a WebGL canvas is indexed: no text, no links, no product names. Every headline, description, price, feature and link lives in HTML on top of or beside the canvas.
- Each 3D "scene", "room" or "chapter" that holds distinct content gets its own URL with its own HTML content, title and description, linked with real `<a href>`. Never one single URL where all content is only reachable by moving the camera.
- 3D clickables that navigate are mirrored by visible HTML links (also needed for keyboard users).
- `<canvas role="img" aria-label="3D model of the red Knot running shoe">` describes the scene; the poster `<img>` has descriptive `alt` and file name.

## 2. Render HTML first, 3D second

- Use SSG/SSR (Next.js, Astro, Nuxt) for the page; load the 3D on the client only (`next/dynamic` with `ssr: false`, or a dynamic `import()` after first paint / when the canvas nears the viewport).
- The HTML must be complete and readable before, and without, the 3D. Check with "view source" and with WebGL disabled.
- Never a full-screen loading screen that hides content until the model loads.

## 3. Core Web Vitals with 3D

Targets at the 75th percentile: **LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1.**

- **LCP:** make a real poster `<img>` (or the HTML headline) the largest element, not the canvas. Give the poster `fetchpriority="high"` and modern formats (AVIF/WebP). The 3D fades in over it later.
- **INP:** three.js, the model and its decoding compete for the main thread. Load them after the page is interactive, decode Draco/KTX2 in workers (the loaders do this), keep per-frame work small, pause rendering off-screen, and never run heavy setup inside a click handler.
- **CLS:** the canvas and poster occupy a fixed, reserved box (`aspect-ratio` or set height) so nothing jumps when the 3D appears.
- Keep the hero model under ~3 MB and compressed; preconnect to model/CDN hosts.

## 4. Structured data and rich results

- Describe the real thing the 3D shows: `Product` (with `image`, `offers`), `Organization`, `CreativeWork` or `3DModel` (a schema.org type with `encoding` pointing to the `.glb`) as fits. Only mark up what is visible on the page.
- Provide normal photos of the product too (`image` in structured data, `<img>` on the page): image search and shopping results use images, not canvases.
- Products: keep Merchant Center feed data identical to the page.

## 5. Share previews

Every 3D page has an Open Graph image (1200x630) that is a beautiful still of the scene, plus title and description. Social and chat apps cannot run WebGL.

## 6. Video of the scene

A short recorded clip of the interaction (MP4/WebM, `<video>` with poster and captions, `VideoObject` structured data) gives search and social something they can index and show.

## 7. Checklist

- [ ] All text, prices and links are HTML, not drawn in 3D
- [ ] Distinct scenes have their own URLs, titles, descriptions and h1
- [ ] Page is SSG/SSR; 3D is client-only and lazy
- [ ] Poster image is the LCP element; canvas space reserved (no CLS)
- [ ] INP ≤ 200ms during model load and interaction on a mid-range phone
- [ ] Canvas aria-label, poster alt, descriptive file names
- [ ] Product/Organization/3DModel JSON-LD validated
- [ ] OG image is a still of the scene
- [ ] Works and reads fully with WebGL off and JavaScript off

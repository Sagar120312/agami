# Realism audit

Run this after everything is built, before handing over. Every visible layer is checked, not just the hero object. One fake layer (a CSS gradient sky, zigzag SVG mountains, dot stars) makes the whole scene read as fake, however good the car or product is.

## 1. How to run it

1. Screenshot every story beat (each scroll section, each camera stop), at 390 wide on a phone profile and at 1440, in light and in dark mode. Use the real page, not a still-mode render.
2. Make a contact sheet per size and theme, and look at the sheets side by side, then at each frame at full size.
3. List every layer you can see, back to front, in the table below. Include layers that only show in one theme or one section (night sky, headlight glow, dust).
4. Grade each layer: **real** (would pass as a photo or a film frame), **styled on purpose** (an illustration or graphic the direction chose, and it doesn't pretend to be real), or **fake-real** (pretends to be real and doesn't make it). Placeholders count as fake-real.
5. Every fake-real layer is fixed with the matching fix in §3, or deliberately restyled so it no longer pretends, or removed. Never ship one.
6. Re-shoot the same frames and grade again. Report the table to the user: layer, grade before, what changed, grade after, and anything still simplified.

## 2. Layers to check, back to front

| Layer | Real looks like | Fake-real tells |
|---|---|---|
| Sky | Physical scattering: deep blue overhead, pale and warm toward the horizon, a brighter region toward the sun, twilight bands at dusk | Two- or three-stop CSS gradient, flat colour, the same gradient at every time of day |
| Stars and night sky | Varied brightness (a few bright, many faint), slight colour (warm and blue-white), a faint Milky Way band, none below the ridgeline | Evenly spread same-size white dots, stars drawn over mountains |
| Far terrain, mountains | Ridged, eroded shapes; snow where it would sit (high and not too steep); aerial perspective (each further range paler and bluer); lit from the same sun as the subject | Zigzag polylines, flat silhouette layers in solid colours, repeated triangles, same contrast near and far |
| Mid and near ground | Texture at the right scale, contact with the subject, falls off into the backdrop with haze, not a hard edge | A disc that ends in nothing, a ground with no texture or a texture that swims, a hard horizon line between 3D ground and backdrop |
| Subject model | Real proportions, bevelled edges, panel gaps, real tyres and glass, enough detail at the closest camera | Boxes and cylinders, no bevels, toy proportions, floating parts, glass with no reflection |
| Materials | PBR with micro detail: clear coat with flake, rubber, brushed metal, rough plastic; reflections of the same environment as the backdrop | Uniform plastic shine, everything the same roughness, reflections of a different sky than the one behind it |
| Light | One sun or key, consistent direction across subject, terrain and shadows; colour temperature matches the time of day | Subject lit from the left with shadows going left; daylight subject in front of a dusk sky |
| Shadows and contact | Soft contact shadow under the tyres, directional shadow from the key, ambient occlusion in creases | No shadow, a shadow that doesn't match the light, a blob that reads as a stain |
| Atmosphere | Haze, dust kicked up by motion, light shafts, in moderation, and moving with the wind | Blurred circles or sprites that read as smudges, fog that sits on top of the subject |
| Lights and glow | Headlights, screens and lamps with bloom only where bright, light hitting the ground | Glow halos on everything, bloom on white UI, lights that light nothing |
| Motion | Mass and inertia: suspension settles, a turn rolls the body, wheels match ground speed | Linear moves, instant stops, wheels sliding, cameras that swing with no ease |
| Images (renders, photos, galleries) | Same subject, same paint, same light logic as the live scene; sharp at the shown size on a DPR 3 phone | Upscaled blur, a different car in the photos than in 3D, renders with plastic ground |
| UI over the scene | Panels that read as glass or paper in that light: blur, edge highlight, shadow falling the same way as the scene's shadows | Cards with shadows going a different way than the sun, glass with no blur, panels that glow at night |

## 3. Fixes for the usual fake-real layers

- **Sky and mountains:** render the backdrop instead of drawing it. `scripts/terrain_backdrop.py` path-traces a fractal mountain range under a physical sky with aerial perspective, at day, golden hour, dusk and night, from the same camera so the frames line up. Crossfade the frames by scroll or time; keep the subject's light (HDRI, key colour) in step with the frame showing. Ship a portrait render for phones (`FOCAL=70`, 1080×1920) as a `<picture>` source, not a crop of the wide one. Real photographs (licensed) are the other good route.
- **Stars:** baked into the night frame by the same script, or drawn with varied size and alpha and masked by the ridgeline.
- **Ground:** give the subject a textured plateau that fades into the backdrop's foreground haze, with the same colour as the backdrop's near ground at that time of day. Keep the camera at least about 10° above the ground plane (measured against the ground's own slope); seen edge-on, a ground disc collapses into a line across the frame and the subject floats. Phones need this most because their stops are pulled back and down. Fade the ground only below that angle.
- **Subject:** a real or AI-generated model (`realism.md` §2), cleaned with `scripts/glb_intake.py`; else the procedural polish pass (`models-and-look.md` §7-8).
- **Atmosphere:** remove sprite smudges. Use a height fog uniform or a soft noise-textured plane that moves slowly, at low opacity, behind the subject.
- **Contact:** bake a soft occlusion texture under the object with `scripts/bake_contact_shadow.py` and multiply-blend it on a plane; a single shadow map leaves objects floating. Replace any radial-gradient "shadow" blob.
- **Reflections of the wrong world:** light the object with a panorama of the backdrop's own world (`terrain_backdrop.py PANO=1`), not a studio or field HDRI.
- **Backdrop seen from the wrong angle:** a flat backdrop is right from one direction only; keep camera yaw over it small or pan a panoramic strip with the yaw (`studio-craft.md` §2).
- **Light mismatch:** pick the sun direction once and use it for the HDRI rotation, the key light, the backdrop render (`SUN_AZ`) and the CSS shadow offsets of UI panels.

## 4. Honest report

Say which layers are real, which are deliberately styled, and which are still simplified and why (time, file size, phone budget). "Photoreal" in a report means every layer passed, not just the hero.

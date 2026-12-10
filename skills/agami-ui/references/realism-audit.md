# Realism audit (interfaces)

Run this after everything is built, on any page that uses photos, renders, 3D, illustrated scenery, glass or "tactile" controls, or when the user asks for realistic or premium. Every visible layer is checked, not only the hero. One layer that pretends to be real and fails (a CSS-gradient sky behind a photo, flat zigzag mountains, a shadow from the wrong side) makes the whole page feel fake.

## 1. How to run it

1. Screenshot every section at 390 wide on a phone profile and at 1440, in light and dark mode. Make a contact sheet per size and theme.
2. List every visual layer, back to front: page background, backgrounds of sections, imagery, illustrations, cards and panels, controls, icons, overlays, footer.
3. Grade each one: **real** (would pass as a photo or a real material), **styled on purpose** (a graphic the direction chose that doesn't pretend to be real), or **fake-real** (pretends and fails). Placeholders are fake-real.
4. Fix, restyle or remove every fake-real layer, re-shoot, grade again, and report the table to the user (layer, before, change, after, still simplified).

## 2. What to check

| Layer | Real or deliberate looks like | Fake-real tells |
|---|---|---|
| Backgrounds and scenery | A photo or render, or a clearly graphic pattern | Gradients standing in for skies, polygon mountains, clip-art landscapes under real product shots |
| Photos and renders | One subject, one light logic across the page; sharp on a DPR 3 phone; real crops, not stretched | Mixed styles of render, a different product in photos than in 3D, upscaled blur, AI artefacts (melted text, extra wheels) |
| Shadows and elevation | All shadows fall the same way, softer and lighter as they get bigger; matches any light in the imagery | Shadows going different ways, hard black shadows, glow used as shadow on light backgrounds |
| Glass | Backdrop blur, a thin bright top edge, a darker bottom edge, tint from what's behind, readable text | A white box at 70% opacity with no blur, glass over a flat colour where there is nothing to refract |
| Tactile controls | Wells look pressed in, raised parts cast a shadow, the press moves 1-2 px and the shadow shrinks | Inset and outset shadows mixed at random, a "3D" button that doesn't move when pressed |
| Icons and illustrations | One set, one stroke, chosen style | Emoji, mixed icon sets, 3D clip-art next to line icons |
| Night or dark mode | Imagery and scenery switch too (night render, darker photo), glows only on real light sources | Light-mode photos on a dark page, panels that glow, a daytime sky behind dark UI |
| Motion | Presses and arrivals have mass: ease out, a short settle | Linear slides, bounces on everything |

## 3. Fixes

- Replace drawn scenery with renders or licensed photos (the `agami-3d` skill has `scripts/terrain_backdrop.py` for skies and mountains at four times of day).
- Pick one light direction for the page and set the shadow offsets of `--sh-1..3` from it.
- Give each theme its own imagery where scenery shows (a night render for dark mode).
- If real material is missing, restyle the layer as an honest graphic and say so, rather than ship a weak imitation.

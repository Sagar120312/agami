# Realism audit (motion)

Run this after the animation is finished, whenever the piece claims to be realistic (a 3D product, a vehicle, a landscape, a physical object), and report it. It sits alongside the visual audit in `agami-3d` (`references/realism-audit.md`) and `agami-ui`.

## 1. How to run it

1. Render stills at every beat and at three in-between points per move, on a phone and on desktop, in light and dark mode. Watch it in motion once at real speed and once at quarter speed.
2. List every thing that moves or changes: camera, subject, parts, wheels, suspension, lights, sky and time of day, atmosphere (dust, haze, particles), shadows, UI.
3. Grade each: **real**, **styled on purpose**, or **fake-real**. Fix every fake-real item, re-check, and report the table.

## 2. What to check

| Mover | Real looks like | Fake-real tells |
|---|---|---|
| Camera | Eases in and out, slight overshoot on long moves, no roll unless deliberate, speed matches the scale (big things move slowly) | Linear dolly, sudden stops, swinging through the subject, motion that ignores scale |
| Vehicles and heavy objects | Mass: acceleration squats the rear, braking dives the nose, turns roll the body, suspension settles after a stop (spring-damper) | Sliding at constant speed, instant stops, a rigid body on a bumpy road |
| Wheels | Spin rate = speed ÷ radius, steer before the body turns | Spinning while parked, sliding, wrong direction |
| Light and time of day | Sky, sun direction, key-light colour, shadows and the backdrop change together | The sky changes while the subject stays in noon light; shadows don't move with the sun |
| Atmosphere | Dust trails from tyres and drifts with the wind, haze thickens with distance | Puffs that pop in and out, sprites that keep their shape |
| Contact | Shadows and the ground stay attached; nothing floats or sinks | A shadow that lags, wheels through the ground |
| UI responses | Presses have weight and a short settle | Bounce on everything, motion with no cause |

## 3. Fixes

- Drive heavy parts with a spring-damper (`3d-motion.md` §8), not tweens.
- Keyframe sky, light, shadows and backdrop from the same timeline value so they can't drift apart.
- Tie wheel spin to the distance travelled, not to time.
- Replace popping particles with continuous emitters that fade with age.

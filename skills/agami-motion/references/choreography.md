# Choreography

## 1. Story in three beats

Every sequence, from a 2-second hero intro to a 10-second reel, has:

| Beat | Job | Example (product scroll story) |
|---|---|---|
| Setup | Show the subject and the question | The car at rest, headline "Electric to the top" |
| Turn | The change that explains something | The body lifts away and the battery pack lights up |
| Payoff | The answer, held still for a moment | "520 km on one charge" lands with a small pulse |

A longer story is a chain of turns, each one answering a question the visitor has. Write them as a list before animating.

## 2. Staging

- **One subject moves most.** Camera, background and labels move less. If two things compete, delay one.
- **One idea per beat.** One caption or label at a time; swap, don't stack.
- **Lead the eye:** motion starts where the eye already is and travels to where it should go next.
- **Leave room:** keep the subject and text inside the safe area, away from edges and fixed UI.
- **Hold the payoff:** after the last move, hold 0.6-1.5 s (video) or let the section rest (scroll) before anything else happens.

## 3. Timing

| Use | Duration |
|---|---|
| A pop, tick or count step | 150-250 ms |
| An element arriving | 400-700 ms |
| A camera move between beats | 800-1600 ms (or one scroll section) |
| A line or route drawing itself | 1-2.5 s |
| Hold on the payoff | 600-1500 ms |
| Total page-load intro | under 2.5 s, content readable from the first frame |

Exits are faster than entrances. Bigger distance, slightly longer time; never so long that the user waits.

## 4. Easing

- **Arrivals:** strong ease-out (`power3.out`, `cubic-bezier(.22,1,.36,1)`). Things decelerate into place.
- **Exits:** ease-in (`power2.in`).
- **Moves between two states:** ease-in-out (`power2.inOut`) or smoothstep.
- **Scroll-scrubbed:** `none`/linear on the timeline (scroll is the easing), with `scrub: 1` smoothing.
- **Overshoot:** `back.out(1.4-1.8)` only for drops, pins, pops and tags. Never on text, layout or controls.
- **Physical:** springs (or damp) for things the user drags.

## 5. Stagger and build-up

- Lists and grids arrive in reading order, 40-80 ms apart, at most six items, once.
- Build-up sequences (blocks, bars, layers) accelerate slightly: later items faster, so the end feels confident.
- The last item to arrive is the payoff, not a random one.

## 6. Payoff

- The final number or claim lands with a small scale pulse (1 → 1.06 → 1) or a ring that expands and fades.
- Counters slow down at the end (ease-out) and land exactly on the real value.
- Then stillness. No idle wobble on the payoff.

## 7. Words on screen

- One line at a time, low in the frame for video, beside the subject for web.
- 2-7 words per line; plain sentence case; numbers formatted for the locale.
- Text appears with a short fade and 6-12 px rise, or a clip wipe; never letter-by-letter typewriter for long lines.

## 8. Taste

- Calm beats busy. No extra arrows, chips, sparkles or callouts beyond the one idea.
- No looping attention-grabbers (pulses, shimmer, bounce) on things that are not live.
- Match the voice: a luxury product moves slowly and settles; a playful one can pop.
- Motion that only decorates, cut. Motion that explains, keep.

## 9. Phones

- Plan the phone version of every beat: where the subject sits (top half), where the words sit (bottom panel), how far things travel (60-70% of desktop distances).
- Phones scroll fast and in flicks: scroll-linked beats need at least one full screen (100svh) each and `scrub` smoothing so a flick does not skip a beat.
- Touch has no hover: anything revealed on hover needs a tap or an automatic reveal on scroll.
- Fewer simultaneous movers and particles; no blur filters on large layers.
- Check every beat at 360 and 390 wide with touch emulation, not only at desktop size.

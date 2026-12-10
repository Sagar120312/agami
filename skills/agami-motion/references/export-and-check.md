# Check and export

## 1. Stills before motion

Because state is a function of `t`/`p`, render stills at each beat and look at them before watching the whole thing.

```python
# playwright: one PNG per beat
for t in [0, 0.8, 1.6, 2.4, 3.2]:
    await page.evaluate(f"window.renderAt({t})")
    await page.screenshot(path=f"still-{t}.png")
```
For a scroll story, scroll to each section (`el.scrollIntoView()`), wait for the scrub to settle (~1.2 s with `scrub: 1`), screenshot. Check at 1440x900 and 390x844, and once with `reduced_motion='reduce'`.

**Contact sheet:** tile the stills into one image (ffmpeg `tile` filter or PIL) to compare beats side by side.

Look for: subject inside the safe area, text never over the subject, labels on one line, nothing cut at the edges, the payoff frame clear.

## 2. Watch it once

Watch the full motion at the real size. Check: no jumps between beats, easing feels settled, the payoff holds, nothing loops by mistake, frame rate holds on a mid-range phone (Chrome DevTools CPU throttling 4x).

## 3. Safe areas for video

- 9:16 reels (1080x1920): keep text and the subject out of the top ~220 px and bottom ~420 px (platform UI), and ~60 px from the sides. Draw a red safe-area frame on the contact sheet.
- 16:9 (1920x1080): 5% title-safe margin.
- 1:1 (1080x1080): crop close on the change.

## 4. Export video from a web animation

Expose `window.renderAt(t)` that renders the exact frame for time `t`, then capture frames deterministically:
```js
// node + playwright
for (let f = 0; f < fps * dur; f++) {
  await page.evaluate(t => window.renderAt(t), f / fps);
  await page.screenshot({ path: `frames/${String(f).padStart(5, '0')}.png` });
}
```
```bash
ffmpeg -framerate 30 -i frames/%05d.png -c:v libx264 -crf 17 -pix_fmt yuv420p -vf "scale=1080:1920:flags=lanczos" out.mp4
# add voice: -i vo.wav -map 0:v -map 1:a -af "apad,loudnorm=I=-14:TP=-1.5" -c:a aac -shortest
```
- WebGL in headless Chrome: `--use-angle=swiftshader --enable-unsafe-swiftshader` when there is no GPU (slow but correct).
- Never record real time with a screen recorder for final output: dropped frames.

## 5. Captions timed to voice

Get word timings (a speech-to-text aligner), group into 1-3 word captions, start each on its first word and end before the next. Cuts land on caption beats.

## 6. Report

Spec, beats with times, stills checked (which sizes), reduced-motion behaviour, performance notes, and the file or URL.

## Realism audit

After the export checks, run `realism-audit.md` on everything that moves and include its table in the report.

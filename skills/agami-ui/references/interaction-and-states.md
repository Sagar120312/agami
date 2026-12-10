# Interaction and states

An element missing a state is not finished.

## 1. The eight states

| State | Treatment |
|---|---|
| Default | Base styling |
| Hover | One signal inside `@media (hover: hover)`: a colour step, border step or 1px lift of a child. Raises contrast. Never moves the element out from under the pointer |
| Focus | `:focus-visible` ring at once: `outline: 2px solid var(--focus); outline-offset: 2px`, 3:1 against both element and page. Never `outline: none` without a replacement |
| Active | 1px drop, one step darker, or scale 0.97-0.98 |
| Disabled | Lower opacity + `cursor: not-allowed` + native `disabled` (or `aria-disabled` if it must stay focusable). Near the user's attention, say why |
| Loading | Inline progress; label stays readable; width does not jump |
| Error | Error colour on border and message, `aria-invalid`, never colour alone |
| Success | The real result from the server; no success state where no request happened |

## 2. Semantics and keyboard

- `<button>` for actions, `<a>` for navigation (supports Cmd/middle click). Never `<div onClick>`.
- Icon-only buttons: `aria-label`. Decorative icons: `aria-hidden="true"`.
- Async updates (toasts, validation): `aria-live="polite"`.
- Compound controls: `:focus-within`. Sticky headers must not cover the focused element.
- Gestures (drag, swipe, pinch) always have a click and keyboard alternative.
- `autoFocus` only on desktop with one obvious primary input.

## 3. Forms

- Visible label above every field (clickable, `for`/wrapping). Placeholder shows a format ("01 Jan 2026…"), never acts as the label.
- Correct `type` and `inputmode` (email, tel, url, number); `autocomplete` and a meaningful `name`; `spellcheck="false"` on emails, codes, usernames.
- Never block paste.
- Validate on blur once touched, then on input. Errors inline under the field, tied with `aria-describedby`; on submit, focus the first error.
- Error text: what broke, why, what to do. One sentence.
- Required fields marked with a word and `aria-required`, not colour alone.
- Submit stays enabled at rest; disabled with a spinner only during the request.
- Warn before leaving with unsaved changes.
- Checkbox/radio: label and control share one hit target.

**Make every control match:** use the form kit in §9 so text inputs, selects, date pickers, number inputs, sliders, segmented choices and buttons share one height, radius, border, font and focus ring on every browser and phone.

**The field:** border width never changes between states (move state to colour, background, outline). Reserve a transparent outline at rest so focus causes no shift. Reserve a ~24px right-edge slot for clear, error or spinner icons. Helper line reserves its height; the error replaces it. Input height matches the adjacent button. Textarea `resize: vertical`. Prefer native selects, checkboxes (`accent-color`) and radios; custom ones must keep native keyboard and screen-reader behaviour.

## 4. Overlays

- Modals: native `<dialog>` with `showModal()` (focus trap, Escape, `::backdrop`), `inert` on the page behind, close on Escape, backdrop and a visible button, first focus on the first control, `overscroll-behavior: contain`.
- A modal is rarely the first answer: try inline editing, a drawer or progressive disclosure first. Use one when a task needs interruption or protected focus.
- Popovers and menus: Popover API, anchor positioning or `position: fixed`, flip at viewport edges, never clipped by `overflow: hidden`. Arrow keys cycle, Enter selects, Escape closes, `aria-expanded` mirrors state.
- Tooltips: 800-1000ms delay on hover, none on focus; never the only place important information lives.

## 5. Undo over confirm

Reversible actions run immediately with Undo for 5-10 seconds. Irreversible ones (delete account, drop data) keep a confirm where the user types the name of what is being destroyed. Destructive actions are never instant without one of the two.

## 6. Loading and empty

- Skeletons where the content's shape is known; a spinner only inside a button. Show after 150-300ms, keep at least 300ms; say "Loading…" past 2 seconds.
- Optimistic updates for quick, likely-to-succeed actions, with rollback and a clear error.
- Empty state: one line on what is empty, one on why it matters, one action. Empty states are onboarding moments. Never a bare "No results".

## 7. State in the URL

Filters, tabs, pagination, sort and open panels live in query params so they survive refresh, back and sharing.

## 8. Touch

`touch-action: manipulation`; intentional `-webkit-tap-highlight-color`; 44x44 targets; during drag disable text selection; hover effects need a tap path.

## 9. Form kit (controls that match everywhere)

Native controls render differently on iOS Safari, Android Chrome and desktop: dates are taller, selects get a grey gradient, sliders and number spinners differ. Normalise them once:

```css
:root{--ctl-h:52px;--ctl-r:12px;--ctl-bd:color-mix(in srgb,var(--ink) 22%,transparent)}
.input,.select,input[type=text],input[type=email],input[type=tel],input[type=number],input[type=date],select{
  -webkit-appearance:none;appearance:none;display:block;width:100%;min-width:0;height:var(--ctl-h);margin:0;
  padding:0 16px;border:1px solid var(--ctl-bd);border-radius:var(--ctl-r);background:var(--panel);color:var(--ink);
  font:400 16px/1.2 var(--body);box-shadow:0 1px 0 rgb(0 0 0/.02);
  transition:border-color .15s var(--ease),box-shadow .2s var(--ease),background-color .15s var(--ease)}
input::placeholder{color:var(--ink3);opacity:1}
@media (hover:hover){input:hover,select:hover{border-color:color-mix(in srgb,var(--ink) 40%,transparent)}}
input:focus-visible,select:focus-visible{outline:none;border-color:var(--accent);box-shadow:0 0 0 4px color-mix(in srgb,var(--accent) 22%,transparent)}
/* select chevron */
select{padding-right:44px;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8'%3E%3Cpath d='M1 1l5 5 5-5' stroke='%23666' stroke-width='1.6' fill='none'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 16px center}
/* date: same height and left-aligned value on iOS */
input[type=date]{line-height:var(--ctl-h)}
input[type=date]::-webkit-date-and-time-value{text-align:left;margin:0}
input[type=date]::-webkit-calendar-picker-indicator{opacity:.6;cursor:pointer}
/* number: no spinners */
input[type=number]{-moz-appearance:textfield}
input[type=number]::-webkit-inner-spin-button,input[type=number]::-webkit-outer-spin-button{-webkit-appearance:none;margin:0}
/* range: one look everywhere */
/* :where() keeps this global rule at zero specificity so a component (a before/after slider, a scrubber) can restyle
   its own range without losing a cascade fight; 44px tall so the whole row is a touch target */
:where(input[type=range]){-webkit-appearance:none;appearance:none;width:100%;height:44px;background:transparent;touch-action:pan-y}
input[type=range]::-webkit-slider-runnable-track{height:6px;border-radius:6px;background:linear-gradient(var(--accent),var(--accent)) 0/var(--fill,50%) 100% no-repeat,var(--line)}
input[type=range]::-moz-range-track{height:6px;border-radius:6px;background:var(--line)}
input[type=range]::-moz-range-progress{height:6px;border-radius:6px;background:var(--accent)}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:26px;height:26px;margin-top:-10px;border-radius:50%;background:var(--panel);border:2px solid var(--accent);box-shadow:0 2px 6px rgb(0 0 0/.18);transition:transform .15s var(--ease)}
input[type=range]::-moz-range-thumb{width:22px;height:22px;border-radius:50%;background:var(--panel);border:2px solid var(--accent)}
input[type=range]:active::-webkit-slider-thumb{transform:scale(1.15)}
input[type=range]:focus-visible{outline:none}input[type=range]:focus-visible::-webkit-slider-thumb{box-shadow:0 0 0 6px color-mix(in srgb,var(--accent) 25%,transparent)}
```
Set `--fill` from script on input: `el.style.setProperty('--fill', (el.value-el.min)/(el.max-el.min)*100+'%')`.

Rules:
- One control height for inputs, selects, segmented options and buttons in a form (48-52 px on phones).
- One radius family: controls share `--ctl-r`; the card around them is larger (inner = outer - padding).
- Labels above fields, 6-8 px gap; helper/error text below with reserved height so nothing jumps.
- Fields sit on the panel colour (white on light themes), never a grey fill that reads as disabled.
- Segmented choices (radio groups) use the same height and radius, with a sliding selected indicator (§10).
- Checkbox and radio: native with `accent-color`, 20-24 px, label in the same hit area.

## 10. Microinteractions (feedback people can feel)

Every tap, choice and entry gets a small, fast response. Keep them under 250 ms, on transform and opacity, and keep them under `prefers-reduced-motion` only where they carry meaning (colour, focus).

| Moment | Response |
|---|---|
| Button press | `:active { transform: scale(.97) }` 100 ms, release springs back 200 ms; on touch also `@media (hover:none)` uses `:active` instead of hover |
| Button hover (pointer devices) | background one step darker + 1 px lift of the label/icon, 150 ms |
| Primary submit | label → spinner (width stays fixed) → check icon drawing in (stroke-dashoffset 300 ms) → result |
| Field focus | border to accent + 4 px soft ring fading in 200 ms; label colour to ink |
| Typing valid value | a small check fades in at the right edge after blur, not per keystroke |
| Error on submit | message slides down 4 px + fades in; field shakes once (translateX ±4 px, 300 ms; skipped under reduced motion); focus moves to the first error |
| Choice change (segmented, tabs) | a selected indicator slides under the choice (transform translateX, 250 ms) |
| Card or swatch selected | border/ring scales in from .9 to 1 with a 200 ms ease-out; others fade back |
| Number changes (EMI, price, totals) | tween the value over 300-500 ms with tabular figures |
| Slider drag | thumb grows 1.15x while pressed; filled track follows |
| Accordion | height via `grid-template-rows: 0fr → 1fr` (or `interpolate-size`), icon rotates 45° |
| Success | panel cross-fades in, check draws, focus moves to the message |
| Copy / save | inline "Copied" swap on the button for 1.5 s, no toast |

```css
.btn{transition:transform .2s var(--ease),background-color .15s var(--ease),box-shadow .2s var(--ease)}
.btn:active{transform:scale(.97);transition-duration:.08s}
@keyframes shake{20%,60%{transform:translateX(-4px)}40%,80%{transform:translateX(4px)}}
.field.err input{animation:shake .3s}
.seg{position:relative}.seg .thumb{position:absolute;inset:4px auto 4px 4px;width:calc((100% - 8px)/var(--n));border-radius:calc(var(--ctl-r) - 4px);background:var(--ink);transform:translateX(calc(var(--i)*100%));transition:transform .25s var(--ease)}
.check path{stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .3s var(--ease) .05s}.done .check path{stroke-dashoffset:0}
```

## 11. Button motion kit

A button must visibly answer a tap on a phone, where there is no hover. Use more of the kit as the energy dial rises (`direction.md` §8).

| Layer | Calm | Balanced | Vivid |
|---|---|---|---|
| Press | scale .98 | scale .96 + shadow shrinks | scale .95, shadow shrinks, release with a small spring |
| Tap ripple | none | none | circle expands from the touch point, 450 ms |
| Hover (pointer only) | colour step | colour step + 1 px lift | lift 2 px, larger accent shadow, sheen sweeps across |
| Icon | none | none | arrow nudges 3 px right on hover and press |
| Attention | none | none | primary hero CTA gets one sheen sweep every ~6 s while idle (off under reduced motion) |

```css
.btn{position:relative;overflow:hidden;isolation:isolate;transition:transform .35s cubic-bezier(.34,1.56,.64,1),box-shadow .25s var(--ease),background-color .2s var(--ease)}
.btn:active{transform:scale(.95);transition-duration:.09s;box-shadow:0 4px 10px -6px rgb(0 0 0/.35)}
.btn .rip{position:absolute;border-radius:50%;background:currentColor;opacity:.28;transform:scale(0);pointer-events:none;animation:rip .5s var(--ease) forwards;z-index:-1}
@keyframes rip{to{transform:scale(1);opacity:0}}
.btn-primary::after{content:"";position:absolute;inset:0;background:linear-gradient(110deg,transparent 35%,rgb(255 255 255/.35) 50%,transparent 65%);transform:translateX(-120%);z-index:-1}
@media (hover:hover){.btn-primary:hover::after{transition:transform .7s var(--ease);transform:translateX(120%)}}
.btn .arr{transition:transform .25s var(--ease)}
@media (hover:hover){.btn:hover .arr{transform:translateX(3px)}}.btn:active .arr{transform:translateX(3px)}
```
```js
// ripple from the touch point
document.addEventListener('pointerdown', e => {
  const b = e.target.closest('.btn'); if (!b || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const r = b.getBoundingClientRect(), s = Math.max(r.width, r.height) * 2.2, i = document.createElement('span');
  i.className = 'rip'; i.style.cssText = `width:${s}px;height:${s}px;left:${e.clientX - r.left - s/2}px;top:${e.clientY - r.top - s/2}px`;
  b.appendChild(i); setTimeout(() => i.remove(), 600);
});
```
Cards and tiles that can be chosen get the same treatment: press scale .98, lift and `--sh-3` on hover, an accent ring and check when selected.

## 12. Tactile control kit (3D sliders, selectors and fields)

For vivid pages, the form kit (§9) gets physical depth. Same sizes and radius; only the surface changes.

```css
/* fields: recessed wells */
input[type=text],input[type=email],input[type=tel],input[type=number],input[type=date],select{background-color:rgb(249 247 243/.92);border:1px solid rgb(40 22 8/.12);box-shadow:var(--well)}
input:focus-visible,select:focus-visible{box-shadow:var(--well),0 0 0 4px color-mix(in srgb,var(--accent) 24%,transparent)}
/* slider: grooved track, glowing fill, glossy bead with an accent core */
input[type=range]::-webkit-slider-runnable-track{height:10px;border-radius:10px;background:linear-gradient(180deg,var(--accent-light),var(--accent)) 0/var(--fill,0%) 100% no-repeat,linear-gradient(180deg,rgb(40 22 8/.18),rgb(40 22 8/.06));box-shadow:inset 0 2px 3px rgb(40 22 8/.28),0 1px 0 rgb(255 255 255/.9)}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:32px;height:32px;margin-top:-11px;border:0;border-radius:50%;background:radial-gradient(circle,var(--accent) 0 5px,transparent 6px),radial-gradient(circle at 35% 28%,#fff 0 20%,#f1ede6 55%,#cfc6b9 100%);box-shadow:inset 0 1px 0 #fff,inset 0 -3px 4px rgb(40 22 8/.14),0 3px 6px rgb(40 22 8/.3),0 12px 20px -8px rgb(40 22 8/.4);transition:transform .15s}
input[type=range]:active::-webkit-slider-thumb{transform:scale(1.12)}
/* segmented selector: recessed tray with a raised, glossy key that slides */
.seg{background:linear-gradient(180deg,rgb(40 22 8/.09),rgb(40 22 8/.03));border:1px solid rgb(40 22 8/.08);box-shadow:var(--well)}
.seg .thumb{background:linear-gradient(180deg,#fff,#f2eee7);box-shadow:var(--raised);transition:transform .45s cubic-bezier(.34,1.56,.64,1)}
.seg label:has(input:checked){color:var(--accent);font-weight:600}
/* checks, radios and toggles: raised, filled with the accent when on */
.check{background:linear-gradient(180deg,#fff,#ece7df);box-shadow:var(--raised)}
.check.on{background:linear-gradient(180deg,var(--accent-light),var(--accent));box-shadow:inset 0 1px 0 rgb(255 255 255/.5),0 6px 14px -6px var(--accent)}
```
Add matching `-moz-` rules for Firefox (track, progress, thumb). Keep 44 px+ hit areas, visible focus and 4.5:1 text contrast; depth never replaces a clear label or state.

## 13. Controls that always work (touch, mouse, keyboard)

A control that works "sometimes" is worse than none. These rules come from a real bug: a before/after slider whose handle wouldn't move on a phone and whose two side labels looked like buttons but did nothing. Root causes were an invisible range input used as the drag surface, a global `input[type=range]{height:36px}` that won the cascade and shrank that surface to a thin strip, an intro wiggle that kept resetting the value while the visitor dragged, and pill labels styled like buttons.

1. **Looks clickable means is clickable, and the other way round.** A pill or chip with a background and border reads as a button. Make it a real `<button>` that does the obvious thing (the "Live 3D" / "Render" labels jump the slider to that side and show `aria-pressed`), or restyle it as plain text. Never put `cursor:pointer` on something that does nothing.
2. **Custom drag controls** (before/after, scrubbers, knobs, carousels):
   - handle `pointerdown/move/up/cancel` on the container with `setPointerCapture`; jump to the tapped point on `pointerdown`; `touch-action: pan-y` so vertical page scroll still works; `user-select:none`; images inside get `pointer-events:none` and `-webkit-user-drag:none`
   - keep a native range (or `role="slider"` with `aria-valuenow`) for keyboard and screen readers, with `pointer-events:none` so it never intercepts touches
   - never use an invisible native range as the touch surface: iOS Safari only drags a range from its thumb, and global range styles can shrink it
   - keep the knob fully inside the frame at 0% and 100%
3. **Global control styles never reach into components.** Write form-kit rules with `:where()` (zero specificity) or scope them (`.field input[type=range]`), and give component controls a selector that wins. After styling, check the real hit box, not the picture.
4. **Animations yield.** Any intro, autoplay, wiggle or carousel timer stops for good on the visitor's first `pointerdown`, `keydown`, `focus` or `input` on that control.
5. **Reveals don't move controls far.** A section that contains controls reveals in 0.5 s or less and moves 12 px or less, so a tap during the reveal still lands.
6. **Targets and covers.** Every target is at least 44×44 on touch screens (inline text links excepted), and nothing sits on top of it: sticky bars, cookie banners, overlays, decorative layers and canvases get `pointer-events:none` or move out of the way.
7. **Prove it.** Run `scripts/interaction_check.py` against the page (phone and desktop). It hit-tests every control, flags small targets and things that look clickable but aren't, drags every slider by touch and mouse on arrival and after settling, taps the track, and presses arrow keys. It must pass before handing over.

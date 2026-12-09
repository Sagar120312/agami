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

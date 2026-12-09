# UX flows, copy and hardening

## 1. Plan before pixels

For a new feature or flow, write first:
- **User and context:** who, on what device, in what situation, how often.
- **Job:** the one thing they came to do, and what "done" looks like.
- **Steps:** the shortest path from intent to result. Remove every step that is not needed.
- **States:** first use, empty, loading, partial, error, success, many items, permission denied.
- **Edge cases:** see §5.

## 2. Cognitive load

Eliminate effort caused by design; structure effort the task needs.

Checklist (4+ failures = critical):
- [ ] One clear primary task per screen
- [ ] Information chunked in groups of four or fewer
- [ ] Related items visibly grouped (proximity, shared surface)
- [ ] Obvious visual hierarchy: the most important thing reads first
- [ ] One decision at a time
- [ ] Four or fewer visible options at a decision point (1 primary, 1-2 secondary, rest in a menu)
- [ ] No need to remember information from an earlier screen
- [ ] Complexity revealed only when needed (progressive disclosure)

Navigation: five or fewer top-level items; always show where the user is.

## 3. Usability heuristics (use for critiques)

Score each 0-4 and cite evidence: visibility of system status; match with the real world (the user's words); user control and freedom (undo, cancel, back); consistency and standards; error prevention; recognition over recall; flexibility and efficiency (shortcuts for experts); aesthetic and minimal design; help users recover from errors; help and documentation.

Severity for findings: **P0** blocks the task or excludes users (broken flow, inaccessible control); **P1** causes errors or real friction; **P2** slows or confuses; **P3** polish.

## 4. Onboarding

- The job is getting to the first moment of value fast, not teaching everything.
- Collect the minimum at sign-up; ask for more later, explaining why.
- Teach 1-3 core concepts, by doing, with progress shown ("Step 1 of 3"). Skippable for experienced users; never blocks the product.
- Teach features in context when needed: empty states, hints at the point of use.
- Smart defaults and templates beat blank canvases.

## 5. Hardening (designs must survive real data)

- **Text:** very long and very short names and titles, emoji, accents. Use `truncate`/`line-clamp`/`overflow-wrap`, `min-width: 0` on flex children, no fixed widths on text buttons.
- **Numbers:** millions and billions, negatives, zero. `Intl.NumberFormat`, tabular figures, one format per screen.
- **Lists:** 0, 1, 1000+ items. Virtualise long lists (over ~50 rendered rows), paginate or load more.
- **Network:** offline, slow, timeout. Show what is happening, keep user input, offer retry.
- **API errors:** 400 (show the field), 401 (sign in again, keep their place), 403 (explain and who to ask), 404 (a helpful dead-end page), 429 (when to retry), 500 (apologise briefly, retry, don't lose data).
- **Concurrency:** double submits (disable during request, idempotent actions), stale data, edits from elsewhere.
- **i18n:** allow 30-40% longer text (German); RTL with logical properties (`margin-inline-start`, `padding-inline`) and `dir`; dates and currency with `Intl.DateTimeFormat`/`NumberFormat`; `translate="no"` on brand names and code. CJK and Arabic need fonts drawn for the script and no letter-spacing.
- **Zoom** to 200% and large OS text sizes still work.

## 6. UX copy

- The product's own words; active voice; second person.
- Headlines say what the product does for whom. Swap test: if it fits a competitor, rewrite with a noun only this product has.
- Section heads say what the visitor will see ("Three plans, no setup fee"), not "Features" or "Why us".
- Buttons are the verb of the action ("Save API key", "Book a fitting"); "Continue" only mid-flow.
- Errors: what happened, why if known, what to do. No "Oops", no blame.
- Empty states: what, why it matters, one action.
- Changes state their comparison ("+12% vs last month").
- Short labels ("Search", not "Search anything...").
- No exclamation marks in UI, no greeting headlines with emoji, no hype (seamless, unlock, supercharge, revolutionize, game-changing, AI-powered on everything), no "It's not just X, it's Y", no adjective triads.
- No trailing periods on headlines, labels, buttons; full stops on real sentences.
- Unverifiable claims ("10x faster", "Loved by 10,000+ teams") only if the user confirms them; otherwise remove and list them in the report.
- Sample data looks real and plausible (never "[X]", "Lorem ipsum" or "123,456"), and never reads as a claim.

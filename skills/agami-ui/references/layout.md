# Layout

## 1. Page invariants

- One container width, capped and centred (content ~1200-1280, apps up to 1440-1600). At 1920 the gutters grow, not the grid.
- One primary button style, one column gap below the hero, one radius per nesting level.
- `overflow-x: clip` on html and body (never `hidden`, never `100vw` widths). Grid tracks with images: `minmax(0, 1fr)`. Long headings: `overflow-wrap: break-word; min-width: 0`.
- Prefer flex/grid to measuring with JS. Full-bleed layouts respect `env(safe-area-inset-*)`.

## 2. Landing pages (Persuade)

**Build from the job.** Name the visitor's action (buy, book, sign up, subscribe, hire) and build sections the category really uses (a menu for a restaurant, a lineup for a festival, pricing for SaaS), not a default run of features, three steps and an email band.

**Hero:**
- Headline 7 words or fewer, saying what this product does for whom. One sentence of 12 words or fewer. One primary action, at most one secondary. All visible at 1280x800.
- Strongest options: a full-bleed scene with the headline on its calm empty part; an asymmetric split (text one side, the visual at least half); text over a large product view rising from the bottom edge. Centred-and-stacked only for a short hero with no visual.
- In a split, centre the text vertically against the visual; shorten a tall visual rather than pushing text down.
- Long headlines align left; centre only one or two short lines.
- The first screen is composed as a whole, no dead empty band.

**Body:**
- Six to nine sections including hero and footer; about 80 words per screen, 450 visible words per page.
- One idea per section, set big. Fullness comes from scale and pictures, not more words.
- Vary compositions: never the same icon + heading + text card grid three times. Never more centred heading groups than left-aligned ones.
- Pictures at most a third of the page below the hero; never two photo-led sections in a row.
- Nav: logo, existing links, one button; Log in as a quiet text link. Collapses to one menu button on small screens.

## 3. App screens (Operate)

- The shell fills the viewport: sidebar 240-280, header 56-64, fluid content with 24-32 page padding, capped ~1440-1600. Never squeeze an app into a narrow centred column.
- Navigation is the densest part: rows 32-36 tall, 2-4 apart, icons in one column; a section label sits closer to its items (8 below) than to the section above (24 above).
- Standard patterns are a feature: top bar + side nav, breadcrumbs, tabs, command palette (⌘K). Don't reinvent affordances for flavour.
- Density is allowed where users need it. Tables at 120ch+ are fine.
- Overlays escape their container: `<dialog>`, the Popover API, `position: fixed` or a portal, never clipped by `overflow: hidden`.

## 4. Dashboards

- One main chart is clearly the biggest thing (at least two thirds of the width, 280-360 tall). Other data is smaller and different in kind: a ranked list with thin bars, a short table.
- Stat cards are numbers: label, big tabular figure, change with what it compares to ("+12% vs last month"). No sparklines, icons or mini bars to fill them. 3-4 per row, equal height.
- Vary sizes: compact stats above one wide chart, or a wide chart beside a narrow list. Equal cards everywhere read as a template.
- Chart type follows the data: trend = line, comparison = bars, share = one stacked bar or list with bars, single goal = progress bar.
- One accent per chart for the thing that matters; everything else in neutral steps. Muted grid, muted mono labels, no rainbow within one series, no glowing bars.
- Placeholder noise becomes plausible data that tells something.
- Title names the context ("October 2026"), never "Welcome back, Name! 👋".

## 5. Read surfaces

Measure 65-75ch, clear heading hierarchy (h1-h6 in order), `scroll-margin-top` on anchors, a skip link, one reading path with related links gathered at the end, current location always shown (breadcrumbs, active nav, progress).

## 6. Responsive

- Design mobile as its own layout, not a zoomed desktop. Everything stacks in reading order; the visual comes after the actions.
- Dense previews get simpler on mobile (fewer rows and columns), and text never drops under 11px (16px for inputs, or iOS zooms).
- Sidebars collapse into a drawer; tables become cards or scroll horizontally inside a contained wrapper.
- Touch targets 44x44 (expand with a pseudo-element without changing the look).
- Test at 390, 768, 1280, 1440 and 1920, and at 200% zoom.

## 7. Not cluttered

Busy pages feel cheap and hide the action. Rich does not mean crowded.

- One idea per section; one primary action per screen; at most two buttons side by side.
- Section padding at least 64 px on phones and 96 px on desktop for vivid pages; 24-32 px between a heading group and its content.
- Cards: at most 3 per row on desktop, 1 on phones; 24 px+ inside padding; no more than 4-5 facts per card.
- Lists of features: 3-5 items, not 10. Move detail to a second level (accordion, "See all specs").
- No stacked badges, ribbons, chips, ratings and counters on one card.
- Text blocks under ~70 characters wide; headings short.
- Leave at least one calm area on every screen (sky, image, empty space) where the eye can rest.
- Squint test: if nothing stands out, remove things until one does.

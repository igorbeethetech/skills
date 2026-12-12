# Phase 4 · Browser stress test

Code that looks right proves nothing. Line wraps, width overflow and overlaps only show up with the
screen rendered and fed bad data. This phase is the skill's definition of done.

## Sequence

1. **Build the worst case.** Use the `break-ui` skill if it is installed. The data that breaks most:
   - a very long name or title, and one with no spaces at all (`AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA`);
   - large values ("$1,284,560.75", "1,204 items") and zeros;
   - every list and column full, and every one empty;
   - a translated label longer than the original;
   - an item carrying every optional piece of metadata at once.
   Keep the mode reachable through a parameter (`?stress=1`) or a toggle, so it can be repeated.
2. **Capture at the widths** 1440, 1024, 768 and 390 px, plus one pass at 320. At each one, the
   normal state and the worst case.
3. **Measure overflow** at each width (snippet below). A good-looking screenshot with `scrollWidth`
   larger than `clientWidth` is still a defect.
4. **Repeat in light and dark.**
5. **Look at each screenshot** for:
   - text clipped without an ellipsis, or clipped too early;
   - a metadata line that wrapped into two;
   - a truncated column or tab title;
   - one element on top of another (button over image, text over artwork);
   - content touching the edge, or leaving it;
   - a diacritic touching the line below;
   - a large empty area next to a cramped one.
6. **Fix the cause and capture again.** Up to three rounds. If a severe defect is still there after
   the third, stop and report instead of stacking patches.
7. **Specific passes**, when they apply: `fix-layout-shift` (content that jumps while loading),
   `mobile-native` (screens used on phones), `review-animations` (any motion), `emil-design-eng`
   (interaction polish).
8. **Detector:** `npx impeccable detect` in the project directory, if `impeccable` is set up. Exit
   code 2 means there are findings.

## Opening and capturing

Use whatever browser automation the session has. In order of preference:

**A browser the agent can drive** (a built-in browser pane, Playwright, a Chrome DevTools connection).
Start the project's dev server, then for each width set the viewport, take a screenshot and measure
overflow:

```js
({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth })
```

**Headless Chrome or Edge**, for full-resolution captures (good for desktop and for full pages):

```bash
# macOS / Linux
google-chrome --headless=new --hide-scrollbars --virtual-time-budget=8000 \
  --window-size=1440,900 --screenshot=out.png "http://localhost:3000/"

# Windows (Git Bash)
"/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --disable-gpu \
  --hide-scrollbars --virtual-time-budget=8000 --window-size=1440,900 \
  --screenshot="C:/path/out.png" "http://localhost:3000/"
```

Headless Chromium on desktop refuses windows narrower than roughly 500 px: a 390 px capture comes out
cropped and is useless. For phone widths, use a driven browser with device emulation.

For a full page, read `document.documentElement.scrollHeight` first and pass that height to
`--window-size`.

**Real customer data.** If the product shows third-party data (tickets, CRM records, case files),
test in a demo or seed mode. Screenshots holding real customer data do not go into reports or shared
pages.

When finished, reset any emulated viewport and stop the servers you started.

## CSS patterns that prevent the most common defects

These five were behind almost every defect found while validating the skill:

```css
/* 1. A grid or flex child holding text: without this it refuses to shrink and bursts its parent */
.grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
.row > * { min-width: 0; }

/* 2. A long word with no spaces */
.title { overflow-wrap: anywhere; }

/* 3. One line with an ellipsis: the item allowed to shrink is declared; the rest stay fixed */
.meta { display: flex; gap: 6px; white-space: nowrap; min-width: 0; }
.meta > * { flex: none; }
.meta .flexible { flex: 0 1 auto; min-width: 0; overflow: hidden; text-overflow: ellipsis; }

/* 4. Two lines with a clamp */
.description { display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }

/* 5. A header that does not fit on a phone: hide the secondary parts instead of squeezing everything */
@media (max-width: 760px) { .brand-suffix, .clock, .summary { display: none; } }
```

Other findings that became rules:

- An empty column needs a minimum width wide enough for its own title.
- An all-caps condensed headline with line-height below 0.95 lets a cedilla touch the next line.
- Text over artwork with lines (a pitch, a map, a chart) loses contrast: give the text its own
  flat-background area.
- On desktop, a headline whose `max-width` is too short runs to many lines and pushes the action
  below the fold. Tune `max-width` in `ch` and check at 1440 px.

## Severity

| Level | What it is | Example |
|---|---|---|
| Severe | Blocks reading or acting | Overlapping text, horizontal overflow, primary button off screen |
| Medium | Gets in the way, still usable | Metadata on two lines, truncated title, small touch target |
| Minor | Polish | Optical alignment, uneven spacing |

Done means zero severe. Medium and minor defects left open go into the report.

## Report template

```
## What the test found
| Severity | File:line | Before | After | Why |
|---|---|---|---|---|
| Severe | components/Board.tsx:88 | At 375 px the content is 441 px wide | Brand suffix hidden below 760 px | Horizontal overflow |

## Widths and themes tested
1440, 1024, 768, 390, 320 · light and dark · normal and worst case

## Not verified
(for example: a real device, a screen reader, the second language)
```

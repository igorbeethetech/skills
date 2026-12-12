# Build and review checklist

Concrete rules gathered from the skills this workflow draws on (`impeccable`, `design-taste-frontend`,
`emil-design-eng`, `make-interfaces-feel-better`, `web-design-guidelines`). Use it while building and
again while reviewing. When a rule here conflicts with the project's `DESIGN.md`, the project wins.

## Typography

- Headings use `text-wrap: balance`; paragraphs use `text-wrap: pretty`.
- `-webkit-font-smoothing: antialiased` on the body.
- Numbers that change or line up in a column use `font-variant-numeric: tabular-nums`.
- One display family and one text family, with clear roles. Do not use Inter for everything, or the
  same typeface on every project.
- Heading line-height is never so tight that a diacritic or a descender touches the line below. In
  all-caps condensed type, 0.95 is the floor; test with characters such as "Ç", "Á" and "Õ".
- Body line length is capped (60 to 75 characters).
- No all-caps body text and no exaggerated letter-spacing.
- Curly quotes, a single-character ellipsis (…) and a non-breaking space between number and unit.
- Secondary text has a 12 px floor. Form fields on mobile are at least 16 px, so the browser does
  not zoom the page.
- Dates, numbers and currency follow the page's locale, including capitalisation.

## Colour

- Tokens named by role, as CSS variables, with light and dark values.
- Text contrast of at least 4.5:1 (3:1 for large text). Check secondary text and text on brand colour.
- Colour is never the only signal: an overdue item in red also gets weight or a label.
- `color-scheme` declared, so scrollbars and native controls follow the theme.
- One accent colour. A second one only with a defined job (error, success, warning).

## Layout

- Concentric radii: outer radius equals inner radius plus the gap between them.
- Space proportional to content. An empty column, list or section shrinks and shows the next action.
- Vary the spacing between sections; the same gap everywhere makes the page monotonous.
- The first screen holds the promise, the proof and the primary action.
- At 390 px: one column, full-width buttons, no horizontal scrolling.
- On desktop the screen uses the available width. A phone-width column centred on a monitor is a
  defect, not simplicity.
- Device safe areas with `env(safe-area-inset-*)`; full-height layouts with `dvh`.
- In grid and flex, children that hold text get `min-width: 0`, and columns use `minmax(0, 1fr)`.

## Components

- 44 px touch targets on mobile; at least 40 px on dense desktop UI.
- Pressed state with `transform: scale(0.97)`.
- Layered shadows (one short and crisp, one long and soft) instead of a single heavy one.
- Icons from a single set, with one stroke width (1.5 or 2).
- Optical alignment: play icons and arrows usually need a 1 or 2 px nudge.
- Images declare `width` and `height`, to reserve space before they load.
- Empty, loading and error states designed for every list and panel.
- Text that can grow has a declared rule: wrap to two lines with a clamp, or one line with an
  ellipsis. Never "whatever happens".
- No native `alert()` or `confirm()`; use the component system's dialog.

## Motion

- Animate only `transform` and `opacity`. Never `transition: all`.
- Ease-out `cubic-bezier(0.23, 1, 0.32, 1)`; ease-in-out `cubic-bezier(0.77, 0, 0.175, 1)`. Never
  `ease-in` for an entrance.
- Durations: press 100 to 160 ms; tooltip 125 to 200 ms; menu 150 to 250 ms; modal and drawer 200 to
  500 ms.
- Staggered entrance with 30 to 80 ms between items.
- Nothing is born from `scale(0)`.
- Hover inside `@media (hover: hover) and (pointer: fine)`.
- `prefers-reduced-motion` respected.
- Before animating, ask whether the motion explains something (where it came from, where it went,
  what changed). If it explains nothing, do not animate.

## Accessibility

- Visible focus with `:focus-visible` on every interactive element.
- Icon-only buttons have an `aria-label`.
- Headings in order, no skipped levels. One `h1` per page.
- Images have `alt` text describing what they show; decorative images get `alt=""` or `aria-hidden`.
- Messages that appear on their own (notices, toasts) live in an `aria-live` region.
- Tab order matches visual order.
- Form fields have an associated label, and errors are written next to the field.

## Copy

- The `h1` names the product category and who it is for, or states the main promise in the customer's
  words.
- At most two actions in the hero. Buttons are verb plus object.
- True facts only. In a redesign, reuse the sentences already in the project's copy; if you write an
  example, label it as an example.
- All copy comes from the translation files, never hard-coded in a component, when the project uses
  i18n.
- Spelling, diacritics and agreement checked on every label, including `alt`, `aria-label`, `title`
  and error messages.

## Final pass before phase 4

- [ ] No ban-list item on the screen.
- [ ] Project tokens used; no stray colour or size inside a component.
- [ ] Light and dark checked.
- [ ] Empty, loading and error states exist.
- [ ] Copy is in the translation files and reads correctly in each language.

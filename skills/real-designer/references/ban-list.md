# Ban list

Every item below is a signal readers have learned to associate with a carelessly generated page. One
of them alone does not condemn a screen; three together do. The "instead" column exists because
banning without an alternative only swaps one habit for another.

The list starts from the one published by @hewarsaber and from the rules in the `impeccable`,
`design-taste-frontend` and `make-interfaces-feel-better` skills, merged and adjusted.

## Structure

| Banned | Why | Instead |
|---|---|---|
| Small all-caps label above every headline (eyebrow, kicker, badge chip) | It becomes repeated noise and pushes the headline down | Put the information in the supporting sentence. Exception: once per page, if it is real information |
| A row of three feature cards with icon, title and two lines | The most recognisable generated structure, and it treats different features as equal | Show the feature working: a sequence, a timeline, a real screenshot, or text rows separated by rules |
| A grid of identical cards | Nothing stands out; the eye has no entry point | Hierarchy: one larger primary item, the rest as a list |
| Card inside a card; every section in a box | Border on border, and the page loses rhythm | Text directly on the page. Background or border only on the one or two sections that need emphasis |
| 01, 02, 03 labels on sections that are not a sequence | Decorative numbering | Number real steps only |
| Generic section label ("Features", "Benefits", "How it works") | It says nothing | A heading that states something specific about the product |
| Decorative section dividers (waves, dotted flourishes, ornaments) | Decoration with no job | White space or a hairline |
| Fake dashboard in the hero; tilted illustrative mock | Visitors can tell it is not the product | A real product screenshot in a straight frame. With nothing real to show, no image beats a fake one |
| A row of three or four big numbers at the top ("10k users", "99.9%") | A cliché, and usually invented | One real figure, with its source, inside the copy |
| Wall of text | Nobody reads it | One idea per section; short sentences; lists only for real items |

## Colour and effects

| Banned | Why | Instead |
|---|---|---|
| Purple or blue-purple gradient | The visual signature of a default model output | The brand colour, flat |
| Gradient text or glowing text | Hurts legibility and contrast | Solid colour, weight and size |
| Soft radial halo or blob in the background | Decoration that muddies the page | Flat background; texture only when it is part of the brand |
| Pulsing icon, blinking "live" badge, scrolling marquee | Motion competing with content | Motion only in response to an action |
| Cream or beige palette as the default "premium" look | It became the new generic | A palette taken from the phase 1 reference. Cream stays allowed where it already is the brand |
| Coloured stripe down the side of a card | Cheap emphasis; fights radius and shadow | A colour dot, a label, or text weight |
| Drop shadow on a headline | Dated, and it hides a contrast problem | Guarantee contrast against the background |

## Icons and images

| Banned | Why | Instead |
|---|---|---|
| Emoji used as icons | They render differently on every system | SVG icons from the project's set |
| An icon in a coloured tile above every heading | Repeats the heading and standardises what is different | No icon, or a small inline icon when it helps scanning |
| More than one icon set in the same project | Different strokes and proportions | One set, one stroke width |
| A decorative icon on every button and every item | Noise | Icons only where they shorten reading |

## Copy

| Banned | Why | Instead |
|---|---|---|
| Placeholder names (Sarah Chen, Marcus Chen), invented testimonials and figures | A lie readers recognise | Real data, or the section does not exist |
| Buzzwords ("revolutionise", "supercharge", "all-in-one solution", "simple and intuitive") | They carry no information | Say what the product does, for whom, with an example |
| The "it's not X, it's Y" construction and heavy em-dash use | A tic of generated copy | A direct sentence |
| More than two actions in the hero | Dilutes the decision | One primary action and at most one secondary |
| Buttons that say "Learn more", "Get started", "Submit" | They do not say what happens | Verb plus object: "Download on the App Store", "Create my first invoice" |
| Colour names such as "ink", "paper", "ember" shown to users | Generator jargon | Role names in code (`--text`, `--surface`); none of it appears in the interface |

## Motion

| Banned | Why | Instead |
|---|---|---|
| `transition: all` | Animates properties it should not, and costs performance | List the properties; prefer `transform` and `opacity` |
| Animating from `scale(0)` | It appears out of nowhere | Start at `scale(0.95)` with `opacity: 0` |
| `ease-in` on an entrance | Starts slow and feels stuck | `cubic-bezier(0.23, 1, 0.32, 1)` |
| Fade-in-on-scroll on every section | Delays reading | An entrance on the first screen only, once |
| Hover styles without a pointer condition | On touch the state sticks | `@media (hover: hover) and (pointer: fine)` |

## Using the list in a review

1. Walk the screen top to bottom and mark each occurrence.
2. For each one, ask what information that element carried. If none, remove it. If some, move it to
   the place the table points to.
3. After removing, check that the page still has hierarchy. Stripping everything and adding nothing
   leaves a screen that is empty and directionless, which is a defect of its own.

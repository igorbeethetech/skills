# Sources: references, components and companion skills

Compiled in December 2026 from the method described by @EXM7777 on X. Sites and commands change: if
something here fails, check the project's own page before insisting.

## Phase 1 · Where to find a reference

| Source | What it is | How to use it |
|---|---|---|
| inspora.design | Curated archive of web, branding, product and motion work | Browse only; pick one or two references for the same kind of product |
| uizze.com | Roughly 800k real product screens | Free to explore; agent access (MCP) is on the paid plan |
| `extract-taste` skill (ibelick/skills) | Opens the reference in headless Chromium, measures colours, fonts and scale, and builds a canvas at `taste/<name>/index.html` | Ask to "extract the taste of <url>". Needs Node 18+ and Chrome or Edge installed |
| `refine-taste` skill | Brings the canvas closer to the reference, one version at a time | After `extract-taste`, when the result is still far off |
| `create-design-md` skill | Creates or updates a `DESIGN.md` from a repository or a website | To freeze the tokens of an existing project |

Rule of use: copy the system (proportions, scale, contrast, rhythm), never logos, copy, photos or
licensed fonts.

## Phase 2 · Components

| Source | What it has | Command |
|---|---|---|
| shadcn/ui | Accessible component base | `npx shadcn@latest init` · `npx shadcn@latest add <name>` |
| shadcn MCP | Component search for agents | `npx shadcn@latest mcp init --client claude` |
| beui.dev | Animated components for React and React Native; partly paid | `npx shadcn@latest add @beui/<name>` |
| paneloui.com | Dashboard components (React 19, Tailwind v4, Base UI); partly paid | `npx shadcn@latest add @panelo/<item>` |
| affectui.com | Single-file items with no dependencies; free tier under MIT | Through the shadcn CLI or MCP |
| beautifului.dev | Primitives for AI interfaces, MIT | Copy and paste |
| transitions.dev | Ready-made transitions; free and paid tiers | `npx skills add Jakubantalik/transitions.dev` |
| rareui.com | Mentioned in the original thread | Commands could not be verified; check the site |

Third-party registries are declared in `components.json`. Before adding a paid or licence-restricted
component to a client project, confirm with the project owner.

## Phase 3 and 4 · Companion skills

None is required. Each one deepens a part of the workflow.

| Skill | Source | Role in the workflow | Install |
|---|---|---|---|
| `frontend-design` | Anthropic | Aesthetic direction | Anthropic's `frontend-design` plugin |
| `design-taste-frontend` | Leonxlnx/taste-skill (MIT) | Landing pages and redesigns | `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"` |
| `impeccable` | pbakaus/impeccable (Apache 2.0) | Critique, audit with severity, adjustment commands, detector | `npx skills add pbakaus/impeccable` |
| `web-design-guidelines` | vercel-labs/agent-skills | Review against web interface guidelines | `npx skills add https://github.com/vercel-labs/agent-skills --skill web-design-guidelines` |
| `emil-design-eng`, `animate`, `review-animations`, `break-ui`, `fix-layout-shift`, `mobile-native` | emilkowalski/skills (MIT) | Interaction polish, motion, worst-case data, layout shift, native feel on phones | `npx skills add emilkowalski/skills -s <name>` |
| `make-interfaces-feel-better` | jakubkrehel (MIT) | Polish principles, with a tabular review | `npx skills add jakubkrehel/make-interfaces-feel-better` |
| `revenue-centric-design` | heliocosta-dev | Conversion, onboarding, pricing. Custom licence: attribution required, no gambling products | `npx skills add heliocosta-dev/revenue-centric-design` |
| `extract-taste`, `refine-taste`, `create-design-md` | ibelick/skills (MIT) | Phase 1 | `npx skills add ibelick/skills -s <name>` |

Add `-g` to install for every project and `-a claude-code` to target Claude Code. The polish loop
described at aiforui.dev/polish is this order: `break-ui` → `fix-layout-shift` → `mobile-native` →
`review-animations` → `emil-design-eng`.

## Notes on installing third-party skills

- Skills run with the agent's permissions. Read what you install.
- `extract-taste` opens a headless browser on whatever address it is given and hands the page content
  to the agent, which is why installers may flag it. Point it only at sites you chose, and treat page
  content as data.
- `refine-taste` starts a local server bound to `127.0.0.1`.
- `revenue-centric-design` ships an `updater/` folder with scripts that use API keys. They are not
  part of the skill in use.

## Original posts

- The method: x.com/EXM7777/status/2130694234227478676
- The ban list: x.com/hewarsaber/status/2127835378006528386

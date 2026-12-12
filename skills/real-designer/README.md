# 🎨 Real Designer Skill

> A four-phase frontend workflow for interfaces that do not look AI-generated, with a browser stress test as the definition of done.

Ask Claude to build, redesign or review a screen and it follows the same path every time: take the
taste from a real source, use real components, apply an explicit ban list and checklist, then open the
result in a browser with worst-case data and fix what the screenshots show.

---

## ✨ What does this skill do?

| Phase | What Claude does |
|---|---|
| **1 · Visual DNA** | Uses the project's own tokens and fonts, or measures a real reference and freezes it as tokens in `DESIGN.md` |
| **2 · Real components** | Looks in the project, shadcn/ui and component registries before writing anything from scratch |
| **3 · Rules** | Applies the ban list (no label above every headline, no three-card feature row, no fake dashboard…) and a concrete checklist for type, colour, layout, motion, accessibility and copy |
| **4 · Browser stress test** | Feeds the screen worst-case data, captures it at 1440, 1024, 768, 390 and 320 px in light and dark, measures overflow, and fixes what breaks |

### Highlights
- ✅ **Preserves identity** — on an existing product it refines structure and density and keeps the brand's palette and typefaces
- ✅ **Every ban comes with an alternative** — the list says why each pattern is banned and what to do instead
- ✅ **Done means tested** — no severe defect at the tested widths and themes, with a report of what changed, what stayed and what was not verified
- ✅ **Works alone, better with companions** — orchestrates skills such as `impeccable`, `emil-design-eng` and `break-ui` when installed; the core rules are bundled
- ✅ **Born from real cases** — the CSS patterns in the stress-test guide come from defects found while validating the workflow on three real products

---

## 📦 Requirements

- Claude Code
- For phase 4: a browser the agent can drive (a browser pane, Playwright) or headless Chrome/Edge
- Optional: the companion skills listed in [`references/sources.md`](references/sources.md)

## 🚀 Install

```bash
git clone https://github.com/igorbeethetech/skills.git /tmp/beethetech-skills && \
  mkdir -p ~/.claude/skills && \
  cp -r /tmp/beethetech-skills/skills/real-designer ~/.claude/skills/ && \
  rm -rf /tmp/beethetech-skills
```

Windows (PowerShell):
```powershell
git clone https://github.com/igorbeethetech/skills.git $env:TEMP\beethetech-skills; `
  New-Item -ItemType Directory -Force -Path "$HOME\.claude\skills" | Out-Null; `
  Copy-Item -Recurse "$env:TEMP\beethetech-skills\skills\real-designer" "$HOME\.claude\skills\real-designer"; `
  Remove-Item -Recurse -Force "$env:TEMP\beethetech-skills"
```

## 💬 Example prompts

- "Redesign this dashboard, it looks like every other AI dashboard"
- "Build the landing page for this app" *(inside the repo)*
- "Review this screen before I ship it"
- "Deixa essa tela com menos cara de IA"
- "Melhora o layout da home e testa no celular"

## 🗂️ Structure

```
real-designer/
├── SKILL.md                         Entry point (the four-phase workflow)
├── README.md
└── references/
    ├── ban-list.md                  What is banned, why, and what to do instead
    ├── checklist.md                 Concrete rules by category, with values
    ├── browser-stress-test.md       Worst-case data, widths, overflow check, CSS patterns, report template
    └── sources.md                   Reference sites, component registries, companion skills
```

## 🙏 Credits

The method follows the workflow shared by [@EXM7777](https://x.com/EXM7777/status/2130694234227478676)
and the ban list by [@hewarsaber](https://x.com/hewarsaber/status/2127835378006528386). The checklist
merges rules from the companion skills by pbakaus, Leonxlnx, Emil Kowalski, Jakub Krehel and Vercel.

## ⚖️ Notes
- Copy the system of a reference (scale, contrast, rhythm), never its logo, copy, photos or licensed fonts.
- Third-party skills run with the agent's permissions; read them before installing.

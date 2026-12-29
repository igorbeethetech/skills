# gamedesign-mastering

Craft and polish techniques for 2D and 3D games made with AI: how to avoid gross failures in models, rigs, animation, rendering and sprites, and where, when and how to use VFX, game feel, camera, cutscenes, lighting, textures and audio.

> The guides are written in Brazilian Portuguese. Claude reads them and answers in the language you use.

It complements [`game-dev-studio`](../game-dev-studio/): that skill runs the project; this one answers "why does it look bad, and how does it get good".

## What it covers

| Area | Guide |
|---|---|
| Working cycle, briefs, where to spend tokens | `references/01-ciclo-e-briefs.md` |
| 3D models and characters | `references/02-modelos-3d.md` |
| Rig and weights | `references/03-rig-e-pesos.md` |
| Animation (code clips and reference video) | `references/04-animacao.md` |
| VFX: where, when and how | `references/05-vfx.md` |
| Game feel | `references/06-game-feel.md` |
| Camera | `references/07-camera.md` |
| Cutscenes | `references/08-cutscenes.md` |
| Lighting and rendering | `references/09-luz-e-render.md` |
| Textures and materials | `references/10-texturas.md` |
| Sprites, pixel art and 2D | `references/11-sprites-2d.md` |
| Audio | `references/12-audio.md` |
| AI models and tools | `references/14-modelos-e-ferramentas.md` |
| 43 experiments with pass criteria | `references/13-experimentos.md` |
| Sources and how each was read | `references/fontes.md` |

`SKILL.md` is a router: it maps a symptom ("clothes stretch", "render looks grey", "sprite flickers") to the guide that explains the cause and the fix.

## Script

| Script | What it does | Needs |
|---|---|---|
| `score_render.py` | Scores a render against a target image (color, light, contrast, detail, 0 to 100) and saves a side-by-side | numpy, Pillow |

```bash
pip install numpy Pillow
python scripts/score_render.py --render shot.png --referencia target.png --lado-a-lado compare.png
```

## Templates

`assets/modelos/BRIEF.md` (one task per session) and `assets/modelos/EXPERIMENTO.md` (record of a tested technique).

## Status

- The techniques come from a study of posts, articles and talks (December 2026). **Almost none has been tested in a game by the author of this skill.** Each one is a hypothesis with a source and a pass criterion; all 43 experiments start as "to test".
- The audio guide is the thinnest, for lack of good sources.

## License

MIT

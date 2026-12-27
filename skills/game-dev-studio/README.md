# game-dev-studio

A complete guide that lets Claude run game production like a small studio: from the idea to the store page, in **Godot, Unity, Unreal, the browser (Phaser, three.js) or Roblox**.

> The guides are written in Brazilian Portuguese. Claude reads them and answers in the language you use.

## What it covers

| Area | Guides |
|---|---|
| Planning | Concept, scope, market research, engine and art style choice |
| Building | Architecture, data, saves, multiplayer, combat and game feel |
| Art | Pixel art and 2D, 3D models, prompts, textures, lighting, rarity |
| Characters | Rigging, animation, and animation from a reference video |
| Finish | HUD and menus, audio, performance |
| Quality | Automated tests, repeatable screenshots, art review, playtests |
| Shipping | Process, generation costs, store page, AI disclosure |

`SKILL.md` is a router: Claude finds out where the project is and opens only the guide the task needs.

## Scripts

| Script | What it does | Needs |
|---|---|---|
| `rig_reference.py` | Draws the real bones, one color each, over the character | Blender |
| `extract_poses.py` | Reads a video and returns the angle of each bone | opencv-python, numpy |
| `apply_poses.py` | Puts those angles on the rig and exports a GLB clip | Blender |
| `motion_metrics.py` | Measures pops, loop closure and foot sliding in a GLB | numpy |
| `normalize_asset.py` | Real size, origin, triangle and texture budget | Blender |
| `painterly.py` | Gives textures from different sources the same brushwork | opencv-python, numpy |
| `contact_sheet.py` | Review sheets and before/after comparisons | Pillow |
| `frame_stats.py` | Median and worst frame times, version comparison | numpy |
| `audio_loop.py` | Trims silence, levels volume and closes loops | ffmpeg |

`rig_common.py` is a shared library: keep it next to the others.

```bash
pip install numpy opencv-python Pillow
blender -b -P scripts/rig_reference.py -- hero.glb --out ref.png --view side
```

Paid generators (Tripo, fal, PixelLab and others) are optional. The skill also covers work without them.

## Usage

```
I want to make a co-op survival game for PC, I work alone. Where do I start?
The run animation of my character looks stiff, can you fix it?
My game drops to 40 fps in the city. Find out why.
```

## Project status

- The Godot guide comes from hands-on production. The commands in the Unity, Unreal, web and Roblox guides have not been tested in a real project yet.
- Animation from reference video is **experimental**: checked with rendered video, not yet with AI-generated video.

## License

MIT

# Transparent Gif Loop 🎞️

![Licence](https://img.shields.io/badge/licence-MIT-blue?style=flat-square) ![Python](https://img.shields.io/badge/python-3.10%2B-3776ab?style=flat-square) ![Claude Skill](https://img.shields.io/badge/Claude-skill-d97757?style=flat-square) ![Shadewater Labs](https://img.shields.io/badge/Shadewater%20Labs-%E2%9A%97%EF%B8%8F-6b4fa2?style=flat-square) [![Release](https://img.shields.io/github/v/release/BrinShadewater/Transparent-Gif-Loop-Skill?style=flat-square)](https://github.com/BrinShadewater/Transparent-Gif-Loop-Skill/releases/latest)

[Release notes](RELEASE.md) · [Changelog](CHANGELOG.md)

Takes an animated GIF with a matte-black background and gives you back a clean, transparent, properly-looping WebP.

Built for the specific and very common problem of a spinning 3D render, sticker, or reaction GIF that was exported onto black, snaps visibly at the loop seam, and plays about 40% too fast for comfort.

![A pixel-art submarine on black. At threshold 10 the checkerboard shows through the bottom of the hull. At threshold 4 the hull is intact and the background is transparent.](docs/thresholds.png)

The default threshold of `10` removes the black background and takes a worrying amount of submarine with it. The shadow under the portholes measures `8` in greyscale, so `--threshold 4` keeps it.

[Original GIF](docs/sub.gif) · [Transparent loop (2.16 seconds)](docs/sub-loop.webp) · [Transparent still](docs/sub-still.webp)

## 📦 Install

> The [v0.1.0](https://github.com/BrinShadewater/Transparent-Gif-Loop-Skill/releases/tag/v0.1.0) ZIP includes the bouncing ball demo. The submarine is a separate download in [Quick Start](#-quick-start).

**Try the ZIP.** Download the versioned ZIP from [the latest release](https://github.com/BrinShadewater/Transparent-Gif-Loop-Skill/releases/latest) under **Assets**. Extract it and open a terminal in the folder containing `SKILL.md` and `scripts`. No agent or Git required.

```shell
python -m pip install Pillow
python examples/run_demo.py
```

The offline demo makes a bouncing ball GIF on black, then checks the transparent loop and a still at the top of the bounce. It cleans up afterwards. Run `python examples/run_demo.py --output demo` to keep `bounce.gif`, `bounce.webp` and `apex.webp` in a new `demo` folder.

**As an agent skill** (Claude Code, Codex) — clone it into your skills directory so the
agent picks up `SKILL.md`:

```shell
git clone https://github.com/BrinShadewater/Transparent-Gif-Loop-Skill ~/.claude/skills/transparent-gif-loop
```

Codex users: swap `~/.claude/skills` for `~/.codex/skills`.

**Standalone from Git**

```shell
git clone https://github.com/BrinShadewater/Transparent-Gif-Loop-Skill
cd Transparent-Gif-Loop-Skill
python -m pip install Pillow
python scripts/process_gif.py --help
```

## ⚙️ Requirements

- Python 3.10+
- Pillow with animated WebP support

## 🚀 Quick Start

If your checkout includes `docs/sub.gif`, copy it beside `SKILL.md`. Otherwise [download the original GIF](https://raw.githubusercontent.com/BrinShadewater/Transparent-Gif-Loop-Skill/ec7313b3de40959eca0d95d9ba4bb6760846342d/docs/sub.gif) and save it there as `sub.gif`. Try frame zero both ways and open the two stills on a light background.

```shell
python scripts/process_gif.py still sub.gif default.webp
python scripts/process_gif.py still sub.gif sub-still.webp --threshold 4
```

Now make the loop. The sub already bobs back into place, so we can skip the extra frames and keep the pixel art crisp.

```shell
python scripts/process_gif.py animated sub.gif sub-loop.webp --threshold 4 --midpoint-frames 0 --bridge-frames 0
```

## 🔧 What It Actually Does

- Preserves existing transparency when removing near-black matte pixels
- Resizes frames for web delivery
- Retimes playback with a speed scale
- Interpolates midpoint frames between adjacent frames for smoother motion
- Adds an **eased last-to-first bridge** so the loop seam stops snapping
- Optionally trims to a cleaner internal frame range

## 🎛️ Flags Worth Knowing

| Flag | Effect |
|---|---|
| `--threshold` | Lower values preserve more dark detail (raise it if the matte lingers) |
| `--size` | Maximum output dimension in pixels |
| `--speed-scale` | `>1` slows playback, `<1` speeds it up |
| `--midpoint-frames` | Interpolated frames between every adjacent pair |
| `--bridge-frames` | Extra eased frames added **only** at the loop seam |
| `--bridge-duration` | Milliseconds per seam frame |
| `--loop-start` / `--loop-end` | Inclusive frame range for trimming to a clean cycle |
| `--still-frame` | Frame index to use in `still` mode |

## 🧭 Workflow

1. Run `animated` mode with the defaults first. Often that's enough.
2. If the seam still snaps, raise `--bridge-frames` and `--bridge-duration`.
3. If the source has dead frames or repeated poses, trim to a cleaner cycle with `--loop-start` / `--loop-end`.
4. If it's *still* ugly — stop tuning. That is a source-asset problem, not a bridge problem. Ask for a better export or fall back to a still cutout.

## ⚠️ Honest Limitations

This can hide a bad seam. It cannot invent a mathematically perfect loop out of source frames that never return to the same pose. Step 4 above exists because overfitting the bridge to a hopeless source wastes more time than re-exporting does.

Animated WebP is almost always a better web target than GIF once the cleanup is done.

## 🗺️ Project Map

```text
SKILL.md                Skill definition and workflow
scripts/process_gif.py  Animated and still modes
scripts/smoke_test.py   Checks transparency, timing and the loop seam
agents/openai.yaml      Agent-facing config
```

Run `python scripts/smoke_test.py` from the repository root to check the converter without supplying artwork.

## 🔗 Related

- **[webp-me-daddy](https://github.com/BrinShadewater/Webp-Me-Daddy-Skill)** — the still-image site pipeline. It calls this script for its `animate` command, so for website assets start there instead.

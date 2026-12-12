# Transparent Gif Loop v0.1.0

**Keep the bounce. Lose the black box.**

Turn a black-matte animation into a looping transparent WebP, or pull a single still from the frame you actually wanted.

## In this release

- Remove a black matte, adjust playback speed and bridge the seam between the last and first frames.
- Extract a transparent still using the same cleanup settings.
- Run the bouncing-ball example and check the loop, still and alpha channel with Pillow.

## Try it

Extract `Transparent-Gif-Loop-Skill-v0.1.0.zip` and open a terminal inside `Transparent-Gif-Loop-Skill`.
Install Pillow with `python -m pip install Pillow`, then run `python examples/run_demo.py --output demo`. Open `demo/bounce.webp` and `demo/apex.webp` on a light background.

## What the checks cover

[Release checks](https://github.com/BrinShadewater/Transparent-Gif-Loop-Skill/actions/workflows/release-checks.yml) run on Windows and Linux with Python 3.10 and 3.12. The smoke suite and bouncing-ball demo check animation, transparency and still extraction.

Black artwork can look like the matte. Check dark details and the loop seam against your actual background.

[Full guide](README.md) · [Changelog](CHANGELOG.md) · [MIT licence](LICENSE)

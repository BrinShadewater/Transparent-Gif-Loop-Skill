"""Check an extracted release offline. Only run on a trusted copy of the project."""

import ast
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = """
README.md LICENSE RELEASE.md CHANGELOG.md
scripts/process_gif.py
scripts/smoke_test.py
examples/run_demo.py
docs/sub.gif
docs/sub-loop.webp
docs/sub-still.webp
docs/thresholds.png
""".split()
SKILLS = {
    "transparent-gif-loop": "SKILL.md",
}


def check_files():
    for name in REQUIRED:
        if not (ROOT / name).is_file():
            raise SystemExit(f"Missing {name}")
    for name, path in SKILLS.items():
        text = (ROOT / path).read_text("utf-8")
        front = re.match(r"---\n(.+?)\n---\n", text, re.S)
        if not front or f"name: {name}" not in front[1].splitlines() or "description: " not in front[1]:
            raise SystemExit(f"Invalid skill header in {path}")

    for path in ROOT.rglob("*"):
        local = path.relative_to(ROOT)
        if path.name in {"identifiers.local.txt", "scrub_private.txt", ".env", ".git"}:
            raise SystemExit(f"Local file in archive: {local}")
        if path.suffix == ".py":
            ast.parse(path.read_bytes(), filename=str(local))
        if path.suffix == ".md":
            text = re.sub(r"```.*?```", "", path.read_text("utf-8-sig"), flags=re.S)
            for link in re.findall(r"\]\(([^)]+)\)", text):
                if "://" in link or link.startswith(("#", "mailto:")):
                    continue
                target = (path.parent / unquote(link.split("#")[0])).resolve()
                if not target.is_relative_to(ROOT) or not target.exists():
                    raise SystemExit(f"{local}: broken local link {link}")


def check_example(home):
    env = dict(os.environ, PYTHONUTF8="1", HOME=str(home), USERPROFILE=str(home))

    def run(*args, cwd=ROOT):
        subprocess.run([sys.executable, *args], cwd=cwd, env=env, check=True)

    run("scripts/smoke_test.py")
    run("examples/run_demo.py")

    # The ball demo can't catch a dark hull disappearing with the black matte.
    from PIL import Image

    source = "docs/sub.gif"
    for threshold, expected_alpha in [(10, 0), (4, 255)]:
        out = home / f"still-{threshold}.webp"
        args = [] if threshold == 10 else ["--threshold", "4"]
        run("scripts/process_gif.py", "still", source, str(out), *args)
        with Image.open(out) as still:
            alpha = still.convert("RGBA").getchannel("A")
            if alpha.getpixel((0, 0)) != 0 or alpha.getpixel((110, 108)) != expected_alpha:
                raise SystemExit(f"Unexpected background or hull alpha at threshold {threshold}")

    loop = home / "sub-loop.webp"
    run("scripts/process_gif.py", "animated", source, str(loop), "--threshold", "4",
        "--midpoint-frames", "0", "--bridge-frames", "0")
    with Image.open(loop) as image:
        duration = 0
        for frame in range(image.n_frames):
            image.seek(frame)
            image.load()
            duration += image.info["duration"]
        if image.n_frames != 24 or duration != 2160:
            raise SystemExit("Expected the 24-frame, 2.16-second submarine loop")


if __name__ == "__main__":
    check_files()
    with tempfile.TemporaryDirectory() as tmp:
        check_example(Path(tmp))
    print("Package checks passed.")

"""Turn a bouncing ball on black into a transparent WebP loop and still."""

import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw


CLI = Path(__file__).resolve().parents[1] / "scripts" / "process_gif.py"


def demo(folder: Path) -> None:
    source = folder / "bounce.gif"
    frames = []
    for y in (98, 63, 42, 35, 42, 63):
        frame = Image.new("RGB", (128, 128), "black")
        draw = ImageDraw.Draw(frame)
        draw.ellipse((44, y - 20, 84, y + 20), fill="#ffb543")
        draw.ellipse((53, y - 12, 61, y - 4), fill="#fff2cd")
        frames.append(frame)
    frames[0].save(source, save_all=True, append_images=frames[1:], duration=80, loop=0)

    loop = folder / "bounce.webp"
    still = folder / "apex.webp"
    subprocess.run(
        [sys.executable, CLI, "animated", source, loop, "--bridge-frames", "2"],
        check=True,
    )
    subprocess.run([sys.executable, CLI, "still", source, still, "--still-frame", "3"], check=True)

    for path, expected_y in ((loop, 98), (still, 35)):
        with Image.open(path) as image:
            if image.format != "WEBP" or image.is_animated != (path == loop):
                raise ValueError(f"Unexpected format or animation in {path.name}")
            alpha = image.convert("RGBA").getchannel("A")
            if alpha.getpixel((0, 0)) != 0 or alpha.getpixel((64, expected_y)) != 255:
                raise ValueError(f"Unexpected transparency in {path.name}")
            if path == loop and image.info.get("loop") != 0:
                raise ValueError("The animation should loop indefinitely.")
    print("Verified a looping WebP and a still at the top of the bounce, both transparent.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Keep the example files in a new folder.")
    output = parser.parse_args().output
    if output is None:
        with tempfile.TemporaryDirectory() as scratch:
            demo(Path(scratch))
    else:
        output.mkdir(parents=True, exist_ok=False)
        demo(output.resolve())

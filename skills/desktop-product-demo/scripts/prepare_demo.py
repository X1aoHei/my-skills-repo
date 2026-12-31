"""Prepare a local, linear screenshot demo from reviewed desktop captures."""
import argparse
import json
import tempfile
from pathlib import Path

from PIL import Image, ImageOps


def label(obj, key):
    """Require readable text for player controls and captions."""
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing {key}")
    return value.strip()


def frame(step, index, last, root, folder):
    """Copy only approved image pixels and normalize the click on this frame."""
    if not isinstance(step, dict):
        raise ValueError(f"Step {index} must be an object")
    path = (root / label(step, "image")).resolve(strict=True)
    if root not in path.parents or not path.is_file():
        raise ValueError(f"Step {index}: image must be inside the input directory")
    name = f"images/{index:03d}.png"
    with Image.open(path, formats=("PNG", "JPEG", "WEBP")) as source:
        if getattr(source, "is_animated", False):
            raise ValueError(f"Step {index}: use a still image")
        pixels = ImageOps.exif_transpose(source).convert("RGBA")
        pixels.info.clear()
        w, h = pixels.size
        pixels.save(folder / name)
    item = dict(image=name, text=label(step, "text"), width=w, height=h)
    for axis, size in (("x", w), ("y", h)):
        if last:
            if axis in step:
                raise ValueError("Final step must have no hotspot")
            continue
        value = step.get(axis)
        if type(value) not in (int, float) or not 0 <= value < size:
            raise ValueError(f"Step {index}: {axis} must be in [0, {size})")
        item[axis + "Pct"] = round(100 * value / size, 6)
    return item


def prepare(config, output):
    """Validate and stage all assets before publishing a fresh directory."""
    config = config.resolve(strict=True)
    spec = json.loads(config.read_text(encoding="utf-8-sig"))
    if not isinstance(spec, dict) or not isinstance(spec.get("steps"), list):
        raise ValueError("Expected an object with a steps array")
    steps = spec["steps"]
    if len(steps) < 2:
        raise ValueError("Provide an action frame and a result frame")
    title = label(spec, "title")
    if output.exists() or output.is_symlink():
        raise FileExistsError(f"Choose a new output directory: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as staging:
        folder = Path(staging) / "demo"
        (folder / "images").mkdir(parents=True)
        frames = [frame(step, i, i == len(steps), config.parent, folder)
                  for i, step in enumerate(steps, 1)]
        payload = json.dumps(dict(title=title, steps=frames), allow_nan=False)
        (folder / "demo-data.js").write_text(
            "window.DESKTOP_DEMO = " + payload + ";\n", encoding="utf-8")
        folder.rename(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        prepare(args.config, args.output)
    except (ValueError, OSError, Image.DecompressionBombError) as error:
        parser.error(str(error))
    print(args.output / "demo-data.js")

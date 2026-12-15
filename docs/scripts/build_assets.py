"""Generate build assets for the VitePress docs."""

from __future__ import annotations

import inspect
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import easy_pil
from easy_pil import Canvas, Editor, Font, LinearGradient, RadialGradient
from easy_pil.effect import Effect

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
PUBLIC = DOCS / "public"
GENERATED = DOCS / ".vitepress" / "theme" / "generated"

# Effects whose constructor needs arguments.
EFFECT_KWARGS: dict[str, dict[str, Any]] = {
    "ColorOverlay": {"color": "#8b93ff"},
    "Gradient": {"colors": ["#8b93ff", "#5eead4"]},
    "PixelateRegion": {"box": (200, 120, 440, 280)},
}


def _fmt(value: Any) -> str:
    if isinstance(value, str):
        return json.dumps(value)
    if isinstance(value, list):
        return "[" + ", ".join(_fmt(v) for v in value) + "]"
    return repr(value)


def make_samples(out: Path) -> dict[str, Path]:
    """Write avatar.png (256x256) and photo.png (640x400) into ``out``."""
    out.mkdir(parents=True, exist_ok=True)

    avatar = Editor(Canvas((256, 256), color=RadialGradient(["#8b93ff", "#323a63"])))
    avatar.text(
        (128, 128),
        "EP",
        font=Font.montserrat("bold", size=96),
        color="#f1f2fa",
        anchor="mm",
    )
    avatar.save(out / "avatar.png")

    photo = Editor(
        Canvas(
            (640, 400),
            color=LinearGradient(
                ["#ffb36b", "#e2557a", "#323a63"], direction="vertical"
            ),
        )
    )
    photo.ellipse((390, 90), 140, 140, fill="#ffe3a3")
    photo.polygon(
        [
            (0, 400),
            (0, 260),
            (150, 170),
            (280, 260),
            (420, 150),
            (640, 280),
            (640, 400),
        ],
        fill="#20243d",
    )
    photo.polygon(
        [(0, 400), (0, 320), (200, 250), (380, 330), (640, 300), (640, 400)],
        fill="#171a2e",
    )
    photo.save(out / "photo.png")
    return {"avatar.png": out / "avatar.png", "photo.png": out / "photo.png"}


def _effect_classes() -> list[type[Effect]]:
    found = []
    for name in easy_pil.__all__:
        obj = getattr(easy_pil, name)
        if isinstance(obj, type) and issubclass(obj, Effect) and obj is not Effect:
            found.append(obj)
    return found


def render_effects(out_dir: Path, json_path: Path) -> list[dict[str, str]]:
    """Render every effect onto the sample photo and write a JSON index."""
    out_dir.mkdir(parents=True, exist_ok=True)
    samples = make_samples(out_dir / "_src")
    items = []
    for cls in _effect_classes():
        name = cls.__name__
        kwargs = EFFECT_KWARGS.get(name, {})
        args = ", ".join(f"{k}={_fmt(v)}" for k, v in kwargs.items())
        Editor(samples["photo.png"]).effect(cls(**kwargs)).save(out_dir / f"{name}.png")
        doc = (inspect.getdoc(cls) or "").split("\n\n")[0].replace("\n", " ")
        items.append(
            {
                "name": name,
                "code": f"{name}({args})",
                "doc": doc,
                "image": f"/effects/{name}.png",
            }
        )
    shutil.rmtree(out_dir / "_src")
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(items, indent=2) + "\n", encoding="utf-8")
    return items


def build_wheel(out_dir: Path) -> str:
    """Build the easy_pil wheel into ``out_dir`` and write manifest.json."""
    shutil.rmtree(out_dir, ignore_errors=True)
    out_dir.mkdir(parents=True)
    if shutil.which("uv"):
        cmd = ["uv", "build", "--wheel", "--out-dir", str(out_dir), str(ROOT)]
    else:
        cmd = [
            sys.executable,
            "-m",
            "pip",
            "wheel",
            "--no-deps",
            "-w",
            str(out_dir),
            str(ROOT),
        ]
    subprocess.run(cmd, check=True)  # noqa: S603
    wheel = next(out_dir.glob("easy_pil-*.whl")).name
    manifest = json.dumps({"wheel": wheel}) + "\n"
    (out_dir / "manifest.json").write_text(manifest, encoding="utf-8")
    return wheel


def copy_static(public: Path) -> None:
    """Copy runnable examples, source images, README and logo into ``public``."""
    examples = public / "examples"
    examples.mkdir(parents=True, exist_ok=True)
    for src in (ROOT / "examples" / "outputs").iterdir():
        shutil.copy2(src, examples / src.name)
    for script in (ROOT / "examples").glob("*.py"):
        shutil.copy2(script, examples / script.name)
    for name in (
        "avatars.jpg",
        "kyoto.jpg",
        "lookout.jpg",
        "night-drive.jpg",
        "ridge.jpg",
    ):
        shutil.copy2(ROOT / "examples" / "assets" / name, examples / name)
    shutil.copy2(ROOT / "README.md", public / "README.md")
    shutil.copy2(
        ROOT / "examples" / "assets" / "easy-pil-logo.png", public / "logo.png"
    )


def main() -> None:
    """Generate every docs build asset."""
    make_samples(PUBLIC / "samples")
    render_effects(PUBLIC / "effects", GENERATED / "effects.json")
    build_wheel(PUBLIC / "wheels")
    copy_static(PUBLIC)


if __name__ == "__main__":
    main()

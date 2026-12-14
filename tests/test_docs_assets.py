"""Tests for docs/scripts/build_assets.py."""

import importlib.util
import json
from pathlib import Path

from PIL import Image

import easy_pil
from easy_pil.effect import Effect

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location(
        "build_assets", ROOT / "docs" / "scripts" / "build_assets.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _effect_names() -> list[str]:
    return [
        n
        for n in easy_pil.__all__
        if isinstance(getattr(easy_pil, n), type)
        and issubclass(getattr(easy_pil, n), Effect)
        and n != "Effect"
    ]


def test_make_samples(tmp_path: Path) -> None:
    paths = _load().make_samples(tmp_path)
    assert Image.open(paths["avatar.png"]).size == (256, 256)
    assert Image.open(paths["photo.png"]).size == (640, 400)


def test_render_effects_covers_every_effect(tmp_path: Path) -> None:
    items = _load().render_effects(tmp_path / "fx", tmp_path / "effects.json")
    names = sorted(i["name"] for i in items)
    assert names == sorted(_effect_names())
    for item in items:
        assert (tmp_path / "fx" / f"{item['name']}.png").is_file()
        assert item["code"].startswith(f"{item['name']}(")
        assert item["image"] == f"/effects/{item['name']}.png"
    assert json.loads((tmp_path / "effects.json").read_text()) == items


def test_component_page_links_end_in_html() -> None:
    import re

    theme = Path(__file__).resolve().parents[1] / "docs" / ".vitepress" / "theme"
    for vue in (theme / "components").glob("*.vue"):
        for link in re.findall(
            r"withBase\(\s*[`'\"](/[^`'\"]*)", vue.read_text(encoding="utf-8")
        ):
            page = link.split("#")[0]
            if "." in page.rsplit("/", 1)[-1] or page.endswith("/"):
                continue
            raise AssertionError(f"{vue.name}: {link} needs .html")


def test_readme_docs_links_point_to_pages() -> None:
    import re

    root = Path(__file__).resolve().parents[1]
    readme = (root / "README.md").read_text(encoding="utf-8")
    links = re.findall(
        r"https://easy-pil\.readthedocs\.io/en/latest/([^)\s#]*)", readme
    )
    assert links
    for path in links:
        if path in ("", "llms.txt"):
            continue
        page = root / "docs" / path.removesuffix(".html")
        assert page.with_suffix(".md").exists() or (page / "index.md").exists(), path

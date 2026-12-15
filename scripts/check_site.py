"""Validate public data and generated routes; run after Jekyll build."""
import json
import pathlib
import re
from urllib.parse import urlsplit
root = pathlib.Path("_site")
assert root.is_dir(), "Build the site first"
def resolve(url):
    path = urlsplit(url).path
    p = root / path.lstrip("/")
    return p / "index.html" if path.endswith("/") else p
groups = json.loads(pathlib.Path("_data/estudos.json").read_text(encoding="utf-8"))
assert len(groups) == 6 and len({g["id"] for g in groups}) == 6
cv = json.loads(pathlib.Path("_data/curriculo.json").read_text(encoding="utf-8"))
ids = [e["id"] for k in ("education","experience","research","projects","certificates") for e in cv[k]]
assert len(ids) == len(set(ids)), "Duplicate curriculum record"
routes = ["/", "/notas/", "/disciplinas/", "/curriculo/", "/curriculo/profissional/", "/curriculo/academico/", "/certificacoes/"]
routes += [e["url"] for g in groups for e in g["entries"]]
routes += [e["url"] for k in ("research","projects") for e in cv[k]]
for url in routes:
    p = resolve(url)
    assert p.is_file(), f"Missing route: {url}"
    s = p.read_text(encoding="utf-8")
    assert "<html" in s, f"HTML layout missing: {url}"
    assert not re.search(r"&lt;section class=", s), f"Escaped HTML section: {url}"
for slug in ("profissional","academico"):
    s = resolve(f"/curriculo/{slug}/").read_text(encoding="utf-8")
    assert cv["name"] in s and 'window.print()' in s
print(f"OK: {len(set(routes))} routes, {len(ids)} curriculum records")

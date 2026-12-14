# Buduje index.html: wstawia dane map (geo.json) w miejsce __GEO__ w page.html
import pathlib
d = pathlib.Path(__file__).parent
html = (d / "page.html").read_text(encoding="utf-8").replace("__GEO__", (d / "geo.json").read_text(encoding="utf-8"))
(d.parent / "index.html").write_text(html, encoding="utf-8")

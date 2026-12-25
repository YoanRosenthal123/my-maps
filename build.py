"""בונה את index.html: קובץ אחד שמכיל הכול. להריץ אחרי כל שינוי ב-src.html."""
from pathlib import Path

here = Path(__file__).parent
html = (here / "src.html").read_text(encoding="utf-8")
for mark, name in (("/*LEAFLET_CSS*/", "leaflet.css"), ("/*LEAFLET_JS*/", "leaflet.js")):
    html = html.replace(mark, (here / "vendor" / name).read_text(encoding="utf-8"))
(here / "index.html").write_text(html, encoding="utf-8")

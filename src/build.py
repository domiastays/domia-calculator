"""Build the calculator from src/calculator.src.html.

Outputs:
  index.html              full HTML document for GitHub Pages / the website
  dist/artifact.html      page body only, for publishing as a Claude artifact (accountant section on)
Logos are embedded as data URIs from src/brand/ (official files from domia-website).
"""
import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"


def data_uri(name):
    raw = (SRC / "brand" / name).read_bytes()
    return "data:image/svg+xml;base64," + base64.b64encode(raw).decode()


body = (SRC / "calculator.src.html").read_text(encoding="utf-8")
body = body.replace("__MONO__", data_uri("monogram-gold.svg")).replace("__LOGO__", data_uri("logo-gold.svg"))

(ROOT / "dist").mkdir(exist_ok=True)
# The private preview always shows the accountant section.
preview = body.replace("<header", "<script>window.DOMIA_REVIEW = true;</script>\n<header", 1)
(ROOT / "dist" / "artifact.html").write_text(preview, encoding="utf-8")

page = (
    '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    + body.replace("<header", "</head>\n<body>\n<header", 1)
    + "\n</body>\n</html>\n"
)
(ROOT / "index.html").write_text(page, encoding="utf-8")
print("built", len(page), "bytes")

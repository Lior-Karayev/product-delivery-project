"""Build the standalone presentation (index.html) from src/ and ../RISK_REGISTER.md. No dependencies."""
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"
sys.path.insert(0, str(SRC))
from register import load  # noqa: E402


def uri(name, mime):
    return f"data:{mime};base64," + base64.b64encode((SRC / name).read_bytes()).decode()


def swap(text, marker, value):
    assert text.count(marker) == 1, marker
    return text.replace(marker, value)


css = (SRC / "styles.css").read_text(encoding="utf-8")
css = swap(css, "{{FONT_DISPLAY}}", uri("fonts/bricolage.woff2", "font/woff2"))
css = swap(css, "{{FONT_TEXT}}", uri("fonts/figtree.woff2", "font/woff2"))
html = (SRC / "template.html").read_text(encoding="utf-8")
html = swap(html, "{{IMAGE}}", uri("opening.webp", "image/webp"))
html = swap(html, "/*{{DATA}}*/[]", json.dumps(load(), ensure_ascii=False).replace("</", "<\\/"))
html = swap(html, "/*{{JS}}*/", (SRC / "app.js").read_text(encoding="utf-8"))
html = swap(html, "/*{{CSS}}*/", css)
(HERE / "index.html").write_text(html, encoding="utf-8")
print(f"index.html written ({len(html) // 1024} KB), risk values verified against RISK_REGISTER.md")

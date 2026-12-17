"""Small SVG toolkit shared by every v4 diagram."""
import html
import os
import subprocess
import tempfile

from PIL import Image, ImageFont

NAVY, INK, MUTED, RED, GOLD = "#1F3864", "#1F2A3C", "#5B6473", "#C00000", "#F5C342"
GRID, BUF, ORANGE, PURPLE, EXTC, GREY = "#E4E8EF", "#FBE5D6", "#E08A3C", "#7B5EA7", "#2F6DA8", "#8A94A6"
FONT = "Arial, 'Liberation Sans', Helvetica, sans-serif"
_F = {}


def tw(s, size, bold=False):
    """Text width in px, measured with the metric-compatible Liberation Sans."""
    k = (size, bold)
    if k not in _F:
        name = "LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf"
        for d in ("/usr/share/fonts/truetype/liberation/", "/usr/share/fonts/truetype/liberation2/", ""):
            try:
                _F[k] = ImageFont.truetype(d + name, size)
                break
            except OSError:
                continue
    return _F[k].getlength(s) if k in _F else len(s) * size * (0.58 if bold else 0.52)


def wrap(s, width, size, bold=False, lines=2):
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if tw(t, size, bold) <= width or not cur:
            cur = t
        else:
            out.append(cur)
            cur = w
    out.append(cur)
    if len(out) > lines:
        out = out[:lines]
        while tw(out[-1] + "…", size, bold) > width and " " in out[-1]:
            out[-1] = out[-1].rsplit(" ", 1)[0]
        out[-1] += "…"
    return out


def t(x, y, s, size=14, fill=INK, bold=False, anchor="start", extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{"bold" if bold else "normal"}" '
            f'text-anchor="{anchor}" {extra}>{html.escape(str(s))}</text>')


def rect(x, y, w, h, fill="#FFFFFF", stroke="none", sw=1, rx=0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(0.5, w):.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def line(x1, y1, x2, y2, stroke=GRID, sw=1, extra=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def diamond(cx, cy, r, fill=GOLD, stroke=RED, sw=2.5):
    return f'<polygon points="{cx:.1f},{cy - r:.1f} {cx + r:.1f},{cy:.1f} {cx:.1f},{cy + r:.1f} {cx - r:.1f},{cy:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def hexagon(x, y, w, h, fill="#FFF4CC", stroke="#B8860B", sw=2, extra=""):
    c = min(14, h / 2)
    pts = [(x + c, y), (x + w - c, y), (x + w, y + h / 2), (x + w - c, y + h), (x + c, y + h), (x, y + h / 2)]
    return f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


# one look for each dependency class, used in every map
STYLE = {"critical": (RED, 3.0, ""), "Mandatory": (GREY, 1.6, ""), "External": (EXTC, 2.0, "9 4"), "Decision gate": ("#B8860B", 2.0, "3 4"),
         "Optional": (PURPLE, 1.8, "7 5"), "Conditional": (PURPLE, 1.8, "7 5")}


def path(d, kind, opacity=1.0, sw=None):
    c, w, dash = STYLE[kind]
    return (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw or w}" stroke-opacity="{opacity}" '
            f'{f"stroke-dasharray=\"{dash}\"" if dash else ""} marker-end="url(#a{kind.split()[0]})"/>')


def defs():
    m = "".join(f'<marker id="a{k.split()[0]}" markerWidth="{11 if k == "critical" else 9}" markerHeight="{11 if k == "critical" else 9}" viewBox="0 0 10 10" refX="9" refY="5" orient="auto" '
                f'markerUnits="userSpaceOnUse"><path d="M0,0 L10,5 L0,10 z" fill="{v[0]}"/></marker>' for k, v in STYLE.items())
    return (f'<defs><pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="10" fill="{BUF}"/>'
            f'<line x1="0" y1="0" x2="0" y2="10" stroke="{ORANGE}" stroke-width="3" stroke-opacity="0.5"/></pattern>'
            f'<pattern id="wait" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><rect width="8" height="8" fill="#E3ECF6"/>'
            f'<line x1="0" y1="0" x2="0" y2="8" stroke="{EXTC}" stroke-width="2" stroke-opacity="0.45"/></pattern>{m}</defs>')


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" viewBox="0 0 {w:.0f} {h:.0f}" font-family="{FONT}">'
            f'{defs()}<rect width="{w:.0f}" height="{h:.0f}" fill="#FFFFFF"/>' + "\n".join(body) + "</svg>")


def _chrome(args, page_html):
    with tempfile.TemporaryDirectory() as td:
        hp = os.path.join(td, "m.html")
        open(hp, "w", encoding="utf-8").write(page_html)
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={td}/p", *args, f"file://{hp}"],
                       check=True, capture_output=True, timeout=120)


def write(base, w, h, body, scale=1.5):
    """Write base.svg, base.png and base.pdf (one page in the size of the drawing)."""
    s = svg(w, h, body)
    open(base + ".svg", "w", encoding="utf-8").write(s)
    css = f"@page{{size:{w:.0f}px {h:.0f}px;margin:0}}html,body{{margin:0;padding:0;background:#fff;overflow:hidden}}svg{{display:block}}"
    doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{s}</body></html>'
    _chrome([f"--force-device-scale-factor={scale}", f"--window-size={int(w)},{int(h)}", f"--screenshot={base}.png"], doc)
    Image.open(base + ".png").convert("RGB").quantize(200, dither=Image.Dither.NONE).save(base + ".png", optimize=True)
    pdf([s], [(w, h)], base + ".pdf")
    print("wrote", os.path.basename(base), f"{w:.0f}x{h:.0f}")


def pdf(svgs, sizes, out):
    css = "html,body{margin:0;padding:0}svg{display:block;break-after:page}"
    css += "".join(f"@page p{i}{{size:{w:.0f}px {h:.0f}px;margin:0}}.p{i}{{page:p{i}}}" for i, (w, h) in enumerate(sizes))
    doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>' + "".join(f'<div class="p{i}">{s}</div>' for i, s in enumerate(svgs)) + "</body></html>"
    _chrome(["--no-pdf-header-footer", f"--print-to-pdf={out}"], doc)

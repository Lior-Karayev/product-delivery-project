"""Builds MVP_Presenter_N_HE.md and .pdf: one combined file per presenter for the 5-minute live MVP demo (no slides, no terminal).

Each file has a short Hebrew step-by-step guide followed by
the English speaking script. The English script is read from MVP_Demo_Presentation.md (section 5),
so that file stays the single source of truth for the spoken text.
PDF: HTML printed with headless Chrome (same approach as make_presenter_guides.py).
Run: python3 _presentation_generation/make_mvp_presenter_guides.py
"""
import os
import re
import subprocess
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SOURCE = os.path.join(ROOT, "MVP_Demo_Presentation.md")

GUIDES = {
    1: {
        "title": "Start in seconds",
        "slot": "0:00–1:40",
        "about": "הבעיה, הרשמה מהירה עם פרטיות, והוספת קורס ביד.",
        "before": "לפני ההרצאה: איפוס נתונים. במחשב: `rm -rf data && npm run seed:demo && npm start`. ב-Render: **Synthetic data only** בפוטר ← קוד האיפוס ← מסמנים את התיבה ← **Reset demo**. משאירים את דף הכניסה פתוח.",
        "steps": [
            ("דף הכניסה: מצביעים על הכותרת ועל שלוש שורות הערך.", "מציגים את הבעיה ואת הפתרון."),
            ("**Create a simulated account** ← מקלידים `me@uni.ac.il`.", "הכפתור נשאר אפור: אין מיילים אמיתיים (AT-02)."),
            ("מוחקים ומקלידים `Demo Student 7` ← לוחצים על הקישור **Privacy Policy**.", "חייבים לאשר את המדיניות לפני שהחשבון נוצר (AT-18)."),
            ("**Accept and close** ← **Create simulated account**.", "נכנסים לדשבורד ריק שמסביר מה לעשות (AT-01, AT-15)."),
            ("**Add a course** ← `Calculus 1`, קוד `MATH-101` ← **Add course**.", "קורס ידני (AT-07)."),
            ("**Add a section** ← `Week 1` ← **Add section**.", "חלוקה לפרקים (AT-08)."),
            ("**Add assignment** ← כותרת ריקה ← **Add assignment**.", "מופיע Enter a title, שום דבר לא נשמר (AT-12)."),
            ("מקלידים `Exercise sheet 1`, Section `Week 1`, בלי תאריך ← **Add assignment**. (מדלגים אם מאחרים)", "דדליין לא חובה (AT-11)."),
        ],
        "handover": "Presenter 2 will import the rest of the semester in about ten seconds.",
    },
    2: {
        "title": "Always know what's next",
        "slot": "1:40–3:20",
        "about": "ייבוא סמסטר בקליק, הדשבורד מראה מה הבא, וייבוא חוזר שומר על השינויים של הסטודנט.",
        "before": "",
        "steps": [
            ("**Import** בתפריט ← **Choose a JSON file** ← `sample-import.json`.", "נפתחת תצוגה מקדימה: 2 courses · 3 sections · 5 assignments."),
            ("פותחים את **Data Structures** ומצביעים על **Exclude** (לא לוחצים).", "אפשר להוציא פריטים מהייבוא."),
            ("**Import** ← **Go to the dashboard**.", "הסמסטר בפנים."),
            ("מצביעים על **Next up** ועל הסדר.", "באיחור ← הכי קרוב ← בלי תאריך ← הושלמו (AT-16)."),
            ("**Complete** על הפריט העליון.", "Lab 1 הופך ל-Next up (AT-14)."),
            ("**Reopen** ואז שוב **Complete**. (מדלגים אם מאחרים)", "השלמה ניתנת לביטול (AT-14)."),
            ("**Homework 1** ← משנים כותרת ל-`Homework 1: PRD outline (draft 2)` ← **Save assignment**. מעתיקים את כתובת הדף.", "עריכה. Presenter 3 צריך את הכתובת."),
            ("באותו דף: **Prepare questions for the guest lecture** ← **Delete assignment**.", "מחיקה (AT-13)."),
            ("**Import** ← שוב `sample-import.json`. מצביעים על **Keeps your edits** ועל **Skipped: you deleted it** ← **Import**.", "בלי כפילויות, העריכה נשמרת, המחוק לא חוזר (AT-09)."),
            ("**Choose a JSON file** ← `invalid-wrong-version.json`.", "שגיאה ברורה, שום דבר לא משתנה (AT-10)."),
        ],
        "handover": "Presenter 3 will show why students can trust this with their data.",
    },
    3: {
        "title": "Trust and measurement",
        "slot": "3:20–5:00",
        "about": "הנתונים של כל סטודנט שלו בלבד, ומודדים ערך בלי לקרוא תוכן. סיום עם התוצאות.",
        "before": "",
        "steps": [
            ("**Sign out** ← **Continue** ליד **Demo Student B**.", "סטודנט אחר."),
            ("מצביעים על **Problem set 1** באדום למעלה.", "באיחור, ראשון ברשימה (AT-16)."),
            ("מדביקים את הכתובת של Presenter 2 ← Enter.", "Not found: אין גישה לנתונים של אחר (AT-06)."),
            ("**Back** ← **Statistics** ← **Delete course** ← **Cancel**. (מדלגים אם מאחרים)", "מחיקה של קורס עם מטלות דורשת אישור (AT-07). לא מוחקים!"),
            ("**Privacy Policy** בפוטר ← מצביעים על הפסקה השנייה.", "מזהה פסאודונימי, בלי תוכן, בלי צפיות בדפים (AT-17, AT-18)."),
            ("**Dashboard** ← אומרים את התוצאות ומסיימים.", "18/18 מבחנים · 74 בדיקות · 0 בעיות נגישות · 6 ms · פיילוט 20 סטודנטים."),
        ],
        "handover": None,
    },
}


def english(n):
    """The English script block for presenter n, from MVP_Demo_Presentation.md."""
    text = open(SOURCE, encoding="utf-8").read()
    m = re.search(rf"^### Presenter {n}:.*?$(.*?)(?=^### |^---|\Z)", text, re.S | re.M)
    if not m:
        raise SystemExit(f"Presenter {n} script not found in {SOURCE}")
    return m.group(1).strip()


def build_md(n, g):
    o = [f"# MVP Demo — Presenter {n}: {g['title']}", "", '<div dir="rtl">', "",
         f"**זמן:** {g['slot']}  ", f"**מה מראים:** {g['about']}", ""]
    if g["before"]:
        o += [f"> {g['before']}", ""]
    o += ["## צעד אחר צעד", ""]
    o += [f"{i}. {a} — {b}" for i, (a, b) in enumerate(g["steps"], 1)]
    if g["handover"]:
        o += ["", f"**משפט מעבר:** \"{g['handover']}\""]
    o += ["", "</div>", "", "---", "", "## Script", "",
          "_`>` = spoken · *[brackets]* = action_", "", english(n), ""]
    return "\n".join(o)


# ---------------- PDF ----------------
CSS = """
@page { size: A4; margin: 15mm 16mm 16mm 16mm; }
body { font-family: 'Noto Sans Hebrew', 'Noto Sans', Arial, sans-serif; color: #172033; font-size: 11pt; line-height: 1.5; }
h1 { color: #3446c4; font-size: 20pt; margin: 0 0 3mm; }
h2 { color: #172033; font-size: 13.5pt; margin: 5mm 0 2mm; padding-bottom: 1mm; border-bottom: 1.5px solid #e2e6ee; }
h3 { color: #3446c4; font-size: 12pt; margin: 4mm 0 1.5mm; }
.meta { background: #eef0fd; border-radius: 8px; padding: 3mm 4mm; margin-bottom: 3mm; }
.parts { border: 1.5px solid #3446c4; border-radius: 8px; padding: 2mm 4mm; margin-bottom: 3mm; font-size: 10.5pt; }
.goal { background: #fff6e6; border-radius: 8px; padding: 2.5mm 4mm; margin: 2mm 0; }
.why { color: #586377; }
.note { color: #586377; font-style: italic; margin: 1mm 0 0; }
ul, ol { margin: 0; padding-inline-start: 6mm; } li { margin: 1mm 0; }
.rtl { direction: rtl; text-align: right; }
.script { direction: ltr; text-align: left; page-break-before: always; }
.script p { margin: 0 0 2.5mm; font-size: 12pt; }
.speech { border-left: 3px solid #3446c4; padding-left: 4mm; margin-bottom: 3mm; }
.action { color: #586377; font-style: italic; font-size: 10.5pt; }
.transition { color: #9a4a06; font-weight: bold; }
code { font-family: 'Noto Sans Mono', monospace; color: #2a3aa8; font-size: 10pt; }
"""


def inline(t, rtl=False):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    codes = []  # protect code spans from the bidi wrapping below

    def keep(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"
    t = re.sub(r"`(.+?)`", keep, t)
    if rtl:  # isolate English/number runs so they do not reorder the Hebrew around them
        t = re.sub(r"(?<![&#\w])([A-Za-z0-9][A-Za-z0-9 .+/:–-]*[A-Za-z0-9])(?![\w;])", r"<bdi>\1</bdi>", t)
    t = re.sub(r"\x00(\d+)\x00", lambda m: f'<bdi><code dir="ltr">{codes[int(m.group(1))]}</code></bdi>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)\*", r"<i>\1</i>", t)
    return t


def script_html(n):
    out, para, open_speech = [], [], False

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()
    for line in english(n).splitlines():
        s = line.strip()
        if s.startswith("**") and s.endswith("**") and "Hand-over" not in s:  # sub-heading like **Slide 1 (0:00–0:25)**
            flush()
            if open_speech:
                out.append("</div>")
            out.append(f"<h3>{inline(s[2:-2])}</h3><div class='speech'>")
            open_speech = True
        elif s.startswith(">"):
            txt = s[1:].strip()
            para.append(txt) if txt else flush()
        elif s.startswith("*["):
            flush()
            out.append(f"<p class='action'>{inline(s.strip('*'))}</p>")
        elif s.startswith("**Hand-over:**"):
            flush()
            out.append(f"<p class='transition'>{inline(s)}</p>")
    flush()
    if open_speech:
        out.append("</div>")
    return "\n".join(out)


def build_html(n, g):
    steps = "<ol>" + "".join(f"<li>{inline(a, True)} — <span class='why'>{inline(b, True)}</span></li>" for a, b in g["steps"]) + "</ol>"
    before = f"<div class='goal'>{inline(g['before'], True)}</div>" if g["before"] else ""
    handover = (f"<p><b>משפט מעבר:</b> <span dir='ltr'>\"{g['handover']}\"</span></p>" if g["handover"] else "")
    return f"""<!doctype html><html lang="he"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1 dir="ltr">MVP Demo — Presenter {n}: {g['title']}</h1>
<div class="rtl">
<div class="meta"><b>זמן:</b> {inline(g['slot'], True)}<br><b>מה מראים:</b> {inline(g['about'], True)}</div>
{before}
<h2>צעד אחר צעד</h2>{steps}
{handover}
</div>
<div class="script"><h2>Script</h2>
<p class="note">Spoken lines in plain text; actions in grey italics.</p>
{script_html(n)}</div>
</body></html>"""


def write_pdf(html, pdf_path):
    with tempfile.TemporaryDirectory() as td:
        hp = os.path.join(td, "guide.html")
        with open(hp, "w", encoding="utf-8") as f:
            f.write(html)
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                        "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", f"file://{hp}"],
                       check=True, capture_output=True)


if __name__ == "__main__":
    for n, g in GUIDES.items():
        md = os.path.join(ROOT, f"MVP_Presenter_{n}_HE.md")
        with open(md, "w", encoding="utf-8") as f:
            f.write(build_md(n, g))
        pdf = os.path.join(ROOT, f"MVP_Presenter_{n}_HE.pdf")
        write_pdf(build_html(n, g), pdf)
        print("wrote", os.path.relpath(md, ROOT), "and", os.path.relpath(pdf, ROOT))

#!/usr/bin/env python3
"""Generate Presenter_1_HE.md ... Presenter_4_HE.md (6-minute version).

Each guide = short Hebrew explanation (written below) + the presenter's English
speaking text, copied verbatim from Study_Planner_Presentation_Script.md so both stay in sync.
Also writes Presenter_N_HE.pdf (same content, printed with headless Chrome).
Usage: python3 make_presenter_guides.py
"""
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCRIPT = open(os.path.join(ROOT, "Study_Planner_Presentation_Script.md"), encoding="utf-8").read()


def english(presenter):
    """The presenter's '#### Slide' blocks (speech + transition), verbatim from the script."""
    sec = next(s for s in re.split(r"^## ", SCRIPT, flags=re.M) if s.startswith(f"Presenter {presenter} "))
    body = sec.split("\n---")[0]
    return "\n".join(body.splitlines()[1:]).strip()


GUIDES = {
    1: dict(
        slides="שקף 1 (פתיחה) + שקף 2 (FRD ומטריצת קבלה)", time="כ-90 שניות (10 שניות פתיחה + 80 שניות תוכן)",
        concepts=[
            ("FRD – מסמך דרישות פונקציונליות", "מסמך שמתאר **מה** המערכת צריכה לעשות (לא איך). כל דרישה כתובה כפעולה שאפשר לראות ולבדוק."),
            ("PRD – מסמך דרישות מוצר", "המסמך שמגדיר את מטרות המוצר, את מדדי ההצלחה (KPIs) ואת היקף ה-MVP. כל שאר המסמכים נגזרים ממנו."),
            ("MoSCoW", "שיטה לקבוע סדר עדיפויות: Must = חובה, Should = רצוי, Could = אם יהיה זמן, Won't = לא עכשיו."),
            ("MVP", "הגרסה הקטנה ביותר של המוצר שכבר נותנת ערך אמיתי למשתמש."),
            ("Acceptance Matrix – מטריצת קבלה", "טבלה שבה כל דרישה מקבלת בדיקה: פעולה + תוצאה צפויה. כך יודעים בדיוק מתי דרישה \"עובדת\"."),
            ("בדיקה מדידה", "בדיקה שהתוצאה שלה ברורה: עבר / נכשל. לא \"נראה בסדר\", אלא תוצאה שאפשר לבדוק."),
        ],
        apply=[
            "ה-**PRD** (`KPIS & PRD.docx`) קובע את המטרות, ה-KPIs ו-7 דרישות ראשיות (FR-01 עד FR-07). ה-FRD מפרק אותן ל-**22 דרישות** (למשל FR-02.3 היא חלק מ-FR-02).",
            "**14 Must**: 13 מהן הן ה-MVP, ועוד אחת (דוח KPI) נמסרת בגרסה הסופית. **4 Should** (רצוי, אחרי ה-MVP), **4 Won't** (לא עכשיו, למשל Moodle וציונים).",
            "יש **25 בדיקות קבלה**. **18 מהן חובה ל-MVP** (AT-01 עד AT-18): ה-MVP מתקבל רק אם כולן עוברות.",
            "הדוגמה: **FR-02.3 – ייבוא קורסים מקובץ JSON** בלי כפילויות. **AT-09** – מייבאים את אותו קובץ פעמיים, וכל פריט מופיע פעם אחת. **AT-10** – מייבאים קובץ שבור, ומקבלים הודעת שגיאה ברורה בלי שהנתונים משתנים.",
        ],
        points=[
            "דרישה אומרת **מה** צריך; בדיקה מוכיחה **שזה עובד**.",
            "בזכות הבדיקות, \"הייבוא עובד\" הופך ממשפט כללי לתוצאה שאפשר למדוד.",
            "שקף הפתיחה קצר מאוד (10 שניות) – רק להציג את המוצר ואת הנושא: תכנון הפרויקט.",
        ],
    ),
    2: dict(
        slides="שקף 3 (Backlog מפורט, אילוצים ומשאבים)", time="כ-90 שניות",
        concepts=[
            ("Backlog – רשימת עבודה", "כל העבודה שצריך לעשות כדי לבנות את המוצר."),
            ("Work package – חבילת עבודה", "יחידת עבודה גדולה (למשל: ייבוא אקדמי) שמפורקת למשימות קטנות."),
            ("Story Points", "הערכה **יחסית** של גודל ומאמץ של משימה. זה לא מספר שעות."),
            ("פירוק משימות (Decomposition)", "חלוקה של עבודה גדולה למשימות קטנות. קל יותר להעריך, לחלק לאנשים ולעקוב אחרי התקדמות."),
            ("Constraint – אילוץ", "מגבלה שהתוכנית חייבת לכבד: זמן, תקציב, זמינות הצוות."),
            ("Resource – משאב", "מה שיש לנו כדי לעבוד: אנשים, כלים, תשתית."),
        ],
        apply=[
            "ב-Backlog יש **18 חבילות עבודה**, **67 משימות** ובסך הכול **157 Story Points**. חבילה אחת (B-14 תזכורות) היא **Stretch** – רק אם יישאר זמן.",
            "הדוגמה: **B-06 ייבוא JSON** כולל 6 משימות ו-16 SP. החלוקה: Backend (קריאה, בדיקה ושמירה בטוחה), Frontend (מסך ייבוא), Integration (חיבור), QA (בדיקת קובץ תקין וקובץ שבור).",
            "אילוצים: **זמן** – 8 שבועות, MVP בסוף שבוע 5; **תקציב** – מוגבל, כלים חינמיים; **זמינות** – 4 סטודנטים, כ-15 שעות בשבוע לכל אחד.",
            "משאבים: **4 חברי צוות**, כלי פיתוח, ותשתית ענן (Free tier).",
        ],
        points=[
            "האילוצים משפיעים על התוכנית: קודם עושים את עבודת ה-Must, ושומרים זמן חוצץ (Buffer) לעיכובים.",
            "חשוב להגיד: ההערכות (כ-2 שעות ל-Story Point) הן **הנחות תכנון, לא תוצאות שנמדדו**. נבדוק אותן אחרי השבועיים הראשונים.",
            "לא צריך להסביר את כל הטבלאות – מספיק המספרים הגדולים ודוגמה אחת.",
        ],
    ),
    3: dict(
        slides="שקף 4 (Product Roadmap)", time="כ-90 שניות",
        concepts=[
            ("Product Roadmap – מפת דרכים", "תמונה פשוטה של התוכנית על ציר זמן אחד: שלבים ואבני דרך בלבד, בלי משימות קטנות."),
            ("Milestone – אבן דרך", "נקודה חשובה בזמן שבה משהו מוכן (מוצג כיהלום)."),
            ("Buffer – חוצץ זמן", "זמן שמור בלי עבודה מתוכננת. הוא מגן על תאריך המסירה אם משהו מתעכב."),
            ("Pilot – פיילוט", "ניסוי קטן עם משתמשים אמיתיים כדי לקבל משוב לפני הגרסה הסופית."),
            ("למה MVP קודם?", "מקבלים מוצר עובד מוקדם, בודקים אותו עם משתמשים, לומדים ומשפרים. ואם יש עיכוב – הדברים החשובים כבר מוכנים."),
        ],
        apply=[
            "שבוע 1: **עיצוב** והקמת הכלים. עד שבוע 4: **בניית פיצ'רי ה-MVP**. אחר כך: **בדיקות קבלה של ה-MVP**.",
            "**מסירת ה-MVP** (אבן דרך M4) מתוכננת לשבוע 5, קצת לפני הדדליין בסוף שבוע 5. החוצץ שנשאר קטן (כ-0.2 שבוע).",
            "מיד אחרי המסירה: **פיילוט** עם כ-20 סטודנטים. בשבועות 6–7: דוח KPI, **תיקונים ושיפורים**. בסוף: **בדיקות סופיות**.",
            "**המוצר הסופי מוכן** (M7) לפני הדדליין בסוף שבוע 8, עם חוצץ של כחצי שבוע.",
        ],
        points=[
            "המפה מציגה את **המוקד העיקרי** של כל תקופה. בתוכנית המפורטת השלבים חופפים (למשל, הבנייה מתחילה כבר בשבוע 1).",
            "שתי אבני הדרך האדומות הן העיקר: MVP בסוף שבוע 5, מוצר סופי בסוף שבוע 8.",
            "אין תאריכים קלנדריים – רק שבועות. המשכים הם **הערכות תכנון**, לא תוצאות.",
        ],
    ),
    4: dict(
        slides="שקף 5 (מפת תלויות וסיכום)", time="כ-90 שניות",
        concepts=[
            ("Dependency – תלות", "קשר בין משימות: משימה אחת צריכה משימה אחרת לפניה כדי להתחיל או להסתיים."),
            ("עבודה במקביל", "משימות שלא תלויות זו בזו יכולות לרוץ באותו זמן. זה חוסך זמן."),
            ("Critical Path – נתיב קריטי", "שרשרת המשימות שאין לה זמן פנוי. אם אחת מהן מתעכבת – תאריך המסירה זז. במפה: החצים האדומים."),
            ("Buffer – חוצץ זמן", "זמן שמור שמגן על הדדליין. אם יש עיכוב קטן, החוצץ \"בולע\" אותו."),
            ("Should – פיצ'ר אופציונלי", "פיצ'ר רצוי אבל לא חובה. אם מאחרים – אפשר להוריד אותו בלי לחסום את המסירה."),
        ],
        apply=[
            "**במקביל**: בשבוע 1 מתחילים יחד עיצוב (B-01), תשתית (B-02) ופורמט הייבוא (B-06).",
            "**תלות** (הדוגמה בשקף): בדיקות הקבלה של ה-MVP (B-09.03, בדיקות AT-01 עד AT-18) חייבות להסתיים לפני אישור ומסירת ה-MVP (M4). אחריהן יש **חוצץ MVP** קטן עד סוף שבוע 5.",
            "החוצץ קטן, ולכן בודקים את קצב העבודה מוקדם (נקודת בקרה בסוף שבוע 2).",
            "**אופציונלי**: סינון, רישום הגשה וסיכום השלמה (B-13, B-15, B-16, Should) – אפשר להוריד אותם בלי לעכב את המסירה הסופית. תזכורות (B-14) הן Stretch.",
        ],
        points=[
            "ה-Roadmap אומר **מתי**; מפת התלויות אומרת **באיזה סדר**.",
            "לא צריך להסביר כל קופסה במפה – הצביעו על החצים האדומים ועל הדוגמה המוגדלת.",
            "**הסיכום**: PRD = המטרות; FRD = מה לבנות; מטריצת קבלה = איך מוכיחים שזה עובד; Backlog = העבודה, בתוך האילוצים והמשאבים; Roadmap ומפת תלויות = מתי ובאיזה סדר. ביחד – תוכנית אחת מתואמת.",
        ],
    ),
}


def build(n, g):
    o = [f"# Presenter {n} — מדריך הכנה בעברית", "", '<div dir="rtl">', "",
         f"**שקפים:** {g['slides']}  ", f"**זמן דיבור:** {g['time']}", "",
         "> המטרה: להבין את הרעיונות, לא לשנן. מספרים, שעות ותאריכים הם **הנחות תכנון** – לא תוצאות שנמדדו.", "",
         "## המושגים בעברית פשוטה", ""]
    o += [f"- **{a}** — {b}" for a, b in g["concepts"]]
    o += ["", "## איך זה מתבטא ב-Study Planner", ""] + [f"- {x}" for x in g["apply"]]
    o += ["", "## מה הכי חשוב להבין", ""] + [f"- {x}" for x in g["points"]]
    o += ["", "</div>", "", "## English speaking script", "",
          "_Same text as the PowerPoint speaker notes (from `Study_Planner_Presentation_Script.md`)._", "",
          english(n), ""]
    return "\n".join(o)


# ---------------- PDF (HTML printed with headless Chrome) ----------------
CSS = """
@page { size: A4; margin: 16mm 16mm 18mm 16mm; }
body { font-family: 'Noto Sans Hebrew', Arial, sans-serif; color: #1F2A3C; font-size: 11.5pt; line-height: 1.5; }
h1 { font-family: Cambria, 'Noto Serif Hebrew', serif; color: #1F3864; font-size: 22pt; margin: 0 0 4mm; }
h2 { color: #1F3864; font-size: 14pt; margin: 6mm 0 2mm; padding-bottom: 1mm; border-bottom: 1.5px solid #D5DAE3; }
h3 { color: #4E8AC8; font-size: 12pt; margin: 4mm 0 1.5mm; }
.meta { background: #F4F6FA; border-radius: 6px; padding: 3mm 4mm; margin-bottom: 3mm; }
.note { color: #5B6473; font-style: italic; margin: 2mm 0 0; }
ul { margin: 0; padding-inline-start: 6mm; } li { margin: 1mm 0; }
.rtl { direction: rtl; text-align: right; }
.script { direction: ltr; text-align: left; page-break-before: always; }
.script p { margin: 0 0 2.5mm; font-size: 12pt; }
.speech { border-left: 3px solid #4E8AC8; padding-left: 4mm; }
.transition { color: #A0521A; font-weight: bold; }
code { font-family: inherit; color: #5B6473; }
"""


def inline(t, rtl=False):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    if rtl:  # isolate English/number runs so they do not reorder the Hebrew around them
        t = re.sub(r"(?<![&#\w])([A-Za-z0-9][A-Za-z0-9 .+/–-]*[A-Za-z0-9])(?![\w;])", r"<bdi>\1</bdi>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return t


def script_html(n):
    out, para, in_speech = [], [], False

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()
    for line in english(n).splitlines():
        if line.startswith("#### "):
            flush()
            if in_speech:
                out.append("</div>"); in_speech = False
            out.append(f"<h3>{inline(line[5:])}</h3><div class='speech'>"); in_speech = True
        elif line.startswith(">"):
            txt = line[1:].strip()
            if txt:
                para.append(txt)
            else:
                flush()
        elif line.startswith("**Transition:**"):
            flush()
            out.append(f"<p class='transition'>{inline(line)}</p>")
    flush()
    if in_speech:
        out.append("</div>")
    return "\n".join(out)


def build_html(n, g):
    li = lambda items: "<ul>" + "".join(f"<li>{inline(x, True)}</li>" for x in items) + "</ul>"
    return f"""<!doctype html><html lang="he"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>Presenter {n} — מדריך הכנה בעברית</h1>
<div class="rtl">
<div class="meta"><b>שקפים:</b> {inline(g['slides'], True)}<br><b>זמן דיבור:</b> {inline(g['time'], True)}
<p class="note">המטרה: להבין את הרעיונות, לא לשנן. מספרים, שעות ותאריכים הם <b>הנחות תכנון</b> – לא תוצאות שנמדדו.</p></div>
<h2>המושגים בעברית פשוטה</h2>{li([f"**{a}** — {b}" for a, b in g["concepts"]])}
<h2>איך זה מתבטא ב-Study Planner</h2>{li(g["apply"])}
<h2>מה הכי חשוב להבין</h2>{li(g["points"])}
</div>
<div class="script"><h2>English speaking script</h2>
<p class="note">Same text as the PowerPoint speaker notes (from Study_Planner_Presentation_Script.md).</p>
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
        p = os.path.join(ROOT, f"Presenter_{n}_HE.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write(build(n, g))
        pdf = os.path.abspath(os.path.join(ROOT, f"Presenter_{n}_HE.pdf"))
        write_pdf(build_html(n, g), pdf)
        print("wrote", p, "and", pdf)

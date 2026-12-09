"""Builds MVP_Presenter_N_HE.md and .pdf: one combined file per presenter for the 5-minute MVP demo.

Each file has a Hebrew preparation guide (concepts, what to click, key messages, plan B) followed by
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
        "slot": "0:00–1:20 (כ-80 שניות)",
        "on_screen": "שקף 1 (כותרת והבעיה) ← דמו חי: הרשמה ודשבורד ריק",
        "tests": "AT-01, AT-18, AT-15",
        "goal": "להראות שאין חסם כניסה: תוך פחות מדקה הסטודנט בפנים, והפרטיות שלו מוגנת מהרגע הראשון.",
        "concepts": [
            ("MVP", "הגרסה הקטנה ביותר של המוצר שכבר נותנת ערך אמיתי. אצלנו: כל דרישות ה-Must של ה-FRD שסומנו MVP."),
            ("כניסה מדומה (Simulated authentication)", "החלטת PM (DEC-23): אין סיסמאות ואין מיילים אמיתיים. בוחרים חשבון דמו או יוצרים חשבון עם שם בדוי. ה-Sessions, ההגנה מ-CSRF והפרדת הנתונים בין משתמשים אמיתיים לגמרי."),
            ("מדיניות פרטיות (NFR-04)", "לפני שהחשבון נוצר, הסטודנט חייב לסמן \"I accept the Privacy Policy\". הקישור פותח חלון קופץ שמסביר מה נשמר ולמה. עד שמסמנים את התיבה ומזינים שם תקין, הכפתור Create simulated account מושבת (אפור). האירועים לא מכילים שמות קורסים או מטלות."),
            ("מבחן קבלה (AT)", "שורה במטריצת הקבלה: פעולה ותוצאה צפויה. AT-01 = הרשמה תקינה, AT-18 = הודעת פרטיות, AT-15 = תוכן הדשבורד ומצב ריק."),
            ("Empty state", "מסך ריק שמסביר מה לעשות עכשיו, במקום עמוד לבן. חלק מ-FR-04.1."),
        ],
        "steps": [
            "שקף 1 על המסך. מדברים כ-25 שניות על הבעיה.",
            "עוברים לדפדפן: דף הכניסה (`/signin`). מצביעים על הכותרת \"All your courses and deadlines in one place\".",
            "לוחצים **Create a simulated account** ומקלידים `Demo Student 7`. מצביעים על הכפתור האפור: הוא מושבת עד שמאשרים את המדיניות.",
            "לוחצים על הקישור **Privacy Policy**: מדיניות הפרטיות נפתחת בחלון קופץ, לפני שהחשבון קיים.",
            "לוחצים **Accept and close** (התיבה **I accept the Privacy Policy** מסומנת והכפתור הופך לכחול), ואז **Create simulated account**.",
            "הדשבורד הריק מופיע. מצביעים על הכפתור **Import JSON** ומעבירים את העכבר ל-Presenter 2.",
        ],
        "points": [
            "המסר: **אפס חסם כניסה**. שדה אחד, קליק אחד, והסטודנט בפנים.",
            "הכניסה המדומה היא **החלטה מודעת** (DEC-23), לא חוסר: לא אוספים פרטים אישיים אמיתיים במוצר אקדמי.",
            "הפרטיות מגיעה **לפני** החשבון: אי אפשר להירשם בלי לאשר את המדיניות. זה גם PRD (NFR-04) וגם אמון של המשתמש.",
            "כל פעולה שמראים היא **מבחן קבלה שעובר**. אומרים את מספר ה-AT בקול, בקצרה.",
        ],
        "plan_b": [
            "אם ההרשמה נכשלת או שהשרת לא עונה: \"הנה אותו שלב מהרצת הבדיקות שלנו\", ומציגים את צילום המסך המוכן.",
            "אם יש הודעת שגיאה על השם: מקלידים שם אחר עם אותיות ומספרים בלבד (בלי @).",
        ],
        "handover": "Presenter 2 will fill this semester in about ten seconds.",
    },
    2: {
        "title": "Always know what's next",
        "slot": "1:20–2:40 (כ-80 שניות)",
        "on_screen": "דמו חי: ייבוא ← דשבורד ← השלמה ← עריכה ← ייבוא חוזר ← קובץ שבור",
        "tests": "AT-09, AT-16, AT-14, AT-10",
        "goal": "להראות את ערך הליבה: סמסטר שלם נכנס בקליק, והדשבורד אומר לסטודנט מה לעשות עכשיו, בלי לאבד את מה שהוא ערך.",
        "concepts": [
            ("ייבוא JSON (FR-02.3)", "תוסף הדפדפן של Study Planner מייצא קורסים, פרקים ומטלות לקובץ JSON (schema v1). האפליקציה מייבאת אותו."),
            ("תצוגה מקדימה (Preview)", "אחרי שבוחרים קובץ נפתח חלון קופץ שמראה מה ייובא: כל קורס נפתח ונסגר ומציג את הפרקים והמטלות שלו, ולכל פריט תגית: New, Up to date, Keeps your edits. ליד כל קורס, פרק ומטלה יש כפתור Exclude שמוציא אותו מהייבוא (הפס בצד הופך לאדום). שום דבר לא נשמר עד שלוחצים Import, ו-Cancel סוגר בלי לשנות כלום."),
            ("ייבוא חוזר בלי כפילויות", "ייבוא של אותו קובץ שוב לא יוצר כפילויות ושומר עריכות של המשתמש (\"kept with your edits\"). זה AT-09. פריט שהמשתמש מחק לא חוזר."),
            ("סדר עדיפויות (FR-04.2)", "באיחור ← הקרוב ביותר בזמן ← בלי תאריך ← הושלמו. הפריט הדחוף ביותר מסומן **Next up**. החלטת PM Q5 (DEC-22). זה AT-16."),
            ("השלמה ≠ הגשה (FR-03.3)", "סימון Complete אומר שהסטודנט סיים. זו לא הגשה (PRD §7). רישום הגשה הוא פיצ'ר Should לגרסה הסופית."),
            ("קובץ לא תקין (AT-10)", "קובץ שבור או בגרסה לא נכונה מקבל הודעת שגיאה ברורה, ושום דבר בחשבון לא משתנה."),
        ],
        "steps": [
            "בדשבורד הריק לוחצים **Import JSON** ← **Choose a JSON file** ← `sample-import.json`. נפתח חלון התצוגה המקדימה.",
            "מצביעים על **2 courses · 3 sections · 5 assignments**, פותחים את הקורס **Data Structures** ומראים את הפרקים והמטלות שלו. לוחצים **Import**.",
            "בסיכום (**Import finished**) לוחצים **Go to the dashboard**.",
            "מצביעים על **Next up** (\"Read chapter 2\") ועל הסדר לפי תאריך.",
            "לוחצים **Complete** על הפריט העליון. הוא עובר ל-Completed, ו-**Lab 1** הופך ל-Next up.",
            "לוחצים על **Homework 1: write a PRD outline** ומשנים את הכותרת ל-`Homework 1: PRD outline (draft 2)` ← **Save assignment**.",
            "**מעתיקים את כתובת עמוד הקורס** משורת הכתובת (Presenter 3 צריך אותה).",
            "**Import** ← **Choose a JSON file** ← אותו קובץ `sample-import.json`. בתצוגה המקדימה מצביעים על **This file adds nothing new** ועל התגית **Keeps your edits** של שיעורי הבית. לוחצים **Import**.",
            "**Choose a JSON file** ← `invalid-wrong-version.json`. השגיאה מופיעה מיד, בלי תצוגה מקדימה. מצביעים על **The file was not imported / Nothing in your account was changed**.",
            "מעבירים את העכבר ל-Presenter 3.",
        ],
        "points": [
            "המסר: **הדשבורד עונה על שאלה אחת: מה עושים עכשיו?** זה הערך המרכזי של המוצר (PRD FR-04).",
            "הייבוא החוזר הוא ה\"וואו\" הטכני: אפשר לסנכרן כל שבוע **בלי כפילויות ובלי לאבד עריכות**.",
            "ייבוא מהיר מקדם את יעד הפיילוט **PT-1**: לפחות 80% יוצרים או מייבאים קורס.",
            "**חוק זמן:** אם בשעון 2:40 עוד לא הגעתם לקובץ השבור, מדלגים עליו (AT-10) ומעבירים מיד.",
        ],
        "plan_b": [
            "אם בורר הקבצים לא מוצא את הקובץ: פותחים **Paste the JSON instead**, מדביקים את התוכן ולוחצים **Preview import**. אפשר גם לגרור את הקובץ לאזור ה-Drop.",
            "אם שכחתם להעתיק את כתובת הקורס: Presenter 3 פותח `/courses/1` (קורס של Demo Student A), וגם הוא מחזיר Not found.",
        ],
        "handover": "Presenter 3 will show why students can trust this with their data.",
    },
    3: {
        "title": "Trust and measurement",
        "slot": "2:40–5:00 (כ-140 שניות)",
        "on_screen": "דמו חי: Demo Student B ← בידוד חשבונות ← טרמינל `npm run events` ← שקף 2 (תוצאות) וסיום",
        "tests": "AT-16, AT-06, AT-17, AT-18",
        "goal": "להראות שאפשר לסמוך על המוצר: הנתונים של כל סטודנט שלו בלבד, והמדידה בודקת ערך אמיתי בלי לקרוא את התוכן. אחר כך לסגור עם הוכחות ועם הצעד הבא.",
        "concepts": [
            ("בידוד חשבונות (FR-01.4, AT-06)", "כל שאילתה מסוננת לפי המשתמש המחובר. משתמש אחר שפותח קישור לקורס שלא שלו מקבל **Not found**, כך שאפילו לא ברור שהקורס קיים."),
            ("פעולה משמעותית (A-09)", "פעולה אקדמית אמיתית: יצירה או ייבוא של קורס, יצירה, עריכה או מחיקה של פרק או מטלה, השלמה ופתיחה מחדש. גלישה בין עמודים לא נספרת."),
            ("מזהה פסאודונימי", "במקום מזהה המשתמש נשמר HMAC עם salt. אי אפשר לדעת מי הסטודנט, ואין באירועים שמות קורסים או מטלות (AT-17, AT-18)."),
            ("KPIs", "KPI-01 הרשמות, KPI-02 שימור (חזרה אחרי 4 שבועות), KPI-04 פעולות משמעותיות למשתמש פעיל. כולם מחושבים מהאירועים."),
            ("שער ה-MVP (MVP gate)", "ה-MVP מתקבל רק אם כל 18 מבחני החובה (AT-01 עד AT-18) עוברים ואין באג קריטי. **התנאי הזה מתקיים.**"),
            ("יעדי פיילוט", "כ-20 סטודנטים. PT-1: לפחות 80% יוצרים או מייבאים קורס. PT-2: לפחות 60% חוזרים ומבצעים פעולה משמעותית בשבוע הרביעי."),
        ],
        "steps": [
            "לוחצים **Sign out** ← **Continue** ליד **Demo Student B**.",
            "מצביעים על **Problem set 1**: באיחור, באדום ובראש הרשימה (AT-16).",
            "מדביקים בשורת הכתובת את הכתובת ש-Presenter 2 העתיק ← Enter. מצביעים על **Not found** (AT-06).",
            "עוברים לטרמינל ומריצים `npm run events` (הפקודה כבר מוקלדת). מצביעים על עמודות **actor** (מזהה פסאודונימי), **type** ו-**meaningful**, ועל כך שאין שמות.",
            "עוברים ל**שקף 2**: 18/18, 69 בדיקות, 0 בעיות נגישות, 6 ms.",
            "מסיימים במשפט הסיום ובתודה. לא מוסיפים \"זהו\" או \"יש שאלות?\".",
        ],
        "points": [
            "המסר: **אמון ומדידה**. הנתונים של כל סטודנט שלו, ואנחנו מודדים ערך, לא זמן מסך. זה העיקרון המנחה של ה-PRD (§10).",
            "המספרים בשקף 2 הם **תוצאות מדודות** מהרצת הבדיקות, לא הנחות תכנון.",
            "\"Next\" = פיילוט, אחריו דוח KPI (FR-05.2) ורישום הגשות (FR-03.4, KPI-06).",
            "יש לכם הכי הרבה זמן (2:20). אם מאחרים, מקצרים את הטרמינל לשתי שניות ועוברים לשקף.",
        ],
        "plan_b": [
            "אם אין טרמינל או שהפקודה נכשלת: מציגים צילום מסך של טבלת האירועים.",
            "אם Demo Student B לא מראה פריט באיחור, כי ה-seed לא הורץ היום: אומרים \"here an item would be overdue\" וממשיכים. אל תתקנו על הבמה.",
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
         f"**הזמן שלך:** {g['slot']}  ",
         f"**מה על המסך:** {g['on_screen']}  ",
         f"**מבחני קבלה שמוצגים:** {g['tests']}", "",
         f"> **המטרה:** {g['goal']}", "",
         "> להבין את הרעיונות, לא לשנן. מילים מודגשות בתסריט הן רגע להצביע על המסך.", "",
         "## המושגים בעברית פשוטה", ""]
    o += [f"- **{a}** — {b}" for a, b in g["concepts"]]
    o += ["", "## מה עושים על המסך (לפי הסדר)", ""]
    o += [f"{i}. {s}" for i, s in enumerate(g["steps"], 1)]
    o += ["", "## מה הכי חשוב להעביר", ""] + [f"- {p}" for p in g["points"]]
    o += ["", "## אם משהו משתבש (Plan B)", ""] + [f"- {p}" for p in g["plan_b"]]
    if g["handover"]:
        o += ["", f"**משפט המעבר (באנגלית, בזמן שהבא בתור לוקח את העכבר):** \"{g['handover']}\""]
    o += ["", "</div>", "", "---", "", "## English speaking script", "",
          "_Lines that start with `>` are spoken; *[brackets]* are actions. Source: `MVP_Demo_Presentation.md`, section 5._",
          "", english(n), ""]
    return "\n".join(o)


# ---------------- PDF ----------------
CSS = """
@page { size: A4; margin: 15mm 16mm 16mm 16mm; }
body { font-family: 'Noto Sans Hebrew', 'Noto Sans', Arial, sans-serif; color: #172033; font-size: 11pt; line-height: 1.5; }
h1 { color: #3446c4; font-size: 20pt; margin: 0 0 3mm; }
h2 { color: #172033; font-size: 13.5pt; margin: 5mm 0 2mm; padding-bottom: 1mm; border-bottom: 1.5px solid #e2e6ee; }
h3 { color: #3446c4; font-size: 12pt; margin: 4mm 0 1.5mm; }
.meta { background: #eef0fd; border-radius: 8px; padding: 3mm 4mm; margin-bottom: 3mm; }
.goal { background: #fff6e6; border-radius: 8px; padding: 2.5mm 4mm; margin: 2mm 0; }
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
    li = lambda items, tag="ul": f"<{tag}>" + "".join(f"<li>{inline(x, True)}</li>" for x in items) + f"</{tag}>"
    handover = (f"<p><b>משפט המעבר:</b> <span dir='ltr'>\"{g['handover']}\"</span></p>" if g["handover"] else "")
    return f"""<!doctype html><html lang="he"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1 dir="ltr">MVP Demo — Presenter {n}: {g['title']}</h1>
<div class="rtl">
<div class="meta"><b>הזמן שלך:</b> {inline(g['slot'], True)}<br><b>מה על המסך:</b> {inline(g['on_screen'], True)}<br>
<b>מבחני קבלה שמוצגים:</b> {inline(g['tests'], True)}</div>
<div class="goal"><b>המטרה:</b> {inline(g['goal'], True)}</div>
<p class="note">להבין את הרעיונות, לא לשנן. מילים מודגשות בתסריט הן רגע להצביע על המסך.</p>
<h2>המושגים בעברית פשוטה</h2>{li([f"**{a}** — {b}" for a, b in g["concepts"]])}
<h2>מה עושים על המסך (לפי הסדר)</h2>{li(g["steps"], "ol")}
<h2>מה הכי חשוב להעביר</h2>{li(g["points"])}
<h2>אם משהו משתבש (Plan B)</h2>{li(g["plan_b"])}
{handover}
</div>
<div class="script"><h2>English speaking script</h2>
<p class="note">Spoken lines in plain text; actions in grey italics. Source: MVP_Demo_Presentation.md, section 5.</p>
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

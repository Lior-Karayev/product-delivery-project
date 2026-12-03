#!/usr/bin/env python3
"""Generate Presenter_1_HE.md ... Presenter_4_HE.md.

Each guide = Hebrew explanation (written below) + the presenter's English speaking
text, copied verbatim from Study_Planner_Presentation_Script.md so both stay in sync.
Usage: python3 make_presenter_guides.py
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCRIPT = open(os.path.join(ROOT, "Study_Planner_Presentation_Script.md"), encoding="utf-8").read()


def english_blocks(presenter):
    """Return the '#### Slide' blocks (heading + quoted speech + transition) of one presenter."""
    sec = re.split(r"^## ", SCRIPT, flags=re.M)
    body = next(s for s in sec if s.startswith(f"Presenter {presenter} "))
    body = body.split("### Hebrew explanation")[0]
    lines = body.splitlines()[1:]
    return "\n".join(lines).strip()


GUIDES = {
    1: dict(
        slides="1–3", topics="פתיחה, שרשרת המסמכים, מסמך הדרישות (FRD)",
        handover="Presenter 2",
        onslide=[
            "**שקף 1 – פתיחה:** שם המוצר, חמשת הנושאים, תווית \"Proposed academic baseline v2\" ופס של 8 שבועות עם אבני דרך בסוף שבוע 5 ובסוף שבוע 8.",
            "**שקף 2 – שרשרת המסמכים:** חמישה כרטיסים מחוברים בחצים. כל כרטיס עונה על שאלה אחת ומציג מספר מרכזי (12 דרישות, 15 בדיקות, 66 משימות, 8 אילוצים, 8 שבועות). למטה – \"חוט העקיבות\": FR-04 → AT-06·AT-07 → B-06 → T07 → M4.",
            "**שקף 3 – FRD:** 12 אריחים צבעוניים (ירוק = Must, סגול = Should, אפור = Could) וארבע דרישות לדוגמה בניסוח המקורי של ה-FRD.",
        ],
        concepts=[
            ("FRD – Functional Requirements Document", "מסמך שמתאר מה המערכת צריכה לעשות (ולא איך). כל דרישה כתובה כהתנהגות שאפשר לראות ולבדוק."),
            ("MoSCoW", "שיטת תעדוף: Must = חובה, Should = רצוי, Could = נחמד שיהיה, Won't = לא עכשיו. אצלנו: 8 Must, 3 Should, 1 Could."),
            ("MVP", "הגרסה המינימלית שעדיין נותנת ערך אמיתי. אצלנו ה-MVP = כל דרישות ה-Must (FR-01 עד FR-08), ומועד המסירה הוא סוף שבוע 5."),
            ("Traceability – עקיבות", "קישור בין המסמכים בעזרת מזהים: FR (דרישה) → AT (בדיקה) → B (משימה) → T (חבילת עבודה בגאנט) → M (אבן דרך). כך אפשר לוודא שלכל דרישה יש בדיקה, עבודה ותאריך."),
            ("Proposed baseline – בסיס מוצע", "זו תוכנית לימודית. כל המספרים הם הערכות ולא תוצאות אמיתיות."),
        ],
        decisions=[
            "בחרנו ב-**FR-04 (ייבוא אקדמי)** כדוגמה שעוברת לאורך כל המצגת: זו חבילת העבודה הגדולה ביותר (21 SP), היא על הנתיב הקריטי, ויש לה גם בדיקה חיובית (AT-06) וגם שלילית (AT-07).",
            "**FR-12 (המלצות אישיות)** היא Could ולכן נדחתה – היא לא נכנסת ל-8 השבועות.",
            "ב-FR-03 תאריך היעד יכול להיות ריק – ולכן ב-FR-07 יש קבוצה של משימות \"בלי תאריך\" שמופיעות אחרונות.",
        ],
        qa=[
            ("Why is FR-10 not in the MVP?", "It is a Should requirement. The MVP includes only the eight Must requirements, so reminders come after the MVP.", "תזכורות הן Should, ולכן הן אחרי ה-MVP."),
            ("Why only one import source?", "To keep the scope small and realistic for eight weeks. This is also constraint C-04.", "כדי לשמור על היקף קטן ומציאותי. זה גם אילוץ C-04."),
            ("Is this product already built?", "No. This is a proposed planning baseline for the course, not a development commitment.", "לא. זו תוכנית לימודית בלבד."),
        ],
        tips="דבר/י לאט בשקף 2 – הוא \"מפת הדרכים\" של כל המצגת. הצביע/י על חוט העקיבות בתחתית השקף כשאת/ה אומר/ת FR-04.",
    ),
    2: dict(
        slides="4–6", topics="מטריצת קבלה, Backlog מפורט, דוגמה לפירוק חבילת עבודה",
        handover="Presenter 3",
        onslide=[
            "**שקף 4 – Acceptance Matrix:** ארבעה כרטיסי בדיקה (AT-02, AT-06, AT-07, AT-10), בכל אחד: פעולה ותוצאה צפויה. מימין – לוח \"MVP gate\" כחול.",
            "**שקף 5 – Backlog מפורט:** שלושה מספרים גדולים (18 חבילות, 66 משימות, 158 SP) וגרף עמודות של Story Points לפי תחום.",
            "**שקף 6 – דוגמה B-06:** תרשים זרימה של שש משימות הבת של ייבוא אקדמי, צבועות לפי תחום (Product, Backend, Frontend, Integration, QA), עם חצים שמראים סדר.",
        ],
        concepts=[
            ("Acceptance Matrix – מטריצת קבלה", "לכל דרישה יש בדיקה עם תרחיש, פעולה ותוצאה צפויה. כך יודעים בצורה ברורה מתי דרישה עובדת."),
            ("Negative test – בדיקה שלילית", "בדיקה של מצב שגוי: סיסמה לא נכונה (AT-02) או קובץ שבור (AT-07). המערכת צריכה להגיב נכון גם כשמשהו משתבש."),
            ("MVP gate – שער MVP", "ה-MVP מתקבל רק אם כל 11 הבדיקות המחייבות (AT-01 עד AT-11) עוברות ואין תקלות קריטיות. כרגע כל הבדיקות במצב Not Tested."),
            ("Work package / child task – חבילת עבודה / משימת בת", "B-06 היא חבילת עבודה; B-06.01 עד B-06.06 הן משימות הבת שלה. ב-Backlog יש 18 חבילות ו-66 משימות בת."),
            ("Story Points", "יחידת הערכה יחסית של גודל ומורכבות – לא שעות. אחרי הפירוק ההערכה עלתה מ-94 ל-158 SP, כי מגלים עבודה שלא נראתה ברמה הכללית."),
            ("Definition of Done", "התנאי שמגדיר שמשימה הסתיימה. לדוגמה B-06.03: \"ייבוא חוזר לא יוצר כפילויות\"."),
            ("Predecessor – משימה קודמת", "משימה שחייבת להסתיים לפני שמשימה אחרת מתחילה. למשל B-06.02 (parsing) מחכה ל-B-06.01 (הגדרת הפורמט)."),
        ],
        decisions=[
            "כל פיצ'ר מפורק ל-**Frontend, Backend, Integration ו-QA** – כך לכל חלק יש בעלים ברור, ובדיקות מתוכננות מההתחלה ולא בסוף.",
            "ב-B-06 משימת המוצר (הגדרת פורמט הייבוא) היא הראשונה, כי בלי פורמט ידוע אי אפשר לבנות parsing (קשור לאילוץ C-04).",
            "Frontend ו-Backend עובדים **במקביל**, ו-Integration מחבר אותם – זה מקצר את הזמן.",
            "B-13 (המלצות, Could, 12 SP) נדחתה ולא תוזמנה.",
        ],
        qa=[
            ("Why did the estimate grow from 94 to 158 story points?", "When we broke each package into smaller tasks, we found more work, for example integration and QA tasks for every feature.", "בפירוק לפרטים מגלים עוד עבודה, למשל משימות אינטגרציה ובדיקות לכל פיצ'ר."),
            ("Why are all tests 'Not Tested'?", "Because this is a plan. Tests are executed during MVP acceptance testing in Week 4 (T10).", "כי זו תוכנית. הבדיקות יבוצעו בשבוע 4."),
            ("What does a critical defect mean for the MVP?", "If one remains, the MVP gate is not passed, even if the tests ran.", "אם נשארה תקלה קריטית – ה-MVP לא עובר את השער."),
        ],
        tips="בשקף 6 עקוב/עקבי עם היד אחרי החצים משמאל לימין. סיים/י במשפט על AT-06 ו-AT-07 – זה מחבר בחזרה לשקף 4.",
    ),
    3: dict(
        slides="7–9", topics="אילוצים, משאבים, Product Roadmap",
        handover="Presenter 4",
        onslide=[
            "**שקף 7 – אילוצים:** שישה כרטיסים (C-01 עד C-06). בכל כרטיס: האילוץ ו\"תגובת התוכנית\" בירוק. C-07 ו-C-08 בשורה בתחתית.",
            "**שקף 8 – משאבים:** ארבעה חברי צוות עם תפקיד ושעות מתוכננות; גרף שעות צוות לפי שבוע (ראש הציר = 60 שעות קיבולת); תיבה כתומה עם הנחת ההערכה.",
            "**שקף 9 – Roadmap:** ציר זמן אחד של 8 שבועות, ארבעה שלבים, שבע אבני דרך, ושני שערים באדום: MVP בסוף שבוע 5 ומסירה סופית בסוף שבוע 8.",
        ],
        concepts=[
            ("Constraint – אילוץ", "מגבלה שהפרויקט חייב לעבוד בתוכה: זמן, אנשים, תקציב, מערכות חיצוניות, פרטיות, פיילוט. לכל אילוץ יש תגובה בתוכנית."),
            ("Resource – משאב", "מה שעומד לרשותנו: 4 חברי צוות, כלים (GitHub, כלי פיתוח, AI), תשתית ענן חינמית, מתנדבים לפיילוט, המרצה."),
            ("Capacity – קיבולת", "כמה שעות זמינות. ההנחה: 15 שעות לאדם בשבוע → 60 שעות לצוות בשבוע → 480 שעות בסך הכול."),
            ("Estimation assumption – הנחת הערכה", "1 Story Point ≈ 1.5 שעות. זו הנחה (A11), לא מדידה. נבדוק אותה אחרי שבועות 1–2; אם היא שגויה – נוריד פיצ'רים מסוג Should."),
            ("Product Roadmap", "תמונה ברמה גבוהה: שלבים ואבני דרך בלבד, בלי משימות, בעלים או Story Points. מראה מה ומתי – לא איך."),
            ("Buffer – חוצץ זמן", "זמן שמור בלי עבודה מתוכננת שמגן על תאריך יעד. בסך הכול 2 שבועות: חוצץ MVP (שבוע 5), חוצץ מזין (W7b) וחוצץ פרויקט (W8b)."),
        ],
        decisions=[
            "**שבוע 5 כמעט ריק בכוונה** (3 שעות בלבד) – זה חוצץ ה-MVP שמגן על המסירה בסוף שבוע 5.",
            "בגלל **C-04** (מקור ייבוא אחד) – הגדרת פורמט הייבוא (B-06.01) מתוזמנת כבר בשבוע 1.",
            "בגלל **C-05** (פרטיות) – כל חשבון מבודד, ונבדק ב-AT-02 וב-AT-09.",
            "סך השעות של הצוות נמוך מהקיבולת בכל שבוע, אבל **חלק מהחברים מגיעים ל-100% בשבוע מסוים** – לכן בודקים עומס כל שבוע.",
            "חלוקת התפקידים והשעות היא **הצעה** שהצוות צריך לאשר (C-02).",
        ],
        qa=[
            ("What if one story point takes more than 1.5 hours?", "We check it after Weeks 1–2. If it is higher, we first use the buffers and then remove Should features, starting with reminders.", "נבדוק אחרי שבועיים. אם זה יותר – נשתמש בחוצצים ואז נוריד פיצ'רים מסוג Should."),
            ("Why is week five almost empty?", "It is the MVP buffer. It protects the MVP delivery at the end of week five.", "זה חוצץ ה-MVP שמגן על תאריך המסירה."),
            ("Why is the roadmap so simple?", "On purpose. It is for a quick overview. The details are in the Gantt Chart and the Dependency Map.", "בכוונה – זו סקירה מהירה, הפרטים בגאנט ובמפת התלויות."),
        ],
        tips="בשקף 8 אמור/אמרי בבירור את המילה assumption – חשוב שהמרצה ישמע שאלה הערכות ולא תוצאות. בשקף 9 הצביע/י על שני השערים האדומים.",
    ),
    4: dict(
        slides="10–12", topics="תרשים גאנט, מפת תלויות, עקיבות מקצה לקצה וסיום",
        handover="שאלות מהקהל",
        onslide=[
            "**שקף 10 – Gantt:** תרשים הגאנט הקיים (17 חבילות עבודה + 2 אבני מסירה על רשת של חצאי שבועות) וארבעה נתונים מימין: 17 חבילות, 17/19 על הנתיב הקריטי, 2 שבועות חוצץ, 7 אבני דרך.",
            "**שקף 11 – Dependency Map:** מפת התלויות המלאה, הגדלה של שער ה-MVP (T10 → חוצץ → T11) ושלושה נתונים: 46 קשרים, אדום = שרשרת קריטית, T14–T16 ניתנים להסרה.",
            "**שקף 12 – עקיבות וסיום:** שרשרת של שישה צעדים: FR-04 → AT-06·AT-07 → B-06 → T07 → T10 → M4, ואז \"Thank you — questions?\".",
        ],
        concepts=[
            ("Gantt Chart", "טבלה עם ציר זמן: כל שורה היא חבילת עבודה וכל פס מראה מתי היא מתבצעת. אצלנו כל שבוע מחולק לחצי a (שני–רביעי בצהריים) וחצי b (רביעי בצהריים–שישי)."),
            ("Critical Path – נתיב קריטי", "שרשרת המשימות שאין לה זמן פנוי (Float = 0). עיכוב בה מעכב את המסירה. אצלנו 17 מתוך 19 פריטים קריטיים – לכן אנחנו מגינים עליהם בחוצצים."),
            ("Float – מרווח", "כמה אפשר לאחר משימה בלי לעכב את הפרויקט. רק ל-T14 ול-T16 יש מרווח (חצי שבוע)."),
            ("Dependency types – סוגי תלות", "FS (Finish-to-Start): מתחילים אחרי שהקודמת נגמרת. SS (Start-to-Start): מתחילים אחרי שהקודמת התחילה. FF (Finish-to-Finish): מסיימים אחרי שהקודמת הסתיימה. יש לנו 18 FS, ‏16 SS, ‏12 FF."),
            ("Lag – השהיה", "\"SS+0.5w\" אומר: להתחיל חצי שבוע אחרי שהמשימה הקודמת התחילה."),
            ("Descoping – הורדת היקף", "T14–T16 (פיצ'רים מסוג Should) מסומנים כניתנים להסרה. אם נאחר – נוריד אותם, והמסירה הסופית לא תזוז."),
        ],
        decisions=[
            "תכנון ברזולוציה של **חצי שבוע** (DEC-01) – מאפשר לתזמן 66 משימות קטנות בצורה מדויקת.",
            "**שלושה חוצצים** (סה\"כ 2 שבועות) במקום מרווח בכל משימה – כי כמעט הכול על הנתיב הקריטי.",
            "**הפיילוט מתחיל רק אחרי מסירת ה-MVP** (DEC-13) – כדי שהמשתמשים יבדקו את המוצר האמיתי.",
            "סדר הורדת ההיקף המוצע אם יש עיכוב: T15 (תזכורות) → T16 (סינון) → T14 (התקדמות).",
        ],
        qa=[
            ("Why are almost all tasks critical?", "The work packages are strongly connected, so there is little free time. That is why we protect the deadlines with three buffers.", "המשימות מחוברות חזק, ולכן אין הרבה זמן פנוי. בגלל זה יש שלושה חוצצים."),
            ("What happens if the MVP is late?", "First we use the MVP buffer in week five. If that is not enough, we escalate and remove Should features.", "קודם משתמשים בחוצץ של שבוע 5, ואם לא מספיק – מורידים פיצ'רים מסוג Should."),
            ("Why do the Gantt dates say 2027?", "The start date is a placeholder in the plan. We plan in weeks, and the dates update automatically when the real start date is set.", "תאריך ההתחלה הוא זמני; התאריכים מתעדכנים אוטומטית."),
        ],
        tips="בשקף 11 הצביע/י על ההגדלה (zoom) – קשה לקרוא את המפה המלאה מרחוק. בשקף 12 אמור/אמרי את המזהים לאט, ובסוף הזמן/י שאלות.",
    ),
}


def render(n, g):
    out = []
    out.append(f"# Presenter {n} — מדריך הכנה בעברית")
    out.append("")
    out.append("<div dir=\"rtl\">")
    out.append("")
    out.append(f"**שקפים:** {g['slides']} · **זמן:** כ-2.5 דקות · **נושאים:** {g['topics']} · **מעבר אל:** {g['handover']}")
    out.append("")
    out.append("> חשוב לזכור: זו **תוכנית מוצעת (proposed baseline)** לצורך הקורס. מספרים, שעות ותאריכים הם **הערכות** – לא תוצאות שנמדדו.")
    out.append("")
    out.append("## מה רואים בשקפים שלי")
    out.append("")
    out += [f"- {x}" for x in g["onslide"]]
    out.append("")
    out.append("## המושגים – בעברית פשוטה")
    out.append("")
    for term, expl in g["concepts"]:
        out.append(f"- **{term}** — {expl}")
    out.append("")
    out.append("## החלטות של הפרויקט שכדאי להבין")
    out.append("")
    out += [f"- {x}" for x in g["decisions"]]
    out.append("")
    out.append("## שאלות אפשריות מהקהל")
    out.append("")
    out.append("</div>")
    out.append("")
    for q, a, he in g["qa"]:
        out.append(f"- **Q:** {q}  ")
        out.append(f"  **A:** {a}  ")
        out.append(f"  <span dir=\"rtl\">({he})</span>")
    out.append("")
    out.append("<div dir=\"rtl\">")
    out.append("")
    out.append("## טיפ להצגה")
    out.append("")
    out.append(g["tips"])
    out.append("")
    out.append("</div>")
    out.append("")
    out.append("---")
    out.append("")
    out.append("## English speaking text (same as the script and the speaker notes)")
    out.append("")
    out.append(english_blocks(n))
    out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    for n, g in GUIDES.items():
        p = os.path.join(ROOT, f"Presenter_{n}_HE.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write(render(n, g))
        print("wrote", p)

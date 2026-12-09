# MVP Demo — Presenter 3: Trust and measurement

<div dir="rtl">

**הזמן שלך:** 2:40–5:00 (כ-140 שניות)  
**מה על המסך:** דמו חי: Demo Student B ← בידוד חשבונות ← טרמינל `npm run events` ← שקף 2 (תוצאות) וסיום  
**מבחני קבלה שמוצגים:** AT-16, AT-06, AT-17, AT-18

> **המטרה:** להראות שאפשר לסמוך על המוצר: הנתונים של כל סטודנט שלו בלבד, והמדידה בודקת ערך אמיתי בלי לקרוא את התוכן. אחר כך לסגור עם הוכחות ועם הצעד הבא.

> להבין את הרעיונות, לא לשנן. מילים מודגשות בתסריט הן רגע להצביע על המסך.

## המושגים בעברית פשוטה

- **בידוד חשבונות (FR-01.4, AT-06)** — כל שאילתה מסוננת לפי המשתמש המחובר. משתמש אחר שפותח קישור לקורס שלא שלו מקבל **Not found**, כך שאפילו לא ברור שהקורס קיים.
- **פעולה משמעותית (A-09)** — פעולה אקדמית אמיתית: יצירה או ייבוא של קורס, יצירה, עריכה או מחיקה של פרק או מטלה, השלמה ופתיחה מחדש. גלישה בין עמודים לא נספרת.
- **מזהה פסאודונימי** — במקום מזהה המשתמש נשמר HMAC עם salt. אי אפשר לדעת מי הסטודנט, ואין באירועים שמות קורסים או מטלות (AT-17, AT-18).
- **KPIs** — KPI-01 הרשמות, KPI-02 שימור (חזרה אחרי 4 שבועות), KPI-04 פעולות משמעותיות למשתמש פעיל. כולם מחושבים מהאירועים.
- **שער ה-MVP (MVP gate)** — ה-MVP מתקבל רק אם כל 18 מבחני החובה (AT-01 עד AT-18) עוברים ואין באג קריטי. **התנאי הזה מתקיים.**
- **יעדי פיילוט** — כ-20 סטודנטים. PT-1: לפחות 80% יוצרים או מייבאים קורס. PT-2: לפחות 60% חוזרים ומבצעים פעולה משמעותית בשבוע הרביעי.

## מה עושים על המסך (לפי הסדר)

1. לוחצים **Sign out** ← **Continue** ליד **Demo Student B**.
2. מצביעים על **Problem set 1**: באיחור, באדום ובראש הרשימה (AT-16).
3. מדביקים בשורת הכתובת את הכתובת ש-Presenter 2 העתיק ← Enter. מצביעים על **Not found** (AT-06).
4. עוברים לטרמינל ומריצים `npm run events` (הפקודה כבר מוקלדת). מצביעים על עמודות **actor** (מזהה פסאודונימי), **type** ו-**meaningful**, ועל כך שאין שמות.
5. עוברים ל**שקף 2**: 18/18, 69 בדיקות, 0 בעיות נגישות, 6 ms.
6. מסיימים במשפט הסיום ובתודה. לא מוסיפים "זהו" או "יש שאלות?".

## מה הכי חשוב להעביר

- המסר: **אמון ומדידה**. הנתונים של כל סטודנט שלו, ואנחנו מודדים ערך, לא זמן מסך. זה העיקרון המנחה של ה-PRD (§10).
- המספרים בשקף 2 הם **תוצאות מדודות** מהרצת הבדיקות, לא הנחות תכנון.
- "Next" = פיילוט, אחריו דוח KPI (FR-05.2) ורישום הגשות (FR-03.4, KPI-06).
- יש לכם הכי הרבה זמן (2:20). אם מאחרים, מקצרים את הטרמינל לשתי שניות ועוברים לשקף.

## אם משהו משתבש (Plan B)

- אם אין טרמינל או שהפקודה נכשלת: מציגים צילום מסך של טבלת האירועים.
- אם Demo Student B לא מראה פריט באיחור, כי ה-seed לא הורץ היום: אומרים "here an item would be overdue" וממשיכים. אל תתקנו על הבמה.

</div>

---

## English speaking script

_Lines that start with `>` are spoken; *[brackets]* are actions. Source: `MVP_Demo_Presentation.md`, section 5._

*[Click **Sign out** → **Continue** as **Demo Student B**.]*

> I'm now a different student. Look at the top: an **overdue** problem set, in red, ranked first. The ranking works for everyone (**AT-16**).

*[Paste Presenter 2's course URL into the address bar → Enter.]*

> This is Presenter 2's course link. As another user, I get **"Not found"**. Every query is filtered by the owner, so I can't even tell that the course exists. That's **account isolation**, **AT-06**.

*[Switch to the terminal and run `npm run events`.]*

> Finally, measurement. The PRD says: measure how well we help students, **not how much time they spend** on the site. So we log **meaningful actions**: importing, creating, completing. Each event has a **pseudonymous ID** and **no content**: no course names, no titles (**AT-17**, **AT-18**). Page views aren't counted. These events feed our KPIs: registrations, retention and engagement.

*[Switch to Slide 2.]*

> So what do we have? **Eighteen out of eighteen** MVP acceptance tests pass, which means our MVP gate is met. **Sixty-nine** automated tests, **no serious accessibility issues** on desktop and mobile, and a dashboard with two hundred assignments loads in **six milliseconds**.
>
> Next is a pilot with about twenty students. Our targets: **eighty percent** create or import a course, and **sixty percent** come back in week four. After that we build the KPI report and the submission record.
>
> Study Planner: one place for your semester, and always a clear next step. Thank you.

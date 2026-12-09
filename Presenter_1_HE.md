# Presenter 1 — מדריך הכנה בעברית

<div dir="rtl">

**שקפים:** שקף 1 (פתיחה) + שקף 2 (FRD ומטריצת קבלה)  
**זמן דיבור:** כ-90 שניות (10 שניות פתיחה + 80 שניות תוכן)

> המטרה: להבין את הרעיונות, לא לשנן. מספרים, שעות ותאריכים הם **הנחות תכנון** – לא תוצאות שנמדדו.

## המושגים בעברית פשוטה

- **FRD – מסמך דרישות פונקציונליות** — מסמך שמתאר **מה** המערכת צריכה לעשות (לא איך). כל דרישה כתובה כפעולה שאפשר לראות ולבדוק.
- **PRD – מסמך דרישות מוצר** — המסמך שמגדיר את מטרות המוצר, את מדדי ההצלחה (KPIs) ואת היקף ה-MVP. כל שאר המסמכים נגזרים ממנו.
- **MoSCoW** — שיטה לקבוע סדר עדיפויות: Must = חובה, Should = רצוי, Could = אם יהיה זמן, Won't = לא עכשיו.
- **MVP** — הגרסה הקטנה ביותר של המוצר שכבר נותנת ערך אמיתי למשתמש.
- **Acceptance Matrix – מטריצת קבלה** — טבלה שבה כל דרישה מקבלת בדיקה: פעולה + תוצאה צפויה. כך יודעים בדיוק מתי דרישה "עובדת".
- **בדיקה מדידה** — בדיקה שהתוצאה שלה ברורה: עבר / נכשל. לא "נראה בסדר", אלא תוצאה שאפשר לבדוק.

## איך זה מתבטא ב-Study Planner

- ה-**PRD** (`KPIS & PRD.docx`) קובע את המטרות, ה-KPIs ו-7 דרישות ראשיות (FR-01 עד FR-07). ה-FRD מפרק אותן ל-**22 דרישות** (למשל FR-02.3 היא חלק מ-FR-02).
- **14 Must**: 13 מהן הן ה-MVP, ועוד אחת (דוח KPI) נמסרת בגרסה הסופית. **4 Should** (רצוי, אחרי ה-MVP), **4 Won't** (לא עכשיו, למשל Moodle וציונים).
- יש **25 בדיקות קבלה**. **18 מהן חובה ל-MVP** (AT-01 עד AT-18): ה-MVP מתקבל רק אם כולן עוברות.
- הדוגמה: **FR-02.3 – ייבוא קורסים מקובץ JSON** בלי כפילויות. **AT-09** – מייבאים את אותו קובץ פעמיים, וכל פריט מופיע פעם אחת. **AT-10** – מייבאים קובץ שבור, ומקבלים הודעת שגיאה ברורה בלי שהנתונים משתנים.

## מה הכי חשוב להבין

- דרישה אומרת **מה** צריך; בדיקה מוכיחה **שזה עובד**.
- בזכות הבדיקות, "הייבוא עובד" הופך ממשפט כללי לתוצאה שאפשר למדוד.
- שקף הפתיחה קצר מאוד (10 שניות) – רק להציג את המוצר ואת הנושא: תכנון הפרויקט.

</div>

## English speaking script

_Same text as the PowerPoint speaker notes (from `Study_Planner_Presentation_Script.md`)._

#### Slide 1 — Opening (0:10)

> Good morning. We are presenting **Study Planner**, a web app that helps students manage courses, assignments and deadlines. Today we show how we planned the project.

#### Slide 2 — FRD & Acceptance Matrix (1:20)

> Our **PRD** sets the product goals and the KPIs. The **FRD**, the Functional Requirements Document, turns it into what the product must do. It lists **twenty-two functional requirements**. We sorted them with MoSCoW. **Thirteen are Must**, and they form our MVP. One more Must, the KPI report, comes with the final release. Four are Should, and four are outside the scope for now.
>
> But a requirement is useful only if we can check it. So the **Acceptance Matrix** turns each requirement into a test, with an action and an expected result. We have **twenty-five tests**. **Eighteen are mandatory** for the MVP: the MVP is accepted only when all eighteen pass.
>
> Here is an example. **FR-02.3** says: import courses from a JSON file, with no duplicates. **AT-09** imports the same file twice, and every item must appear only once. **AT-10** imports a broken file, and the user must see a clear error. Now "import works" is something we can measure.

**Transition:** "Presenter 2 will now explain the work behind these requirements."

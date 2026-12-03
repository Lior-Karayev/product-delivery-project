# Presenter 1 — מדריך הכנה בעברית

<div dir="rtl">

**שקפים:** שקף 1 (פתיחה) + שקף 2 (FRD ומטריצת קבלה)  
**זמן דיבור:** כ-90 שניות (10 שניות פתיחה + 80 שניות תוכן)

> המטרה: להבין את הרעיונות, לא לשנן. מספרים, שעות ותאריכים הם **הנחות תכנון** – לא תוצאות שנמדדו.

## המושגים בעברית פשוטה

- **FRD – מסמך דרישות פונקציונליות** — מסמך שמתאר **מה** המערכת צריכה לעשות (לא איך). כל דרישה כתובה כפעולה שאפשר לראות ולבדוק.
- **MoSCoW** — שיטה לקבוע סדר עדיפויות: Must = חובה, Should = רצוי, Could = אם יהיה זמן, Won't = לא עכשיו.
- **MVP** — הגרסה הקטנה ביותר של המוצר שכבר נותנת ערך אמיתי למשתמש.
- **Acceptance Matrix – מטריצת קבלה** — טבלה שבה כל דרישה מקבלת בדיקה: פעולה + תוצאה צפויה. כך יודעים בדיוק מתי דרישה "עובדת".
- **בדיקה מדידה** — בדיקה שהתוצאה שלה ברורה: עבר / נכשל. לא "נראה בסדר", אלא תוצאה שאפשר לבדוק.

## איך זה מתבטא ב-Study Planner

- יש לנו **12 דרישות**: 8 Must (הן ה-MVP), 3 Should (אחרי ה-MVP), 1 Could (נדחתה).
- יש **15 בדיקות קבלה**. **11 מהן חובה ל-MVP** (AT-01 עד AT-11): ה-MVP מתקבל רק אם כולן עוברות.
- הדוגמה: **FR-04 – ייבוא אקדמי** (ייבוא קורסים ומטלות בלי כפילויות). **AT-06** – מייבאים את אותו קובץ פעמיים, וכל פריט מופיע פעם אחת. **AT-07** – מייבאים מידע שבור, ומקבלים הודעת שגיאה ברורה בלי שינוי בנתונים.

## מה הכי חשוב להבין

- דרישה אומרת **מה** צריך; בדיקה מוכיחה **שזה עובד**.
- בזכות הבדיקות, "הייבוא עובד" הופך ממשפט כללי לתוצאה שאפשר למדוד.
- שקף הפתיחה קצר מאוד (10 שניות) – רק להציג את המוצר ואת הנושא: תכנון הפרויקט.

</div>

## English speaking script

_Same text as the PowerPoint speaker notes (from `Study_Planner_Presentation_Script.md`)._

#### Slide 1 — Opening (0:10)

> Good morning. We are presenting **Study Planner**, an app that helps students manage courses, assignments and deadlines. Today we show how we planned the project.

#### Slide 2 — FRD & Acceptance Matrix (1:20)

> We start with the **FRD**, the Functional Requirements Document. It lists **twelve functional requirements**: what the product must do. We sorted them with MoSCoW. **Eight are Must**, and they form our MVP. Three are Should, for after the MVP. One is Could, and it is deferred.
>
> But a requirement is useful only if we can check it. So the **Acceptance Matrix** turns each requirement into a test, with an action and an expected result. We have **fifteen tests**. **Eleven are mandatory** for the MVP: the MVP is accepted only when all eleven pass.
>
> Here is an example. **FR-04** says: import courses and assignments, with no duplicates. **AT-06** imports the same file twice, and every item must appear only once. **AT-07** imports broken data, and the user must see a clear error. Now "import works" is something we can measure.

**Transition:** "Presenter 2 will now explain the work behind these requirements."

# MVP Demo — Presenter 2: Always know what's next

<div dir="rtl">

**הזמן שלך:** 1:20–2:40 (כ-80 שניות)  
**מה על המסך:** דמו חי: ייבוא ← דשבורד ← השלמה ← עריכה ← ייבוא חוזר ← קובץ שבור  
**מבחני קבלה שמוצגים:** AT-09, AT-16, AT-14, AT-10

> **המטרה:** להראות את ערך הליבה: סמסטר שלם נכנס בקליק, והדשבורד אומר לסטודנט מה לעשות עכשיו, בלי לאבד את מה שהוא ערך.

> להבין את הרעיונות, לא לשנן. מילים מודגשות בתסריט הן רגע להצביע על המסך.

## המושגים בעברית פשוטה

- **ייבוא JSON (FR-02.3)** — תוסף הדפדפן של Study Planner מייצא קורסים, פרקים ומטלות לקובץ JSON (schema v1). האפליקציה מייבאת אותו.
- **תצוגה מקדימה (Preview)** — אחרי שבוחרים קובץ נפתח חלון קופץ שמראה מה ייובא: כל קורס נפתח ונסגר ומציג את הפרקים והמטלות שלו, ולכל פריט תגית: New, Up to date, Keeps your edits. ליד כל קורס, פרק ומטלה יש כפתור Exclude שמוציא אותו מהייבוא (הפס בצד הופך לאדום). שום דבר לא נשמר עד שלוחצים Import, ו-Cancel סוגר בלי לשנות כלום.
- **ייבוא חוזר בלי כפילויות** — ייבוא של אותו קובץ שוב לא יוצר כפילויות ושומר עריכות של המשתמש ("kept with your edits"). זה AT-09. פריט שהמשתמש מחק לא חוזר.
- **סדר עדיפויות (FR-04.2)** — באיחור ← הקרוב ביותר בזמן ← בלי תאריך ← הושלמו. הפריט הדחוף ביותר מסומן **Next up**. החלטת PM Q5 (DEC-22). זה AT-16.
- **השלמה ≠ הגשה (FR-03.3)** — סימון Complete אומר שהסטודנט סיים. זו לא הגשה (PRD §7). רישום הגשה הוא פיצ'ר Should לגרסה הסופית.
- **קובץ לא תקין (AT-10)** — קובץ שבור או בגרסה לא נכונה מקבל הודעת שגיאה ברורה, ושום דבר בחשבון לא משתנה.

## מה עושים על המסך (לפי הסדר)

1. בדשבורד הריק לוחצים **Import JSON** ← **Choose a JSON file** ← `sample-import.json`. נפתח חלון התצוגה המקדימה.
2. מצביעים על **2 courses · 3 sections · 5 assignments**, פותחים את הקורס **Data Structures** ומראים את הפרקים והמטלות שלו. לוחצים **Import**.
3. בסיכום (**Import finished**) לוחצים **Go to the dashboard**.
4. מצביעים על **Next up** ("Read chapter 2") ועל הסדר לפי תאריך.
5. לוחצים **Complete** על הפריט העליון. הוא עובר ל-Completed, ו-**Lab 1** הופך ל-Next up.
6. לוחצים על **Homework 1: write a PRD outline** ומשנים את הכותרת ל-`Homework 1: PRD outline (draft 2)` ← **Save assignment**.
7. **מעתיקים את כתובת עמוד הקורס** משורת הכתובת (Presenter 3 צריך אותה).
8. **Import** ← **Choose a JSON file** ← אותו קובץ `sample-import.json`. בתצוגה המקדימה מצביעים על **This file adds nothing new** ועל התגית **Keeps your edits** של שיעורי הבית. לוחצים **Import**.
9. **Choose a JSON file** ← `invalid-wrong-version.json`. השגיאה מופיעה מיד, בלי תצוגה מקדימה. מצביעים על **The file was not imported / Nothing in your account was changed**.
10. מעבירים את העכבר ל-Presenter 3.

## מה הכי חשוב להעביר

- המסר: **הדשבורד עונה על שאלה אחת: מה עושים עכשיו?** זה הערך המרכזי של המוצר (PRD FR-04).
- הייבוא החוזר הוא ה"וואו" הטכני: אפשר לסנכרן כל שבוע **בלי כפילויות ובלי לאבד עריכות**.
- ייבוא מהיר מקדם את יעד הפיילוט **PT-1**: לפחות 80% יוצרים או מייבאים קורס.
- **חוק זמן:** אם בשעון 2:40 עוד לא הגעתם לקובץ השבור, מדלגים עליו (AT-10) ומעבירים מיד.

## אם משהו משתבש (Plan B)

- אם בורר הקבצים לא מוצא את הקובץ: פותחים **Paste the JSON instead**, מדביקים את התוכן ולוחצים **Preview import**. אפשר גם לגרור את הקובץ לאזור ה-Drop.
- אם שכחתם להעתיק את כתובת הקורס: Presenter 3 פותח `/courses/1` (קורס של Demo Student A), וגם הוא מחזיר Not found.

**משפט המעבר (באנגלית, בזמן שהבא בתור לוקח את העכבר):** "Presenter 3 will show why students can trust this with their data."

</div>

---

## English speaking script

_Lines that start with `>` are spoken; *[brackets]* are actions. Source: `MVP_Demo_Presentation.md`, section 5._

*[Click **Import JSON** → **Choose a JSON file** → `sample-import.json`. The preview pop-up opens.]*

> Our browser extension exports a student's courses as a JSON file. Before anything is saved, we get a **preview**: **two courses, three sections, five assignments**, and each course opens to show its sections and deadlines.

*[Open "Data Structures" in the preview → **Import** → **Go to the dashboard**.]*

> One click on **Import**, and the semester is in. No typing.

> Here is the core value. The dashboard answers one question: **what should I do next?** Overdue items come first, then the nearest deadline, then items with no date. The most urgent item is highlighted as **Next up**. That's **AT-16**, the priority rule the PM approved.

*[Click **Complete** on the top item.]*

> I finish the reading and mark it complete. It moves to Completed, and **Lab 1** becomes my next step (**AT-14**). Completing an assignment is not the same as submitting it, as the PRD requires.

*[Click "Homework 1" → change the title to "Homework 1: PRD outline (draft 2)" → **Save**. Copy the course URL from the address bar.]*

> Now the hard part: I edit an imported assignment and **import the same file again**.

*[**Import** → **Choose a JSON file** → `sample-import.json`.]*

> The preview already knows: **nothing new**, and my homework says "**Keeps your edits**".

*[**Import**.]*

> **No duplicates**, and my edit is kept (**AT-09**). Students can re-sync every week without losing their changes.

*[**Choose a JSON file** → `invalid-wrong-version.json`.]*

> A wrong file gives a clear error straight away, and **nothing in the account changes** (**AT-10**).

**Hand-over:** "*Presenter 3 will show why students can trust this with their data.*"

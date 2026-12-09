# MVP Demo — Presenter 2: Always know what's next

<div dir="rtl">

**זמן:** 1:40–3:20  
**מה מראים:** ייבוא סמסטר בקליק, הדשבורד מראה מה הבא, וייבוא חוזר שומר על השינויים של הסטודנט.

## צעד אחר צעד

1. **Import** בתפריט ← **Choose a JSON file** ← `sample-import.json`. — נפתחת תצוגה מקדימה: 2 courses · 3 sections · 5 assignments.
2. פותחים את **Data Structures** ומצביעים על **Exclude** (לא לוחצים). — אפשר להוציא פריטים מהייבוא.
3. **Import** ← **Go to the dashboard**. — הסמסטר בפנים.
4. מצביעים על **Next up** ועל הסדר. — באיחור ← הכי קרוב ← בלי תאריך ← הושלמו (AT-16).
5. **Complete** על הפריט העליון. — Lab 1 הופך ל-Next up (AT-14).
6. **Reopen** ואז שוב **Complete**. (מדלגים אם מאחרים) — השלמה ניתנת לביטול (AT-14).
7. **Homework 1** ← משנים כותרת ל-`Homework 1: PRD outline (draft 2)` ← **Save assignment**. מעתיקים את כתובת הדף. — עריכה. Presenter 3 צריך את הכתובת.
8. באותו דף: **Prepare questions for the guest lecture** ← **Delete assignment**. — מחיקה (AT-13).
9. **Import** ← שוב `sample-import.json`. מצביעים על **Keeps your edits** ועל **Skipped: you deleted it** ← **Import**. — בלי כפילויות, העריכה נשמרת, המחוק לא חוזר (AT-09).
10. **Choose a JSON file** ← `invalid-wrong-version.json`. — שגיאה ברורה, שום דבר לא משתנה (AT-10).

**משפט מעבר:** "Presenter 3 will show why students can trust this with their data."

</div>

---

## Script

_`>` = spoken · *[brackets]* = action_

*[Click **Import** in the top menu → **Choose a JSON file** → `sample-import.json`. The preview pop-up opens.]*

> Our browser extension exports a student's courses as a JSON file. Before anything is saved, we get a **preview**: **two courses, three sections, five assignments**. Each course opens to show its sections and deadlines, and anything I don't want I can **exclude** right here.

*[Open "Data Structures", point at an **Exclude** button (don't click it) → **Import** → **Go to the dashboard**.]*

> One click, and the semester is in. No typing.

> Here is the core value. The dashboard answers one question: **what should I do next?** Overdue first, then the nearest deadline, then items with no date, like Presenter 1's exercise sheet. The most urgent item is **Next up** (**AT-16**), the priority rule the PM approved.

*[Click **Complete** on the top item.]*

> I finish the reading and mark it complete. **Lab 1** becomes my next step. If I clicked by mistake, **Reopen** puts it back (**AT-14**). And completing is not submitting, as the PRD requires.

*[Click **Reopen** on the completed item, then **Complete** again. Cut this step if late.]*

*[Click "Homework 1" → change the title to "Homework 1: PRD outline (draft 2)" → **Save assignment**. Copy the course URL from the address bar.]*

*[On the same course page click "Prepare questions for the guest lecture" → **Delete assignment** (**AT-13**).]*

> Now the hard part. I edited one imported item and deleted another. What happens if I **import the same file again**?

*[**Import** (top menu) → **Choose a JSON file** → `sample-import.json`.]*

> The preview already knows: my homework **keeps my edits**, and the item I deleted is **skipped**. It doesn't come back.

*[**Import**.]*

> **No duplicates**, nothing overwritten (**AT-09**). Students can re-sync every week and stay in control.

*[**Choose a JSON file** → `invalid-wrong-version.json`.]*

> A wrong file gives a clear error straight away, and **nothing in the account changes** (**AT-10**).

**Hand-over:** "*Presenter 3 will show why students can trust this with their data.*"

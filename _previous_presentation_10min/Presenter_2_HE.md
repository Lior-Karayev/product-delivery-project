# Presenter 2 — מדריך הכנה בעברית

<div dir="rtl">

**שקפים:** 4–6 · **זמן:** כ-2.5 דקות · **נושאים:** מטריצת קבלה, Backlog מפורט, דוגמה לפירוק חבילת עבודה · **מעבר אל:** Presenter 3

> חשוב לזכור: זו **תוכנית מוצעת (proposed baseline)** לצורך הקורס. מספרים, שעות ותאריכים הם **הערכות** – לא תוצאות שנמדדו.

## מה רואים בשקפים שלי

- **שקף 4 – Acceptance Matrix:** ארבעה כרטיסי בדיקה (AT-02, AT-06, AT-07, AT-10), בכל אחד: פעולה ותוצאה צפויה. מימין – לוח "MVP gate" כחול.
- **שקף 5 – Backlog מפורט:** שלושה מספרים גדולים (18 חבילות, 66 משימות, 158 SP) וגרף עמודות של Story Points לפי תחום.
- **שקף 6 – דוגמה B-06:** תרשים זרימה של שש משימות הבת של ייבוא אקדמי, צבועות לפי תחום (Product, Backend, Frontend, Integration, QA), עם חצים שמראים סדר.

## המושגים – בעברית פשוטה

- **Acceptance Matrix – מטריצת קבלה** — לכל דרישה יש בדיקה עם תרחיש, פעולה ותוצאה צפויה. כך יודעים בצורה ברורה מתי דרישה עובדת.
- **Negative test – בדיקה שלילית** — בדיקה של מצב שגוי: סיסמה לא נכונה (AT-02) או קובץ שבור (AT-07). המערכת צריכה להגיב נכון גם כשמשהו משתבש.
- **MVP gate – שער MVP** — ה-MVP מתקבל רק אם כל 11 הבדיקות המחייבות (AT-01 עד AT-11) עוברות ואין תקלות קריטיות. כרגע כל הבדיקות במצב Not Tested.
- **Work package / child task – חבילת עבודה / משימת בת** — B-06 היא חבילת עבודה; B-06.01 עד B-06.06 הן משימות הבת שלה. ב-Backlog יש 18 חבילות ו-66 משימות בת.
- **Story Points** — יחידת הערכה יחסית של גודל ומורכבות – לא שעות. אחרי הפירוק ההערכה עלתה מ-94 ל-158 SP, כי מגלים עבודה שלא נראתה ברמה הכללית.
- **Definition of Done** — התנאי שמגדיר שמשימה הסתיימה. לדוגמה B-06.03: "ייבוא חוזר לא יוצר כפילויות".
- **Predecessor – משימה קודמת** — משימה שחייבת להסתיים לפני שמשימה אחרת מתחילה. למשל B-06.02 (parsing) מחכה ל-B-06.01 (הגדרת הפורמט).

## החלטות של הפרויקט שכדאי להבין

- כל פיצ'ר מפורק ל-**Frontend, Backend, Integration ו-QA** – כך לכל חלק יש בעלים ברור, ובדיקות מתוכננות מההתחלה ולא בסוף.
- ב-B-06 משימת המוצר (הגדרת פורמט הייבוא) היא הראשונה, כי בלי פורמט ידוע אי אפשר לבנות parsing (קשור לאילוץ C-04).
- Frontend ו-Backend עובדים **במקביל**, ו-Integration מחבר אותם – זה מקצר את הזמן.
- B-13 (המלצות, Could, 12 SP) נדחתה ולא תוזמנה.

## שאלות אפשריות מהקהל

</div>

- **Q:** Why did the estimate grow from 94 to 158 story points?  
  **A:** When we broke each package into smaller tasks, we found more work, for example integration and QA tasks for every feature.  
  <span dir="rtl">(בפירוק לפרטים מגלים עוד עבודה, למשל משימות אינטגרציה ובדיקות לכל פיצ'ר.)</span>
- **Q:** Why are all tests 'Not Tested'?  
  **A:** Because this is a plan. Tests are executed during MVP acceptance testing in Week 4 (T10).  
  <span dir="rtl">(כי זו תוכנית. הבדיקות יבוצעו בשבוע 4.)</span>
- **Q:** What does a critical defect mean for the MVP?  
  **A:** If one remains, the MVP gate is not passed, even if the tests ran.  
  <span dir="rtl">(אם נשארה תקלה קריטית – ה-MVP לא עובר את השער.)</span>

<div dir="rtl">

## טיפ להצגה

בשקף 6 עקוב/עקבי עם היד אחרי החצים משמאל לימין. סיים/י במשפט על AT-06 ו-AT-07 – זה מחבר בחזרה לשקף 4.

</div>

---

## English speaking text (same as the script and the speaker notes)

#### Slide 4 — Acceptance Matrix (0:55)

> Thank you. The **Acceptance Matrix** turns each requirement into a test. We have **fifteen tests**, AT-01 to AT-15. Every test has a scenario, an action and an expected result.
>
> For example, **AT-02** tests a wrong password: access is denied and no personal data is shown. For import we have two tests. **AT-06** imports the same file twice, and the data must appear only once. **AT-07** imports broken data: the user sees a clear error, and nothing changes. **AT-10** checks the urgency order.
>
> We also defined an **MVP gate**. The MVP is accepted only when all eleven mandatory tests, **AT-01 to AT-11**, pass, and no critical defects remain. Right now, all tests are **"Not Tested"**. This is a plan, not a result.

#### Slide 5 — Detailed Backlog (0:45)

> Next is the **Detailed Backlog**, which describes the work. We have **eighteen work packages**, B-01 to B-18, and we broke them into **sixty-six smaller tasks**. Each task has a discipline, an owner, a definition of done and predecessors.
>
> After this breakdown, our estimate grew from **ninety-four to one hundred fifty-eight story points**. Story points are relative estimates, not hours. The chart shows that **Backend and QA** are the largest parts of the work. Every feature has its own QA task, so testing is planned from the start, not left for the end. One package, personal recommendations, is deferred.

#### Slide 6 — Work package example: B-06 Academic Import (0:50)

> Here is one example: **B-06, Academic Import**. It implements FR-04, and it is our biggest package, with twenty-one story points.
>
> First, a **Product** task defines the import format. Then **Backend** builds parsing and validation, and then duplicate-safe saving. At the same time, **Frontend** builds the import screen. **Integration** connects both sides. Finally, **QA** tests valid files, duplicates and broken data, which are exactly tests AT-06 and AT-07.
>
> So one requirement becomes six small tasks, with a clear order and clear owners. Now Presenter 3 will explain what limits our plan.

**Transition to Presenter 3:** "...Now Presenter 3 will explain what limits our plan."

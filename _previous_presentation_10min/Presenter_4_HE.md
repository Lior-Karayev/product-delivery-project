# Presenter 4 — מדריך הכנה בעברית

<div dir="rtl">

**שקפים:** 10–12 · **זמן:** כ-2.5 דקות · **נושאים:** תרשים גאנט, מפת תלויות, עקיבות מקצה לקצה וסיום · **מעבר אל:** שאלות מהקהל

> חשוב לזכור: זו **תוכנית מוצעת (proposed baseline)** לצורך הקורס. מספרים, שעות ותאריכים הם **הערכות** – לא תוצאות שנמדדו.

## מה רואים בשקפים שלי

- **שקף 10 – Gantt:** תרשים הגאנט הקיים (17 חבילות עבודה + 2 אבני מסירה על רשת של חצאי שבועות) וארבעה נתונים מימין: 17 חבילות, 17/19 על הנתיב הקריטי, 2 שבועות חוצץ, 7 אבני דרך.
- **שקף 11 – Dependency Map:** מפת התלויות המלאה, הגדלה של שער ה-MVP (T10 → חוצץ → T11) ושלושה נתונים: 46 קשרים, אדום = שרשרת קריטית, T14–T16 ניתנים להסרה.
- **שקף 12 – עקיבות וסיום:** שרשרת של שישה צעדים: FR-04 → AT-06·AT-07 → B-06 → T07 → T10 → M4, ואז "Thank you — questions?".

## המושגים – בעברית פשוטה

- **Gantt Chart** — טבלה עם ציר זמן: כל שורה היא חבילת עבודה וכל פס מראה מתי היא מתבצעת. אצלנו כל שבוע מחולק לחצי a (שני–רביעי בצהריים) וחצי b (רביעי בצהריים–שישי).
- **Critical Path – נתיב קריטי** — שרשרת המשימות שאין לה זמן פנוי (Float = 0). עיכוב בה מעכב את המסירה. אצלנו 17 מתוך 19 פריטים קריטיים – לכן אנחנו מגינים עליהם בחוצצים.
- **Float – מרווח** — כמה אפשר לאחר משימה בלי לעכב את הפרויקט. רק ל-T14 ול-T16 יש מרווח (חצי שבוע).
- **Dependency types – סוגי תלות** — FS (Finish-to-Start): מתחילים אחרי שהקודמת נגמרת. SS (Start-to-Start): מתחילים אחרי שהקודמת התחילה. FF (Finish-to-Finish): מסיימים אחרי שהקודמת הסתיימה. יש לנו 18 FS, ‏16 SS, ‏12 FF.
- **Lag – השהיה** — "SS+0.5w" אומר: להתחיל חצי שבוע אחרי שהמשימה הקודמת התחילה.
- **Descoping – הורדת היקף** — T14–T16 (פיצ'רים מסוג Should) מסומנים כניתנים להסרה. אם נאחר – נוריד אותם, והמסירה הסופית לא תזוז.

## החלטות של הפרויקט שכדאי להבין

- תכנון ברזולוציה של **חצי שבוע** (DEC-01) – מאפשר לתזמן 66 משימות קטנות בצורה מדויקת.
- **שלושה חוצצים** (סה"כ 2 שבועות) במקום מרווח בכל משימה – כי כמעט הכול על הנתיב הקריטי.
- **הפיילוט מתחיל רק אחרי מסירת ה-MVP** (DEC-13) – כדי שהמשתמשים יבדקו את המוצר האמיתי.
- סדר הורדת ההיקף המוצע אם יש עיכוב: T15 (תזכורות) → T16 (סינון) → T14 (התקדמות).

## שאלות אפשריות מהקהל

</div>

- **Q:** Why are almost all tasks critical?  
  **A:** The work packages are strongly connected, so there is little free time. That is why we protect the deadlines with three buffers.  
  <span dir="rtl">(המשימות מחוברות חזק, ולכן אין הרבה זמן פנוי. בגלל זה יש שלושה חוצצים.)</span>
- **Q:** What happens if the MVP is late?  
  **A:** First we use the MVP buffer in week five. If that is not enough, we escalate and remove Should features.  
  <span dir="rtl">(קודם משתמשים בחוצץ של שבוע 5, ואם לא מספיק – מורידים פיצ'רים מסוג Should.)</span>
- **Q:** Why do the Gantt dates say 2027?  
  **A:** The start date is a placeholder in the plan. We plan in weeks, and the dates update automatically when the real start date is set.  
  <span dir="rtl">(תאריך ההתחלה הוא זמני; התאריכים מתעדכנים אוטומטית.)</span>

<div dir="rtl">

## טיפ להצגה

בשקף 11 הצביע/י על ההגדלה (zoom) – קשה לקרוא את המפה המלאה מרחוק. בשקף 12 אמור/אמרי את המזהים לאט, ובסוף הזמן/י שאלות.

</div>

---

## English speaking text (same as the script and the speaker notes)

#### Slide 10 — Gantt Chart (0:50)

> Thank you. The **Gantt Chart** is the detailed version of the roadmap. It has **seventeen work packages** and two delivery milestones, and each work package matches one backlog package. We plan in **half-weeks**, so every week has an "a" half and a "b" half. For example, T07, Academic Import, starts in week one, half a, and ends in week three, half b.
>
> The **red dashed lines** are the two deadlines: the end of week five and the end of week eight. The light orange bars are the **three buffers**, two weeks in total. Seventeen of nineteen items are on the **critical path**. This means that a delay in almost any task uses up buffer time, so we will track the buffers every week.

#### Slide 11 — Dependency Map (0:50)

> The **Dependency Map** shows why the Gantt looks this way. Each box is a work package, and each arrow shows what must happen before what. We have **forty-six links** of three types: finish-to-start, start-to-start and finish-to-finish.
>
> The **red arrows** are the critical chain. In the zoom you can see the **MVP gate**: integration and acceptance testing, then the MVP buffer, then MVP delivery. The Should features, like reminders and filtering, are **optional**. If we are late, we can remove them, and the final delivery still works.

#### Slide 12 — Traceability and close (0:50)

> To finish, let's connect everything with one example. **FR-04**, academic import, is tested by **AT-06 and AT-07**. It is built in backlog package **B-06**, with six tasks. It is scheduled as **T07**, in weeks one to three, on the critical path. It is verified in **T10**, MVP acceptance testing, and delivered at milestone **M4**, at the end of week five.
>
> Our plan has the same links for all twelve requirements. If a requirement changes, we can quickly see which tests, tasks and dates change with it. This makes the plan easy to check and easy to update. Thank you. We are happy to take your questions.

**Closing:** Presenter 4 invites questions; any presenter answers questions about their own slides.

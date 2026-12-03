# Presenter 3 — מדריך הכנה בעברית

<div dir="rtl">

**שקפים:** 7–9 · **זמן:** כ-2.5 דקות · **נושאים:** אילוצים, משאבים, Product Roadmap · **מעבר אל:** Presenter 4

> חשוב לזכור: זו **תוכנית מוצעת (proposed baseline)** לצורך הקורס. מספרים, שעות ותאריכים הם **הערכות** – לא תוצאות שנמדדו.

## מה רואים בשקפים שלי

- **שקף 7 – אילוצים:** שישה כרטיסים (C-01 עד C-06). בכל כרטיס: האילוץ ו"תגובת התוכנית" בירוק. C-07 ו-C-08 בשורה בתחתית.
- **שקף 8 – משאבים:** ארבעה חברי צוות עם תפקיד ושעות מתוכננות; גרף שעות צוות לפי שבוע (ראש הציר = 60 שעות קיבולת); תיבה כתומה עם הנחת ההערכה.
- **שקף 9 – Roadmap:** ציר זמן אחד של 8 שבועות, ארבעה שלבים, שבע אבני דרך, ושני שערים באדום: MVP בסוף שבוע 5 ומסירה סופית בסוף שבוע 8.

## המושגים – בעברית פשוטה

- **Constraint – אילוץ** — מגבלה שהפרויקט חייב לעבוד בתוכה: זמן, אנשים, תקציב, מערכות חיצוניות, פרטיות, פיילוט. לכל אילוץ יש תגובה בתוכנית.
- **Resource – משאב** — מה שעומד לרשותנו: 4 חברי צוות, כלים (GitHub, כלי פיתוח, AI), תשתית ענן חינמית, מתנדבים לפיילוט, המרצה.
- **Capacity – קיבולת** — כמה שעות זמינות. ההנחה: 15 שעות לאדם בשבוע → 60 שעות לצוות בשבוע → 480 שעות בסך הכול.
- **Estimation assumption – הנחת הערכה** — 1 Story Point ≈ 1.5 שעות. זו הנחה (A11), לא מדידה. נבדוק אותה אחרי שבועות 1–2; אם היא שגויה – נוריד פיצ'רים מסוג Should.
- **Product Roadmap** — תמונה ברמה גבוהה: שלבים ואבני דרך בלבד, בלי משימות, בעלים או Story Points. מראה מה ומתי – לא איך.
- **Buffer – חוצץ זמן** — זמן שמור בלי עבודה מתוכננת שמגן על תאריך יעד. בסך הכול 2 שבועות: חוצץ MVP (שבוע 5), חוצץ מזין (W7b) וחוצץ פרויקט (W8b).

## החלטות של הפרויקט שכדאי להבין

- **שבוע 5 כמעט ריק בכוונה** (3 שעות בלבד) – זה חוצץ ה-MVP שמגן על המסירה בסוף שבוע 5.
- בגלל **C-04** (מקור ייבוא אחד) – הגדרת פורמט הייבוא (B-06.01) מתוזמנת כבר בשבוע 1.
- בגלל **C-05** (פרטיות) – כל חשבון מבודד, ונבדק ב-AT-02 וב-AT-09.
- סך השעות של הצוות נמוך מהקיבולת בכל שבוע, אבל **חלק מהחברים מגיעים ל-100% בשבוע מסוים** – לכן בודקים עומס כל שבוע.
- חלוקת התפקידים והשעות היא **הצעה** שהצוות צריך לאשר (C-02).

## שאלות אפשריות מהקהל

</div>

- **Q:** What if one story point takes more than 1.5 hours?  
  **A:** We check it after Weeks 1–2. If it is higher, we first use the buffers and then remove Should features, starting with reminders.  
  <span dir="rtl">(נבדוק אחרי שבועיים. אם זה יותר – נשתמש בחוצצים ואז נוריד פיצ'רים מסוג Should.)</span>
- **Q:** Why is week five almost empty?  
  **A:** It is the MVP buffer. It protects the MVP delivery at the end of week five.  
  <span dir="rtl">(זה חוצץ ה-MVP שמגן על תאריך המסירה.)</span>
- **Q:** Why is the roadmap so simple?  
  **A:** On purpose. It is for a quick overview. The details are in the Gantt Chart and the Dependency Map.  
  <span dir="rtl">(בכוונה – זו סקירה מהירה, הפרטים בגאנט ובמפת התלויות.)</span>

<div dir="rtl">

## טיפ להצגה

בשקף 8 אמור/אמרי בבירור את המילה assumption – חשוב שהמרצה ישמע שאלה הערכות ולא תוצאות. בשקף 9 הצביע/י על שני השערים האדומים.

</div>

---

## English speaking text (same as the script and the speaker notes)

#### Slide 7 — Constraints (0:50)

> Thank you. Every project has limits. We listed **eight constraints**. Here are six.
>
> **Time:** eight weeks, with the MVP at the end of week five, so Must work comes first. **People:** four students, and our weekly hours are not confirmed yet. **Budget:** we use only free tools. **External systems:** we support one import source, so we define the format in the first week. **Privacy:** this is personal academic data, so every account is isolated. And the **pilot:** we still need to recruit volunteers before week six.
>
> Two more constraints, other courses and free-tier limits, are handled with buffers and weekly checks.

#### Slide 8 — Resources (0:45)

> Our resources are **four team members** with clear roles. Member 1 is the product owner and integrator. Member 2 does UX and front-end. Member 3 does back-end and data. And Member 4 does import, QA and DevOps.
>
> The chart shows **planned team hours per week**. The top of the chart is our capacity: sixty hours per week. The team stays below capacity, but some members reach their limit in single weeks, so we review the load weekly. Week five is almost empty on purpose: it is the MVP buffer.
>
> One important note: these hours are based on an **assumption**. We assume fifteen hours per person per week, and one story point is about one and a half hours. We will check this after the first two weeks.

#### Slide 9 — Product Roadmap (0:55)

> Now, the **Product Roadmap**: the simplest view of our schedule, with four phases on one timeline.
>
> **Phase one**, design and foundation, in weeks one and two. **Phase two**, MVP build and release, from week one to week five. **Phase three**, pilot and improvements. And **phase four**, final testing and closure.
>
> The two big gates are in red. The **MVP is delivered at the end of week five**, and the **final product at the end of week eight**. The hatched areas are **time buffers**. They protect our deadlines.
>
> For the details, Presenter 4 will show you the Gantt Chart and the Dependency Map.

**Transition to Presenter 4:** "...For the details, Presenter 4 will show you the Gantt Chart and the Dependency Map."
